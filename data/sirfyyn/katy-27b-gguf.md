# sirfyyn/Katy-27B-GGUF

## Resumen

Katy-27B-GGUF es una cuantización en formato GGUF del modelo multimodal ukisai/Swift-1.5-Qwen3.8-27b, publicada por el usuario sirfyyn. Se distribuye en tres niveles de compresión (IQ4_XS, IQ3_S e IQ2_S) con matriz de importancia (imatrix), pensados para ejecutarse en llama.cpp sobre hardware de consumo y estaciones de trabajo con GPU de 16 a 32 GB. El modelo base es un derivado de la familia Qwen3.8 con capacidades de visión (pipeline image-text-to-text) y una ventana de contexto declarada de 262.144 tokens.

El paquete incluye además una cabeza de borrador especulativo DFlash2 (procedente de z-lab/Qwen3.8-27B-DFlash2, Apache-2.0) y un codificador visual mmproj en BF16, lo que permite acelerar la decodificación hasta 127 tok/s en una RTX PRO 4500 Blackwell de 32 GB según las mediciones del autor. La relevancia actual reside en que ofrece una vía práctica para desplegar un modelo de 27B multimodal con contexto largo en una sola GPU, con licencia propia (swift-open-license-1.0) que conviene revisar antes de un uso comercial.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen3.8) con cabeza de borrador especulativo DFlash2; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 1.924.404.480 según safetensors del modelo base referenciado; el nombre comercial indica 27B (dato no verificado en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración de referencia del autor) |
| Tipos de cuantizacion | IQ4_XS, IQ3_S, IQ2_S (con imatrix); cabeza DFlash2 en Q8_0; mmproj en BF16 |
| Idiomas soportados | no disponible (la imatrix incluye datos multilingües y alemán, pero no se declara lista de idiomas) |
| Licencia | swift-open-license-1.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es ukisai/Swift-1.5-Qwen3.8-27b, un derivado de Qwen3.8 con torre de visión y pipeline image-text-to-text. Katy no reentrena el modelo: lo cuantiza con llama.cpp aplicando una matriz de importancia (imatrix) calculada sobre 250 documentos y aproximadamente 264.000 tokens. La mezcla de calibración por tokens es: código 60k, multilingüe 42k, chat en alemán 40k, razonamiento 37k, agéntico 32k, barrido de vocabulario 22k, gráficos 17k y datos estructurados 16k. Las fuentes son el corpus público AtomicChat/calib-corpora y piezas de chat en alemán del propio autor; no se distribuye el texto, solo la matriz resultante.

La innovación destacable es la integración de decodificación especulativa mediante la cabeza DFlash2 más la búsqueda n-grama (ngram-mod) en el fork FLE de llama.cpp. El autor reporta que sin especulación el modelo decodifica a 46,6 tok/s y con DFlash2 + ngram-mod alcanza 116,6 tok/s, subiendo a 127,3 tok/s con la configuración ng8 (n-min 8, n-max 32, n-match 16). En las 20 de 40 tareas sin repetición en la salida la ganancia baja a 79,5 tok/s (1,7x). No se detallan el número de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imágenes mediante el codificador mmproj en BF16 (pipeline image-text-to-text).
- Razonamiento y tareas agénticas: la imatrix incluye datos de tipo agentic y reasoning, aunque no se documentan capacidades específicas de tool calling.
- Soporte multilingüe parcial: la calibración incluye datos multilingües y alemán, pero no se declara una lista oficial de idiomas.
- Contexto largo de hasta 262.144 tokens en la configuración de referencia.
- Aceleración por decodificación especulativa con la cabeza DFlash2 y búsqueda n-grama.
- No se documentan capacidades de audio ni un modo de razonamiento explícito con etiquetas think en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: el contexto de 262.144 tokens permite procesar informes, contratos o expedientes completos junto con sus figuras, usando el mmproj para la entrada visual.
- Asistente local de atención al cliente: conversaciones multi-turno con historial extenso gracias a la ventana de contexto y a la decodificación acelerada, desplegado en una única GPU de 32 GB.
- Generación y revisión de código en local: el modelo puede integrarse en flujos de desarrollo sobre llama.cpp, con la ventaja de no enviar código a servicios externos.
- Transcripción y descripción de capturas o diagramas: el pipeline image-text-to-text permite generar descripciones textuales de imágenes técnicas para documentación.
- Procesamiento por lotes en estaciones de trabajo: con IQ4_XS (14,26 GiB) cabe en GPUs de 16-24 GB y permite ejecutar tareas de resumen o extracción sobre grandes volúmenes de texto.
- Investigación y evaluación de cuantizaciones: el paquete incluye imatrix, cabecera DFlash2 y mmproj, lo que lo hace útil para reproducir experimentos de compresión y decodificación especulativa.
- Despliegue en entornos con memoria muy limitada: la variante IQ2_S (9,14 GiB) permite ejecutar el modelo en GPUs de 12-16 GB a costa de mayor pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta mediciones de velocidad y divergencia KL parcial:

