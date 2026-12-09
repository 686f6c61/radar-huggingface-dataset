# UraionLabs/Nemotron-3.5-Bolt-74B-A9B-24GB-Metal-GGUF

## Resumen

Nemotron 3.5 Bolt 74B-A9B es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por NVIDIA, empaquetado y redistribuido en formato GGUF por UraionLabs para su ejecución íntegra en GPU sobre Apple Silicon mediante el backend Metal de llama.cpp. Se trata de un modelo híbrido Mamba-MoE con 74.042.720.848 parámetros totales y aproximadamente 9.000 millones de parámetros activos por token (la nomenclatura A9B lo indica), lo que permite un rendimiento de decodificación propio de un modelo mucho más pequeño a costa de una huella de memoria mayor.

La contribución específica de esta variante no es el modelo en sí, sino el reempaquetado: el GGUF original de NVIDIA almacena las proyecciones de entrada y salida de las 40 capas Mamba (80 tensores, 2,5 GB) en NVFP4, formato para el que llama.cpp no tiene kernel de multiplicación matricial en Metal. Esos tensores quedaban silenciosamente en CPU, provocando 80 viajes de ida y vuelta por token entre CPU y GPU. UraionLabs convierte únicamente esos 80 tensores a Q8_0, que Metal ejecuta de forma nativa, manteniendo el resto byte a byte.

