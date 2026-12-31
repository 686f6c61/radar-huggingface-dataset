# qmint-ai/Muse-1.5-30B-MLX-24GB

## Resumen

Muse-1.5-30B-MLX-24GB es una cuantizacion mixta (3 y 4 bits) realizada por qmint-ai sobre el modelo multimodal denso Muse-Glimmer-1.5-30B de meta-models. El objetivo es empaquetar un VLM de 30.000 millones de parametros y 52 capas en 13,59 GiB de pesos nativos MLX, de modo que pueda ejecutarse en Macs Apple Silicon de 24 GB de memoria unificada, donde la version BF16 original (55,46 GiB) no cabe y la cuantizacion uniforme de 4 bits (16,18 GiB) queda demasiado ajustada frente al limite Metal por defecto de 17,76 GiB.

El modelo combina un transformer multimodal con una torre de vision de 50 capas (hidden_size 1536, patch_size 14) y una columna de atencion/MLP de 52 capas (hidden_size 6656, intermediate_size 19968, vocab_size 202048). La cuantizacion protege las proyecciones de atencion sensibles con 6 y 4 bits y aplica 3 bits al resto, logrando un equilibrio entre ajuste de memoria y calidad: pico Metal de 14,13 a 15,31 GiB y entre 19,3 y 21,5 tokens por segundo de decodificacion en un M5 Pro de 24 GB.

Su relevancia actual radica en que permite inferencia multimodal local (imagen-texto-a-texto) con licencia Apache 2.0 en hardware de consumo Apple, sin codigo remoto y con servidores compatibles con las APIs OpenAI y Anthropic (oMLX, mlx-vlm).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (52 capas de texto + torre de vision de 50 capas) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (verificado hasta 16K en las pruebas del autor) |
| Tipos de cuantizacion | Mixta 3-bit / 4-bit / 6-bit (MLX), 13,59 GiB totales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (4 shards, 14.589.830.360 bytes) |

## Arquitectura y entrenamiento

El modelo base, Muse-Glimmer-1.5-30B de meta-models, es un VLM denso de 52 capas con hidden_size 6656, intermediate_size 19968 y un vocabulario de 202.048 tokens, acoplado a una torre de vision de 50 capas con hidden_size 1536 y patch_size 14. La cuantizacion de qmint-ai aplica una estrategia mixta por sensibilidad: en la columna de atencion (260 proyecciones, grupo g=64 afino) protege 107 proyecciones a 6 bits y 58 a 4 bits, dejando 95 en 3 bits; en el bloque MLP (156 proyecciones) asigna 4 bits a 32 proyecciones de alta sensibilidad y 3 bits a las 124 restantes (mayoritariamente con g=128).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Como innovacion destacable de este empaquetado, el autor menciona un parche de prefill fusionado para Muse Glimmer activo en oMLX, carga estricta (`strict=True`) sin codigo remoto y verificacion SHA-256 de los cuatro shards. La cuantizacion se evalua frente al profesor BF16 y frente a otras cuantizaciones (4-bit uniforme de lmstudio-community y 3-bit LayerFit de netprojects) mediante KLD de WikiText, perplejidad y tareas downstream.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto-a-texto (pipeline `image-text-to-text`).
- Razonamiento con esfuerzo configurable mediante etiquetas think y parametro `reasoning-effort` (low, medium, high, xhigh; el valor por defecto del chat template es xhigh).
- Razonamiento matematico y resolucion de problemas: GSM8K 97,7% y MATH 86,0% en la evaluacion del autor.
- Generacion de codigo: HumanEval+ 92,1%.
- Comprension lectora y conocimiento: ARC-C 63,6%.
- Lectura y verificacion de imagenes (el ejemplo de la model card pide leer numeros de una imagen y comprobar el total).
- Servidor local compatible con APIs OpenAI y Anthropic `/v1/messages` mediante oMLX, con cache KV paginada en SSD.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion y verificacion de datos de documentos escaneados: el modelo puede recibir una imagen (factura, tabla, captura) y extraer cifras con razonamiento paso a paso, util en Macs de 24 GB sin GPU dedicada.
- Asistente local de analisis de imagenes tecnicas: revision de diagramas o capturas de error con el CLI de mlx-vlm, manteniendo los datos en el equipo gracias a la inferencia 100% local.
- Generacion de codigo en estaciones de trabajo Apple: con HumanEval+ del 92,1%, es adecuado para autocompletado y refactorizacion mediante el servidor OpenAI-compatible de mlx-vlm.
- Resolucion de problemas matematicos y cuantitativos: GSM8K del 97,7% y MATH del 86,0% lo hacen viable para tutoria o validacion de ejercicios, ajustando `reasoning-effort` segun la dificultad.
- Prototipado de aplicaciones VLM en desarrollo: el servidor oMLX expone endpoints compatibles con OpenAI y Anthropic, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion e investigacion de cuantizacion: el repositorio publica KLD, perplejidad y resultados por tarea frente a otras cuantizaciones, sirviendo como referencia reproducible para estudiar el impacto de esquemas mixtos 3/4/6 bits.
- Chat multimodal de contexto medio: con hasta 16K tokens verificados y 2,45-3,63 GiB de margen de memoria, puede sostener conversaciones multi-turno con imagenes en un Mac de 24 GB.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no del modelo base):

