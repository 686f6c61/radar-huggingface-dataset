# YijiaFan/DGA-LLaDA-8B

## Resumen

DGA-LLaDA-8B es un conjunto de checkpoints de adaptadores LoRA (PEFT) entrenados mediante DGA (Diffusion-Gibbs Alignment), un metodo de aprendizaje por refuerzo para modelos de lenguaje de difusion presentado en ACL 2026. El modelo se construye sobre el modelo base GSAI-ML/LLaDA-8B-Instruct, un diffusion language model de 8.000 millones de parametros que genera texto mediante un proceso de difusion iterativo en lugar de la decodificacion autoregresiva clasica.

El repositorio contiene cinco subcarpetas, una por tarea (GSM8K, MATH500, Countdown, Sudoku y codigo), y cada una incluye dos adaptadores: el adaptador de politica (LoRA con r = 128 y alpha = 64), que es el modelo evaluado en el articulo, y el adaptador de energia (LoRA con r = 32 mas una cabeza MLP), que se emplea durante el entrenamiento y para el analisis de energia. La generacion solo requiere el adaptador de politica.

Su relevancia radica en que demuestra que el aprendizaje por refuerzo basado en alineamiento de Gibbs por energia puede aplicarse eficazmente a modelos de difusion para lenguaje, una familia emergente que plantea desafios distintos a los de los transformers autoregresivos. Los resultados reportados incluyen GSM8K 82,9 %, MATH500 36,6 %, Countdown 76,6 %, Sudoku 91,6 %, HumanEval 34,8 % y MBPP 45,9 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para lenguaje (LLaDA) con adaptadores LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; el modelo base LLaDA-8B-Instruct tiene 8.000 millones |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion usa longitudes de generacion de 256 y 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA PEFT y cabeza MLP de energia) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct, un diffusion language model que genera secuencias completas mediante denoising iterativo en lugar de prediccion token a token. Sobre ese tronco se aplican adaptadores LoRA: el de politica con rango 128 y alpha 64, y el de energia con rango 32 junto a una cabeza MLP (`energy_head.safetensors`) que modela una funcion de energia E_phi.

El entrenamiento sigue el metodo DGA (Diffusion-Gibbs Alignment), un esquema de aprendizaje por refuerzo para modelos de difusion basado en alineamiento de Gibbs por energia. La evaluacion emplea decodificacion greedy, longitud de bloque 32 y un numero de pasos igual a la longitud dividida por 2. El checkpoint de politica es el mejor checkpoint de desarrollo de cada ejecucion; el modelo de energia corresponde al ultimo estado guardado del entrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO clasicos.

## Capacidades

- Generacion de texto mediante difusion iterativa con decodificacion por bloques.
- Razonamiento matematico y aritmetico: evaluado en GSM8K y MATH500.
- Resolucion de problemas de conteo y restricciones: evaluado en Countdown.
- Resolucion de Sudoku: evaluado con 91,6 % de acierto.
- Generacion de codigo: evaluado en HumanEval y MBPP.
- Analisis de energia: el adaptador de energia permite puntuar completaciones (valores bajos indican preferencia).
- Soporte de tool calling, agentes y modo de razonamiento explicito: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Razonamiento matematico de nivel escolar: el checkpoint `gsm8k/policy` alcanza 82,9 % en GSM8K con longitud 256, adecuado para resolver problemas aritmeticos de varios pasos en entornos educativos o de evaluacion automatica.
- Problemas matematicos avanzados: el checkpoint `math/policy` obtiene 36,6 % en MATH500 (38,2 % con longitud 512), util para experimentacion en razonamiento simbolico y comparacion de metodos de RL sobre modelos de difusion.
- Tareas de restriccion y conteo: el checkpoint `countdown/policy` logra 76,6 %, aplicable a puzzles numericos y generacion de soluciones bajo restricciones.
- Resolucion de Sudoku: con 91,6 % de acierto, el checkpoint `sudoku/policy` sirve para validar capacidades de planificacion global, ya que la difusion genera la rejilla completa de forma conjunta.
- Generacion de codigo: el checkpoint `code/policy` obtiene 34,8 % en HumanEval y 45,9 % en MBPP, util como linea base para investigacion en RL aplicado a modelos de difusion para programacion.
- Investigacion en alineamiento de modelos de difusion: los adaptadores de energia permiten estudiar la funcion de energia aprendida y comparar completaciones, lo que facilita experimentos reproducibles con el harness del repositorio.
- Evaluacion reproducible: el repositorio incluye scripts (`scripts/eval_test.sh`) y el dataset `YijiaFan/DGA-artifacts` con generaciones de test y splits de entrenamiento, adecuado para replicar resultados en 2 o 4 GPU.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Longitud |
|---|---|---|---|
| GSM8K | Test Pass@1 | 82,9 % | 256 |
| GSM8K | Test Pass@1 | 83,4 % | 512 |
| MATH500 | Test Pass@1 | 36,6 % | 256 |
| MATH500 | Test Pass@1 | 38,2 % | 512 |
| Countdown | Test Pass@1 | 76,6 % | 256 |
| Sudoku | Test Pass@1 | 91,6 % | 256 |
| HumanEval | Pass@1 | 34,8 % | 256 |
| MBPP | Pass@1 | 45,9 % | 256 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 4,3 GB y el modelo base LLaDA-8B-Instruct requiere memoria acorde a sus 8.000 millones de parametros.
- GPU recomendadas: el harness de evaluacion se ejecuta con 4 GPU o 2 GPU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa PyTorch 2.7.1 con CUDA 12.8, la libreria `peft` y el codigo del repositorio `waltstephen/DGA`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DGA-LLaDA-8B | Adaptadores sobre base de 8B | No disponible | MIT | Hugging Face (YijiaFan/DGA-LLaDA-8B) |
| GSAI-ML/LLaDA-8B-Instruct | 8B | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de difusion para lenguaje o con modelos autoregresivos de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; los resultados en MATH500 (36,6 %) y HumanEval (34,8 %) indican margen de error considerable en tareas complejas.
- Limitaciones de contexto e idioma: el modelo solo soporta ingles y no se especifica la longitud maxima de contexto; las evaluaciones se limitan a 256 y 512 tokens de generacion.
- Restricciones de licencia: licencia MIT, que permite uso comercial, aunque el modelo base LLaDA-8B-Instruct tiene su propia licencia no detallada aqui.
- Caveats para produccion: se trata de checkpoints de investigacion por tarea, no de un modelo generalista; la generacion requiere el adaptador de politica y el harness del repositorio, y la evaluacion esta pensada para 2 o 4 GPU. El modelo de energia solo se usa en entrenamiento y analisis.

## Enlaces

- Hugging Face: https://huggingface.co/YijiaFan/DGA-LLaDA-8B
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Dataset de artefactos: https://huggingface.co/datasets/YijiaFan/DGA-artifacts
- Repositorio GitHub: https://github.com/waltstephen/DGA
- Articulo (ACL 2026): Reinforcement Learning for Diffusion LLMs via Energy-Based Gibbs Alignment (Fan, Yang, Liu, Cai, Wang, Wang y Zhang)
