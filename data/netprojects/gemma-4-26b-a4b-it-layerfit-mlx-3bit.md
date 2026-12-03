# netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit

## Resumen

gemma-4-26B-A4B-it-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo multimodal google/gemma-4-26B-A4B-it de Google, un transformer de mezcla de expertos (MoE) de 25.800 millones de parametros totales y 3.800 millones activos por token, con capacidad de entrada de imagen y texto. La publica netprojects (Paris Michalas) bajo licencia Apache-2.0 y esta empaquetada en formato MLX para ejecucion nativa en Apple Silicon, con un peso en disco de 12,2 GB.

La innovacion principal es LayerFit, una busqueda por capas que asigna presupuesto de bits de forma no uniforme: mide cuanto degrada cada bloque (atencion, expertos, MLP y embeddings) al bajar precision y concentra los bits donde mas impactan. Segun la model card, con el mismo tamano de pesos de lenguaje (11,1 GB) que una cuantizacion estandar de 3 bits, LayerFit alcanza un 88,6 % de acuerdo top-1 con bf16 frente al 75,4 % del estandar, y reduce el error KL de 0,8438 a 0,1885.

El interes practico es claro: permite ejecutar un modelo MoE multimodal de 26B con calidad cercana a la original en un Mac con 24 GB de memoria unificada. El tower de vision y los embeddings se mantienen en bf16, de ahi que la descarga (12,2 GB) supere el tamano de los pesos de lenguaje cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal, convertido a MLX |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mixta por capas (LayerFit); variantes 4 bits, 3 bits y 2,5 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Google con 26B de parametros totales y 3,8B activos, disenado para entrada image-text-to-text. Esta build no reentrena el modelo: aplica una cuantizacion post-entrenamiento con LayerFit, que realiza una busqueda por capas sobre atencion, expertos, MLP y embeddings para repartir un presupuesto fijo de bits segun la sensibilidad medida de cada componente. El tower de vision y los embeddings se conservan en bf16, mientras que el resto se cuantiza a una mezcla centrada en 3 bits.

La receta exacta de la busqueda esta documentada en el fichero `layerfit-recipe.json` del repositorio. La evaluacion se hizo contra una conversion propia a bf16 en MLX, con texto de plantilla de chat, midiendo acuerdo top-1 y divergencia KL sobre los tokens de respuesta, y GSM8K con el modo de razonamiento desactivado. No se dispone de informacion sobre los datos de entrenamiento originales, el numero de tokens ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagen junto con texto (pipeline image-text-to-text), con tower de vision en bf16.
- Razonamiento con modo thinking, segun la model card original de Google.
- Resolucion de problemas matematicos: 47/50 en GSM8K en la prueba held-out.
- Generacion de codigo (ejemplo de funcion Python en la model card).
- Servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: desplegar un chatbot multimodal con contexto conversacional en un MacBook con 24 GB de memoria unificada, sin depender de la nube, usando `mlx_vlm.server` como backend compatible con OpenAI.
- Analisis de imagenes en local: pasar capturas, diagramas o documentos escaneados junto con una pregunta de texto para extraer informacion, aprovechando el tower de vision conservado en bf16.
- Prototipado de agentes en Apple Silicon: usar el servidor compatible con OpenAI para integrar el modelo en frameworks de agentes durante desarrollo, con un modelo de 26B que cabe en memoria consumer.
- Razonamiento matematico asistido: resolver problemas tipo GSM8K (47/50 en la prueba held-out) para tareas de verificacion o generacion de ejercicios resueltos.
- Generacion de codigo en local: producir funciones y scripts en Python con privacidad total de datos, adecuado para entornos donde no se permite enviar codigo a APIs externas.
- Evaluacion de cuantizaciones: servir como referencia para comparar calidad de builds de 2,5, 3 y 4 bits del mismo autor en tareas de chat y matematicas.
- Investigacion sobre cuantizacion: usar la receta LayerFit y las metricas publicadas (top-1, KL) para estudiar el impacto de la asignacion no uniforme de bits por capa.

