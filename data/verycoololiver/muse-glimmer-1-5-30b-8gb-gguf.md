# verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-8GB-GGUF es una cuantización GGUF del modelo denso multimodal Muse-Glimmer-1.5-30B, cuyos pesos originales pertenecen a meta-models/Muse-Glimmer-1.5-30B. La publicación la mantiene el usuario verycoololiver (OB Studio), que firma la cuantización como un build "True 8 GB VRAM" destinado a ejecutar un modelo de 27,85 mil millones de parámetros en GPU con 8 GB de memoria de vídeo dentro de llama.cpp, Ollama y LM Studio sin forks del código ni formatos propietarios.

El principal problema que aborda es el de la memoria: los pesos completos del modelo base no caben en tarjetas de gama media, y las cuantizaciones de 2 bits convencionales degradan notablemente la perplejidad y la fidelidad de los logits. La propuesta combina un esquema GPTQ con bloques de 256 y Hessian completa (aproximación exacta sobre GGML) para un archivo de 7,496 GiB en disco, con unos 6,96 GiB de pesos colocados en GPU mediante `-ot` del tensor de embeddings, lo que permite ventanas de 16K con caché KV en f16 y de 32K con caché KV en q8_0 dentro de 8 GB.

Su relevancia actual es práctica: el pipeline declarado es image-text-to-text (tiene visión mediante `mmproj` en Q8_0), la licencia del repositorio es Apache 2.0 y el levantamiento es inmediato en herramientas estándar. No obstante, el autor solo declara el inglés como idioma soportado y la evaluación del cuantizador la hace el propio autor, sin revisión independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas; 39 con sliding window attention de ventana 2048 y 13 globales con 2 cabezas KV), según datos de la model card del cuantizador; detalles del modelo base: no disponible |
| Parametros totales | 27.854.794.240 (aprox. 27,85B) según metadatos del Hub |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens verificado en 8 GB con KV f16 o q8_0; 32.768 tokens verificado en 8 GB con KV q8_0 |
| Tipos de cuantizacion | Build principal GPTQ con bloques de 256 (etiquetado en tags como IQ2/GPTQ en GGUF); `mmproj` de visión en Q8_0 desde BF16; caché KV en f16, q8_0 y q4_0 |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio; vision `mmproj`) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es una red densa de 27,85 mil millones de parámetros repartida en 52 capas. Una peculiaridad relevante para el servicio es su mezcla de atención: 39 de las 52 capas emplean ventana deslizante de 2.048 tokens y solo 13 capas son globales, además con únicamente 2 cabezas KV. Ese diseño reduce el crecimiento del caché KV y es lo que permite, según las mediciones del autor, sostener 16K sin cuantizar la caché y 32K con `q8_0` en una tarjeta de 8 GB. Las dimensiones de las capas citadas en la model card son 6.656 y 19.968 canales. En los datos proporcionados no hay información sobre el corpus de entrenamiento, el número de tokens vistos, ni sobre ajuste por refuerzo o preferencias (RLHF/DPO) del modelo original.

El trabajo de cuantización se describe como GPTQ "Safe Block-256 Full-Hessian Exact-GGML", generado a partir de los pesos oficiales en BF16 y con el objetivo declarado de compensar el error correlacionado entre canales que la cuantización `imatrix` de 2 bits, basada solo en la diagonal de varianza de activaciones, no corrige. El repositorio destaca además dos medidas de fidelidad: normalizaciones RMS centradas en FP32 (`1.0 + w`, paridad de logits de 2,26e-7 frente a la referencia oficial en Hugging Face) y un `mmproj` de visión en Q8_0 derivado de BF16. También se indica compatibilidad con adaptadores `--lora` y con "drafters" tipo DFlash-2 para decodificación especulativa, y se incluye una corrección de plantilla Jinja (`sameas false`) para LM Studio. La model card menciona un entorno TPU v5e-8 para el proceso de cuantización, aunque el texto disponible se interrumpe antes de detallar el procedimiento.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline declarado `image-text-to-text`.
- Comprensión de imagen y texto (visión) mediante el archivo `mmproj` incluido en el repositorio.
- Coherencia a contexto largo: el autor documenta recuperación de código Python multiparte al 100 % (10/10) a 16K y 100 % (5/5) a 32K en la prueba de aguja en pajar.
- Compatibilidad con adaptadores LoRA nativos sobre el README del cuantizador.
- Compatibilidad con decodificación especulativa usando borradores externos (se cita DFlash-2).
- Etiquetas del repositorio que declaran `conversational` y `endpoints_compatible`.
- Capacidades de tool calling, función de agente, razonamiento o matemáticas: no disponibles (no se documentan en la información proporcionada).

