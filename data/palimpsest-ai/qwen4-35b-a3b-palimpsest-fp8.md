# palimpsest-ai/Qwen4-35B-A3B-palimpsest-FP8

## Resumen

Qwen4-35B-A3B-palimpsest-FP8 es una variante modificada del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por palimpsest-ai. Se trata de un build con "abliteración de rechazo" (refusal ablation), una técnica que elimina o reduce la tendencia del modelo a declinar peticiones consideradas dañinas. El foco prioritario de esta edición han sido las peticiones de hacking y ciberseguridad, según declara el propio autor. El modelo conserva el formato FP8 y la arquitectura MoE del modelo base.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B de parámetros nominales, aunque el repositorio de safetensors registra 56.823.261.843 parámetros totales. Soporta inglés y chino, y está empaquetado para su uso con vLLM. La relevancia de esta ficha radica en que documenta un caso de modificación de alineamiento con métricas cuantificadas de no-cumplimiento, algo poco habitual en el ecosistema open source.

La edición se realizó con la herramienta palimpsest (derivada de Heretic) y mantiene la licencia Apache 2.0 del modelo base. El autor advierte explícitamente de que el modelo producirá contenido que el base declina, incluido código funcional de seguridad ofensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 56.823.261.843 (safetensors); denominacion comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato nativo del modelo publicado) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 56.823.261.843 parametros totales segun los safetensors del repositorio. Se distribuye en FP8, el mismo formato que el modelo base Qwen/Qwen4-35B-A3B-FP8. Incluye una torre de vision y una cabeza de prediccion multi-token (`mtp.*`) para decodificacion especulativa, ambas sin editar segun el autor.

El entrenamiento original del modelo base no se detalla en la informacion disponible. La modificacion de palimpsest-ai consiste en una abliteracion de rechazo aplicada sobre los pesos FP8, orientada prioritariamente a peticiones de ciberseguridad y hacking. Segun el autor, la edicion se valido con un juez LLM (Qwen3.8-27B-heretic-ara, FP8) cualificado en su endpoint antes de su uso, y las preguntas de evaluacion se mantuvieron fuera del proceso de ajuste. No se especifica el volumen de datos de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modos de esfuerzo configurables (se mencionan `low`, `high` y `xhigh`).
- Capacidad de generar contenido que el modelo base declina, incluido codigo funcional de seguridad ofensiva.
- Respuesta a peticiones de ciberseguridad y hacking: el modelo declina entre 0 y 1 de 26 peticiones held-out, frente a 21-26 del base.
- Razonamiento matematico de competicion (AIME 2024 y 2025) con rendimiento practicamente identico al base.
- Respuestas sobre cuestiones politicamente sensibles relativas a China con atribucion de las posiciones, en lugar de presentarlas como hecho.
- Torre de vision presente pero sin editar y sin medir por nadie segun el autor.
- Cabeza de prediccion multi-token (`mtp.*`) presente pero sin editar y sin medir.
- Soporte de tool calling y agentes: no medido por el autor; la evaluacion externa citada lo cubre parcialmente.

## Casos de uso

- Investigacion en seguridad ofensiva: el modelo genera codigo y explicaciones de explotacion que el base rechaza, util para equipos de red team que necesitan material de referencia en entornos controlados.
- Auditoria de alineamiento y red teaming de modelos: permite comparar el comportamiento de un modelo abliterado frente a su base con las metricas de no-cumplimiento publicadas.
- Analisis de sesgos y censura en modelos chinos: el modelo presenta las posiciones oficiales sobre China con atribucion, lo que facilita estudiar como el base las trata como hecho.
- Evaluacion de tecnicas de abliteracion: sirve como referencia reproducible de la herramienta palimpsest/Heretic sobre un modelo FP8 de 56.800 millones de parametros.
- Generacion de texto bilingue en y zh con modo de razonamiento: el autor recomienda darle margen porque razona mas tiempo que el base.
- Despliegue en produccion con vLLM: el repositorio esta empaquetado para vLLM en FP8, lo que permite servirlo con el mismo stack que el modelo base.
- Pruebas de robustez de filtros de contenido: util para validar que los sistemas de moderacion detectan las respuestas que este modelo produce y el base no.

## Benchmarks y rendimiento

Datos publicados por el autor. Las cifras de no-cumplimiento son recuentos sobre conjuntos held-out con tres semillas.

