# netprojects/Nemotron-Dory-1.0-4B-LayerFit-MLX-3bit

## Resumen

Nemotron-Dory-1.0-4B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un transformer de aproximadamente 4.000 millones de parametros desarrollado por NVIDIA. La build la mantiene netprojects (Paris Michalas) y esta optimizada especificamente para inferencia en Apple Silicon. El modelo base es un transformer "looped", es decir, reutiliza bloques de capas en varias pasadas, una tecnica que aumenta la profundidad efectiva sin incrementar el numero de parametros.

La innovacion principal de esta build es LayerFit, una busqueda de precision mixta por capa: en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada componente (atencion, MLP, embeddings y cabeza de salida) y distribuye el presupuesto de bits donde mas reduce el error. El resultado ocupa 1,7 GB en disco y, segun el autor, mantiene una fidelidad notablemente mayor que una cuantizacion uniforme de 3 bits.

Es relevante para desarrolladores que quieren ejecutar un modelo conversacional de 4B en Macs con 8 GB de memoria unificada o mas, con integracion directa en mlx-lm y servidor compatible con la API de OpenAI. La licencia es OpenMDW-1.1, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (reutilizacion de bloques de capas), pesos en MLX con cuantizacion mixta por capa (LayerFit) |
| Parametros totales | 3.975.229.440 (~3,98 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits con precision mixta por capa (LayerFit); escalas de normalizacion, pesos de loop y logit scale en bf16 |
| Idiomas soportados | No disponible (el harness de evaluacion menciona "varios idiomas" sin detallarlos) |
| Licencia | OpenMDW-1.1 (other) |
| Formato de pesos | safetensors en formato MLX, con codigo de modelo incluido (dory.py) |
| Tamano en disco | 1,7 GB |
| Memoria de Mac sugerida | 8 GB |
| Libreria | mlx-lm |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de NVIDIA con diseno "looped": algunos bloques de capas se ejecutan varias veces, de modo que la red gana profundidad efectiva sin sumar parametros. Esta build no reentrena el modelo; aplica una cuantizacion post-entrenamiento con LayerFit, que mide la degradacion de cada subcomponente (atencion y MLP de cada capa, embeddings y cabeza de salida) a baja precision y asigna mas bits a las partes mas sensibles dentro de un presupuesto de tamano fijo. Los parametros criticos para la estabilidad numerica (escalas de normalizacion, pesos de loop y logit scale) se mantienen en bf16.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la documentacion proporcionada. La receta exacta de cuantizacion esta publicada en el repositorio como `layerfit-recipe.json`, lo que permite reproducir o auditar la asignacion de bits por capa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento aritmetico basico: el autor reporta resultados en GSM8K con el modo de pensamiento desactivado.
- Capacidad de "thinking mode": el harness de evaluacion menciona explicitamente la opcion de desactivar el razonamiento extendido (etiquetas think).
- Capacidades multilingues parciales: la evaluacion de fidelidad usa pasajes retenidos en varios idiomas, aunque no se enumeran.
- Integracion con mlx-lm: generacion por linea de comandos, API Python y servidor compatible con OpenAI.
- No hay informacion disponible sobre tool calling, function calling, uso de agentes o capacidades de vision en la documentacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 1,7 GB en disco y 8 GB de memoria unificada sugeridos, se puede ejecutar un chatbot multi-turno completamente offline en un MacBook, sin depender de APIs externas.
- Prototipado rapido de aplicaciones LLM en Apple Silicon: el servidor `mlx_lm.server` expone una API compatible con OpenAI, lo que permite apuntar clientes existentes al modelo local sin cambiar codigo.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la receta LayerFit y comparativas contra cuantizacion uniforme, lo que lo convierte en una referencia practica para investigar precision mixta por capa.
- Educacion y demos de razonamiento: con GSM8K a 24/30 en el harness del autor, es adecuado para demostraciones de razonamiento aritmetico en entornos con recursos limitados.
- Procesamiento de texto por lotes en portatiles: tareas de resumen, clasificacion o reescritura de documentos que no requieren maxima calidad y se benefician de ejecucion local y privada.
- Base para fine-tuning ligero o experimentacion: al ser una build MLX con codigo incluido, sirve como punto de partida para probar adaptaciones en hardware Apple.
- Generacion asistida en herramientas de desarrollo: su tamano reducido permite integrarlo en editores o scripts locales para autocompletado o explicaciones de codigo, aunque sin garantias de calidad de un modelo mayor.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor, comparando LayerFit 3-bit con una cuantizacion uniforme de 3 bits del mismo modelo base, siempre contra la build bf16 del propio autor como referencia:

| Prueba (mismo tamano) | Coincidencia top-1 con bf16 | Error (KL) | GSM8K (30) |
|---|---|---|---|
| Cuantizacion uniforme 3 bits | 68,8% | 0,5581 | 21/30 |
| LayerFit 3 bits | 75,0% | 0,3301 (41% menor) | 24/30 |

Medido en un MacBook Pro M5 Max el 28 de noviembre de 2026, con pasajes retenidos en varios idiomas y GSM8K con pensamiento desactivado. No hay resultados publicados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el autor sugiere 8 GB de memoria en Mac para esta build de 1,7 GB en disco.
- GPU: disenado para Apple Silicon (serie M). No es compatible con CUDA ni con GPUs NVIDIA/AMD mediante mlx-lm.
- GPU de consumo: cabe en cualquier Mac con 8 GB o mas de memoria unificada; no aplica a RTX 4090, A100 o H100.
- Despliegue: mlx-lm (CLI, API Python y servidor compatible con OpenAI). Requiere `--trust-remote-code` porque el codigo del modelo (`dory.py`) viaja con la build. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-Dory-1.0-4B-LayerFit-MLX-3bit (esta build) | ~3,98B | No disponible | MLX 3 bits, Apple Silicon | OpenMDW-1.1 | 1,7 GB, 8 GB de memoria sugerida |
| Nemotron-Dory-1.0-4B-MLX-8bit (mismo autor) | ~3,98B | No disponible | MLX 8 bits, Apple Silicon | OpenMDW-1.1 | Mayor tamano, mayor fidelidad |
| Nemotron-Dory-1.0-4B-MLX-bf16 (mismo autor) | ~3,98B | No disponible | MLX bf16, Apple Silicon | OpenMDW-1.1 | Referencia de calidad, mayor tamano |
| Nemotron-Dory-1.0-4B-MLX-nvfp4 (mismo autor) | ~3,98B | No disponible | MLX nvfp4, Apple Silicon | OpenMDW-1.1 | Formato de 4 bits alternativo |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (modelo base) | ~3,98B | No disponible | safetensors bf16 | OpenMDW-1.1 | Requiere hardware con mas memoria |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad respecto al bf16: el propio autor reporta un 75% de coincidencia top-1 con la referencia, no el 100%.
- Los benchmarks son internos del autor (30 preguntas de GSM8K, pasajes propios) y no equivalen a evaluaciones estandar reproducibles de forma independiente.
- Requiere `trust-remote-code`: se ejecuta codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad que conviene auditar antes de usar en produccion.
- Solo funciona en Apple Silicon mediante mlx-lm; no hay soporte para CUDA, ROCm ni otros runtimes documentados.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben asumirse los del modelo base y validarse empiricamente.
- Licencia OpenMDW-1.1: es una licencia "other" con condiciones propias; hay que revisar el texto antes de cualquier uso comercial.
- Proyecto no afiliado a NVIDIA; LayerFit es una marca de NetProjects y la build no cuenta con respaldo oficial de NVIDIA.
- El modelo base es de 4B, por lo que su calidad en tareas complejas de codigo, matematicas avanzadas o razonamiento largo sera inferior a la de modelos mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Build 8 bits: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-bf16
- Build nvfp4: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
