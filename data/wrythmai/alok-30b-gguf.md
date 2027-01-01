# WrythmAI/Alok-30B-GGUF

## Resumen
Alok-30B-GGUF es la suite oficial de cuantizaciones GGUF del modelo multimodal WrythmAI/Alok-30B, publicada por el propio autor WrythmAI. El paquete incluye cuatro cuantizaciones (Q8_0, Q6_K, UD-Q4_K_XL y UD-IQ4_XS) calibradas con una importance matrix de 128 fragmentos (imatrix), junto con proyectores vision/video ViT-G/14 en BF16 y Q8_0, un borrador especulativo DFlash-2 en INT4 (1,88 GB) y un Modelfile listo para Ollama.

El modelo base tiene 27.854.794.240 parámetros (unos 27,85 mil millones) y cubre tareas de image-text-to-text con soporte de visión, vídeo y razonamiento. Su relevancia actual radica en que permite ejecutar un modelo de casi 28B en GPUs de consumo de 16 GB (la variante UD-IQ4_XS ocupa 14,99 GiB) manteniendo, según el autor, un 96 % de retención de precisión en MATH-100 en las cuatro cuantizaciones.

La licencia Apache 2.0 y los formatos estándar de llama.cpp/Ollama lo sitúan como una opción práctica para despliegue local y en servidor, con aceleración especulativa de hasta 3,07× sobre AMD Instinct MI300X.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; proyector ViT-G/14) |
| Parametros totales | 27.854.794.240 (aprox. 27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (num_ctx en el Modelfile de Ollama) |
| Tipos de cuantizacion | Q8_0, Q6_K, UD-Q4_K_XL, UD-IQ4_XS; proyector ViT-G/14 en BF16 y Q8_0; drafter DFlash-2 en INT4 Q4_K |
| Idiomas soportados | en, hi, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base no confirmado) |

## Arquitectura y entrenamiento
La información disponible describe el paquete como cuantizaciones GGUF de WrythmAI/Alok-30B, con calibración mediante una importance matrix de 128 fragmentos multi-dominio (`alok_v2_imatrix.dat`, 26,8 MB). Incluye proyectores multimodales ViT-G/14 para imagen y vídeo (BF16 de 3,85 GB y Q8_0 de 2,06 GB) y un borrador especulativo DFlash-2 en INT4 Q4_K de 1,88 GB para decodificación especulativa en llama.cpp. También se menciona una plantilla de chat `chat_template_v3` con enrutado de razonamiento en cuatro modos.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifica la arquitectura interna del modelo base (transformer, MoE, híbrida, etc.).

## Capacidades
- Generación de texto conversacional multi-turno.
- Razonamiento con modos configurables mediante etiquetas think y enrutado en cuatro modos (`reasoning_effort="high"` documentado).
- Capacidades multimodales de imagen y vídeo mediante el proyector ViT-G/14 (pipeline image-text-to-text).
- Comprensión de imagen evaluada en MMMU-Pro Vision (77,63 % reportado con el proyector BF16).
- Matemáticas avanzadas: evaluación en MATH-500 con 96/100 de acierto en la partición estratificada.
- Multilingüe con soporte declarado de inglés, hindi y otros idiomas (etiqueta `multilingual`).
- Compatible con llama.cpp, Ollama y endpoints compatibles (etiqueta `endpoints_compatible`).
- Decodificación especulativa mediante el drafter DFlash-2 (hasta 220 tok/s con Q8_0 en MI300X).

## Casos de uso
- Asistente multimodal local en equipos de 16 GB: usar UD-IQ4_XS (14,99 GiB) con el proyector Q8_0 permite responder preguntas sobre imágenes en una GPU de consumo sin depender de la nube.
- Atención al cliente con contexto largo: el contexto de 32.768 tokens y el formato conversacional permiten mantener hilos multi-turno extensos; el Modelfile de Ollama simplifica el despliegue.
- Análisis de vídeo en investigación: el proyector ViT-G/14 en BF16 (3,85 GB) procesa entradas de vídeo para tareas de descripción y extracción de información visual en entornos de servidor (48 GB o más).
- Razonamiento matemático asistido: con `reasoning_effort="high"` y 512 tokens de anclaje, el modelo logra 96/100 en MATH-100, útil para tutoría o verificación de problemas.
- Inferencia de alto rendimiento en servidor: combinando Q8_0 (27,58 GiB) con DFlash-2 se alcanzan 220 tok/s en AMD MI300X, adecuado para servicios con muchos usuarios concurrentes.
- Informes técnicos bilingües inglés-hindi: aprovechando la etiqueta multilingual y el soporte declarado de hindi, para documentación o soporte en mercados de habla hindi.
- Integración en pipelines de llama.cpp: la imatrix y los checksums SHA-256 permiten reproducibilidad en entornos de I+D; el drafter especulativo reduce la latencia en tareas de generación extensa.

## Benchmarks y rendimiento
Evaluación sobre una partición estratificada de MATH-500 (100 ítems, 20 por nivel 1-5, `reasoning_effort="high"`, 512 anclas, temp=1.0, top_p=0.95, top_k=64) en AMD Instinct MI300X con llama.cpp ROCm HIP y caché KV F16:

