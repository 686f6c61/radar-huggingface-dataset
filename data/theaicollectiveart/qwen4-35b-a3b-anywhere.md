# TheAiCollectiveART/Qwen4-35b-a3b-Anywhere

## Resumen

Qwen4-35b-a3b-Anywhere es un paquete de pesos cuantizados y un motor de inferencia en C puro con optimizaciones AVX2/NEON, publicado por TheAiCollectiveART, que permite ejecutar el modelo multimodal Qwen/Qwen4-35B-A3B (56,823 mil millones de parametros totales en BF16, 105,84 GiB) en hardware de consumo con tan solo 8 GiB de RAM. El modelo base es un transformer MoE multimodal de Qwen con 40 capas, 256 expertos por capa (10.240 expertos en total) y una torre de vision ViT de 27 capas con M-RoPE 3D.

El paquete reduce la huella en disco a 29,60 GiB (o 44,83 GiB con los expertos exactos Q4_256 opcionales) mediante cuantizacion FWHT/VQ4_256, un cache LRU de expertos dimensionado segun la RAM disponible, decodificacion especulativa MTP nativa y un verificador exacto de 248.320 filas. La propuesta es relevante porque demuestra inferencia multimodal real de un modelo de 56,8B en un MacBook Pro de 2017 (i5-7267U, doble nucleo, 8 GiB LPDDR3) con velocidades medidas de hasta 3,968 tok/s en decodificacion y 5,48 tok/s en prefill.

