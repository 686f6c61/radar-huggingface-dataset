# YuvrajSingh9886/mathy-sft-lora-k1

## Resumen

`YuvrajSingh9886/mathy-sft-lora-k1` es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `HuggingFaceTB/SmolLM2-360M-Instruct`, orientado a tareas de razonamiento matemático y evaluado sobre el conjunto de test de GSM8K. Lo publica el usuario YuvrajSingh9886 bajo licencia Apache 2.0 y forma parte de una familia de experimentos denominada "Mathy", con variantes identificadas por el parametro `k` (en este caso `k1`).

El modelo hereda la arquitectura y el tamano del base: un transformer decoder-only de 360 millones de parametros con ventana de contexto de 2.048 tokens, disenado originalmente por Hugging Face para instrucciones ligeras en dispositivos de recursos limitados. El adaptador anade un ajuste especifico para resolver problemas aritmeticos de varios pasos, un caso de uso donde los modelos pequenos suelen fallar por falta de capacidad de razonamiento encadenado.

Su relevancia es principalmente experimental: se trata de un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin model card extendida ni resultados de evaluacion publicados en el repositorio. Resulta util como referencia para quien quiera reproducir o comparar tecnicas de SFT con LoRA sobre modelos de menos de 500 millones de parametros en tareas de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (heredada de SmolLM2-360M-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el base soporta cuantizacion a 8 y 4 bits via GGUF/llama.cpp) |
| Idiomas soportados | No disponibles en la model card; el base SmolLM2 esta entrenado principalmente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |
| Modelo base | HuggingFaceTB/SmolLM2-360M-Instruct |
| Tamano del repositorio | 0.0 GB (adaptador ligero) |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA sobre `SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parametros con atencion de tipo grouped-query y contexto de 2.048 tokens. Al ser un adaptador LoRA, no se modifica el peso completo del modelo base: se anaden matrices de bajo rango en las capas de atencion y proyeccion, lo que reduce drasticamente el numero de parametros entrenables y el coste de almacenamiento (el repositorio ocupa 0,0 GB).

El entrenamiento se centra en el dataset GSM8K (problemas aritmeticos de varios pasos en ingles) y se evalua sobre el split de test con tres semillas y `eval-k=1`. La nomenclatura `k1` indica que la evaluacion usa una unica muestra por problema (greedy o k=1), y la model card especifica que solo se conserva el checkpoint final (`final/`), sin checkpoints intermedios. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. Los artefactos del dataset se publican en el repositorio `YuvrajSingh9886/Mathy/sft/lora-k1/`.

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos, orientado a problemas de tipo GSM8K.
- Resolucion de problemas matematicos en ingles (el dataset GSM8K es en ingles).
- Capacidad de seguir instrucciones heredada de `SmolLM2-360M-Instruct`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el base SmolLM2-360M-Instruct no lo documenta de forma destacada).
- Soporte de agentes y razonamiento multi-paso: limitado por el tamano del modelo y la ventana de 2.048 tokens.
- Capacidades multilingues: no disponibles; el base esta entrenado principalmente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluacion academica de tecnicas de SFT con LoRA: el adaptador sirve como punto de comparacion reproducible para medir cuanto mejora un modelo de 360M en GSM8K tras un ajuste supervisado, usando el checkpoint `final/` y `eval-k=1` sobre tres semillas.
- Prototipado de tutores de matematicas basicas: con 360M de parametros y 2.048 tokens de contexto, el modelo puede desplegarse en un portatil o en un movil para resolver problemas aritmeticos de primaria y secundaria en ingles, con coste de inferencia minimo.
- Generacion de cadenas de razonamiento sinteticas: el adaptador puede usarse para producir soluciones paso a paso de problemas GSM8K que sirvan como datos de entrenamiento para modelos mayores.
- Clasificacion y verificacion de soluciones matematicas: dado un problema y una respuesta candidata, el modelo puede comprobar si el resultado final es correcto, aprovechando su ajuste especifico en el dominio.
- Despliegue en entornos con restricciones de memoria: al ser un adaptador LoRA sobre un base de 360M, puede combinarse con cuantizacion a 4 u 8 bits y ejecutarse en CPU o en GPUs de gama baja (por ejemplo, una GTX 1650 con 4 GB de VRAM), lo que permite integrarlo en aplicaciones de escritorio o edge.
- Investigacion sobre olvido catastrofico: comparar el rendimiento del adaptador en tareas generales frente al base original permite estudiar cuanto conocimiento general se pierde al especializar un modelo pequeno en un dominio concreto.
- Benchmarking de pipelines de evaluacion: el formato de evaluacion (GSM8K test, 3 semillas, k=1) es directamente reutilizable para validar frameworks de evaluacion como lm-evaluation-harness o similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se realizo una evaluacion sobre GSM8K test con tres semillas y `eval-k=1`, pero no incluye las cifras obtenidas ni comparaciones con el modelo base u otros adaptadores de la familia "Mathy".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16 para el base de 360M, mas el adaptador LoRA (unos pocos MB); en cuantizacion de 4 bits puede bajar a 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador LoRA, llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM y TGI (menos habituales para un modelo de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion de decenas de tokens por segundo en GPU consumer y de unos pocos tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuvrajSingh9886/mathy-sft-lora-k1 | 360M (base) + LoRA | 2.048 | SFT en GSM8K | Apache 2.0 | Hugging Face (0 descargas) |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360M | 2.048 | Instrucciones generales | Apache 2.0 | Hugging Face (muy popular) |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | Instrucciones generales y matematicas | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1.200M | 131.072 | Instrucciones generales | Llama 3.2 Community License | Hugging Face |

El adaptador de este repositorio se diferencia de los modelos anteriores por estar especializado exclusivamente en GSM8K mediante LoRA, mientras que los demas son modelos base o instructivos de proposito general. No hay datos de rendimiento publicados para este adaptador, por lo que no es posible establecer una comparacion cuantitativa con ellos.

## Limitaciones y advertencias

- No se han publicado resultados de evaluacion ni cifras de GSM8K en el repositorio, por lo que no es posible verificar su rendimiento real.
- El modelo base SmolLM2-360M-Instruct esta entrenado principalmente en ingles; el adaptador hereda esa limitacion y el dataset GSM8K tambien es en ingles.
- La ventana de contexto de 2.048 tokens limita la resolucion de problemas largos o conversaciones multi-turno extensas.
- Un modelo de 360M tiene una capacidad de razonamiento aritmetico intrinsecamente limitada; es probable que falle en problemas con muchos pasos o numeros grandes.
- Riesgo de alucinacion en la generacion de pasos intermedios: los modelos pequenos tienden a producir cadenas de razonamiento plausibles pero incorrectas.
- El adaptador solo se publica como LoRA; es necesario cargarlo junto al base o fusionarlo antes de desplegarlo en motores como llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo experimental sin evaluacion publicada se recomienda precaucion antes de llevarlo a produccion.
- El repositorio tiene 0 descargas y 0 likes, y la model card es minima; no hay garantia de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/YuvrajSingh9886/mathy-sft-lora-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset de artefactos de entrenamiento mencionado en la model card: https://huggingface.co/YuvrajSingh9886/Mathy/sft/lora-k1
- Dataset GSM8K (referencia): https://huggingface.co/datasets/openai/gsm8k