| Build | Pesos | Wiki KLD (vs BF16) | Wiki PPL | ARC-C (1172) | HE+ (164) | GSM8K (300) | MATH (200) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Teacher (meta-models) | 55,46 GiB | 0,0000 | 6,357 | 64,2% | - | - | - |
| lmstudio-community MLX-4bit | 16,18 GiB | 0,0571 | 6,511 | 63,3% | 90,2% | 97,7% | 87,0% |
| qmint-ai MLX-24GB (este repo) | 13,59 GiB | 0,0764 | 6,583 | 63,6% | 92,1% | 97,7% | 86,0% |
| netprojects LayerFit MLX-3bit | 12,94 GiB | 0,1212 | 6,770 | 61,2% | 91,5% | 97,3% | 87,0% |

Rendimiento medido en un Apple M5 Pro de 24 GB: pico Metal de 14,13-15,31 GiB desde prompts cortos hasta 16K de contexto, 19,3-20,6 tokens/s de decodificacion en mlx-vlm y 21,5 tokens/s en oMLX 0.8.10.dev1; 23/23 en la suite de pruebas VLM del autor (4/4 imagenes). El autor indica que no hay diferencia estadisticamente significativa frente a la cuantizacion 4-bit de lmstudio-community en 7/7 tareas downstream (p >= 0,508) y empata con BF16 en 3/3 tareas de log-likelihood normalizadas por longitud (p >= 0,314). Frente al 3-bit de netprojects, este build reduce el KLD un 37,0% y gana ARC-C por 2,4 puntos (p=0,0066).

## Requisitos de hardware

- Memoria: 13,59 GiB de pesos; pico Metal verificado de 14,13-15,31 GiB (margen de 2,45-3,63 GiB sobre el limite de 17,76 GiB de macOS en un M5 Pro de 24 GB).
- Hardware objetivo: Macs Apple Silicon de 24 GB de memoria unificada; verificado en Apple M5 Pro 24 GB. No es un formato para GPUs NVIDIA (es MLX nativo).
- En GPUs de consumo (RTX 4090, etc.) no es ejecutable directamente por el formato MLX; la cuantizacion uniforme de 4 bits (16,18 GiB) queda muy ajustada en 24 GB, segun el autor.
- Despliegue: oMLX (servidor con API OpenAI y Anthropic, cache KV paginada en SSD) y mlx-vlm >= 0.8.6 con mlx >= 0.33.0 (CLI y servidor OpenAI-compatible). Requiere macOS 15+ para oMLX.
- Nota de memoria: en Macs de 24 GB con aplicaciones de escritorio abiertas, el autor recomienda fijar `--memory-guard-gb 17` y mantener al menos 15 GiB libres en SSD para swap.
- Latencia y throughput: 19,3-20,6 tokens/s en mlx-vlm y 21,5 tokens/s en oMLX (M5 Pro 24 GB).
- Ajuste de generacion: el chat template usa por defecto `reasoning_effort="xhigh"`, que puede agotar `--max-tokens 512` dentro del razonamiento; usar `--reasoning-effort low` o subir a 2048-4096 tokens.

## Comparativa con modelos similares

| Modelo | Pesos | Cabe en 24 GB Mac | Wiki KLD | ARC-C | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| BF16 Teacher (meta-models) | 55,46 GiB | No | 0,0000 | 64,2% | Apache 2.0 | Hugging Face |
| lmstudio-community MLX-4bit | 16,18 GiB | Muy ajustado | 0,0571 | 63,3% | Apache 2.0 | Hugging Face |
| qmint-ai MLX-24GB (este) | 13,59 GiB | Si | 0,0764 | 63,6% | Apache 2.0 | Hugging Face |
| netprojects LayerFit MLX-3bit | 12,94 GiB | Si | 0,1212 | 61,2% | Apache 2.0 | Hugging Face |

La cuantizacion 4-bit uniforme conserva mejor la perplejidad (KLD 0,0571 frente a 0,0764) y el Code PPL (2,003 frente a 2,031), pero no cabe con holgura en 24 GB. El build de qmint-ai es 0,65 GiB mayor que el 3-bit de netprojects a cambio de un KLD un 37,0% menor, y empata en las tres tareas de generacion; queda ligeramente por detras en GPQA-LL (p=0,093) y WinoGrande (p=0,069), diferencias no significativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; el autor advierte de que el razonamiento por defecto (xhigh) puede consumir el presupuesto de tokens antes de dar la respuesta final.
- Limitaciones de contexto e idioma: el contexto maximo no esta declarado; las pruebas del autor llegan a 16K tokens. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es de meta-models y no se detallan condiciones adicionales.
- El recuento de parametros (30B) procede del nombre y no esta verificado por la plataforma.
- Es un formato MLX para Apple Silicon: no es utilizable en GPUs NVIDIA ni en entornos Linux con CUDA.
- Requiere versiones concretas de software (mlx >= 0.33.0, mlx-vlm >= 0.8.6, oMLX 0.8.10.dev1) y la carga estricta; versiones antiguas pueden fallar.
- El autor reconoce que no supera a la cuantizacion uniforme de 4 bits en perplejidad; su ventaja es el ajuste de memoria, no la calidad maxima.
- Los benchmarks publicados son del autor de la cuantizacion, con muestras pequenas (164-1172 ejemplos) y sin comparacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qmint-ai/Muse-1.5-30B-MLX-24GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion 4-bit comparable: lmstudio-community (MLX-4bit, referencia citada en la model card)
- Cuantizacion 3-bit comparable: netprojects (LayerFit MLX-3bit, referencia citada en la model card)
- oMLX (releases): https://github.com/jundot/omlx/releases
- mlx-vlm: paquete Python `mlx-vlm` (>= 0.8.6), sin URL explicita en la model card
- mlx: paquete Python `mlx` (>= 0.33.0), sin URL explicita en la model card
