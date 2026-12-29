# ued520/GLM-5.3-Flash-CompressTeam

## Resumen

GLM-5.3-Flash-CompressTeam es una copia comprimida del modelo base zai-org/GLM-5.3-Flash, desarrollada por el autor ued520 mediante un equipo de agentes denominado CompressTeam. El original pesa 305,8 GiB y este checkpoint lo reduce a 88,0 GiB aplicando cuantizacion por experto en un modelo de mezcla de expertos (MoE) con 288 expertos enrutados.

El proposito de la ficha es documentar esa compresion con anchos de bits seleccionados por experto segun su importancia, midiendo el impacto en calidad con perplejidad y benchmarks. Segun la model card, la perplejidad en texto publico apartado pasa de 3,160 a 3,391 (+7,3%) y la media de retencion en GSM8K, HumanEval y TriviaQA es del 95,0% respecto al original. El checkpoint es relevante para la evaluacion de modelos porque muestra el equilibrio entre reduccion de tamano (factor de aproximadamente 3,5x) y degradacion de calidad, y plantea un problema de interoperabilidad al usar un formato propio no compatible con llama.cpp.

La informacion disponible es preliminar: el proceso que genera este checkpoint no ha finalizado y los archivos y cifras pueden cambiar en la version final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de zai-org/GLM-5.3-Flash; 288 expertos enrutados con cuantizacion por experto |
| Parametros totales | no disponible (el original ocupa 305,8 GiB en disco; este checkpoint, 88,0 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y tipologias de bloque ggml por (capa, matriz), con anchos de bits variables por experto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propio cq-ggml-v1: `base.gguf` para la parte compartida y `experts/E.safetensors`, un archivo por cada uno de los 288 expertos; no es GGUF estandar ni lo lee llama.cpp |
| Tamano del repositorio | 4,0 GB (dato de la listing de Hugging Face, en contraste con los 88,0 GiB declarados en la model card) |
| Modelo base | zai-org/GLM-5.3-Flash |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo zai-org/GLM-5.3-Flash, que es una arquitectura de mezcla de expertos con 288 expertos enrutados. La compresion asignada por CompressTeam aplica anchos de bits por experto: cada experto tiene su propio archivo bajo `experts/` y cada bloque (capa, matriz) dentro de el usa un tipo de bloque ggml elegido en funcion de la importancia del experto. La parte compartida del modelo se guarda en `base.gguf`. La cuantizacion emplea FP8 y tipos de bloque ggml variables.

No se dispone de datos sobre el entrenamiento del modelo original (tokens, composicion del dataset, RLHF o DPO) ni sobre innovaciones tecnicas adicionales. La model card indica que los archivos de tokenizer, la plantilla de chat y la licencia son los del modelo original. La ejecucion requiere el motor FreeToken con el cargador per-expert de CompressTeam, en Linux con una GPU NVIDIA grande o en Apple Silicon mediante su motor Metal.

## Capacidades

- Generacion de texto y razonamiento derivados del modelo base GLM-5.3-Flash; no se detallan capacidades especificas en la informacion disponible.
- Rendimiento preservado segun la model card: 97,2% de la puntuacion original en GSM8K, 90,1% en HumanEval y 97,5% en TriviaQA (media de 95,0%).
- Evaluacion de calidad mediante perplejidad: 3,391 frente a 3,160 del original (+7,3%) en texto publico apartado.
- Soporte de tool calling, agentes, capacidades multilingues o modos especiales: no disponible.
- Interoperabilidad: requiere el motor FreeToken con el cargador per-expert de CompressTeam; no es compatible con llama.cpp.

## Casos de uso

- Evaluacion de tecnicas de compresion en modelos MoE: este checkpoint permite medir el coste en calidad de aplicar anchos de bits por experto, usando los datos de perplejidad y de retencion en GSM8K, HumanEval y TriviaQA como referencia frente al original.
- Despliegue en una GPU NVIDIA grande o Apple Silicon: con 88,0 GiB y el motor FreeToken con el cargador per-expert, puede ejecutarse en una unica GPU NVIDIA de gran memoria o mediante Metal en Apple Silicon, reduciendo los 305,8 GiB originales.
- Investigacion sobre seleccion de anchos de bits por experto: la estructura de un archivo por experto bajo `experts/` facilita estudiar como la importancia asignada a cada experto afecta al rendimiento en tareas de matematicas, codigo y conocimiento.
- Analisis de formatos de pesos no estandar: el repositorio sirve como caso de estudio de un formato propio (cq-ggml-v1 con `base.gguf` y safetensors por experto) frente a formatos estandar como GGUF.
- Reproduccion de evaluaciones preliminares: la model card publica resultados intermedios; el checkpoint puede usarse para contrastar metricas mientras el proceso de compresion no ha finalizado.
- Portabilidad de tokenizer y plantilla de chat: al conservar tokenizer, plantilla de chat y licencia del original, puede integrarse en pipeline que ya trabajan con el modelo base, siempre que se adapte el cargador al formato per-expert.

## Benchmarks y rendimiento

| Metrica | Original (zai-org/GLM-5.3-Flash) | Este checkpoint | Retencion |
|---|---|---|---|
| Tamano | 305,8 GiB | 88,0 GiB | ~28,8% del peso |
| Perplejidad en texto publico apartado | 3,160 | 3,391 | +7,3% |
| GSM8K (share de la puntuacion original) | 100% | 97,2% | 97,2% |
| HumanEval (share de la puntuacion original) | 100% | 90,1% | 90,1% |
| TriviaQA (share de la puntuacion original) | 100% | 97,5% | 97,5% |
| Media de los tres benchmarks | 100% | 95,0% | 95,0% |

No se han publicado resultados absolutos (puntuaciones exactas) ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 88,0 GiB de peso comprimido; no se proporciona la estimacion total de VRAM con activaciones y buffers de contexto.
- GPU recomendadas: una unica GPU NVIDIA de gran memoria (segun la model card, "one large NVIDIA card") en Linux; el modelo no cabe en GPUs de consumo como RTX 4090 con 24 GB.
- Apple Silicon: soporte mediante el motor Metal de FreeToken, en equipos con memoria unificada suficiente para los 88,0 GiB.
- Opciones de despliegue: requiere el motor FreeToken con el cargador per-expert de CompressTeam. No compatible con llama.cpp. No se indica soporte de vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash (original) | no disponible (305,8 GiB) | no disponible | MIT | pesos estandar | Perplejidad 3,160; 100% en los benchmarks citados |
| GLM-5.3-Flash-CompressTeam (este) | no disponible (88,0 GiB) | no disponible | MIT | cq-ggml-v1 (base.gguf + safetensors por experto) | Perplejidad 3,391; media de retencion 95,0% |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se localizaron alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Estado preliminar: el proceso que produce el checkpoint no ha finalizado; los archivos y las cifras pueden cambiar y la model card final sustituira a la actual.
- Degradacion de calidad: la perplejidad empeora un 7,3% y la retencion en HumanEval cae al 90,1%, la mas afectada de los tres benchmarks citados.
- Incompatibilidad de formato: no es un GGUF estandar, no lo lee llama.cpp y requiere el motor FreeToken con el cargador per-expert de CompressTeam.
- Requisitos de hardware altos: 88,0 GiB de pesos no caben en GPU de consumo; haria falta una tarjeta NVIDIA de gran memoria o Apple Silicon con memoria unificada elevada.
- Discrepancia de tamano: la listing de Hugging Face indica 4,0 GB de repositorio, frente a los 88,0 GiB declarados en la model card; el dato debe verificarse al publicarse la version final.
- Idiomas y sesgos: no se especifican; no hay datos sobre sesgos conocidos ni sobre riesgo de alucinacion especifico.
- Licencia: MIT, sin restricciones adicionales conocidas para uso comercial, pero las condiciones del original y del motor FreeToken deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/ued520/GLM-5.3-Flash-CompressTeam
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper, blog, repositorio del motor FreeToken y demos: no disponible en la informacion proporcionada.
