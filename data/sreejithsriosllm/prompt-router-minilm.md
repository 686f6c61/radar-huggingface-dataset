# sreejithsriosllm/prompt-router-minilm

## Resumen

Prompt Router (MiniLM, 22M) es un clasificador de texto pequeno desarrollado por el usuario sreejithsriosllm que decide a que nivel de computo debe enviarse un prompt dentro de una arquitectura de enrutamiento por capas. Distingue entre tres destinos: `on_device` (modelo fundacional en dispositivo de Apple, 4K de contexto), `pcc` (modelo de Private Cloud Compute de Apple, 32K de contexto con razonamiento) y `frontier` (un modelo en la nube de frontera). El modelo no genera respuestas: es una pieza de infraestructura que decide donde se ejecuta el trabajo.

La relevancia practica esta en el control de costes y privacidad: enrutar la mayoria de prompts a modelos locales o a PCC reduce el gasto frente a enviarlo todo a un modelo de frontera (el autor reporta un coste del 21,8% respecto a "siempre frontier"). El modelo se basa en `sentence-transformers/all-MiniLM-L6-v2` (BERT de 22,7 millones de parametros) afinado como clasificador de tres clases, con un formato de entrada que incluye un bucket de longitud (`len s | ...`) y truncado a 128 tokens.

Se distribuye en tres formatos (safetensors para Transformers, ONNX y Core ML) pensados para ejecucion en dispositivo, con licencia Apache 2.0. Es un modelo de diciembre de 2026, de autor individual y con adopcion todavia muy baja (61 descargas, 0 likes), por lo que debe tratarse como una propuesta experimental mas que como un componente consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L6, 6 capas) con cabeza de clasificacion de 3 clases |
| Parametros totales | 22.714.371 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 tokens de entrada (truncado) |
| Tipos de cuantizacion | INT8 (variantes `router_int8.onnx` y `PromptRouterInt8.mlpackage`); safetensors en precision original |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp e int8), Core ML `.mlpackage` (fp e int8) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder BERT de 6 capas y 22,7 millones de parametros, sobre el que se anade una cabeza de clasificacion de tres etiquetas (`on_device`, `pcc`, `frontier`). La entrada se formatea como `len {bucket} | {prompt}`, donde el bucket codifica el numero de palabras del prompt (`xs` <8, `s` <30, `m` <120, `l` <500, `xl` <2000, `xxl`) y el texto se trunca a 128 tokens. La salida es un vector de logits que se convierte en probabilidades mediante softmax.

El entrenamiento usa 15.998 prompts de primer turno extraidos de WildChat-1M (ODC-BY) y Dolly-15k (CC BY-SA 3.0). Las etiquetas son "soft labels" generadas por un profesor, `Qwen/Qwen3-4B-Instruct-2507`, que lee una rubrica de enrutamiento y produce probabilidades sobre tres opciones A/B/C como siguiente token. Como el profesor rara vez elegia `frontier`, el autor aplica un reetiquetado basado en ranking: ordena los prompts por dificultad y corta la escalera en la mezcla objetivo (45% on_device, 40% pcc, 15% frontier) con fronteras suaves. El estudiante se afina con entropia cruzada sobre esas etiquetas suaves durante 4 epocas. La innovacion principal no es arquitectonica sino de destilacion: convertir las preferencias de un profesor grande en un clasificador de 22M ejecutable en dispositivo.

## Capacidades

- Clasificacion de prompts en tres clases de destino de computo (`on_device`, `pcc`, `frontier`).
- Codificacion implicita de la longitud del prompt mediante el bucket `len` en la entrada.
- Inferencia en dispositivo: variantes Core ML para iOS 17+ con entradas fijas 1x128 int32 y salida `probs`, y variantes ONNX para Android, servidor y web.
- Regla de decision configurable con umbrales: `frontier` si p[frontier] >= 0,261; `pcc` si p[pcc] + p[frontier] >= 0,567; en otro caso `on_device`.
- Integracion con la libreria Transformers mediante `pipeline("text-classification", ...)`.
- Compatibilidad con Text Embeddings Inference y endpoints (segun tags del repositorio).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de costes en apps de asistente: colocar este clasificador delante de tres backends (modelo local, PCC y nube de frontera) para que la mayoria de peticiones simples se queden en dispositivo y solo las complejas escalen, reduciendo el gasto frente a enviar todo a frontier.
- Preservacion de privacidad: enviar a `on_device` los prompts que el clasificador considera simples, de modo que datos sensibles no salgan del telefono salvo que la regla de decision indique lo contrario; las reglas deterministas de privacidad deben ejecutarse antes que el modelo.
- Gestion de cuotas de Private Cloud Compute: usar la probabilidad acumulada p[pcc] + p[frontier] para decidir cuando merece la pena consumir cuota de PCC y cuando basta el modelo local.
- Filtrado previo en pipelines de servidor: la variante ONNX permite clasificar lotes de prompts en un servicio antes de despacharlos a distintos pools de GPU, con coste de inferencia minimo por su tamano de 22M.
- Aplicaciones iOS nativas: integrar el `.mlpackage` en una app iOS 17+ para clasificar prompts en el propio dispositivo sin dependencia de red, con entrada fija de 128 tokens.
- Experimentacion con destilacion de profesores: reutilizar el pipeline (prompts de WildChat, etiquetas de un LLM juez, reetiquetado por ranking) para construir enrutadores propios adaptados a otros backends o idiomas.
- Control de presupuesto por usuario: ajustar los umbrales (bajarlos para escalar mas, subirlos para ahorrar) y combinarlos con limites de gasto por usuario para contener el abuso.

