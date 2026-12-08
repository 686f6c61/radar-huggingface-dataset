# stridell/cohere-transcribe-2.0-nano-calibrated-GGUF

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs, con 456 millones de parámetros en su versión de precisión completa. Esta ficha describe una familia de cuantizaciones GGUF calibradas publicadas por el usuario stridell bajo la etiqueta "CQ" (calibrated quantization), pensadas para el runtime transcribe.cpp. El problema que resuelve es el de obtener transcripciones cercanas al modelo original con un coste de memoria y almacenamiento muy reducido: el archivo más pequeño de la familia ocupa 224 MB y el más recomendado para uso general, CQ-Q4_K_M, 321 MB.

La relevancia de esta publicación es doble. Por un lado, demuestra una técnica de cuantización que combina GPTQ con los bloques K-quant de ggml, asignación dinámica de bits por tensor y calibración con datos de audio real, logrando que CQ-Q4_K_M sea aproximadamente cuatro veces más fiel al modelo de precisión completa que un Q4_K_M estándar, y que CQ-Q6_K sea un 43% más fiel que un Q6_K estándar, con tamaños inferiores en ambos casos. Por otro, ofrece una guía práctica de selección de cuantización con métricas objetivas (KL por token, deriva de palabras, porcentaje de transcripciones idénticas y WER) medidas sobre 194 clips difíciles en inglés.