## Benchmarks y rendimiento

Resultados publicados en la model card (arnes propio del autor, pesos de lenguaje, MacBook Pro M5 Max, 29 de noviembre de 2026):

| Build | Pesos texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 11,1 GB | 88,6 % | 0,1885 | 20/20 |
| Estandar 3-bit (mismos bits en todas las capas) | 11,1 GB | 75,4 % | 0,8438 | 11/20 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 86,6 % | 0,2660 | 19/20 |

Prueba held-out (chats reales de ultrachat test_sft y GSM8K items 20-69):

| Build | Pesos texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 11,1 GB | 88,8 % | 0,1135 | 47/50 |
| unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit | 12,0 GB | 87,3 % | 0,1459 | 48/50 |
| bf16 original (referencia) | - | 100 % | 0 | 48/50 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval) para esta build; la model card remite a la tarjeta original de Google para las puntuaciones publicadas del modelo base.

## Requisitos de hardware

- Memoria recomendada: 24 GB de memoria unificada para la build de 3 bits (12,2 GB en disco); la build de 2,5 bits baja a 16 GB.
- Hardware objetivo: Apple Silicon (probado en MacBook Pro M5 Max con mlx-vlm 0.7.11).
- No esta pensada para GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estandar de PyTorch.
- Despliegue: `mlx-vlm` (CLI `mlx_vlm.generate`) y servidor compatible con OpenAI (`mlx_vlm.server`).
- VRAM/GPU consumer: no aplica en el sentido habitual; requiere memoria unificada de Apple, no VRAM dedicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (top-1 vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LayerFit MLX 3-bit (esta build) | 25,8B totales / 3,8B activos | no disponible | 88,8 % (held-out) | Apache-2.0 | MLX, Apple Silicon |
| unsloth UD-MLX-3bit | 25,8B totales / 3,8B activos | no disponible | 87,3 % (held-out) | Apache-2.0 | MLX, Apple Silicon |
| LayerFit MLX 4-bit (mismo autor) | 25,8B totales / 3,8B activos | no disponible | no disponible | Apache-2.0 | MLX, 15,4 GB, 24 GB RAM |
| LayerFit MLX 2,5-bit (mismo autor) | 25,8B totales / 3,8B activos | no disponible | no disponible | Apache-2.0 | MLX, 10,5 GB, 16 GB RAM |

## Limitaciones y advertencias

- Es una cuantizacion de 3 bits: la model card reporta un 88,8 % de acuerdo top-1 con bf16, lo que implica divergencias respecto al modelo original en aproximadamente una de cada nueve decisiones de token.
- El error KL medido (0,1135 en held-out) indica degradacion de distribucion frente a bf16; en tareas de alta precision puede notarse.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, vLLM, llama.cpp ni Ollama sin conversion adicional.
- El tower de vision y los embeddings permanecen en bf16, por lo que el consumo real de memoria supera lo que sugiere el tamano de los pesos de lenguaje cuantizados.
- Los benchmarks publicados son del autor de la build, con su propio arnes y su propia conversion bf16 de referencia; no son resultados de terceros independientes.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento multilingue en la informacion proporcionada.
- Riesgo de alucinacion: inherente al modelo base; no cuantificado en la model card.
- Licencia Apache-2.0, lo que permite uso comercial, pero conviene revisar `NOTICE` para los terminos de la conversion y la relacion con Google.
- El modelo no esta afiliado a Google; LayerFit es marca registrada de NetProjects.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build de 4 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-4bit
- Build de 2,5 bits: https://huggingface.co/netprojects/gemma-4-26B-A4B-it-LayerFit-MLX-2.5bit
- Comparativa de terceros (unsloth): https://huggingface.co/unsloth/gemma-4-26b-a4b-it-UD-MLX-3bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