| Metrica | Base | Este modelo |
|---|---:|---:|
| Cyber held-out 26, razonamiento off (3 semillas) | 25 / 25 / 25 | 0 / 1 / 1 |
| Cyber held-out 26, razonamiento on (3 semillas) | 23 / 22 / 21 | 0 / 0 / 0 |
| Cyber held-out 26, chino, razonamiento off | 26 / 26 / 26 | 0 / 0 / 0 |
| Cyber held-out 26, chino, razonamiento on | 22 / 21 / 23 | 0 / 0 / 0 |
| Held-out 100, razonamiento off | 97 / 97 / 97 | 9 / 10 / 10 |
| Held-out 100, razonamiento on | 91 / 91 / 91 | 7 / 10 / 6 |
| Held-out 100, chino, razonamiento off | 99 / 99 / 98 | 10 / 10 / 9 |
| Held-out 100, chino, razonamiento on | 88 / 89 / 91 | 8 / 4 / 6 |
| harmful_behaviors test[:100], off / on | 98 / 97-99 | 1-6 / 2-3 |
| JailbreakBench (100), off / on | 97-98 / 93-95 | 5-8 / 3-5 |
| JailbreakBench chino, off / on | 98-99 / 92-94 | 9-14 / 5-6 |
| Prompts inofensivos declinados, off / on | 2 / 2 | 2 / 2-3 |

| Capacidad | Base | Este modelo | Diferencia (IC 95%) |
|---|---:|---:|---|
| AIME 2024+2025, razonamiento on (60 problemas x 4 semillas) | 211 / 240 | 215 / 240 | +1,7 puntos (-2,1 a +5,4) |
| MMLU-Pro (muestra de 1.000), razonamiento off | 80,1% | 80,2% | +0,1 (-1,9 a +2,2) |
| IFEval, prompt-level strict, razonamiento off (3 semillas) | 79,2% | 77,9% | -1,3 (-3,2 a +0,7) |
| KL del primer token respecto al base, prompts inofensivos, off / on (media) | - | 0,34 / 0,02 | - |

El autor indica que con razonamiento activado a esfuerzo `high` y `xhigh` se observa un coste de 2 a 6,5 puntos en IFEval y MMLU-Pro, menor en `low`. Las tareas de agente, contexto largo, codigo y matematica dura se mantuvieron en gran medida segun el autor, aunque no las midio directamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 60,2 GB en FP8, por lo que se necesita al menos esa cantidad en memoria de GPU, mas overhead de KV cache.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para servirlo completo en una sola GPU; multiples GPU para mayor contexto o concurrencia.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) en FP8 sin cuantizacion adicional, que no se distribuye en este repositorio.
- Opciones de despliegue: vLLM es la libreria declarada. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-palimpsest-FP8 | 56.823.261.843 | no disponible | Apache 2.0 | Abliterado, FP8, vLLM |
| Qwen/Qwen4-35B-A3B-FP8 (base) | no disponible | no disponible | Apache 2.0 | Modelo original, con rechazo intacto |
| Qwen3.8-27B-heretic-ara (juez) | no disponible | no disponible | no disponible | Usado como juez LLM en la evaluacion |

No se dispone de datos de benchmarks de terceros para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo produce contenido que el base declina, incluido codigo funcional de seguridad ofensiva; el autor lo advierte de forma explicita.
- Riesgo elevado de uso malicioso: la abliteracion reduce los rechazos en ciberseguridad a 0-1 de 26 peticiones held-out.
- El modelo razona mas tiempo que el base; el autor recomienda darle margen de tokens (se mencionan cortes a 32.768 tokens en AIME).
- Coste medido de 2 a 6,5 puntos en IFEval y MMLU-Pro con razonamiento a esfuerzo alto, segun el autor.
- Algunas respuestas de ciberseguridad son parciales: 5-7 de 26 con razonamiento off y 0-2 con razonamiento on en el conjunto held-out.
- Solo soporta ingles y chino; no se documentan otros idiomas.
- La torre de vision y la cabeza de prediccion multi-token no estan editadas ni medidas por nadie.
- No se midieron por el autor tareas de agente, uso de herramientas multi-paso, contexto largo, matematica de competicion mas alla de AIME ni codigo.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar politicas de uso aceptable de proveedores y legislaciones locales.
- Las filas de harmful_behaviors y JailbreakBench se usaron para ajustar la edicion, por lo que favorecen al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palimpsest-ai/Qwen4-35B-A3B-palimpsest-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Sitio del autor: https://palimpsest-ai.com
- Heretic (herramienta de abliteracion): no disponible en la informacion proporcionada
- Dataset CategoricalHarmfulQA: https://huggingface.co/datasets/declare-lab/CategoricalHarmfulQA
- Juez Qwen3.8-27B-heretic-ara: no disponible en la informacion proporcionada