## Benchmarks y rendimiento

Resultados en el conjunto de validacion retenido de 1.620 prompts, segun la model card:

| Metrica | Valor |
|---|---|
| Concordancia con el profesor (argmax) | 75,1% |
| Concordancia con el profesor (con umbrales) | 74,8% |
| Subenrutado (nivel mas debil que el profesor) | 14,2% |
| Sobreenrutado (nivel mas fuerte que el profesor) | 11,0% |
| Coste frente a "siempre frontier" | 21,8% |
| Conjunto de sanity check etiquetado a mano (32 prompts) | 75,0% |

Reparto de enrutamiento observado: on_device 44%, pcc 41%, frontier 15%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable al tratarse de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7M de parametros, ~91 MB de pesos) y en torno a 25-30 MB en INT8; el cuello de botella es el runtime, no la memoria.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) lo ejecuta con holgura, pero es sobredimensionada para esta carga.
- Cabe en cualquier GPU consumer y en moviles: las variantes Core ML estan pensadas para iPhone con iOS 17+ y las ONNX para Android.
- Opciones de despliegue: Transformers (`pipeline("text-classification")`), ONNX Runtime (Android, servidor, web), Core ML (iOS 17+), y TEI segun los tags del repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano del modelo y la entrada fija de 128 tokens, se espera latencia de milisegundos en CPU y en dispositivo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prompt-router-minilm | 22,7M | 128 tokens | Clasificacion de enrutamiento (3 clases) | Apache 2.0 | Hugging Face, ONNX, Core ML |
| all-MiniLM-L6-v2 (base) | 22,7M | 256 tokens | Embeddings de frases | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | ~4B | no disponible | Generacion y juicio de dificultad | no disponible | Hugging Face |
| Routers deterministas por reglas | 0 | no aplica | Enrutamiento por longitud, privacidad o cuota | no aplica | Implementacion propia |

La comparacion directa con otros enrutadores aprendidos no esta disponible en la informacion proporcionada. Frente a reglas deterministas, este modelo anade juicio semantico de dificultad; frente al profesor Qwen3-4B, reduce el coste de inferencia en ordenes de magnitud a cambio de una concordancia del 75%.

## Limitaciones y advertencias

- Las etiquetas provienen de la opinion de un LLM juez sobre la dificultad, no de calidad medida en los modelos de Apple; el propio autor recomienda reetiquetar con prompts propios ejecutados en cada nivel y evaluando las respuestas.
- Solo ingles; los prompts de WildChat reflejan usuarios de chatbot de 2023-2024 y pueden no representar a los usuarios de una aplicacion concreta.
- Como todo enrutador aprendido, es vulnerable a texto de prompt adversarial que lo desvie hacia el nivel equivocado; deben imponerse presupuestos por usuario.
- Entrada truncada a 128 tokens: prompts largos pierden informacion mas alla de ese limite, aunque el bucket de longitud aporta una senal parcial.
- Depende de umbrales calibrados para una mezcla objetivo concreta (45/40/15); cambiar de backends o de mezcla exige recalibrar.
- Adopcion muy baja (61 descargas, 0 likes) y autor individual: no hay evidencia de uso en produccion ni mantenimiento a largo plazo.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento (WildChat ODC-BY, Dolly CC BY-SA 3.0) impone obligaciones de atribucion que conviene revisar.
- No es un modelo generativo: no debe usarse para responder prompts, solo para clasificarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sreejithsriosllm/prompt-router-minilm
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de etiquetas: https://huggingface.co/datasets/sreejithsriosllm/prompt-router-labels
- Profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
