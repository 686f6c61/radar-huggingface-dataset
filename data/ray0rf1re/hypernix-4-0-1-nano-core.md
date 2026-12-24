# ray0rf1re/hyperNix.4.0.1-nano-core

## Resumen

hyperNix.4.0.1-nano-core es un modelo de generacion de texto de 3,48 millones de parametros desarrollado por el usuario ray0rf1re, entrenado desde cero con la libreria propia hypernix (arquitectura HyperNix0xV3) y publicado en Hugging Face. Se trata de una continuacion del modelo base ray0rf1re/hyperNix.4-nano-core mediante preentrenamiento continuado (continued pretraining), con un objetivo de investigacion: construir modelos de lenguaje ultrapequenos entrenables en hardware de consumo.

El modelo resuelve, en el ambito de la investigacion experimental, la necesidad de disponer de artefactos pequenos y reproducibles para estudiar dinamicas de entrenamiento (curvas de perdida, optimizadores como PressureCookerV7, mezclas de datos). Su relevancia actual es limitada: es un experimento de laboratorio de 3,48 M de parametros, sin benchmarks publicados, con 0 descargas y 0 likes en el Hub en la fecha de creacion, y con una calidad generativa claramente insuficiente para uso productivo segun las muestras sin editar que incluye la propia model card.

El contexto de entrenamiento declarado es de 1664 tokens, con un presupuesto de 212.992 tokens por paso, y el modelo solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer de lenguaje segun la libreria hypernix; detalles internos no disponibles) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1664 tokens (contexto de entrenamiento declarado) |
| Tipos de cuantizacion | no disponible (entrenamiento en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0, source-available, no aprobada por OSI) |
| Formato de pesos | safetensors (tag del Hub); copia en formato Transformers en el repo ray0rf1re/hyperNix.4.0.1-nano-core-hf |

## Arquitectura y entrenamiento

La arquitectura es HyperNix0xV3, una arquitectura de lenguaje propia implementada en la libreria hypernix (version 0.73.3 para inferencia via `hypernix[wrap]==0.73.3`). No se publican detalles sobre capas, dimensiones de atencion, mecanismos de normalizacion ni si emplea atencion completa o variantes lineales. El modelo se entreno desde cero y despues se sometio a preentrenamiento continuado sobre el checkpoint ray0rf1re/hyperNix.4-nano-core.

La etapa documentada consumio 1.460.060.160 tokens en 6.855 pasos, con 212.992 tokens por paso y contexto de 1664 tokens, durante 64,5 horas en una unica NVIDIA GeForce GTX 1080 de 8 GB (precision fp32, PyTorch 2.14.1+cu126, CUDA 12.6). El optimizador fue PressureCookerV7 balanced con momento en fp32 y LR pico de 0,0002. La perdida en held-out paso de 3,603 a 2,817. La mezcla de datos (todo en streaming) fue: wikipedia de wikimedia (510,0 M tokens frente a 500 M de presupuesto), UltraData-Math de openbmb (450,0 M / 450 M), Nemotron-Math-v2 de nvidia (300,0 M / 300 M), open-instruct-uncensored de QuixiAI (200,0 M / 200 M) y english_quotes de Abirate (0 tokens usados sobre 10 M de presupuesto). El modelo padre se entreno ademas con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. No se documenta RLHF, DPO ni ajuste por preferencias en esta etapa.

## Capacidades

- Generacion de texto autoregresiva en ingles, con calidad muy limitada: las muestras del autor muestran degeneracion y repeticion en prompts simples (ciclo del agua, fibonacci, aritmetica basica).
- Razonamiento matematico basico: entrenado con dos datasets de matematicas (UltraData-Math y Nemotron-Math-v2), aunque las muestras publicadas fallan en una suma elemental como 12 + 30.
- Generacion de codigo: no verificable como capacidad fiable; el ejemplo de `def fibonacci(n)` produce salida incoherente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: solo ingles declarado.
- Capacidades especiales: no se documentan modo thinking, vision ni audio. Etiquetas think: no mencionadas en la model card.
- Instrucciones: el dataset open-instruct-uncensored sugiere datos de instrucciones, pero no hay evaluacion de seguimiento de instrucciones.

## Casos de uso