| Cuantizacion | Tamano | Velocidad sola | Velocidad con DFlash-2 | Aceleracion | MATH-100 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 27,58 GiB | 71,7 tok/s | 220,0 tok/s | 3,07× | 96,0 % (96/100) |
| Q6_K | 22,26 GiB | 74,6 tok/s | 217,5 tok/s | 2,92× | 96,0 % (96/100) |
| UD-Q4_K_XL | 18,98 GiB | 81,5 tok/s | 205,7 tok/s | 2,52× | 96,0 % (96/100) |
| UD-IQ4_XS | 14,99 GiB | 95,5 tok/s | 215,8 tok/s | 2,26× | 96,0 % (96/100) |

Otros resultados citados: MMMU-Pro Vision 77,63 % con el proyector BF16. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM mínima: 14,99 GiB para UD-IQ4_XS (recomendado en GPU de 16 GB o Mac de 24 GB).
- GPU de 24 GB (RTX 3090, RTX 4090, RX 7900 XTX) o Mac de 32 GB: UD-Q4_K_XL (18,98 GiB) más proyector Q8_0 (2,06 GB) y DFlash-2.
- GPU de 32 GB (RTX 5090) o Mac de 48 GB: Q6_K (22,26 GiB) con proyector BF16 y DFlash-2.
- Servidores (AMD MI300X, H100, Mac de 64 GB o más): Q8_0 (27,58 GiB) con proyector BF16 y DFlash-2.
- Cabe en GPU de consumo a partir de 16 GB con la cuantización UD-IQ4_XS; con 24 GB se opta a UD-Q4_K_XL.
- Despliegue: llama.cpp (ROCm HIP y presumiblemente CUDA), Ollama mediante el Modelfile incluido; compatibilidad con endpoints compatibles.
- Rendimiento: 71,7 a 95,5 tok/s en solitario según cuantización y 205,7 a 220 tok/s con el drafter DFlash-2, todo medido en MI300X. La latencia y el throughput en GPUs de consumo no están documentados en la información disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Alok-30B-GGUF (este) | 27,85B | 32.768 | Apache 2.0 | GGUF | Multimodal imagen/vídeo, razonamiento, drafter especulativo propio |
| WrythmAI/Alok-30B (BF16) | 27,85B | no disponible | Apache 2.0 | BF16 | Modelo base sin cuantizar del que derivan estas GGUF |
| WrythmAI/Alok-30B-assistant | no disponible | no disponible | no disponible | BF16 | Asistente DFlash-2 citado en la model card |
| Otros modelos de ~30B | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

Alternativas fuera del catálogo de WrythmAI no se han documentado en la información disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; son previsibles los habituales en modelos entrenados con datos web en inglés e hindi.
- Riesgo de alucinación: presente como en cualquier LLM; el aviso de la model card sobre "lossless" se refiere a retención de precisión, no a ausencia de errores.
- Limitaciones de idioma: los idiomas oficialmente declarados son inglés, hindi y la etiqueta genérica `multilingual`; no se garantiza buen rendimiento en castellano.
- Contexto limitado a 32.768 tokens (num_ctx del Modelfile); no se documenta extensión mayor.
- La etiqueta "100 % retention" se refiere únicamente a la partición MATH-100; no hay benchmarks generales que respalden esa cifra fuera de esa tarea.
- La cuantización UD-IQ4_XS deja muy poco margen de VRAM en GPUs de 16 GB, lo que puede provocar fallos por memoria con contextos largos o el proyector vision añadido.
- Los resultados de rendimiento se han medido en AMD MI300X; el throughput en GPUs de consumo no está confirmado.
- El tamaño del repositorio es de 317,9 GB, por lo que la descarga completa es costosa; conviene descargar solo los ficheros necesarios y verificar con SHA256SUMS.txt.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar siempre el cumplimiento de la licencia del modelo base.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WrythmAI/Alok-30B-GGUF
- Modelo base BF16: https://huggingface.co/WrythmAI/Alok-30B
- Asistente DFlash-2: https://huggingface.co/WrythmAI/Alok-30B-assistant
- Colección Alok-30B: https://huggingface.co/collections/WrythmAI/alok-30b-6b2f8e1718d2a81a94884c5a
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ficheros de cuantización (descargas directas):
  - https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/Alok-30B-Q8_0.gguf
  - https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/Alok-30B-Q6_K.gguf
  - https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/Alok-30B-UD-Q4_K_XL.gguf
  - https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/Alok-30B-UD-IQ4_XS.gguf
- Proyectores multimodales:
  - https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/mmproj-Alok-30B-BF16.gguf
  - https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/mmproj-Alok-30B-Q8_0.gguf
- Drafter especulativo: https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/dflash-Alok-30B-INT4-Q4_K.gguf
- Matriz imatrix: https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/alok_v2_imatrix.dat
- Modelfile para Ollama: https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/Modelfile
- Checksums SHA-256: https://huggingface.co/WrythmAI/Alok-30B-GGUF/resolve/main/SHA256SUMS.txt
