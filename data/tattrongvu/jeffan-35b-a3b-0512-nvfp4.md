# tattrongvu/Jeffan-35B-A3B-0512-NVFP4

## Resumen

Jeffan-35B-A3B-0512-NVFP4 es la version cuantizada en NVFP4 de Jeffan-35B-A3B-0512, un modelo de investigacion derivado de Qwen4-35B-A3B (arquitectura MoE, licencia Apache 2.0). No es un modelo generativo al uso: responde a preguntas de decision estructuradas (un estado y un conjunto de opciones de respuesta multiple) devolviendo, en un unico forward pass, una probabilidad para cada opcion. No se genera texto; la salida es una distribucion de probabilidad sobre las alternativas.

El modelo base emplea una arquitectura Mixture-of-Experts con 40 capas y 256 expertos enrutados por capa, e incorpora componentes poco habituales como atencion dispersa con indexador, atencion lineal, hiper-conexiones y una torre de vision (presente pero sin uso). La cuantizacion NVFP4 aplica 4 bits a pesos y activaciones de los expertos enrutados, manteniendo en bf16 el resto de componentes, lo que reduce el peso en disco de 113,6 GB a 67,4 GB.

Su relevancia actual es doble: por un lado, demuestra un caso de uso especializado en toma de decisiones con evaluacion probabilistica en lugar de generacion autoregresiva; por otro, es un ejemplo temprano de despliegue NVFP4 sobre GPUs NVIDIA Blackwell con TensorRT Model Optimizer y vLLM, con una perdida de fidelidad respecto al modelo bf16 que el autor cifra en torno al 0,2 puntos en su indice publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4MoeForConditionalGeneration), 40 capas, 256 expertos enrutados por capa, atencion dispersa con indexador, atencion lineal, hiper-conexiones |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 98.312 tokens (valor de `--max-model-len` en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones, grupos de 16) en los 256 expertos enrutados de las 40 capas; resto de componentes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y codigo de inferencia) |
| Formato de pesos | safetensors (repo de 67,4 GB; bf16 equivalente: 113,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado con atencion dispersa mediante indexador, atencion lineal, hiper-conexiones y una capa de prediccion multi-token. El checkpoint incluye tambien una torre de vision que no se utiliza en la tarea de decision. La cuantizacion NVFP4 se aplica exclusivamente a los expertos enrutados (pesos y activaciones en 4 bits, grupos de 16) mediante NVIDIA TensorRT Model Optimizer; atencion, indexador de atencion dispersa, atencion lineal, expertos compartidos, router, hiper-conexiones, tablas de n-gramas, embeddings y capa de salida permanecen en bf16, identicos byte a byte al modelo bf16.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta orientado a una tarea de clasificacion/decision: recibe un estado y varias opciones y emite probabilidades por opcion en un solo forward pass, sin decodificacion autoregresiva. La innovacion tecnica destacable es la combinacion de cuantizacion NVFP4 selectiva (solo expertos) con un pipeline de inferencia especifico en vLLM que expone los endpoints `/v1/systemone` y `/v1/decisions`.

## Capacidades

- Toma de decisiones estructurada: dado un estado y un conjunto de opciones de respuesta multiple, devuelve una probabilidad por opcion en un unico forward pass.
- Evaluacion probabilistica de alternativas (no genera texto ni justificaciones).
- Salida de log-probabilidades por opcion, con soporte de hasta 255 logprobs (`--max-logprobs 255`).
- Procesamiento por lotes de varias preguntas por peticion (lecturas batched).
- Soporte de contexto largo de hasta 98.312 tokens.
- Integracion con vLLM mediante plugin propio y endpoints dedicados.
- No se documentan capacidades de tool calling, agentes, vision operativa, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Sistemas de recomendacion con opciones discretas: el modelo recibe el estado del usuario y un catalogo de alternativas y devuelve una distribucion de probabilidad sobre cada opcion, util para ranking y seleccion con umbrales calibrados.
- Enrutamiento de decisiones en pipelines automatizados: clasificar solicitudes entrantes en una de varias rutas de procesamiento, aprovechando la salida probabilistica para derivar casos ambiguos a revision humana.
- Evaluacion de respuestas en benchmarks de opcion multiple: el modelo puede puntuar cada alternativa de un examen tipo test con una sola pasada, lo que simplifica la evaluacion frente a modelos generativos.
- Toma de decisiones en entornos simulados o de investigacion (por ejemplo, agentes en entornos con acciones discretas), donde se necesita una politica probabilistica rapida y barata por paso.
- Clasificacion multietiqueta con incertidumbre: al devolver probabilidades por opcion, permite umbrales y calibracion en tareas de clasificacion donde la confianza importa.
- Despliegue de bajo coste en GPUs Blackwell: al reducir el peso a 67,4 GB y mantener latencias de 25 ms de mediana y 61 ms de p95 en una B200, encaja en servicios de decision de alta frecuencia donde un modelo generativo seria demasiado lento o caro.

## Benchmarks y rendimiento

| Metrica | Jeffan-35B-A3B-0512 (bf16) | Jeffan-35B-A3B-0512-NVFP4 |
|---|---:|---:|
| Indice publico, suite completa del Jev Decision Index 0.3 (140.178 peticiones) | 69,41 | 69,19 |
| Misma opcion que el modelo bf16 en 1.608 preguntas held-out (una pregunta por peticion) | – | 99,13 % |
| Misma opcion que el modelo bf16 en 4.000 preguntas de un segundo conjunto held-out | – | 95,95 % |
| Misma opcion que el modelo bf16 sobre toda la suite publica (varias preguntas por peticion) | – | 97,69 % |
| Latencia por peticion en una NVIDIA B200, 700 peticiones (mediana / p95) | 25 / 74 ms | 25 / 61 ms |

El autor indica que no se trata de un resultado oficial de leaderboard y que no se ha medido en RTX PRO 6000.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 67,4 GB en NVFP4; se recomienda reservar al menos 70-80 GB de memoria de GPU para pesos y overhead de ejecucion.
- GPU recomendadas: NVIDIA Blackwell (el autor cita B200; la cuantizacion NVFP4 requiere soporte de dicha generacion). No se ha medido en RTX PRO 6000.
- Cabe en GPU de consumo: no disponible; el tamano de 67,4 GB y la dependencia de NVFP4 hacen improbable su ejecucion en GPUs consumer convencionales.
- Opciones de despliegue: vLLM (build nightly) con el plugin incluido en `inference/vllm_decisions` y la variable `JEFFAN_VDEC=1`; endpoints `/v1/systemone` y `/v1/decisions`. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 25 ms y p95 de 61 ms por peticion en una B200 sobre 700 peticiones construidas como el conjunto de latencia del leaderboard.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeffan-35B-A3B-0512-NVFP4 | 56,8B totales | 98.312 tokens | Decision probabilistica, NVFP4 | Apache 2.0 | Hugging Face |
| Jeffan-35B-A3B-0512 (bf16) | 56,8B totales | no disponible | Decision probabilistica, bf16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | no disponible | no disponible | MoE generativo (base) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 cambia una pequena proporcion de respuestas respecto al modelo bf16 (entre el 0,87 % y el 4,05 % de discrepancia segun el conjunto evaluado).
- El modelo no genera texto ni justificaciones: solo emite probabilidades sobre opciones predefinidas; no sirve para tareas generativas.
- Requiere GPU NVIDIA Blackwell y un build nightly de vLLM con plugin propio; el soporte fuera de ese entorno no esta documentado.
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico; al ser un modelo de decision, el riesgo se traslada a la calibracion de las probabilidades.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha.
- El checkpoint incluye torre de vision y capa de prediccion multi-token no utilizadas, lo que anade peso y complejidad innecesarios.
- No se ha evaluado en RTX PRO 6000 ni en otras GPUs; los datos de latencia corresponden exclusivamente a una B200.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tattrongvu/Jeffan-35B-A3B-0512-NVFP4
- Modelo base (bf16): https://huggingface.co/tattrongvu/Jeffan-35B-A3B-0512
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