La ficha se basa exclusivamente en la informacion de la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 256 expertos por capa) con torre de vision ViT de 27 capas y M-RoPE 3D [11, 11, 10] |
| Parametros totales | 56,823B (BF16: 105,84 GiB) |
| Parametros activos | No disponible (el nombre del modelo indica 3B activos, no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_256_FWHT (backbone), INT16 DeltaNet, VQ4_256 u4/u5/u7 (expertos), Q4_256 exacto opcional, Q8_row (ViT), Q8_0 (embeddings) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario para el motor qmxy-avx2 (kernel_a, q4_256, engram_a); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE multimodal con 40 capas y 256 expertos por capa (10.240 expertos en total), acompanado de una torre de vision ViT de 27 capas que procesa imagenes en formato PNG, JPG, HEIC y WebP mediante parches preparados con `prep_image_patches.py` y fusionados con M-RoPE 3D. El paquete Anywhere conserva todas las capas y expertos sin poda ("Zero deleted layers", "Zero pruned experts") y anade 128 tablas Engram de 128.

La innovacion tecnica principal reside en el motor de inferencia en C puro con AVX2, FMA, F16C y ARM64 NEON, que combina: cuantizacion FWHT/VQ4_256 para el backbone (1,07 GiB) y los expertos (7,73 GiB en VQ4_256 o 15,23 GiB en Q4_256 exacto); un cache LRU de expertos dimensionado automaticamente segun la RAM libre con QD=8 sobre NVMe; decodificacion especulativa MTP nativa con borrador BHDR-256 (K=8) y verificador exacto de 248.320 filas (`main-bhdr-k=0`); y carga perezosa de la torre de vision (441 MiB en Q8_row, SNR de 39,92 dB) que se libera tras codificar la imagen (5,41 s) sin coste de RAM en estado estacionario. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo thinking activable y desactivable (`/think on` y `/think off`).
- Procesamiento de imagenes en PNG, JPG, HEIC y WebP con preguntas sobre contenido visual (lectura de texto en imagen, descripcion de cuadrantes, etc.).
- Soporte multilingue: ingles, chino y otros idiomas.
- Decodificacion especulativa MTP nativa con verificacion exacta.
- Inferencia en CPU con AVX2 (x86-64) y NEON (ARM64), con modo GPU-ready declarado pero sin detalles.
- Chat interactivo con historial, estadisticas por turno (tok/s, porcentaje de aceptacion MTP, hit rate del LRU, RSS) y modo single-shot por CLI.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente multimodal en portatiles antiguos: ejecutar un modelo de 56,8B con vision en un MacBook Pro de 2017 con 8 GiB de RAM, usando el cache LRU de expertos sobre NVMe y la torre ViT de carga perezosa, para consultas sobre imagenes sin conexion a la nube.
- Analisis de documentos escaneados: enviar una imagen PNG o JPG con `/image` y pedir la lectura de texto o la descripcion de regiones concretas (por ejemplo, "que pone en el cuadrante azul"), aprovechando el pipeline image-text-to-text.
- Razonamiento matematico y logico en local: activar el modo thinking (`/think on`) para problemas que requieren cadenas de razonamiento, aceptando la penalizacion de velocidad frente al modo directo.
- Despliegue en entornos con RAM limitada: usar el paquete de 29,60 GiB en disco con cuantizacion VQ4_256 para servidores edge o estaciones de trabajo sin GPU dedicada, con escalado automatico a modo completamente en RAM en equipos de 16-32 GiB.
- Generacion de codigo y texto en CLI: modo single-shot (`--once`) para integrar el modelo en scripts y pipelines locales de generacion de texto con `--no-think`.
- Experimentacion e investigacion en inferencia eficiente: el motor C puro y el verificador exacto permiten medir aceptacion MTP, hit rate del LRU y throughput en distintas configuraciones de cuantizacion (VQ4_256 frente a Q4_256 exacto).
- Prototipado multilingue ingles-chino: conversaciones y tareas de texto en ambos idiomas en equipos sin GPU.

## Benchmarks y rendimiento

Rendimiento medido en MacBookPro14,2 (2C/4T i5-7267U, 8 GiB RAM):

| Metrica | Baseline (Run 1) | Motor ajustado | Mejora |
|---|---:|---:|---:|
| Velocidad pico de decodificacion | 0,416 tok/s (2.403 ms/tok) | 3,968 tok/s (252 ms/tok) | 9,54x |
| Decodificacion sin swap | +1.513 MiB swap | 3,778 tok/s (Stage H) / 3,792 tok/s (JSON_EXTRACT, 0,0 MiB swap) | Sin swap |
| Velocidad pico de prefill | 0,31 tok/s (62,2 s) | 4,36 tok/s (Stage E) / 5,48 tok/s (JSON_EXTRACT) | 14,1-17,7x |
| RAM en estado estacionario de vision | No disponible | 0,0 MiB (ViT codifica en 5,41 s y se libera) | Sin coste |
| Huella en disco | 105,84 GiB BF16 | 29,60 GiB core multimodal (44,83 GiB con Q4_256 exacto) | 3,58x menor |
| Fidelidad | BF16 completo | Verificador exacto main-bhdr-k=0 (248.320 filas), SNR de vision 39,92 dB | Sin perdida de capas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: minimo 8 GiB demostrado en un MacBook Pro de 2017 (i5-7267U, LPDDR3); modo completamente en RAM con 16-32+ GiB en equipos de escritorio.
- Almacenamiento: 29,60 GiB para el paquete core multimodal; 44,83 GiB si se anaden los expertos Q4_256 exactos; se recomienda NVMe por el acceso QD=8 a expertos.
- GPU: el motor se declara "GPU-ready", pero no se detallan GPU recomendadas ni VRAM estimada; la inferencia demostrada es en CPU con AVX2/NEON.
- CPU: x86-64 con AVX2, FMA y F16C (compilacion con `-O3 -march=native -mavx2 -mfma -mf16c -pthread`) o ARM64 con NEON.
- Sistemas operativos: macOS y Linux x86-64.
- Despliegue: motor propio `engine/qmxy_qwen4_256` compilado con `make -C engine` o `./engine/build_and_run.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 252 ms/tok en decodificacion pico (3,968 tok/s), 5,48 tok/s en prefill, codificacion de vision en 5,41 s, con swap de 0,0 MiB en el modo ajustado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35b-a3b-Anywhere (este) | 56,823B totales (MoE) | No disponible | Apache 2.0 | Hugging Face (motor qmxy-avx2) | Cuantizado para CPU en 8 GiB RAM, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 56,823B totales (MoE) | No disponible | Apache 2.0 | Hugging Face | BF16 105,84 GiB, requiere hardware de gama alta |
| Alternativas de otros proveedores | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios y validacion externa inexistentes.
- La libreria `qmxy-avx2` es propietaria y solo funciona con el motor incluido; no hay conversion documentada a GGUF ni compatibilidad con vLLM, llama.cpp u Ollama.
- El rendimiento medido corresponde a un unico equipo (i5-7267U, 8 GiB); en otros procesadores o sin NVMe rapido el throughput puede degradarse notablemente.
- El acceso a expertos desde NVMe (QD=8) implica latencia dependiente del almacenamiento; el modo sin swap requiere RAM suficiente (16-32+ GiB).
- No se dispone de longitud de contexto documentada, lo que impide planificar cargas con ventanas largas.
- El modo thinking es mas lento; el modo directo puede reducir la calidad en tareas de razonamiento.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del paquete ni del motor.
- El soporte de tool calling y agentes no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/TheAiCollectiveART/Qwen4-35b-a3b-Anywhere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor: incluido en el propio repositorio de Hugging Face (`engine/build_and_run.sh`, `engine/qmxy_qwen4_256`, `engine/chat_qwen4.py`, `engine/autotune.py`)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