El modelo base es un sistema ASR de tipo encoder-decoder con cabeceras de timestamps, entrenado por Cohere para 14 idiomas. Esta cuantización concreta se calibró únicamente con audio en inglés y se distribuye con licencia Apache 2.0. El repo ocupa 2,5 GB e incluye los ocho archivos de cuantización más las referencias de comparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR con cabeceras de timestamps (detalle completo no disponible) |
| Parametros totales | 456.018.823 (modelo base en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CQ-Q6_K, CQ-Q5_K_M, CQ-Q5_K_S, CQ-Q4_K_M, CQ-Q4_K_S, CQ-Q3_K_M, CQ-Q3_K_S, CQ-Q2_K (K-quants calibrados); referencias Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés en esta cuantización (el modelo base soporta 14 idiomas, pero la calibración es solo inglesa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |
| Tamaño del repo | 2,5 GB |
| Librería de inferencia | transcribe.cpp |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de Cohere Labs con 456 millones de parámetros, organizado como encoder-decoder y con cabeceras dedicadas a timestamps. La model card de esta cuantización no detalla la composición del dataset de entrenamiento original ni si hubo etapas de ajuste fino con RLHF o DPO; esos datos no están disponibles en la información proporcionada. Lo que sí se documenta con precisión es el proceso de cuantización, que constituye la innovación técnica principal de esta publicación.

El pipeline de cuantización tiene tres etapas. Primero, se calibró con 320 clips en inglés (LibriSpeech clean/other, People's Speech, AMI headset y far-field, GLOBE y EdAcc), manteniéndolos separados del conjunto de evaluación. Para cada clip, el modelo transcribe de forma greedy y después se ejecuta un forward pass con teacher forcing sobre su propia transcripción para recolectar la matriz de segundos momentos de entrada H = XᵀX de cada matriz de pesos, tanto en el encoder como en el decoder. Segundo, se aplica GPTQ directamente sobre los bloques K-quant de ggml: los pesos se redondean con feedback de error usando la H completa, no solo su diagonal, y cada superbloque de 256 columnas recibe escalas nuevas del cuantizador imatrix de ggml ajustadas a los pesos actualizados por el error; los niveles se empaquetan bit-exact y se verifican contra el dequantizador de ggml. Tercero, se realiza una asignación de bits por tensor: cada una de las 335 matrices se cuantiza por separado, se mide su efecto en la salida como KL, se deriva una sensibilidad por unidad de error y una asignación lagrangiana elige el tipo de cada matriz para minimizar la KL total predicha bajo cada presupuesto de bpw. Las matrices sensibles acaban en Q6_K/Q8_0 y las robustas en Q4_K o inferior; la KL conjunta de cada archivo se mide directamente, no solo se predice. Las normas, convoluciones y cabeceras de timestamp permanecen en F32 en todos los archivos.

## Capacidades

- Transcripción de voz a texto en inglés con salida de timestamps, gracias a las cabeceras dedicadas del modelo base.
- Robusta frente a acentos: la evaluación incluye EdAcc (conversación con acento) y GLOBE (lectura con acento).
- Funciona en audio de reuniones con micrófono de diadema y con micrófono lejano (conjunto AMI).
- Funciona en habla leída limpia (LibriSpeech, People's Speech).
- El modelo base soporta 14 idiomas, aunque esta cuantización solo está calibrada y evaluada en inglés.
- Inferencia en CPU: todos los K-quants corren a velocidad similar en CPU (aproximadamente 4,9 s para un clip de 58 s en un i7-8550U con 8 hilos).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo maneja audio de micrófono de diadema y de campo lejano (evaluado en AMI) y produce timestamps, lo que permite generar actas con marcas temporales sin enviar audio a la nube. CQ-Q4_K_M (321 MB) es la opción equilibrada para este escenario.
- Subtitulado de vídeo con marcas de tiempo: las cabeceras de timestamp del modelo base permiten alinear los subtítulos con el audio; CQ-Q6_K (390 MB) ofrece una fidelidad casi sin pérdida para producción de subtítulos.
- Dictado y notas de voz en aplicaciones de escritorio: con 224-321 MB, el modelo cabe en cualquier portátil y corre en CPU a unos 5 s por minuto de audio, suficiente para transcripción diferida en herramientas de notas.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al ejecutarse en CPU con transcribe.cpp, se pueden procesar colas de archivos en máquinas modestas; CQ-Q4_K_S (307 MB) reduce el uso de disco en despliegues con muchos modelos.
- Transcripción en dispositivos con almacenamiento limitado: CQ-Q2_K (224 MB) permite integrar ASR en entornos donde el espacio es crítico, aceptando una deriva de palabras del 4,08% respecto a BF16 y un 62% de transcripciones idénticas.
- Investigación en cuantización: los archivos publicados, con métricas de KL, deriva de palabras y WER por archivo, sirven como referencia reproducible para estudiar el efecto de la cuantización calibrada en modelos ASR pequeños.
- Preprocesado de datasets de voz en inglés: para generar transcripciones aproximadas a gran escala antes de una revisión humana, CQ-Q4_K_M mantiene un WER de 14,6-15,1% en el conjunto de evaluación, equivalente al 15,0% de BF16.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad respecto al modelo en BF16 medidas en transcribe.cpp sobre 194 clips difíciles en inglés (EdAcc, GLOBE, AMI y habla leída limpia). La KL es la divergencia por token de la distribución del decoder respecto al modelo fp32, con teacher forcing sobre 48 clips reservados.

| Archivo | bpw | Tamaño | KL ↓ | Deriva de palabras vs BF16 ↓ | Transcripciones idénticas | Carga en transcribe.cpp estándar |
|---|---:|---:|---:|---:|---:|:--:|
| CQ-Q6_K | 6,00 | 390 MB | 1,2e-4 | 0,50% | 92% | Sí |
| CQ-Q5_K_M | 5,50 | 362 MB | 2,5e-4 | 0,56% | 91% | Sí |
| CQ-Q5_K_S | 5,25 | 348 MB | 3,9e-4 | 0,90% | 89% | Sí |
| CQ-Q4_K_M | 4,75 | 321 MB | 5,9e-4 | 0,81% | 89% | Sí |
| CQ-Q4_K_S | 4,50 | 307 MB | 1,6e-3 | 1,06% | 85% | Sí |
| CQ-Q3_K_M | 4,00 | 279 MB | 2,2e-3 | 1,43% | 83% | Requiere parche |
| CQ-Q3_K_S | 3,50 | 252 MB | 6,4e-3 | 2,34% | 72% | Requiere parche |
| CQ-Q2_K | 3,00 | 224 MB | 1,3e-2 | 4,08% | 62% | Requiere parche |

Cuantizaciones estándar de referencia del mismo modelo:

| Referencia | bpw | Tamaño | KL ↓ | Deriva de palabras vs BF16 ↓ | Transcripciones idénticas |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,50 | 528 MB | 2,3e-5 | 0,37% | 96% |
| Q6_K | 6,56 | 421 MB | 2,0e-4 | 0,47% | 94% |
| Q5_K_M | 5,93 | 386 MB | 5,5e-4 | 0,59% | 92% |
| Q4_K_M | 5,00 | 335 MB | 2,5e-3 | 1,12% | 87% |

El WER contra referencias humanas es equivalente dentro del ruido para todos los archivos desde 3,5 bpw: 14,6-15,1% en este conjunto, frente al 15,0% de BF16. Según el autor, estos archivos compran fidelidad al modelo original más que una mejora medible de WER. No se han publicado resultados de benchmarks estándar (por ejemplo, LibriSpeech WER global) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los archivos (224-528 MB), la inferencia en GPU requiere muy poca memoria, pero no se documenta una cifra.
- GPU recomendadas: no disponibles; la model card solo documenta mediciones en el backend de CPU.
- Cabe en cualquier GPU de consumo por tamaño de pesos, pero los backends sin kernels K-quant (algunas compilaciones de Vulkan) no pueden ejecutar estos archivos.
- Despliegue: transcribe.cpp, versión v0.6.0 (commit fcdf11c, 2026-12-07) o posterior. Los archivos CQ-Q3_K_M, CQ-Q3_K_S y CQ-Q2_K requieren parchear el allowlist de tipos cuantizados en `src/transcribe-weights-util.h` y recompilar; el resto carga en la versión estándar.
- Latencia en CPU: en un ThinkPad T480s (i7-8550U, 8 hilos) con un clip de 58 s, todos los K-quants tardan aproximadamente 4,9 s, frente a 5,8 s de Q8_0.
- Throughput: no disponible más allá de la latencia anterior.

## Comparativa con modelos similares

No se dispone de datos de otros modelos ASR comparables en la información proporcionada. La comparación disponible es interna, entre las distintas cuantizaciones del mismo modelo base:

| Criterio | CQ-Q6_K | CQ-Q4_K_M | Q4_K_M estándar |
|---|---|---|---|
| Tamaño | 390 MB | 321 MB | 335 MB |
| KL vs fp32 | 1,2e-4 | 5,9e-4 | 2,5e-3 |
| Deriva de palabras | 0,50% | 0,81% | 1,12% |
| Transcripciones idénticas | 92% | 89% | 87% |
| Carga en transcribe.cpp v0.6.0 | Sí | Sí | Sí |

Según el autor, CQ-Q4_K_M es más pequeño que un Q4_K_M estándar y unas cuatro veces más cercano al modelo de precisión completa; CQ-Q6_K es más pequeño que un Q6_K estándar y un 43% más cercano.

## Limitaciones y advertencias

- La calibración se hizo solo con inglés. El modelo base soporta 14 idiomas, pero el resto no se midió y puede perder más calidad de la que indican las cifras.
- En audio muy silencioso, el modelo base puede entrar en bucles de repetición ("TH TH TH…") a cualquier precisión, incluida BF16. Los clips donde algún modelo entró en bucle se excluyeron de las métricas de deriva y WER.
- Los archivos de 3 y 2 bits (CQ-Q3_K_M, CQ-Q3_K_S, CQ-Q2_K) no cargan en transcribe.cpp v0.6.0 sin parchear y recompilar; el fallo es `gguf load error`.
- Los backends sin kernels K-quant (algunas compilaciones de Vulkan) no pueden ejecutar estos archivos.
- Riesgo de alucinación: no se documenta explícitamente, pero es un riesgo inherente a los modelos ASR en audio ruidoso o silencioso; el fenómeno de bucles de repetición es una manifestación concreta.
- Sesgos: no se documentan sesgos específicos; la evaluación se limita a conjuntos en inglés con distintos acentos.
- Licencia Apache 2.0, la misma que el modelo base, sin restricciones comerciales adicionales conocidas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; es una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/stridell/cohere-transcribe-2.0-nano-calibrated-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Release v0.6.0 de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/releases/tag/v0.6.0
