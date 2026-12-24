# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K3-cal-v5

## Resumen

Qwen4-35B-A3B-FITQ2-K3-cal-v5 es una cuantizacion del modelo Qwen4-35B-A3B, un modelo Mixture-of-Experts con capacidad de vision y texto (pipeline image-text-to-text) publicado originalmente por Qwen. La version que nos ocupa la publica el usuario wrldsuksgo2mars y recodifica los pesos para el runtime CuteAFD con el formato propietario FITQ 2.0.

La cuantizacion fija los expertos enrutados en 3.000000 bits por peso (codigo unico `fq3`), mientras que el nucleo denso y la cabeza de salida quedan en `fq6`. El repositorio ocupa 37,3 GB repartidos en 10 archivos safetensors y declara 25.344.191.093 parametros completos en los metadatos del Hub.

Su relevancia ahora es doble: por un lado, permite ejecutar un modelo MoE de gran tamano con un presupuesto de memoria muy reducido; por otro, demuestra un mecanismo de cuantizacion especifico cuyo formato solo carga CuteAFD. No es un modelo nuevo, sino un artefacto de compresion sobre un modelo base existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con torre de vision y capa MTP; 40 capas con 256 expertos cada una |
| Parametros totales | 25.344.191.093 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq3` (3.000000 bpw) para expertos enrutados y `fq6` para el nucleo denso y `lm_head`; resto de tensores mantenidos en el formato de origen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 archivos, contenedor FITQ 2.0 con `fitq_manifest.json` y `cuteafd.json`); no compatible con Transformers ni vLLM |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 40 capas y 256 expertos por capa en el bloque enrutado, mas una capa MTP (multi-token prediction) tambien con 256 expertos. Ademas incorpora una torre de vision y tablas PLE (per-layer n-gram embedding) en 128 capas. La codificacion cuantizada afecta a 31.488 matrices de expertos (gate/up/down de los 40 bloques y de la capa MTP) y a 268 matrices lineales del nucleo denso mas `lm_head`; el resto (988 tensores pequenos, la torre de vision, enrutadores y normas) mantiene el formato original.

Cada matriz cuantizada almacena signos de entrada (±1) y escalas de fila en FP32 con una rotacion de ancho 128. La calibracion se realizo en el dataset `wrldsuksgo2mars/agentic-quant-panel-v5` (2.003.674 tokens: 620 registros de chat, 259 de examen, 676 multilingues, 154 de herramientas, 366 estructurados, 197 en bruto, 40 de codigo y 10 documentos largos completos), usando las activaciones del modelo original. La herramienta fue MCQ de CuteAFD (commit `4c86ea99`) con el codificador FITQ 2.0 de `tpurtell/GPTQModel` (`bc982122`) y contrato de covarianza `fp32-products-k128-fp64-sum-fp32-storage-v1`. El codigo fuente apunta a `Qwen/Qwen4-35B-A3B@c93e56b88723044caa5fb44d752795e41f7a0cc8` en BF16.

## Capacidades

- Generacion de texto y razonamiento, segun el pipeline image-text-to-text del modelo base.
- Comprension de imagenes junto con texto (torre de vision conservada sin cuantizar).
- Capacidad de codigo y matematicas, apoyada por los lotes de codigo y examen del dataset de calibracion.
- Soporte multilingue, ya que la calibracion incluye 676 registros multilingues.
- Uso de herramientas y agentes, con 154 registros de herramientas en la calibracion y opciones de plantilla `preserve_thinking=true` y `reasoning_effort="high"`.
- Modo de razonamiento configurable a traves de la plantilla de chat (etiquetas think preservadas).
- Prediccion multi-token mediante la capa MTP incluida.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con plantilla de chat y modo de razonamiento activable, y la torre de vision permite adjuntar imagenes de tickets o capturas.
- Generacion de codigo en produccion: los lotes de codigo de la calibracion y el soporte de herramientas permiten integrarlo en pipelines con llamadas a funciones, aunque con la restriccion de usar siempre CuteAFD como runtime.
- Analisis de documentos largos: la calibracion incluye 10 documentos completos de hasta 245.106 tokens, lo que sugiere uso para resumen y extraccion sobre textos extensos (la longitud de contexto exacta no se publica).
- Investigacion sobre cuantizacion: es un caso de estudio publico de FITQ 2.0 con metricas de fidelidad verificables frente a BF16, util para evaluar el coste de comprimir a 3 bpw.
- Despliegue en una sola RTX: el autor reporta pruebas de fidelidad en 1x RTX, lo que lo hace idoneo para entornos con una unica GPU consumer o profesional.
- Asistentes multimodales en local: la combinacion de vision, MoE eficiente y bajo presupuesto de bits permite prototipos de asistente de escritorio sin conectividad.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente a BF16, no benchmarks de tareas estandar:

| Metrica | Decode-shaped | Prefill-shaped | Umbral |
|---|---|---|---|
| Posiciones generadas | 13.663 | 12.981 | - |
| KL (nat) | 0,030624 | 0,029606 | <= 0,06 |
| Top-1 | 93,90% | 94,62% | >= 93% |
| Top-1 en predicciones confiadas | 97,93% | 97,81% | >= 96% |
| Top-3 contenido | 99,71% | 99,72% | >= 97% |
| Resultado | PASS | PASS | - |

Configuracion de la prueba: CuteAFD `4c86ea99`, `EXL3_PREFILL=auto` (core=int8, rtx=int8), `EXL3_DECODE=int8`, `GQA_KV_CACHE=fp8`, `DECODE_GRAPHS=true`, veredicto `standard-v2`, 1x RTX. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; el repositorio pesa 37,3 GB, el grueso son los expertos `fq3`. La velocidad y memoria dependen del runtime CuteAFD, que no es un motor estandar y no permite estimaciones con las herramientas habituales.
- GPU recomendadas: el autor reporta pruebas en 1x RTX con EXL3 en int8, pero no especifica el modelo concreto.
- GPU consumer: no se confirma oficialmente; el diseno de un solo RTX apunta a que cabe en GPUs consumer de gama alta, sin precision publicada.
- Opciones de despliegue: exclusivamente CuteAFD (repositorio `tpurtell/cuteafd`, libreria `cuteafd`). Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-K3-cal-v5 (este) | 25,34 mil millones (metadatos) | no disponible | Fidelidad KL ~0,03; sin benchmarks de tareas | Apache 2.0 | Solo CuteAFD, 37,3 GB |
| Qwen/Qwen4-35B-A3B (base BF16) | no disponible en la informacion | no disponible | Linea base de referencia | Apache 2.0 | Transformers y runtimes estandar |
| Qwen/Qwen4-35B-A3B en cuantizacion estandar (GPTQ/AWQ, GGUF) | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Si, plataformas habituales |

La comparativa con terceros se limita al modelo base porque no se dispone de datos de pares equivalentes en FITQ 2.0. Frente al base BF16, este repositorio reduce el peso a 37,3 GB a cambio de un runtime no estandar; cualquier cuantizacion estandar a 3-4 bits sera mas portable pero no esta caracterizada en esta ficha.

## Limitaciones y advertencias

- Bloqueo de runtime: solo carga en CuteAFD. No es un checkpoint generico; el archivo `fitq_manifest.json` describe el empaquetado y es imprescindible para el cargador.
- Sin benchmarks de tarea: las cifras publicadas miden fidelidad frente a BF16 (KL, top-1, top-3), no calidad en MMLU, HumanEval o GSM8K. No extrapolables como rendimiento real.
- Contexto no documentado: no se indica la longitud maxima de contexto efectiva ni el comportamiento en secuencias largas con este formato.
- Idiomas no declarados: la model card no enumera idiomas soportados; solo se sabe que la calibracion incluye 676 registros multilingues.
- Riesgo de alucinacion no evaluado: al ser una cuantizacion, la degradacion puede concentrarse en tareas generativas largas; los umbrales de fidelidad no la descartan.
- Restricciones de licencia: Apache 2.0 del modelo base; el autor indica que la licencia del base aplica y que solo cambia la codificacion de pesos, por lo que se recomienda revisar la `LICENSE` enlazada.
- Parametros activos desconocidos: al ser MoE, el coste real por token depende de expertos activos, dato no publicado, por lo que el coste computacional concreto no se puede validar.
- Repositorio recien creado (23 de diciembre de 2026, 0 descargas, 0 likes) sin validacion de terceros ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K3-cal-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Runtime CuteAFD: https://github.com/tpurtell/cuteafd
- Codificador GPTQModel FITQ 2.0: https://github.com/tpurtell/GPTQModel
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v5
- Referencia de fidelidad: `wrldsuksgo2mars/cuteafd-fidelity@9b60ff33` (no se ha proporcionado URL directa)
