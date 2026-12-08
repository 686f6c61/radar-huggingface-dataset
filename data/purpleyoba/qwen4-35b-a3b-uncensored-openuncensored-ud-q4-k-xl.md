# PurpleYoba/qwen4-35b-a3b-uncensored-openuncensored-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B Uncensored (UD-Q4_K_XL GGUF) es una cuantización de 4 bits en formato GGUF del modelo Qwen4-35B-A3B de Alibaba, sobre la que se ha aplicado una edición de pesos orientada a eliminar el comportamiento de rechazo (abliteration). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros nominales y aproximadamente 3B activos por token, publicado por el equipo Qwen con licencia Apache 2.0. La edición de pesos la realiza el colectivo OpenUncensored, y la cuantización en formato Unsloth Dynamic Q4_K_XL la produce Unsloth. Este repositorio concreto, publicado por PurpleYoba, recompone el GGUF aplicando la edición de OpenUncensored sobre la cuantización de Unsloth.

El interés del artefacto es doble. Por un lado, permite ejecutar localmente un modelo MoE de 35B parámetros con un peso en disco de 36,2 GB y un consumo de memoria contenido gracias a la activación dispersa de expertos. Por otro, sirve como caso de estudio de edición de modelos: la intervención quirúrgica sobre 78 tensores de las capas 8 a 33 elimina un subespacio bidimensional de las matrices de escritura residual, lo que degrada la capacidad del modelo para activar respuestas de rechazo.

Conviene subrayar que el autor declara explícitamente que el archivo no ha sido probado más allá de medir la deriva (drift) en texto ordinario: no hay mediciones de rechazos ni benchmarks, y no se ha ejecutado una conversación de prueba. Es, por tanto, un experimento reproducible y no una release validada. El propio autor lo desaconseja para productos públicos sin moderación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con bloque de predicción multi-token (MTP) |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parámetros activos | aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF UD-Q4_K_XL (52 tensores densos en Q8_0, 26 tensores de expertos enrutados en Q5_K o Q6_K) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards, llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros nominales y unos 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. Incluye un bloque de predicción multi-token (MTP), conservado intacto en esta cuantización, que permite decodificación especulativa y por tanto acelerar la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

La modificación respecto al modelo original es una edición de pesos de tipo abliteration: se elimina un subespacio bidimensional de 78 matrices de escritura residual en las capas 8 a 33, con la transformación W' = W − 1,5·B·Bᵀ·W, donde B define el subespacio eliminado. OpenUncensored publica la edición como `edit.safetensors` junto a los pesos BF16 editados. Este repositorio no entrena ni edita nada: toma la cuantización UD-Q4_K_XL de Unsloth y reaplica la edición sobre los 78 tensores afectados, manteniendo el resto de tensores, la cabecera GGUF y los metadatos byte a byte. La compilación se realizó dos veces (máquina local y Hugging Face) obteniendo el mismo hash SHA-256 en el shard 1, y se documenta tensor a tensor en `build/manifest.json`.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas en esta cuantización.
- Generación de código: capacidades del modelo base, no verificadas en esta cuantización.
- Comportamiento sin rechazo: la edición de pesos elimina el subespacio asociado a respuestas de rechazo, por lo que el modelo puede responder a peticiones que el modelo original rechazaría.
- Decodificación especulativa mediante el bloque MTP conservado del modelo base.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre eliminación de rechazos: el modelo permite estudiar empíricamente cómo la edición de un subespacio bidimensional en las matrices de escritura residual afecta al comportamiento de rechazo, comparando contra el modelo base sin editar.
- Evaluación de técnicas de edición de modelos: sirve como banco de pruebas para medir la deriva (KLD) introducida por la edición y contrastarla con la del modelo stock, usando la metodología ya publicada en la model card.
- Inferencia local en hardware de consumo: con 36,2 GB en disco y cuantización de 4 bits, un MoE de 35B con 3B activos puede ejecutarse en estaciones de trabajo con suficiente memoria unificada o VRAM, algo inviable con un modelo denso equivalente.
- Experimentación con llama.cpp: el formato GGUF y el soporte `qwen4exp` permiten desplegar el modelo con `llama-server` y probar integraciones en pipelines locales de generación.
- Estudio de reproducibilidad de cuantizaciones: el repositorio documenta hashes por tensor y una doble compilación idéntica, lo que lo convierte en un caso útil para auditar procesos de cuantización con importance matrix.
- Uso local con política de contenido propia: el autor lo destina a usuarios que aplican su propia política de contenido, con fines de investigación y no para productos públicos sin moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica publicada es la deriva (drift) de predicción del siguiente token sobre WikiText-2 (20 × 512 tokens, CPU, llama.cpp `4066b9d4`) frente al Qwen4 stock en Q8_0:

