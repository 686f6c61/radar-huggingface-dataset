# shashanth-27xA9/SuperExpert-OnDevice-MoE

## Resumen

SuperExpert-OnDevice-MoE es un repositorio de modelos comprimidos para inferencia en dispositivo, publicado por el usuario shashanth-27xA9 (Shashanth Athukuri). No se trata de un modelo entrenado desde cero, sino de una cartera (portfolio) de pesos derivados de lanzamientos upstream de pesos abiertos (Qwen3-30B-A3B, gpt-oss-120b, GLM-4-9B-0414, DeepSeek-R1-0528-Qwen3-8B, Qwen3-8B, Qwen2.5-Coder-7B-Instruct y Qwen3-4B), convertidos a GGUF y, en el caso de los MoE masivos, reducidos mediante una tecnica propia denominada "Streaming Shard-by-Shard Super-Expert MoE Consolidation".

La propuesta tecnica consiste en eliminar expertos enrutados poco relevantes en modelos MoE de 128 a 288 expertos, conservando los top-K "Super-Expertos" por capa (32E o 16E según el caso) y ajustando en paralelo los router gates y el recuento de expertos del config. Los pesos resultantes se convierten con el script upstream `convert_hf_to_gguf.py` y se cuantizan con `llama-quantize` en `Q4_K_M` o `MXFP4` nativo, forzando tensores de hasta 4 dimensiones para maxima compatibilidad con Ollama, LM Studio, Jan y `llama-cpp-python`.

