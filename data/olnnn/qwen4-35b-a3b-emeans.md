# olnnn/Qwen4-35B-A3B-EMEANS

## Resumen

Qwen4-35B-A3B-EMEANS es una colección de cuantizaciones GGUF de un solo archivo del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 56.378 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con los 256 expertos intactos. La publica el usuario olnnn bajo licencia Apache 2.0 y emplea un esquema de cuantización propietario denominado E-Means, que no es compatible con llama.cpp estándar: requiere un binario específico del fork olsn-bit/llama.cpp-emeans (versión v0.4.0-emeans o superior).

El interés del artefacto reside en la relación entre tamaño en disco y calidad. Frente a los 105,05 GiB del modelo BF16 de referencia (perplejidad WikiText-2 de 8,005), las variantes EM-Q8 (40,43 GiB), EM-Q6 (33,23 GiB) y EM-Q4 (25,54 GiB) mantienen una perplejidad entre 7,944 y 7,997, es decir, una degradación inferior al 1 %. La variante EM-MIX (19,94 GiB) sube a 8,329 (+4,1 %). El modelo incluye además un proyector multimodal mmproj-BF16 de 0,84 GiB para entrada de imágenes y decodificación especulativa nativa MTP opcional.

La relevancia práctica es que permite ejecutar un MoE de 56B totales en GPUs de consumo mediante una caché dinámica de expertos en VRAM/RAM (variable EMEANS_EXPERT_CACHE_RATIO=auto), escalando desde 8 GB de VRAM (27,5 tok/s de generación) hasta 24 GB (45,2 tok/s) sin recuantizar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos, con decodificacion especulativa nativa MTP opcional |
| Parametros totales | 56.378.232.736 (56,38B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Hasta 131.072 tokens (128k) verificado en las pruebas del autor |
| Tipos de cuantizacion | E-Means: EM-Q8, EM-Q6, EM-Q4, EM-Q3, EM-MIX (Q3_Q2L); experimentales descartadas: EM-Q5, EM-Q2_L, EM-Q2_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF de un solo archivo, mas mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y aproximadamente 3B parámetros activos sobre 56,38B totales. La model card de esta cuantización no aporta detalles sobre el dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original Qwen/Qwen4-35B-A3B y no se reproduce aquí.

La innovación técnica de esta publicación es el esquema E-Means, que agrupa los pesos en clústeres con medias por bloque en lugar de la cuantización por bloques convencional, y que conserva los 256 expertos sin podar. Incluye decodificación especulativa MTP nativa (desactivada por defecto, sin coste de VRAM ni cómputo adicional salvo que se active) y una caché de expertos con desalojo LRU que reparte expertos entre VRAM y RAM de forma automática según el presupuesto de memoria disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con soporte de modo directo sin etiquetas think (0-think) verificado en las evaluaciones.
- Generación de código: 93,3 % en HumanEval y 87,6 % en MBPP con EM-Q8; 90,9 % y 88,6 % con EM-Q4.
- Razonamiento matemático: la model card reporta aceleración con MTP en tareas de matemáticas (174,7 tok/s, 1,21x), lo que implica uso en ese dominio.
- Entrada de imágenes mediante el proyector mmproj-BF16 (capacidad multimodal del modelo base).
- Decodificación especulativa nativa MTP para cargas de código, matemáticas y JSON (hasta 1,32x en JSON).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servidor.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local para desarrolladores con GPU de 24 GB: cargando EM-Q4 (25,54 GiB) con llama-server y 32k de contexto se obtienen 141,6 tok/s de decodificación a 16k y 133,7 tok/s a 32k, suficiente para autocompletado y generación de funciones en un IDE.
- Generación de JSON estructurado en pipelines de datos: con MTP activado el modelo alcanza 191,6 tok/s (1,32x) en salida JSON, lo que lo hace adecuado para extracción de entidades y transformación de registros a gran escala.
- Despliegue en estaciones de trabajo con GPU de 8 a 16 GB: la caché automática de expertos permite ejecutar EM-Q6 en 8 GB a 27,5 tok/s de generación y 106 tok/s de prefill, útil para prototipado y agentes de un solo usuario.
- Procesamiento de documentos largos con entrada de imágenes: combinando EM-Q6 con mmproj-BF16 y 32k de contexto se pueden analizar capturas, diagramas o páginas escaneadas junto con texto extenso, manteniendo la visión en CPU si la VRAM es de 8-12 GB.
- Servicio de razonamiento por lotes en servidores con GPU profesional: en una RTX PRO 6000 de 96 GB, EM-Q4 sostiene 99,6 tok/s a contexto completo de 128k y 1.076 tok/s de prefill a 32k, adecuado para resumen y análisis de contratos o expedientes extensos.
- Evaluación e investigación de técnicas de cuantización: la publicación incluye resultados crudos en results/ y variantes comparables (Q8, Q6, Q4, Q3, MIX), lo que permite reproducir experimentos de perplejidad y precisión en código sin entrenar nada.
- Asistencia conversacional autoalojada con requisitos de privacidad: al ser Apache 2.0 y ejecutarse íntegramente en hardware propio, encaja en entornos donde los datos no pueden salir de la infraestructura.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 y precisión en EvalPlus (HumanEval 164 y MBPP 378, modo directo 0-think, KVC q8_0), según la model card del autor:

| Modelo | Tamano | vs BF16 (105,1 GiB) | PPL (BF16 = 8,005) | HumanEval / Plus | MBPP / Plus |
|---|---:|---:|---:|---:|---:|
| EM-Q8 | 40,43 GiB | 2,60x menor | 7,962 (-0,5 %) | 93,3 % / 87,2 % | 87,6 % / 74,9 % |
| EM-Q6 | 33,23 GiB | 3,16x menor | 7,944 (-0,8 %) | 93,3 % / 87,2 % | 88,9 % / 77,0 % |
| EM-Q4 | 25,54 GiB | 4,11x menor | 7,997 (-0,1 %) | 90,9 % / 86,0 % | 88,6 % / 77,2 % |
| EM-Q3 | 21,69 GiB | 4,84x menor | 8,045 (+0,5 %) | 93,9 % / 89,6 % | 87,0 % / 73,3 % |
| EM-MIX | 19,94 GiB | 5,27x menor | 8,329 (+4,1 %) | 95,1 % / 89,6 % | 88,1 % / 74,6 % |

Rendimiento medido con EM-Q4 en NVIDIA RTX PRO 6000 96 GB (-fa 1, ctk/ctv q8_0):

| Contexto | Decodificacion (tok/s) |
|---|---:|
| 512 | 148,1 |
| 2k | 147,6 |
| 8k | 145,2 |
| 16k | 141,6 |
| 32k | 133,7 |
| 64k | 120,7 |
| 128k | 99,6 |

Prefill a 32k: 1.076,2 tok/s. Precisión de la caché KV (10 fragmentos de WikiText-2): f16 = 7,934; q8_0 = 7,997; q4_0 = 8,012.

Escalado de VRAM en NVIDIA L4 24 GB con EMEANS_EXPERT_CACHE_RATIO=auto (llama-bench -p 512 -n 128):

| Limite de VRAM | pp512 (tok/s) | tg128 (tok/s) | Porcentaje |
|---|---:|---:|---:|
| 8 GB | 106,0 | 27,5 | 61 % |
| 12 GB | 435,3 | 37,6 | 83 % |
| 16 GB | 576,7 | 40,8 | 90 % |
| 24 GB | 762,2 | 45,2 | 100 % |

Aceleración con MTP nativo (--spec-type draft-mtp --spec-draft-n-max 3, n=256): JSON 191,6 tok/s (1,32x), matemáticas 174,7 (1,21x), Python 155,2 (1,08x), C++ DP 150,6 (1,04x), prosa 137,4 (0,96x).

## Requisitos de hardware

- VRAM según cuantización: EM-Q8 40,43 GiB, EM-Q6 33,23 GiB, EM-Q4 25,54 GiB, EM-Q3 21,69 GiB, EM-MIX 19,94 GiB, más 0,84 GiB del proyector de visión si se usa.
- Con caché automática de expertos se puede ejecutar en GPUs de 8, 12 y 16 GB, con degradación de velocidad proporcional al porcentaje de expertos que permanecen en VRAM (61 %, 83 % y 90 % respectivamente en la L4).
- GPU recomendadas: RTX PRO 6000 96 GB para contexto completo de 128k a máxima velocidad; NVIDIA L4 24 GB como referencia de servidor; GPUs de consumo de 24 GB (por ejemplo RTX 4090) para EM-Q4 con 32k de contexto; GPUs de 8-16 GB para EM-Q6 con caché automática.
- Despliegue: exclusivamente mediante el fork olsn-bit/llama.cpp-emeans (binarios precompilados para Windows y Linux con CUDA, ROCm y CPU); no funciona en llama.cpp estándar, Ollama, vLLM ni TGI según la información disponible.
- Latencia y throughput: 148,1 tok/s de decodificación a 512 tokens y 99,6 tok/s a 128k en RTX PRO 6000; 45,2 tok/s de generación y 762,2 tok/s de prefill en L4 con VRAM completa; 27,5 tok/s de generación en L4 limitada a 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EMEANS (EM-Q4) | 56,38B totales / ~3B activos | 128k | Apache 2.0 | GGUF E-Means | Requiere fork de llama.cpp; PPL 7,997 |
| Qwen/Qwen4-35B-A3B (BF16) | 56,38B totales / ~3B activos | No disponible | Apache 2.0 | Safetensors | Referencia de calidad, 105,05 GiB, PPL 8,005 |
| Alternativas de otros fabricantes de tamano y categoria comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Los archivos GGUF no se ejecutan en llama.cpp estándar: es obligatorio descargar el binario del fork olsn-bit/llama.cpp-emeans (v0.4.0-emeans o superior). Esto rompe la compatibilidad con el ecosistema habitual (Ollama, LM Studio, vLLM, TGI) y complica el mantenimiento y las actualizaciones.
- La model card está truncada en la información disponible (la tabla de experimentos se corta en "EM-Q4 Prun"), por lo que pueden existir variantes o advertencias adicionales no recogidas aquí.
- La variante EM-MIX presenta una degradación de perplejidad del 4,1 % y las experimentales EM-Q2_L y EM-Q2_S del 6,83 % y 11,39 %; no son recomendables para tareas sensibles a la precisión.
- La aceleración MTP en prosa es de 0,96x, es decir, ligeramente más lenta: conviene activarla solo para código, matemáticas y JSON.
- Riesgo de alucinación: no cuantificado en la información disponible; es intrínseco a los modelos de lenguaje y debe mitigarse con verificación externa en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se debe asumir un rendimiento multilingüe sin evaluarlo.
- Con caché automática de expertos en GPUs pequeñas, el throughput cae hasta el 61 % del máximo en un límite de 8 GB, lo que puede afectar a acuerdos de nivel de servicio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el autor es un particular: no hay garantía de soporte ni de mantenimiento a largo plazo.
- La licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor requerido (fork de llama.cpp): https://github.com/olsn-bit/llama.cpp-emeans/releases/latest
- Pesos EM-Q8: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q8.gguf
- Pesos EM-Q6: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q6.gguf
- Pesos EM-Q4: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q4.gguf
- Pesos EM-Q3: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q3.gguf
- Pesos EM-MIX: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-MIX-Q3_Q2L.gguf
- Proyector de vision: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/mmproj-BF16.gguf