| Archivo | KLD media | Mismo token top-1 |
|---|---|---|
| Este archivo | 0,0840 ± 0,0025 | 88,4% |
| UD-Q4_K_XL stock de Unsloth (referencia) | 0,0424 ± 0,0014 | 91,9% |

El autor advierte que la deriva no dice nada sobre rechazos ni capacidad, y que las cifras de OpenUncensored corresponden a su release en BF16, no a esta cuantización.

## Requisitos de hardware

- VRAM estimada: el peso total en disco es de 36,2 GB (24,7 GB el shard 1 y 11,5 GB el shard 2); la inferencia requiere cargar ambos, por lo que se necesita al menos esa cantidad de memoria más el espacio para el contexto KV.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un MoE de 35B en 4 bits encaja en GPUs con 48 GB o más (A6000, L40S, A100 80 GB, H100), y en configuraciones de memoria unificada de 64 GB o más.
- GPU de consumo: no confirmado; el tamaño total de 36,2 GB supera la VRAM de una RTX 4090 (24 GB), por lo que requeriría offloading parcial a RAM o CPU.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` (comando documentado: `llama-server -m Qwen4-35B-A3B-Uncensored-UD-Q4_K_XL-00001-of-00002.gguf`; llama.cpp localiza el shard 2 en el mismo directorio). No se confirma soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| Este archivo (Qwen4-35B-A3B Uncensored UD-Q4_K_XL) | 56,4B totales, ~3B activos | no disponible | GGUF Q4_K_XL | Apache 2.0 | Experimental, sin benchmarks |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales, ~3B activos | no disponible | BF16 y GGUF | Apache 2.0 | Release oficial con benchmarks propios |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,4B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Edición de pesos con métricas propias en BF16 |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL stock) | 56,4B totales, ~3B activos | no disponible | GGUF Q4_K_XL | Apache 2.0 | Cuantización de referencia, KLD 0,0424 |

## Limitaciones y advertencias

- El autor declara que el archivo no ha sido probado más allá de la deriva: no hay mediciones de rechazos, benchmarks ni conversaciones de prueba. Debe tratarse como experimento, no como release validada.
- La edición de pesos puede degradar capacidades del modelo base; la KLD de 0,0840 frente a Q8_0 es el doble que la del UD-Q4_K_XL stock (0,0424), aunque la comparación no aísla el efecto de la edición del de la cuantización.
- Riesgo de alucinación: no medido en esta cuantización; se desconoce el impacto de la edición sobre la calibración.
- Sesgos conocidos: no documentados; la eliminación de rechazos no corrige sesgos del modelo base.
- El modelo puede responder a peticiones dañinas; el autor lo desaconseja explícitamente para productos públicos sin moderación.
- Idiomas soportados y longitud de contexto no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es Copyright 2026 Alibaba Cloud y el autor no ha validado el comportamiento en producción.
- El shard 2 es el shard de engram de Unsloth, sin modificar; el shard 1 contiene los 78 tensores editados.
- Se requiere una versión de llama.cpp con soporte `qwen4exp`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-openuncensored-ud-q4-k-xl
- Modelo base editado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
