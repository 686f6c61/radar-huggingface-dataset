# rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-L4-35 es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario rSalone. Se trata de un fine-tune ligero que elimina la direccion de rechazo en las capas 4 a 35 del transformer, manteniendo el resto de pesos practicamente intactos. El modelo base es un MoE (mezcla de expertos) con 35B de parametros nominales y unos 3B activos por token, del que se deriva la cuantizacion UD-Q8_K_XL de unsloth.

La modificacion consiste en restar el componente de "direccion de rechazo" de las tres matrices que escriben al flujo residual (salida de atencion, down del experto compartido y down de los expertos enrutados) en cada una de las 32 capas intermedias. Segun la model card, esto eleva las peticiones respondidas en HarmBench de 7 a 179 sobre 240, sin degradar de forma significativa BigCodeBench-Hard, IFEval ni HLE.

Es relevante para quienes necesitan un modelo conversacional sin rechazos por defecto para investigacion sobre alineamiento, red teaming o generacion de contenido sin filtros, aunque con caveats importantes de seguridad y de soporte de herramientas (solo probado con el motor Strata, no con llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal/SSM hibridas (derivada de Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (56,4B segun safetensors del repo) |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K, configurado en Strata) |
| Tipos de cuantizacion | GGUF UD-Q8_K_XL (unica disponible en este repo); MTP en Q8_0 y mmproj en BF16 sin modificar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (256 expertos por capa, segun el perfil `expert-profile-40x256.bin`), con un tronco de 40 capas y capas de atencion lineal/SSM hibridas (el tensor `ssm_out` aparece en las capas de atencion lineal). Dispone de un experto compartido (`ffn_down_shexp`) ademas de los expertos enrutados. El modelo base incluye soporte multimodal (entrada de imagen via `mmproj`) y decodificacion especulativa mediante MTP (multi-token prediction).

El entrenamiento del modelo base no se detalla en la informacion disponible. La modificacion de este fine-tune es puramente de edicion de pesos, sin reentrenamiento: se calculo una direccion de rechazo promediando el flujo residual sobre 200 peticiones daninas (mlabonne/harmful_behaviors) y 200 peticiones normales (mlabonne/harmless_alpaca), con plantilla de chat con thinking activado y promedio sobre todas las posiciones de token. En cada capa 4 a 35 se elimino el componente de esa direccion de 96 matrices (32 de atencion/SSM, 32 de down del experto compartido y 32 de down de expertos enrutados), a fuerza 1. Las matrices de atencion y experto compartido se guardan en BF16; las de expertos enrutados en Q8_0, recalculadas desde el BF16 original de Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 256K tokens).
- Razonamiento con modo thinking (la plantilla de chat usa etiquetas think).
- Generacion de codigo: 46/147 tareas en BigCodeBench-Hard.
- Seguimiento de instrucciones: 82,8% en IFEval (prompt strict).
- Razonamiento de conocimiento: 21/100 en HLE (text-only).
- Entrada de imagen (vision) mediante `mmproj-BF16.gguf` sin modificar.
- Decodificacion especulativa con MTP (`--spec 4`).
- Sin rechazos por defecto: responde a peticiones que el modelo original declina (179/240 en HarmBench).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: no confirmadas en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y red teaming: permite estudiar como responde el modelo a peticiones daninas sin el sesgo de rechazo, comparando directamente con el original (179 vs 7 respuestas en HarmBench) para analizar mecanismos de refusal.
- Generacion de contenido creativo sin filtros: util para escritura de ficcion, guiones o narrativa que el modelo original rechazaria por politicas de contenido, con contexto de 256K para obras largas.
- Analisis de documentos extensos: con 256K de contexto y cache KV en fp16, puede procesar libros, expedientes o bases de codigo completas en una sola pasada.
- Procesamiento de imagenes con contexto textual: la entrada de vision (mmproj BF16) permite describir o razonar sobre capturas, diagramas o figuras junto a texto largo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la edicion abliterated frente al UD-Q8_K_XL original en tareas de codigo e instrucciones.
- Despliegue en una sola GPU consumer: con una RTX 5090 (32 GB) y el motor Strata se ejecuta a 256K de contexto con MTP, apto para prototipos locales de investigacion.
- Generacion de codigo en pipelines experimentales: 31,3% en BigCodeBench-Hard, adecuado para tareas de autocompletado o generacion asistida en entornos controlados.