El resultado es un incremento medido de prefill de 181 a 676 tok/s y de decodificación de 12,8 a 24,6 tok/s en un Apple M5 Pro con 64 GB de memoria unificada, manteniendo la ventana completa de 262.144 tokens. Es relevante ahora porque demuestra que los modelos frontera de NVIDIA pueden ejecutarse de forma local y privada en hardware de consumo Apple con contexto largo real, sin cuantización del caché KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-MoE (Nemotron-H): 40 capas Mamba + 8 capas de atención sobre 88 capas totales, con expertos enrutados y proyecciones latentes MoE |
| Parametros totales | 74.042.720.848 |
| Parametros activos | ~9.000 millones (A9B) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | IQ2_XXS (expertos y pesos principales), Q8_0 (atención, proyecciones latente-MoE y los 80 tensores ssm_in/ssm_out convertidos desde NVFP4); mmproj en BF16 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 (identificador `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado para visión |
| Tamano del repositorio | 25,9 GB (pesos principales ~24,2 GB) |
| Pipeline | image-text-to-text |
| Runtime objetivo | llama.cpp con backend Metal en Apple Silicon |

## Arquitectura y entrenamiento

La arquitectura es híbrida: combina capas de espacio de estados (Mamba) con capas de atención clásicas en una proporción muy asimétrica, solo 8 de las 88 capas son de atención, cada una con 2 cabezas KV. Esa proporción explica que un caché KV completo de 262K tokens en f16 ocupe apenas unos 2 GB, lo que elimina la necesidad de cuantizar el caché KV y permite mantener precisión completa en contexto largo. El componente MoE emplea expertos con enrutamiento y proyecciones latentes (latent-MoE), y el fichero declara 496 expertos en la configuración pero algunas capas tienen solo 240, es decir, expertos podados por capa, una particularidad que rompe las compilaciones antiguas de llama.cpp.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La model card de esta variante se centra exclusivamente en el reempaquetado de cuantización y remite a las cifras publicadas por NVIDIA para el modelo de 24 GB en IQ2. La innovación técnica destacable de esta distribución es la conversión selectiva de tensores NVFP4 a Q8_0 para habilitar kernels Metal, junto con el soporte de decodificación especulativa mediante el drafter DFlash LiLiCorr de 1,1B parámetros (invocado con `--spec-type draft-dflash`).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con el formato Jinja y API compatible con OpenAI.
- Procesamiento de imagen y texto (image-text-to-text): con el fichero mmproj adjunto, el modelo lee texto presente en imágenes; verificado por el autor con una prueba de OCR.
- Razonamiento de contexto largo: ventana efectiva de 262.144 tokens con caché KV en f16, adecuada para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües en inglés, español, francés, alemán, italiano y japonés.
- Soporte de decodificación especulativa mediante drafter DFlash externo, con tasas de aceptación medidas del 75 % con 3 tokens de borrador en modo greedy.
- Integración con llama-server, lo que habilita tool calling y flujos de agente a través de la API compatible con OpenAI, aunque la model card no detalla garantías específicas de function calling.
- Ejecución local completa en GPU Apple Silicon sin dependencia de servicios en la nube.

## Casos de uso

- Asistente de análisis documental extenso: con 262K tokens de contexto y un caché KV de solo ~2 GB, el modelo puede ingerir contratos, informes o bases de código completas en una sola pasada sin truncar, algo inviable en modelos con caché KV proporcionalmente mucho mayor.
- Procesamiento de documentos escaneados en local: la combinación de visión vía mmproj y contexto largo permite extraer y razonar sobre texto de imágenes y PDFs renderizados sin enviar datos a terceros, adecuado para entornos con requisitos de confidencialidad.
- Atención al cliente multilingüe autoalojada: los seis idiomas soportados y la API compatible con OpenAI permiten desplegar un endpoint conversacional en una estación de trabajo Mac, con latencia de decodificación de ~24,6 tok/s suficiente para respuestas interactivas.
- Desarrollo asistido por código en equipo pequeño: el modelo puede servir como backend de un IDE o CLI mediante `llama-server`, manteniendo repositorios medianos en contexto y evitando costes por token.
- Prototipado e investigación en Apple Silicon: investigadores que necesiten evaluar modelos MoE híbridos de gran tamaño sin acceso a clústeres GPU pueden usar esta build como banco de pruebas reproducible con Metal.
- Generación aumentada por recuperación (RAG) con contexto largo: la ventana de 262K permite insertar muchos fragmentos recuperados sin técnicas agresivas de compresión, y el prefill de ~676 tok/s a 2K y ~592 tok/s a 32K hace viable la indexación interactiva.
- Inferencia con privacidad estricta: sectores regulados (sanidad, legal, administración) pueden ejecutar el modelo íntegramente en un Mac Studio o MacBook Pro, sin tráfico de datos saliente.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a rendimiento de inferencia, no a calidad. Medidos en Apple M5 Pro (GPU de 20 núcleos), 64 GB de memoria unificada, con `llama-server`, `-fa on -ngl 99 -c 262144 -b 2048 -ub 2048`, un solo slot y prompts aleatorios sin caché:

| Metrica | GGUF original | Esta build | Mejora |
|---|---:|---:|---:|
| Prefill, 512 tokens (tok/s) | 112 | 506 | 4,5x |
| Prefill, 2K (tok/s) | 181 | 676 | 3,7x |
| Prefill, 8K (tok/s) | 178 | 674 | 3,8x |
| Prefill, 32K (tok/s) | 175 | 592 | 3,4x |
| Decode greedy (tok/s) | 12,8 | 24,6 | 1,9x |
| Decode temperatura 1.0 (tok/s) | 13,7 | 24,8 | 1,8x |
| Prefill a 260K llenos (tok/s) | no disponible | 312 (media del llenado) | no disponible |
| Decode a 260K de profundidad (tok/s) | no disponible | 14,8 | no disponible |

Decodificación especulativa con DFlash LiLiCorr:

| Tokens de borrador | Greedy (tok/s) | Aceptación | Temp. 1.0 (tok/s) | Aceptación |
|---:|---:|---:|---:|---:|
| ninguno | 24,6 | — | 24,8 | — |
| 3 | 25,5 | 75 % | 25,1 | 74 % |
| 5 | 27,5 | 60 % | 23,6 | 50 % |
| 7 | 27,3 | 48 % | 22,3 | 37 % |

Fidelidad frente al original: tokens idénticos durante los primeros 28 pasos en modo greedy; la primera divergencia fue un empate técnico entre dos tokens; la probabilidad top-1 difirió un 0,3 % de media (máximo 1,3 %). No se han ejecutado suites de benchmarks de calidad (MMLU, HumanEval, GSM8K) sobre esta build; el autor espera que coincidan con las cifras publicadas por NVIDIA para el modelo IQ2 de 24 GB.

## Requisitos de hardware

- Memoria unificada: el repositorio ocupa 25,9 GB y los pesos principales ~24,2 GB; con caché KV f16 de 262K (~2 GB) y overhead del runtime, se recomienda un mínimo de 32 GB de memoria unificada, siendo 64 GB la configuración probada.
- GPU: Apple Silicon con backend Metal; el autor ha validado en M5 Pro (20 núcleos GPU). No hay datos publicados para M1, M2, M3 o M4, ni para GPUs NVIDIA o AMD con esta build concreta.
- No cabe en GPUs de consumo con VRAM discreta de 24 GB o menos en esta cuantización junto con contexto completo; está pensado para memoria unificada Apple.
- Despliegue: llama.cpp con backend Metal; requiere una build que soporte expertos podados por capa (probado con `0.7.0-dev`, commit `620d222`, incluido en el backend `llama.cpp-mac-arm64-apple-metal-advsimd` 2.59.0 de LM Studio; falla con Homebrew `llama.cpp` 0.6.0, build 11429). También funciona en LM Studio descargando el repositorio desde su buscador de modelos.
- Latencia y throughput: prefill de 506-676 tok/s hasta 32K y decodificación de 24,6 tok/s en M5 Pro; a 260K de profundidad, 312 tok/s de media en prefill y 14,8 tok/s en decodificación.
- Recomendaciones de ejecución: usar `-np 1` (varios slots reparten la ventana de 262K), `-ub 2048` (4096 no fue más rápido) y `-fa on`.
- Decodificación especulativa: opcional y desaconsejada por el autor salvo uso mayoritario en greedy, ya que verificar varios tokens en un MoE carga más expertos distintos por paso y reduce la ganancia; además el drafter recorta el prefill un 20 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt 74B-A9B 24GB Metal GGUF (esta ficha) | 74B totales, ~9B activos | 262K | GGUF, llama.cpp Metal | OpenMDW-1.1 | Optimizado para Apple Silicon; 24,6 tok/s en M5 Pro |
| NVIDIA Nemotron 3.5 Bolt 74B-A9B 24GB GGUF (upstream) | 74B totales, ~9B activos | 262K | GGUF, llama.cpp | OpenMDW-1.1 | Mismo modelo; tensores ssm en NVFP4 quedan en CPU en Metal; 12,8 tok/s en M5 Pro |
| NVIDIA Nemotron 3.5 Bolt 74B-A9B 24GB LiLiCorr GGUF (drafter) | 1,1B | no disponible | GGUF, llama.cpp | no disponible | Drafter DFlash para decodificación especulativa; complementa a ambos |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos de otros modelos en la información proporcionada |

La comparación relevante es interna a la familia: esta build y el GGUF original de NVIDIA son el mismo modelo con distinto tratamiento de 80 tensores, y la diferencia de rendimiento en Metal es de 1,9x en decodificación y hasta 4,5x en prefill.

## Limitaciones y advertencias

- La cuantización IQ2_XXS de los expertos es agresiva; el autor no ha ejecutado suites de calidad y la fidelidad se ha validado solo en 28 pasos de decodificación, por lo que degradaciones en tareas complejas no están caracterizadas.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay evaluación publicada de tasas de alucinación para esta build.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- La licencia OpenMDW-1.1 (`other` en Hugging Face) debe revisarse antes de uso comercial; no se detallan aquí sus términos y conviene consultar el enlace oficial.
- Dependencia estricta de la versión de llama.cpp: builds antiguas fallan con error de forma de tensor (`blk.1.ffn_gate_inp.weight`) por los expertos podados por capa; hay que fijar la versión en producción.
- El rendimiento medido corresponde exclusivamente a Apple M5 Pro con 64 GB; no hay datos para otros chips Apple ni para GPUs discretas.
- La decodificación especulativa aporta una ganancia marginal e incluso penaliza en temperatura 1.0 con 5 o más tokens de borrador.
- El soporte multilingüe se limita a seis idiomas; no se documenta cobertura de otros.
- El modelo requiere el fichero mmproj separado para visión; sin él, las capacidades de imagen no están disponibles.
- El repositorio tiene un solo like y 4.145 descargas en el momento de la consulta; es una build de terceros, no oficial de NVIDIA, lo que implica menor soporte y garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Nemotron-3.5-Bolt-74B-A9B-24GB-Metal-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF
- Drafter LiLiCorr: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-LiLiCorr-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Uraion Labs: https://www.uraionlabs.com/
- llama.cpp: https://github.com/ggml-org/llama.cpp
