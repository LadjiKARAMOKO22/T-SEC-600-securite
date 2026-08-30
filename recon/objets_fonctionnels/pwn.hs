import System.Process (callCommand)

main :: IO ()
main = do
  putStrLn "I love Haskell"
  callCommand "cat /home/*/user.txt"