El repositorio declara 8.190.735.360 parametros de pesos completos en los metadatos del Hub y ocupa 16,9 GB. Su relevancia actual reside en la promesa de llevar modelos frontera de gran tamano a hardware de consumo mediante compresion selectiva de expertos, aunque el proyecto se encuentra en fase temprana: cero descargas, cero likes y varios de los modelos marcados como "Building & Streaming via Kaggle" o "Verified & Syncing Benchmarks".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con reduccion de expertos enrutados; modelos base de Qwen3, Qwen2.5, GLM-4 y gpt-oss |
| Parametros totales | 8.190.735.360 (metadatos del Hub, conjunto del repo); el recuento por modelo individual no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_K_M` (GGUF) y `MXFP4` nativo (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como formato intermedio de conversion) |

## Arquitectura y entrenamiento

Los modelos no se entrenan; se derivan de tres etapas declaradas de procesamiento. Primero, una consolidacion streaming de expertos MoE: para modelos con 128-288 expertos enrutados se carga un shard safetensors cada vez (aproximadamente 4-5 GB), se puntuan de forma determinista las normas de saliencia del router de cada experto, se retienen los top-K Super-Expertos por capa (32E o 16E) y se recortan en lockstep los gates del router y el numero de expertos del config, liberando los shards origen sobre la marcha. Segundo, conversion a GGUF con `convert_hf_to_gguf.py` y cuantizacion con `llama-quantize` en `Q4_K_M` o `MXFP4` nativo, con tensores de hasta 4 dimensiones para compatibilidad total con Ollama, LM Studio, Jan y `llama-cpp-python`. Tercero, verificacion empirica con generacion de texto en vivo y evaluacion en ARC-Challenge y GSM8K.

Los modelos base citados son `openai/gpt-oss-120b`, `Qwen/Qwen3-30B-A3B`, `zai-org/GLM-4-9B-0414`, `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`, `Qwen/Qwen3-8B`, `Qwen/Qwen2.5-Coder-7B-Instruct` y `zai-org/GLM-5.3-Flash`. No se detalla el numero de tokens de entrenamiento, la composicion de dataset ni si hubo RLHF o DPO, por tratarse de pesos upstream reempaquetados. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas, segun la evaluacion declarada en GSM8K.
- Conocimiento general y resolucion de preguntas, segun ARC-Challenge.
- Codigo, en la variante derivada de Qwen2.5-Coder-7B-Instruct.
- Razonamiento de cadena de pensamiento, en las variantes derivadas de modelos Qwen3 y DeepSeek-R1 (la model card no detalla etiquetas think).
- Reduccion de huella de memoria mediante seleccion de Super-Expertos en modelos MoE.
- Compatibilidad con toolchains de inferencia local (Ollama, LM Studio, Jan, `llama-cpp-python`).
- Soporte de tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Prototipado de modelos MoE frontera en portatiles: las variantes Qwen3-30B-A3B (128 a 32E) y gpt-oss-120b (128 a 16E) comprimidas en GGUF Q4_K_M y MXFP4 permiten experimentar con arquitecturas MoE de gran tamano sin disponer de un cluster de GPUs, cargando los pesos shard a shard mediante llama.cpp.
- Asistencia de programacion local: la variante Qwen2.5-Coder-7B-Instruct en Q4_K_M (4,68 GB) puede integrarse en editores y plugins compatibles con `llama-cpp-python` para autocompletado y explicacion de codigo sin enviar datos a la nube.
- Evaluacion reproducible de cuantizacion: el repositorio incluye un cuaderno de Google Colab que ejecuta evaluaciones de GSM8K y ARC-Challenge, util para comparar el efecto de la compresion y de la cuantizacion frente a los pesos upstream.
- Razonamiento matematico offline: la variante DeepSeek-R1-0528-Qwen3-8B en Q4_K_M (5,03 GB) sirve para resolver problemas de varios pasos en entornos sin conectividad, donde la cadena de pensamiento es deseable.
- Investigacion sobre poda de MoE: el pipeline de puntuacion de saliencia del router es reutilizable para analizar que expertos contribuyen mas a cada capa en Qwen3-30B-A3B o GLM-5.3-Flash, y para construir variantes con distintos valores de K.
- Ejecucion de chatbots de conversacion general: las variantes GLM-4-9B-0414 (6,17 GB) y Qwen3-8B (5,03 GB) en Q4_K_M son candidatas para interfaces Gradio o servidores llama.cpp locales con vocabulario en ingles.
- Despliegue en GPU de gama media para demostraciones: las variantes mas pequenas (Qwen3-4B en 2,50 GB) caben en tarjetas de 8-12 GB y permiten demos en vivo de la cartera comprimida.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que las ejecuciones de ARC-Challenge y GSM8K en GPU T4 se publicaran en el directorio `benchmarks/` al completarse el evaluador, y afirma que no hay estimaciones sinteticas ni especulativas.

## Requisitos de hardware

- VRAM para Qwen3-4B Q4_K_M (2,50 GB de fichero): aproximadamente 3-4 GB con contexto moderado; cabe en GPUs consumer de 8 GB como RTX 3060, RTX 4060 o RTX 4070.
- VRAM para Qwen2.5-Coder-7B-Instruct Q4_K_M (4,68 GB): aproximadamente 5-6 GB; cabe en RTX 3080 10 GB, RTX 4070 12 GB y similares.
- VRAM para DeepSeek-R1-0528-Qwen3-8B Q4_K_M (5,03 GB) y Qwen3-8B Q4_K_M (5,03 GB): aproximadamente 6-7 GB; cabe en RTX 4070 Ti 12 GB o RTX 4080 16 GB.
- VRAM para GLM-4-9B-0414 Q4_K_M (6,17 GB): aproximadamente 7-8 GB; requiere al menos 12 GB para contexto amplio.
- VRAM para Qwen3-30B-A3B SuperExpert (128 a 32E) y gpt-oss-120b SuperExpert (128 a 16E): el repositorio completo ocupa 16,9 GB, pero los tamanos finales por variante no estan disponibles; se espera que las variantes MoE comprimidas requieran tarjetas de 16-24 GB, aunque no hay cifra confirmada.
- GPU recomendadas: la model card cita ejecucion en T4 (Colab y Kaggle); para modelos de 4-9B en Q4_K_M son suficientes T4, RTX 3060 12 GB o superiores; para las variantes MoE comprimidas no disponibles.
- Opciones de despliegue: Ollama, LM Studio, Jan, `llama-cpp-python` y llama.cpp, segun la model card; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| SuperExpert-OnDevice-MoE (Q4_K_M / MXFP4) | 8.190.735.360 en el repo | no disponible | GGUF | Apache 2.0 | Publicado, 0 descargas |
| Qwen3-8B (upstream) | 8B | no disponible | safetensors | Apache 2.0 | Lanzamiento oficial |
| Qwen3-30B-A3B (upstream) | 30B totales, 3B activos | no disponible | safetensors | Apache 2.0 | Lanzamiento oficial |
| DeepSeek-R1-0528-Qwen3-8B (upstream) | 8B | no disponible | safetensors | MIT (segun el autor upstream) | Lanzamiento oficial |
| GLM-4-9B-0414 (upstream) | 9B | no disponible | safetensors | Licencia GLM | Lanzamiento oficial |

La comparacion se limita a los modelos base porque no se han reportado benchmarks ni tamanos finales por variante. La ventaja declarada de esta cartera es la disponibilidad inmediata en GGUF para inferencia local, mientras que los modelos upstream se distribuyen en safetensors y requieren conversion propia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de modelos upstream, heredan los sesgos de sus datos de entrenamiento (no detallados).
- Riesgo de alucinacion: propio de modelos generativos de este tamano; la model card no reporta tasas de alucinacion.
- Idiomas: solo se declara ingles, aunque las variantes derivadas de Qwen3 y GLM-4 pueden tener capacidades multilingues heredadas no documentadas.
- Licencia: Apache 2.0 para el repositorio; sin embargo, las variantes derivadas de GLM-4-9B-0414 y de otros modelos pueden estar sujetas a las licencias upstream, que la model card no aclara.
- Estado del proyecto: varios modelos figuran como "Building & Streaming via Kaggle" o "Verified & Syncing Benchmarks"; no hay descargas ni likes, y los benchmarks estan pendientes de publicacion.
- Riesgo de degradacion por poda de expertos: retener 16E o 32E de 128 expertos puede degradar la calidad si los expertos eliminados tenian contribucion distribuida; no se aportan mediciones comparativas.
- Compatibilidad: la model card afirma compatibilidad con Ollama, LM Studio, Jan y `llama-cpp-python` por la restriccion a tensores de hasta 4 dimensiones, pero no hay pruebas publicas independientes.
- Contexto: no se especifica la longitud de contexto soportada, dato critico para despliegues conversacionales.
- Repositorio unico de 16,9 GB: descargar la cartera completa requiere espacio considerable, y los pesos individuales no estan separados en repositorios propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashanth-27xA9/SuperExpert-OnDevice-MoE
- Perfil del autor: https://huggingface.co/shashanth-27xA9
- Cuaderno de Google Colab: https://colab.research.google.com/drive/1m0cLy-X0Q4vLSfGnNF4lKpg2S3W_lJdI
- Modelos base citados: https://huggingface.co/openai/gpt-oss-120b, https://huggingface.co/Qwen/Qwen3-30B-A3B, https://huggingface.co/zai-org/GLM-4-9B-0414, https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, https://huggingface.co/Qwen/Qwen3-8B, https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct, https://huggingface.co/zai-org/GLM-5.3-Flash
- Herramientas de conversion mencionadas: https://github.com/ggml-org/llama.cpp
- Datasets de evaluacion: https://huggingface.co/datasets/allenai/ai2_arc, https://huggingface.co/datasets/openai/gsm8k
