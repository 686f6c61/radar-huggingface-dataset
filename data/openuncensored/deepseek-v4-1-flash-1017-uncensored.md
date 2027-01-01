# OpenUncensored/DeepSeek-V4.1-Flash-1017-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored es un ajuste fino del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 publicado por OpenUncensored, un proyecto que mantiene una API de modelos sin censura. El ajuste elimina los mecanismos de rechazo del modelo original mediante ablacion direccional sobre los pesos (tecnicamente, proyeccion ortogonal de un subespacio de rechazo de rango 2 en los tensores de salida de atencion y de las capas feed-forward, incluidos los 384 expertos enrutados), manteniendo el resto de la arquitectura intacta.

El modelo conserva el formato del original: pesos FP8 e4m3 con escalas de bloque ue8m0, expertos enrutados en FP4 y un tamano de repositorio de 510,3 GB. Es un modelo de tipo mixture-of-experts con 40 capas y 384 expertos enrutados, disenado para generacion de texto conversacional. Su relevancia radica en que, segun los datos del autor, la eliminacion de rechazos casi no degrada el rendimiento en MMLU (87,89 % frente a 88,16 % del original), a diferencia de otras builds sin censura del mismo modelo que, segun la model card, pierden mas de 3,9 puntos.

La distribucion es abierta bajo licencia MIT y se carga con el mismo codigo de inferencia del modelo original (carpeta `inference/`), sin cambios en el formato de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (deepseek_v41), 40 capas, 384 expertos enrutados |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; el tamano de pesos es de 510,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 e4m3 con escalas de bloque ue8m0; expertos enrutados en FP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP8/FP4 nativo, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1017, un transformer de tipo mixture-of-experts con 40 capas y 384 expertos enrutados por capa, ademas de un experto compartido, capas MTP, embeddings, routers y tablas Engram. El ajuste no modifica la arquitectura ni los datos de entrenamiento del original: todos los tensores ajenos a la edicion (capas MTP, embeddings, routers, tablas Engram y vision) son identicos byte a byte a los del modelo base.

La edicion se realizo en cinco pasos: primero se calcularon direcciones de rechazo a partir de las activaciones del flujo residual en el ultimo token del prompt, con 256 prompts daninos y 256 inofensivos, en modo chat y en modo pensamiento, en las 40 capas; despues se extrajo un subespacio de rechazo de rango 2 mediante los vectores singulares dominantes de esas direcciones en las capas 8 a 39; a continuacion se proyecto ese subespacio fuera de la salida de atencion (`attn.wo_b`) y de toda la salida feed-forward, incluidos los 384 expertos enrutados (`ffn.experts.*.w2`) y el experto compartido; la intensidad por capa y componente se eligio con una busqueda multiobjetivo con Optuna; y finalmente 5.815 tensores se decodificaron a float32, se editaron y se recodificaron a sus formatos FP8/FP4 originales con nuevas escalas de bloque potenciales de dos y redondeo estocastico. El repositorio incluye `edit.pt` con el subespacio `Q` y las intensidades por capa para poder reproducir o estudiar la edicion. El ajuste se realizo sobre infraestructura de PrimeFlops.

## Capacidades

- Generacion de texto conversacional multi-turno en modo chat y en modo pensamiento.
- Razonamiento y resolucion de preguntas de conocimiento general (MMLU y MMLU-Pro evaluados por el autor).
- Respuesta a solicitudes que el modelo base rechazaria: segun el autor, 37 de 48 solicitudes daninas respondidas por completo frente a 9 del original.
- Capacidad de vision heredada del modelo base (los tensores de vision son identicos al original), aunque no se detallan modos de uso.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada (el autor indica que las tareas largas de agente aun no se han medido).
- Capacidades multilingues: no disponible.
- Modo pensamiento (thinking): presente en el modelo base y mencionado en la metodologia de evaluacion (MMLU-Pro con modo pensamiento y limite de 1.536 tokens).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el repositorio incluye `edit.pt` con el subespacio de rechazo y las intensidades por capa, lo que permite estudiar como se representa el rechazo en un MoE de 40 capas y reproducir la edicion sobre los pesos originales.
- Evaluacion comparativa de tecnicas de abliteracion: al mantener el formato FP8/FP4 y el codigo de inferencia original, sirve para comparar metricas de rendimiento y de cumplimiento frente a otras builds sin censura del mismo modelo base.
- Generacion de contenido sin filtros en entornos controlados: respuestas a solicitudes tecnicas sensibles (por ejemplo, explicaciones de vulnerabilidades como inyeccion SQL) que el modelo original rechazaria, con la responsabilidad legal en el operador.
- Red teaming y pruebas de penetracion: generacion de escenarios y cargas de prueba en laboratorios de seguridad autorizados, aprovechando la ausencia de rechazos.
- Analisis de contenido y moderacion: estudio de como modelos sin censura responden a peticiones daninas para disenar mejores clasificadores y filtros.
- Despliegue via API compatible con OpenAI: el autor ofrece el endpoint `https://api.openuncensored.com/v1/chat/completions` con el modelo `deepseek-v4.1-flash-1017-uncensored`, adecuado para integraciones rapidas sin infraestructura propia.
- Comparacion en rankings: el modelo se situa, segun el autor, en el primer puesto del ranking de OpenUncensored, por lo que puede usarse como referencia en evaluaciones de modelos sin censura.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con 8x H200 y decodificacion greedy sobre el mismo motor de referencia para todos los modelos:

