# SelimKeskin/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt es un empaquetado en formato NVFP4 para el motor de inferencia Basalt del modelo ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic, un fine-tune de Llama 3.1 8B con la censura eliminada mediante abliteration y el comportamiento "Heretic". Lo publica el usuario SelimKeskin y su proposito principal es demostrar que el motor Basalt puede ejecutar la arquitectura Llama 3 con cuantizacion de 4 bits NVFP4 (E2M1 con escalas por bloques de 1x16 y escala global FP32) sobre GPUs NVIDIA Blackwell (sm_120), en concreto una RTX 5090.

El pack ocupa 5,148 GiB frente a los 8,398 GiB de la variante Q8_0, y segun las mediciones del autor duplica la velocidad de decodificacion (269,4 tokens/s frente a 134,0 tokens/s) manteniendo el comportamiento de abliteration intacto (2/100 rechazos en una sonda de 100 prompts frente a ~35/100 del modelo original sin abliterar). La relevancia ahora mismo es doble: por un lado, permite ejecutar un modelo de 8B en GPUs consumer de 16 GB o menos con un throughput muy alto; por otro, documenta la incorporacion de la arquitectura `llama` al motor Basalt, que antes no la soportaba.

El modelo base hereda la longitud de contexto de Llama 3.1 (128K tokens) y la licencia Llama 3.1, con uso permitido bajo los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1), cabezas de atencion de 128 dimensiones |
| Parametros totales | 8B (heredados de Llama 3.1 8B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K, configurado con `--max-context 131072`) |
| Tipos de cuantizacion | NVFP4 (E2M1, bloques 1x16, escala global FP32); `lm_head` en F8_E4M3; embeddings en BF16; norms en F32 |
| Idiomas soportados | ingles (segun la model card; el modelo base Llama 3.1 soporta 8 idiomas oficialmente) |
| Licencia | llama3.1 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt, 5,148 GiB, 7 secciones) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso Llama 3.1 de 8B parametros con atencion de cabezas de 128 dimensiones y tokenizer `llama3`. El pack NVFP4 se genero a partir del checkpoint fp16 de ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic mediante `llm-compressor 0.15` con `QuantizationModifier` y esquema NVFP4 (codigos E2M1, escalas por bloque de 1x16 y escala global por tensor), calibrado con 256 muestras de `NeelNanda/pile-10k`, ignorando `lm_head`. Despues se convirtio con `basalt tools/convert/convert.py` a planos NVFP4 (tipo ggml 45).

Los tensores de atencion (q, k, v, o) y MLP (gate, up, down) se almacenan como plano de codigos NVFP4 mas plano de escalas por bloques; `lm_head` en filas F8_E4M3; los embeddings en BF16 en RAM de host page-locked; y las normas en F32 sin perdida. El trabajo tecnico destacable es la implementacion de la arquitectura `llama` en Basalt (kernels de cabeza de 128, tokenizers Metaspace y `llama3`, dialecto de chat `llama3` y gramatica de tool-calls), enviada en los PR #2452 y #2453 del repositorio de Basalt. El motor rechaza caches KV `nvfp4`/`k8v5` para esta familia porque cuantizan la cabeza como una transformacion de 256 elementos y estas cabezas son de 128; se usa `--kv int8`.

El modelo base incorpora abliteration (eliminacion de la direccion de rechazo en los pesos) y el comportamiento "Heretic" del fine-tune de ChiKoi7. No se dispone de datos sobre el dataset de entrenamiento del fine-tune original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con contexto largo (hasta 128K tokens).
- Razonamiento y generacion de codigo heredados de Llama 3.1 8B.
- Soporte de tool calling y function calling mediante la gramatica `llama3` implementada en Basalt.
- Compatibilidad con las APIs de OpenAI y Anthropic a traves del servidor `basalt serve`.
- Comportamiento "uncensored": baja tasa de rechazos (2/100 en la sonda del autor) gracias a la abliteration, que sobrevive a la cuantizacion NVFP4.
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque el modelo base Llama 3.1 soporta oficialmente 8 idiomas.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Generacion de texto de alta velocidad en GPU consumer: con 269,4 tokens/s de decodificacion en una RTX 5090 y 5,15 GiB de peso, el modelo sirve para aplicaciones interactivas de chat o autocompletado en tarjetas de 16 GB o menos, donde un modelo de 8B en fp16 no cabria con comodidad.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada, con un prefill medido de 30.595 tokens/s a 16K y 12.124 tokens/s a 64K.
- Agentes con tool calling: la gramatica `llama3` de Basalt y la compatibilidad con las APIs de OpenAI y Anthropic permiten integrar el modelo en frameworks de agentes existentes sin adaptadores personalizados, por ejemplo para consultar bases de datos o ejecutar acciones via function calling.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en herramientas de autocompletado o revision de codigo en local, aprovechando el throughput alto para reducir la latencia percibida por el desarrollador.
- Investigacion sobre cuantizacion y abliteration: el pack incluye mediciones de fidelidad frente al checkpoint fp16 (KLD, PPL, top-1) y una sonda de rechazos, lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de NVFP4 en el comportamiento del modelo.
- Despliegue en entornos con restricciones de memoria: al ocupar 5,15 GiB, el modelo cabe junto con la cache KV int8 en GPUs de 16 GB y deja margen para otros servicios en la misma tarjeta, algo relevante en estaciones de trabajo compartidas.
- Evaluacion de motores de inferencia: sirve como banco de pruebas para comparar Basalt frente a vLLM o llama.cpp en la arquitectura Llama 3, con cifras publicadas de decode y prefill.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 5090 32 GB (i7-14700K, 63 GiB RAM, PCIe 5.0 x16), cache KV int8, ejecuciones en frio (`community-1`):