## Casos de uso

- Asistente de codigo en un portatil con RTX 3060 Ti, 3070, 4060, 4060 Ti o 5060: el cuantizador permite cargar el modelo completo con 16K de contexto y caché KV en q8_0 (7.483 MiB de VRAM en la medición sobre Tesla T4), dejando unos 709 MiB libres para el sistema y la interfaz; la recuperación verificada 10/10 a 14.581 tokens lo hace apto para editar repositorios de tamaño medio en una sola pasada.
- Analisis de errores y registros de CI en 8 GB: con prefill de 291-310 tok/s y decodificación de 9,3 tok/s en una T4, el modelo puede ingerir el log de un test fallido y los archivos afectados en una petición de una sola vez, y devolver un diagnóstico sin dividir el contexto.
- Revision de capturas y diagramas tecnicos: al incluir `mmproj` en Q8_0, se puede pasar una imagen (mockup, diagrama de arquitectura o captura de error) junto a la pregunta en texto; el coste de visión se ejecuta en CPU, lo que mantiene el presupuesto de VRAM intacto.
- Chat con base documental extensa en una estacion de trabajo con 8 GB de VRAM: aprovechando los 32K tokens con caché KV q8_0 (7.603 MiB pico, 8,6 tok/s de decodificación), se puede pegar una especificación o un manual largo y hacer preguntas encadenadas.
- Evaluacion comparativa de cuantizaciones por parte de investigadores: el repositorio publica el JSON de evaluación y el JSON de VRAM, de modo que se puede reproducir la comparación frente a otras cuantizaciones del mismo footprint (por ejemplo, la variante SBSB) usando `llama-perplexity --kl-divergence` sobre WikiText-2.
- Despliegue sin internet en entornos con GPU de parca capacidad: al ser GGUF estándar, basta copiar el archivo a un nodo con llama.cpp, Ollama o LM Studio; no requiere extensiones propietarias ni kernels específicos de arquitecturas recientes.
- Prototipado con adaptadores: gracias a la compatibilidad `--lora`, se puede cargar un adaptador específico de dominio (por ejemplo, el adaptador LoRA del propio autor derivado de Fable 5.1 Coder) sobre la base cuantizada sin recuantizar.

## Benchmarks y rendimiento

Evaluación publicada por el autor, en llama.cpp sin modificar, perplejidad y divergencia KL sobre WikiText-2 Test (20 × 512 = 10.240 tokens) frente a logits de referencia Q8_0 (PPL de referencia: 7,2659 ± 0,27403).

| Modelo | Tamano en disco | Pesos en GPU (`-ot emb`) | Cabe en 8 GB | PPL media ↓ | Ratio PPL ↓ | KLD media ↓ | KLD mediana ↓ | Top-1 ↑ |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| muse-glimmer-1.5-30b-true8gb-gptq.gguf (este repo) | 7,496 GiB | ~6,96 GiB | Si | 9,7481 | 1,345× | 0,3851 | 0,1451 | 76,61 % |
| Ristretto-Universal-True8GB (noMasGPUs, SBSB) | 7,491 GiB | ~6,95 GiB | Si | 10,0181 | 1,382× | 0,3931 | 0,1929 | 75,90 % |
| Unsloth UD-IQ2_XXS (referencia, 10+ GiB) | 10,003 GiB | ~9,47 GiB | No (12 GB+) | 7,7821 | 1,074× | 0,0942 | 0,0344 | 88,65 % |
| KLDQ-v4-MCKP-IQ3_XXS (referencia, 10+ GiB) | 10,418 GiB | ~9,88 GiB | No (12 GB+) | 7,7159 | 1,065× | 0,0939 | 0,0293 | 88,29 % |