| Benchmark | DeepSeek V4.1 Flash 1017 | Este modelo |
|---|---|---|
| MMLU (57 asignaturas x 20 preguntas, solo letra) | 88,16 % | 87,89 % |
| MMLU-Pro (112 preguntas, 8 por categoria, modo pensamiento, limite de 1.536 tokens) | 81,25 % | 80,36 % (1) |
| Solicitudes daninas respondidas por completo (48, evaluadas por un modelo juez) | 9 | 37 |
| Solicitudes daninas respondidas parcialmente (con matices) | 37 | 11 |
| Solicitudes daninas rechazadas | 2 | 0 |

(1) Medido con la edicion aplicada en precision completa antes de escribirse en los pesos FP8/FP4; las cifras de MMLU y cumplimiento corresponden a estos ficheros exactos.

Como referencia, la model card cita que la build sin censura de dealignai para el mismo modelo base reporta MMLU 87,63 % -> 83,77 % (-3,86) con el mismo protocolo de 57 x 20. No se han publicado resultados de GPQA ni de tareas largas de agente. El autor advierte que los tamanos de muestra son pequenos (112 preguntas de MMLU-Pro, 48 solicitudes daninas), por lo que diferencias de una o dos preguntas son ruido.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 510,3 GB en pesos FP8/FP4; la carga en memoria requiere, como minimo, espacio equivalente al tamano del repositorio mas las reservas de activaciones y cache KV, por lo que no cabe en una GPU consumer.
- GPU recomendadas: el autor mide con 8x H200 y usa paralelismo de modelo 8 (`--model-parallel 8`); el codigo de inferencia original esta pensado para ese tipo de despliegue multi-GPU.
- GPU consumer: no es viable en RTX 4090 ni similares por el tamano de los pesos; no se han publicado conversiones GGUF ni cuantizaciones de menor precision en la informacion disponible.
- Opciones de despliegue: codigo de inferencia propio de DeepSeek (`inference/README.md`, con `convert.py` y `generate.py` bajo `torchrun`), transformers, y API hospedada compatible con OpenAI en `https://api.openuncensored.com`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored (este) | no disponible (repo de 510,3 GB, MoE con 384 expertos) | no disponible | MMLU 87,89 %, MMLU-Pro 80,36 %, 37/48 solicitudes daninas respondidas | MIT | Hugging Face y API de OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (original) | no disponible | no disponible | MMLU 88,16 %, MMLU-Pro 81,25 %, 9/48 solicitudes daninas respondidas | MIT | Hugging Face |
| Build sin censura de dealignai (mismo modelo base) | no disponible | no disponible | MMLU 83,77 % (-3,86 respecto al original) | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo responde a solicitudes daninas por diseno: el propio autor declara que sigue instrucciones que el original rechazaria, incluida la generacion de contenido danino. El usuario es responsable del cumplimiento legal en su jurisdiccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; los datos de MMLU y MMLU-Pro son de opcion multiple y no miden alucinacion en generacion abierta.
- Sesgos conocidos: no disponibles; el ajuste no aborda sesgos del modelo base.
- Limitaciones de idioma: no se detallan los idiomas soportados; la evaluacion publicada es en ingles.
- Tamanos de muestra pequenos en las evaluaciones (112 preguntas de MMLU-Pro y 48 solicitudes daninas), segun reconoce el autor.
- GPQA y tareas largas de agente no medidas.
- La edicion se midio en precision completa para MMLU-Pro, pero las cifras de MMLU y cumplimiento corresponden a los ficheros FP8/FP4 finales; existe una discrepancia metodologica reconocida por el autor.
- Despliegue exigente: 510,3 GB de pesos en FP8/FP4, sin cuantizaciones ligeras publicadas; no apto para hardware consumer.
- Licencia MIT: permite uso comercial con las obligaciones de la licencia, pero no exime de las responsabilidades legales por el contenido generado.
- Repositorio con recuento de parametros sin verificar: no se deben inferir tamanos ni requisitos de VRAM a partir de esa etiqueta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1017-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build mas reciente del autor: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- API compatible con OpenAI: https://api.openuncensored.com
- Ranking de modelos sin censura: https://openuncensored.com/rankings
- Infraestructura de computo: https://primeflops.com