- Investigacion sobre entrenamiento de modelos pequenos: reproducir la curva de perdida y el comportamiento del optimizador PressureCookerV7 con un coste de computo minimo (64,5 horas en una GTX 1080), usando los logs de TensorBoard incluidos en `runs/`.
- Estudio de mezclas de datos: el reparto documentado (wikipedia, matematicas, instrucciones sin censura) permite analizar el efecto de proporciones de dominio en un modelo de 3,48 M de parametros.
- Pruebas de integracion de la libreria hypernix: validar el flujo `pip install "hypernix[wrap]==0.73.3"` y `from_pretrained` en pipelines propios antes de escalar a checkpoints mayores de la familia hyperNix.
- Docencia y demostraciones de tokenizacion y generacion: el modelo es lo bastante pequeno para ejecutarse en CPU y mostrar en clase el comportamiento de un LM entrenado desde cero.
- Baseline de comparacion en experimentos academicos: sirve como referencia de un modelo de ~3,5 M de parametros con perdida held-out conocida (2,817) frente a variantes propias.
- Pruebas de carga y latencia de infraestructura de inferencia: por su tamano, permite validar servidores y herramientas (scripts de carga, monitorizacion) sin consumir VRAM relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente que los benchmarks no han terminado. El unico dato cuantitativo de calidad es la perdida en held-out: 3,603 antes del entrenamiento y 2,817 despues. Las muestras sin editar a temperatura 0,7 muestran repeticion y respuestas incorrectas en aritmetica y codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48 M de parametros, unos 14 MB de pesos mas overhead de activaciones); practicamente despreciable.
- GPU recomendadas: cualquier GPU consumer o integrada; el propio autor entreno con una NVIDIA GeForce GTX 1080 de 8 GB. No requiere A100 ni H100.
- Cabe en consumer GPU y tambien en CPU: si, en cualquier GPU consumer y en CPU (el entrenamiento se hizo con un Intel Core i7-7700 y ~32 GB de RAM).
- Opciones de despliegue: la ruta documentada es la libreria hypernix (`from hypernix.wrap import from_pretrained`); existe una copia en formato Transformers (ray0rf1re/hyperNix.4.0.1-nano-core-hf) que requiere `trust_remote_code=True` y la libreria hypernix. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las muestras del autor usan `max_new_tokens=80`, `temperature=0.7` y decodificacion por muestreo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de una comparativa publicada en la informacion proporcionada. Como referencia estructural (no de rendimiento), se comparan modelos de la misma familia de tamano ultrapequeno:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyperNix.4.0.1-nano-core | 3,48 M | 1664 | MITNC-1.0 (source-available) | Hub de Hugging Face, 0 descargas |
| hyperNix.4-nano-core (modelo padre) | no disponible en la informacion | no disponible | no disponible | Hub de Hugging Face |
| Modelos de ~1-10 M de parametros de la literatura (p. ej. TinyStories) | no disponible | no disponible | no disponible | no disponible |

Rendimiento comparado: no disponible, al no existir benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente; el entrenamiento incluye open-instruct-uncensored, sin tuning de seguridad, por lo que puede reproducir contenido no filtrado presente en ese dataset.
- Riesgo de alucinacion: muy alto. El autor advierte de "datos incorrectos, codigo roto y aritmetica erronea" y las muestras publicadas confirman respuestas sin sentido.
- Limitaciones de contexto e idioma: ventana de 1664 tokens y solo ingles; cualquier otro idioma queda fuera de su entrenamiento.
- Restricciones de licencia: MITNC-1.0 no es una licencia open source aprobada por la OSI; es source-available y excluye expresamente a Anthropic, PBC y afiliados, representantes y sistemas, ademas de reservar derechos de text-and-data-mining frente a esas partes. Los datasets y componentes upstream conservan sus propios terminos.
- Caveats para produccion: no usar en produccion; no hay benchmarks, el modelo no ha recibido ajuste de instrucciones verificable ni de seguridad, y la calidad generativa observada es insuficiente para cualquier tarea fiable.
- Formato de pesos: la ruta principal requiere la libreria hypernix; la copia Transformers exige `trust_remote_code=True`, con el riesgo de ejecucion de codigo remoto que ello implica.
- El repositorio tiene un tamano de 0,0 GB segun metadatos y 0 descargas, lo que sugiere un artefacto recien creado y sin validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core
- Modelo base (padre): https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Copia en formato Transformers: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core-hf
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset nvidia/Nemotron-Math-v2: https://huggingface.co/datasets/nvidia/Nemotron-Math-v2
- Dataset QuixiAI/open-instruct-uncensored: https://huggingface.co/datasets/QuixiAI/open-instruct-uncensored
- Dataset Abirate/english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