| Metrica | Valor |
|---|---|
| Decodificacion sin especulacion (RTX PRO 4500 32 GB) | 46,6 tok/s |
| DFlash2 + ngram-mod | 116,6 tok/s |
| DFlash2 + ngram-mod, configuracion ng8 | 127,3 tok/s |
| Tareas sin repeticion en salida (20 de 40) | 79,5 tok/s (1,7x) |
| Reproduccion con binario FLE v1.1.0 | 127,1 / 127,5 / 127,5 / 127,45 tok/s |
| Divergencia KL frente a BF16 | reportada como media con error estandar; el valor concreto no aparece completo en la información disponible |

## Requisitos de hardware

- VRAM estimada: IQ4_XS ocupa 14,26 GiB de pesos; IQ3_S 11,74 GiB; IQ2_S 9,14 GiB. A ello hay que sumar la caché KV (q8_0 en la configuración del autor) y, si se usa, el mmproj de 931 MB y la cabeza DFlash2 de 1,92 GiB.
- GPU recomendadas: RTX PRO 4500 Blackwell de 32 GB es la referencia medida por el autor; cabría esperar funcionamiento en RTX 4090 (24 GB) con IQ4_XS e IQ3_S, y en GPUs de 16 GB con IQ3_S o IQ2_S, aunque el autor no ha medido qué tarjeta soporta qué archivo con qué contexto.
- Cabe en GPU de consumo: sí, en las variantes IQ3_S e IQ2_S para tarjetas de 16 GB o menos; IQ4_XS requiere al menos 16 GB y holgura para la caché KV.
- Opciones de despliegue: llama.cpp (llama-server), fork FLE v1.1.0 con binarios Linux y Windows; el autor no confirma que la cabeza DFlash2 cargue en el llama.cpp upstream.
- Latencia y throughput: 46,6 tok/s sin especulación y hasta 127,3 tok/s con DFlash2 + ngram-mod en la configuración medida; sin datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Katy-27B-GGUF | 27B (nominal) | 262.144 | swift-open-license-1.0 | GGUF en HF | Cuantización con imatrix y cabeza DFlash2 |
| Kate-Qwen-27B-GGUF-SpedUp-Abliterated | 27B (nominal) | no disponible | no disponible | GGUF en HF | Variante del mismo autor sin la dirección de rechazo; 152,6 tok/s en 32 GB |
| Tess-Qwen4-35B-A3B-FLE-GGUF | 35B-A3B (MoE) | no disponible | no disponible | GGUF en HF | Modelo MoE del mismo autor; 239,5 tok/s en 32 GB |
| ukisai/Swift-1.5-Qwen3.8-27b | 27B (nominal) | no disponible | no disponible | Pesos originales en HF | Modelo base sin cuantizar |

## Limitaciones y advertencias

- La licencia swift-open-license-1.0 es una licencia propia; deben revisarse sus términos antes de cualquier uso comercial, ya que no es una licencia estándar tipo Apache o MIT.
- El autor no ha medido qué archivo cabe en qué GPU con qué longitud de contexto, por lo que las estimaciones de VRAM son orientativas.
- La decodificación especulativa con DFlash2 solo está verificada en el fork FLE; en llama.cpp upstream el comportamiento no está confirmado.
- La cuantización IQ2_S mantiene la capa MTP en Q8_0 porque los tipos IQ2 no la cuantizan sin datos en la matriz, lo que puede afectar a la calidad.
- El modelo base es un derivado de Qwen3.8 sin documentación pública detallada en la información disponible; se desconocen sesgos, datos de entrenamiento y evaluación de seguridad.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas.
- No se declara una lista oficial de idiomas soportados, aunque la calibración incluye datos multilingües y alemán.
- El proyecto es privado y se publica tal cual; no hay garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Cabeza DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Variante Kate: https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Variante Tess: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Fork FLE (binarios): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v1.1.0
- Herramienta FLE Link: https://flelink.run
- Catálogo de modelos del autor: https://flelink.run/models/
- Dataset de calibración: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Vídeo sobre Kate: https://youtu.be/Bye6WPpkxA4
- Vídeo sobre la cuantización de Kate: https://youtu.be/C-rdeBlBsNo
- Vídeo sobre rendimiento: https://youtu.be/6BXT-xaonhU