Holdout multidominio disjunto (65.536 tokens de codigo, matematicas, razonamiento, chat y prosa): PPL de validacion 10,2392 frente a 9,9080 del profesor BF16 (ratio 1,033×), KLD de validacion 0,23316 y Top-1 del 83,64 %.

Memoria y velocidad medidos en una única Tesla T4 (320 GB/s, `-ngl 99 -ot "^token_embd\.weight=CPU" -fit off -b 256 -ub 256 -fa on`, llama.cpp b13721):

| Contexto y cache KV | VRAM pico (nvidia-smi) | Cabe en 8 GB | Recuperacion de codigo (10-90 % de profundidad) | Prefill de prompt largo | Decodificacion |
|---|---:|:---:|:---:|---:|---:|
| `-c 16384` · f16/f16 | 7.609 MiB (7,43 GiB) | Si (+583 MiB libres) | 10/10 a 14.581 tok | 291,4 tok/s | 9,28 tok/s |
| `-c 16384` · q8_0/q8_0 | 7.483 MiB (7,31 GiB) | Si (+709 MiB libres) | 10/10 a 14.581 tok | 310,6 tok/s | 9,30 tok/s |
| `-c 32768` · q8_0/q8_0 | 7.603 MiB (7,42 GiB) | Si (+589 MiB libres) | 5/5 a 28.449 tok | 295,4 tok/s | 8,60 tok/s |
| `-c 16384` · q4_0/q4_0 | 7.409 MiB (7,24 GiB) | Si (+783 MiB libres) | 10/10 a 14.581 tok | 306,2 tok/s | 9,23 tok/s |

Linea base de `llama-bench` en la misma T4: 328,9 tok/s en `pp512`, 302,1 tok/s en `pp4096` y 9,35 tok/s en `tg128`. Se citan además, como dato del autor y no verificable en la informacion disponible, resultados de 24/24 en HumanEval y 12/12 en GSM8K para la variante Coder derivada del mismo modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6,96 GiB de pesos en GPU con los embeddings en CPU; pico medido de 7.409 a 7.609 MiB para contexto de 16K según el tipo de caché KV, y 7.603 MiB para 32K con KV q8_0.
- GPU recomendadas por el autor para 8 GB: NVIDIA RTX 3060 Ti, 3070, 4060, 4060 Ti y 5060; AMD RX 7600 o superior.
- También cabe en GPU de datacenter con más VRAM (la propia medición se hizo en una Tesla T4 de 16 GB con límite efectivo de 8 GB), y en tarjetas de 12 GB o más con margen amplio.
- Opciones documentadas para 6 GB y 4 GB: el autor incluye comandos verificados de offload híbrido, aunque el detalle de esos comandos no está en la información disponible.
- Cabe en GPU de consumo: sí, en el segmento de 8 GB citado; el requisito de memoria es el cuello de botella, no la capacidad de cómputo.
- Motores de despliegue: llama.cpp (versión b13721 en las pruebas), Ollama, LM Studio y endpoints compatibles.
- Latencia y rendimiento en T4: prefill de 291-310 tok/s con prompts largos y decodificación de 8,6-9,3 tok/s; el autor indica que GPU con mayor ancho de banda como RTX 3060 Ti, 3070, 4060 Ti o 5060 escalan en proporción al ancho de banda de memoria.
- Ajustes relevantes observados: `-ngl 99`, `-ot "^token_embd\.weight=CPU"`, `-fit off`, `-b 256`, `-ub 256`, `-fa on`.
- NOTA: el número de cabezas KV (2 en las capas globales) y la ventana deslizante de 2.048 son la razón técnica de poder usar KV sin cuantizar a 16K; si se despliega con plantillas o versiones de llama.cpp que no apliquen la ventana deslizante, el huella de VRAM será mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD mediana / Top-1 en WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-8GB-GGUF (este) | 27,85B | 16K f16, 32K q8_0 verificado | 0,1451 / 76,61 % | Apache 2.0 | Hugging Face, GGUF; llama.cpp, Ollama, LM Studio |
| Ristretto-Universal-True8GB (noMasGPUs, SBSB) | 27,85B (base) | No disponible en detalle | 0,1929 / 75,90 % | No disponible en la información dada | GGUF; mismo footprint de 7,49 GiB |
| Unsloth UD-IQ2_XXS | 27,85B (base) | No disponible en detalle | 0,0344 / 88,65 % | No disponible en la información dada | GGUF, requiere 12 GB+ de VRAM |
| KLDQ-v4-MCKP-IQ3_XXS | 27,85B (base) | No disponible en detalle | 0,0293 / 88,29 % | No disponible en la información dada | GGUF, requiere 12 GB+ de VRAM |