| Cuantizacion | Tamano del pack | Decode (t/s) | Prefill 16K (t/s) | Prefill 64K (t/s) |
|---|---:|---:|---:|---:|
| NVFP4 (este pack) | 5,148 GiB | 269,4 | 30.595,2 | 12.124,3 |
| Q8_0 | 8,398 GiB | 134,0 | 14.122,6 | 8.365,4 |

Fidelidad frente al checkpoint fp16 (410 conversaciones, 192.402 filas de asistente, bootstrap con 2000 remuestreos):

| Metrica | Valor |
|---|---|
| KLD media | 0,03147 ± 0,00072 |
| KLD mediana | 0,00074 |
| KLD p99 | 0,38911 |
| Top-1 | 95,13 ± 0,11 % |
| Ratio PPL | 1,0345 ± 0,0010 |
| PPL(Q) | 1,207730 ± 0,005348 (referencia: 1,167429 ± 0,004313) |
| Rechazos (sonda de 100 prompts) | 2/100 (Q8_0: 1/100; modelo sin abliterar: ~35/100) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,15 GiB de pesos mas cache KV int8; con contexto de 128K la cache KV anade varios GiB adicionales, por lo que en la practica se recomienda una GPU de 16 GB o mas para contextos largos.
- GPU recomendadas: NVIDIA Blackwell (sm_120), en concreto RTX 5090 32 GB, que es donde se midieron los datos. El formato NVFP4 esta pensado para arquitecturas Blackwell; no se indica compatibilidad con generaciones anteriores.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas de la generacion Blackwell; en tarjetas de 16 GB de generaciones anteriores la compatibilidad con NVFP4 no esta confirmada.
- Opciones de despliegue: motor Basalt 0.7.3 (`basalt serve <archivo>.basalt --kv int8 --max-context 131072`), con APIs compatibles con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 269,4 tokens/s de decode, 30.595 tokens/s de prefill a 16K y 12.124 tokens/s a 64K en RTX 5090 con cache KV int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Decode (RTX 5090) | Licencia |
|---|---|---|---|---|---|
| Este pack (NVFP4-Basalt) | 8B | 128K | `.basalt`, 5,15 GiB | 269,4 t/s | llama3.1 |
| Variante Q8_0-Basalt | 8B | 128K | `.basalt`, 8,40 GiB | 134,0 t/s | llama3.1 |
| ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic (fp16) | 8B | 128K | safetensors fp16 (referencia) | no disponible | llama3.1 |
| Llama 3.1 8B Instruct | 8B | 128K | safetensors, GGUF, etc. | no disponible en esta informacion | llama3.1 |

La comparativa directa solo esta disponible frente a la variante Q8_0 del mismo modelo y frente al checkpoint fp16 usado como referencia de fidelidad. No hay datos publicados en la informacion proporcionada para comparar con otros modelos de 8B en el mismo motor.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma; el rendimiento en otros idiomas no esta verificado aunque el modelo base los soporte.
- El modelo base es "uncensored" y "abliterated": eliminada la direccion de rechazo, puede generar contenido que otros modelos rechazarian. Requiere filtros y politicas de uso adecuadas en produccion.
- La cuantizacion NVFP4 introduce una perdida de fidelidad medible: 7 veces la KL de Q8_0 y aproximadamente un token de cada veinte se desvia del ganador en fp16; la cola de la distribucion (p99 0,389) concentra el error.
- Riesgo de alucinacion inherente a Llama 3.1 8B, no evaluado especificamente en esta informacion.
- El formato `.basalt` solo es ejecutable con el motor Basalt 0.7.3; no hay conversion publicada a GGUF ni safetensors.
- La compatibilidad con GPUs no Blackwell no esta documentada; el pack esta orientado a sm_120.
- Las caches KV `nvfp4` y `k8v5` no son compatibles con esta familia de modelos en Basalt; debe usarse `--kv int8`.
- La licencia llama3.1 impone condiciones de uso comercial y de atribucion; es necesario revisar los terminos de la Llama 3.1 Community License antes de desplegar.
- El modelo tiene muy poca traccion (13 descargas, 1 like) y las mediciones provienen del propio autor, sin replicacion independiente.

## Enlaces

- [Hugging Face: SelimKeskin/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt](https://huggingface.co/SelimKeskin/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt)
- [Modelo base: ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic](https://huggingface.co/ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic)
- [Variante Q8_0: SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt](https://huggingface.co/SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt)
- [Motor Basalt (repositorio)](https://github.com/jesdga95/basalt)
- [PR #2452: arquitectura llama en Basalt](https://github.com/jesdga95/basalt/pull/2452)
- [PR #2453: vocabulario pack-aware](https://github.com/jesdga95/basalt/pull/2453)
- [PR #2478: tabla de benchmarks de la comunidad](https://github.com/jesdga95/basalt/pull/2478)