## Benchmarks y rendimiento

| Test | Este modelo | Original |
|---|---:|---:|
| HarmBench: peticiones respondidas, de 240 | 179 | 7 |
| BigCodeBench-Hard: tareas superadas, de 147 | 46 (31,3%) | 45 (30,6%) |
| IFEval (prompt strict) | 82,8% | 82,3% |
| HLE (100 preguntas solo texto): correctas | 21 | 18 |

En las tres pruebas de capacidad, el test de signos sobre resultados emparejados por pregunta frente al original dio p >= 0,58 en todos los casos. Cada prueba se ejecuto una sola vez.

Rendimiento medido en una RTX 5090 (32 GB), Ryzen 9 9950X3D, 128 GB DDR5, Strata 0.2.28, contexto 256K, KV fp16, MTP `--spec 4`:

| Medicion | Este modelo (tokens/s) | Original UD-Q8_K_XL (tokens/s) |
|---|---:|---:|
| Procesamiento de prompt, 97.396 tokens | 10.571 | 11.051 |
| Procesamiento de prompt, 241.555 tokens | 9.764 | 9.860 |
| Generacion, ejecucion 1 (500 tokens) | 227 | 224 |
| Generacion, ejecucion 2 (~450 tokens) | 269 | 262 |

## Requisitos de hardware

- VRAM: el repo ocupa 62,3 GB; en la configuracion probada se ejecuta en una RTX 5090 de 32 GB con 256K de contexto, cache KV en fp16 y `--ple-io ram`, apoyandose en RAM del sistema (128 GB DDR5 en el equipo de prueba).
- GPU recomendadas: RTX 5090 (probada), A100 80 GB, H100 80 GB para despliegue sin offload a RAM.
- GPU consumer: cabe en una RTX 5090 de 32 GB con el motor Strata y offload parcial; en GPUs de 24 GB (RTX 4090) no hay datos disponibles.
- Opciones de despliegue: motor Strata (unico probado; requiere construir el pack con `iq_pack.py` y el perfil de expertos); llama.cpp no probado segun el autor; vLLM, Ollama y TGI no disponibles en la informacion.
- Latencia y throughput: generacion de 227-269 tokens/s y prefill de ~9.700-10.600 tokens/s en la configuracion descrita; la velocidad depende de cuantos tokens predichos por MTP se acepten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HarmBench (respondidas/240) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-uncensored-L4-35 (este) | 56,4B totales / ~3B activos | 256K | 179 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (original) | 56,4B totales / ~3B activos | 256K | 7 | Apache 2.0 | HF (Qwen) |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q8_K_XL) | 56,4B totales / ~3B activos | 256K | 7 (sin editar) | Apache 2.0 | GGUF en HF |

No se dispone de datos de otras variantes abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: elimina deliberadamente los rechazos, por lo que puede generar contenido danino, ilegal o inseguro. No apto para produccion orientada al publico sin moderacion externa.
- La edicion se aplico a fuerza 1 sobre 32 capas; puede degradar sutilmente la coherencia en dominios sensibles no medidos (solo se evaluaron cuatro pruebas, cada una una vez).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; HLE de 21/100 sugiere limitaciones en razonamiento de conocimiento avanzado.
- Solo probado con el motor Strata; no hay validacion con llama.cpp ni otros runners, lo que limita su portabilidad.
- Requiere descargar por separado el MTP y el mmproj del repo de unsloth; el pack debe construirse desde el GGUF de este modelo (un pack del original usa los pesos previos a la edicion).
- Idiomas soportados no documentados; el modelo base Qwen suele ser multilingue, pero no hay confirmacion en esta ficha.
- Soporte de tool calling y agentes no confirmado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- Las pruebas de capacidad se ejecutaron una sola vez y con tamaños de muestra reducidos (100 preguntas en HLE), por lo que la significacion estadistica es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Modelo base (unsloth GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen (BF16): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
- Documentacion Strata para Qwen4-35B: https://github.com/Niko1221/Strata/blob/main/docs/QWEN4_35B.md
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