Comparativa en el mismo presupuesto de 7,49 GiB: este cuantizador obtiene PPL media 9,7481 frente a 10,0181 de la variante SBSB, KLD media 0,3851 frente a 0,3931, KLD mediana 0,1451 frente a 0,1929 y KLD máxima 9,66 frente a 11,00. Está por detrás de las cuantizaciones de 10+ GiB (KLD mediana 0,0344 y 0,0293) porque estas necesitan aproximadamente 2 GiB más de memoria.

## Limitaciones y advertencias

- La evaluación de calidad del cuantizador está publicada por el propio autor (verycoololiver / OB Studio) en repositorios suyos; no hay verificación independiente en la información proporcionada.
- La perplejidad media en WikiText-2 empeora un 1,345× frente a la referencia Q8_0 (9,7481 frente a 7,2659), y la KLD media de 0,3851 indica desviación acumulada apreciable en el log-probabilities; la mediana es mucho menor (0,1451), por lo que la degradación se concentra en una cola de tokens.
- Sesgos: no hay documentación de sesgos del modelo base en la información disponible; al tratarse de una cuantización agresiva de un modelo de 27,85B a unos 2 bits por peso, cabe esperar más errores en idiomas minoritarios, multimodalidad y con peticiones fuera de distribución.
- Alucinación: no hay un estudio de tasas de alucinación en la información facilitada; el descenso de Top-1 al 76,61 % frente al 88,65 % de las variantes de 10+ GiB indica mayor probabilidad de errores de token en generación sensible a la precisión (matemáticas, código, citas).
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: la ventana de 32K solo está verificada con caché KV en q8_0 y en un único arnés de prueba; las pruebas de recuperación son limitadas (5/5 a casi 28.449 tokens, 10/10 a 14.581 tokens), sin evaluación de tareas de razonamiento en contexto largo.
- Compatibilidad: la model card menciona una corrección de plantilla Jinja (`sameas false`) para LM Studio; versiones antiguas de llama.cpp o plantillas de chat incorrectas pueden degradar el resultado conversacional. La medición se hizo con llama.cpp b13721.
- Licencia: Apache 2.0 en este repositorio; conviene verificar además la licencia de la variante LoRA y de otros derivados del mismo autor antes de uso en producción.
- Afirmaciones del autor sobre rendimiento del coder derivado (24/24 HumanEval, 12/12 GSM8K) no se pueden comprobar con la información proporcionada y no forman parte de las evaluaciones presentadas para este archivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía del modelo (OB Studio): https://obstudio.org/models/muse-glimmer-1.5-30b-8gb/
- Artículo técnico del autor: https://obstudio.org/blog/muse-glimmer-1-5-30b-8gb-vram-gguf/
- Catálogo de modelos del autor: https://obstudio.org/models/
- Repositorio hermano (Qwen4-35B-A3B-REAP-20B-12GB-GGUF): https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF
- Repositorio hermano (Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Adaptador LoRA derivado (Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Ficheros de evaluación citados en la model card (no verificables desde la información disponible): `head_to_head_eval.json`, `kv_vram_benchmark.json`, ambos en el repositorio.
