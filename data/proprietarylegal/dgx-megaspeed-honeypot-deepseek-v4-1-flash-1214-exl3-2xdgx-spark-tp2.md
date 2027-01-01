# ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 es un empaquetado de pesos cuantizados en EXL3 (mixed-precision, ~2,8 bits por peso) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario ProprietaryLegal con el objetivo de servir el modelo en dos NVIDIA DGX Spark con tensor parallelism (TP=2). No es un checkpoint entrenado por el autor: los 45 archivos de pesos provienen de la cuantización de Plus-Ten (EXL3 2,8 bpw) y seis tensores Engram (capas 1 y 14) se copian literalmente del pack de Mia-AiLab. El único trabajo original es unir ambos componentes en un único índice (`model.safetensors.index.json`) y facilitar el despliegue mediante el repositorio DGX MegaSpeed Honeypot.

El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) de DeepSeek, con arquitectura `deepseek_v41` y decodificación especulativa mediante drafter MTP (3 archivos `model-mtp0` a `model-mtp2`). El repo ocupa 203,8 GB e integra visión (`model-vision.safetensors`), 40 capas del modelo principal, embedding/head y los tensores Engram. Su relevancia es de nicho: permite ejecutar un DeepSeek V4.1 Flash cuantizado en dos GB10/Spark con un motor parcheado propio, a cambio de renunciar a los runners estándar (Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo).

La licencia declarada es MIT, aunque el uso real está condicionado por las dependencias del ecosistema: el motor del servidor, los archivos Engram externos del checkpoint original de DeepSeek (203 GB adicionales en los ficheros 47 y 48) y las herramientas de cuantización de Plus-Ten.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`deepseek_v41`) con capas Engram y drafter MTP para decodificación especulativa |
| Parametros totales | No disponible (el conteo de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K (probado en SparkModelBench con prompt en frío de 128K) |
| Tipos de cuantizacion | EXL3 mixed-precision, ~2,8 bits por peso, con anchura heterogénea por experto (algunos en medias bits) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (índice `model.safetensors.index.json` + `SHA256SUMS`), formato custom compatibles solo con el motor propio |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE con arquitectura identificada como `deepseek_v41`, que incorpora dos capas Engram (capas 1 y 14) con tensores `k_weight`, `q_weight` y `wkv.weight`, un módulo de visión (`model-vision.safetensors`, 1,0 GB) y tres archivos de drafter (`model-mtp0`, `model-mtp1`, `model-mtp2`, 7,2 GB) para multi-token prediction y decodificación especulativa. El pack contiene 40 capas del modelo principal (193,1 GB), embedding, última norma y cabeza de salida (`model-top.safetensors`, 1,8 GB).

Este checkpoint concreto no ha sido entrenado ni afinado por ProprietaryLegal: se trata de la cuantización EXL3 a 2,8 bits por peso realizada por Plus-Ten, a la que se añade `model-engram-from-mia.safetensors` (0,6 GB) con los seis tensores Engram copiados byte a byte de Mia-AiLab. No se dispone de datos sobre el volumen de tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO del modelo base. La innovación operativa destacada es la ejecución con tensor parallelism TP=2 sobre dos DGX Spark (GB10) mediante un servidor propio con parches que lee directamente los expertos de anchura variable que los runners estándar no pueden interpretar.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y generación de código (medido en SparkModelBench con generación de código).
- Procesamiento multimodal imagen-texto: soporta entrada de imagen mediante el módulo de visión incluido en el pack.
- Decodificación especulativa mediante drafter MTP propio (tres archivos `model-mtp`).
- Contexto largo de hasta 128K tokens, con lectura en frío verificada a 5 561 tokens por segundo.
- Servicio concurrente: 8 peticiones de código simultáneas alcanzaron 179,5 tokens por segundo agregados, incluyendo lectura y espera.
- Tool calling, agentes y capacidades multilingües: no disponible en la documentación proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Servicio de inferencia de código en dos DGX Spark: el servidor propio con TP=2 permite atender 8 peticiones de código concurrentes a 179,5 tokens/s agregados, adecuado para equipos que quieran un endpoint local de generación de código sin depender de la nube.
- Procesamiento de documentos largos con contexto de 128K: la lectura verificada de prompts en frío a 5 561 tokens/s permite analizar repositorios, informes o transcripciones extensas en una sola pasada.
- Asistentes multimodales sobre imagen y texto: el módulo de visión incluido (`model-vision.safetensors`) y el pipeline image-text-to-text permiten describir imágenes o extraer información de capturas y diagramas en un despliegue on-premise.
- Investigación de cuantización de precisión extrema: el formato EXL3 con anchura por experto permite evaluar el compromiso entre compresión (2,8 bpw) y precisión en modelos MoE, usando las mediciones publicadas por Plus-Ten y el banco SparkModelBench.
- Entornos con requisitos de residencia de datos: al ejecutarse íntegramente en dos DGX Spark locales, sirve conversaciones y generación de código sin tráfico saliente a terceros.
- Laboratorio de decodificación especulativa: los tres archivos drafter (`model-mtp0` a `model-mtp2`) permiten experimentar con multi-token prediction en un servidor propio con parches abiertos.
- Pruebas de infraestructura GB10: el repositorio incluye scripts (`scripts/all.sh`, `scripts/download.sh`) para replicar el despliegue exacto probado en los Sparks, útil como benchmark reproducible de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a GitHub y a la página de Plus-Ten para las mediciones de accuracy.

Datos de rendimiento operativo publicados en el servidor de SparkModelBench:

| Metrica | Valor |
|---|---|
| Lectura de prompt en frío (128K) | 5 561 tokens/s |
| Generación de código | "98.4" (unidad no especificada en la información disponible) |
| 8 peticiones de código concurrentes | 179,5 tokens/s agregados (incluye lectura y espera) |

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 203,8 GB empaquetados y el autor no detalla el reparto de memoria por Spark. El despliegue exige además los ficheros 47 y 48 del checkpoint original de DeepSeek.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, tensor parallelism TP=2) es el único hardware documentado y probado; requiere dos máquinas conectadas por SSH con un directorio de modelo dedicado en la segunda Spark.
- Cabe en GPU de consumo: no disponible; no hay evidencia de que funcione en RTX u otras GPUs consumer.
- Opciones de despliegue: solo el motor del repositorio DGX MegaSpeed Honeypot (`scripts/all.sh`). Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargar este checkpoint.
- Almacenamiento: además del repo (203,8 GB), el servidor necesita los archivos 47 y 48 de DeepSeek-V4.1-Flash-1214 (revisión `1589ebaad349c28fa53ee02584ff0b48c1728522`); la sincronización con `rsync --delete` duplica el directorio en la segunda Spark.
- Latencia y throughput: 5 561 tokens/s en lectura de prompt de 128K, 98,4 en generación de código y 179,5 tokens/s con 8 peticiones concurrentes (datos del autor en SparkModelBench; la latencia individual no está detallada).

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Hardware de ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (EXL3 2,8 bpw, TP2) | Cuantización mixed-precision de DeepSeek-V4.1-Flash-1214 | safetensors + índice | 2x DGX Spark (único probado) | MIT | Hugging Face (228 descargas) + GitHub |
| Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | Cuantización EXL3 base | safetensors | No disponible | No disponible | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | Cuantización EXL3 2,9 bpw con Engram | safetensors | No disponible | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 original | Modelo base completo | safetensors | No disponible (203 GB) | No disponible | Hugging Face |

Los tres primeros son cuantizaciones del mismo modelo base con diferencias de bit-width (2,8 vs 2,9 bpw) y de integración de los tensores Engram; los benchmarks comparativos entre ellos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint general: el motor estándar (Transformers, llama.cpp, Ollama, LM Studio, vLLM) no puede cargarlo porque cada experto tiene anchura propia, parte en medias bits, y solo el servidor del repositorio interpreta ese formato.
- Cuantizado a 2,8 bpw: la pérdida de precisión frente al modelo original no está cuantificada en la tarjeta; el autor remite a GitHub y a la página de Plus-Ten.
- Dependencia de archivos externos: sin los ficheros 47 y 48 del checkpoint oficial de DeepSeek (203 GB) el servidor no arranca.
- Bug conocido: el modelo base 1214 puede romper una respuesta ante saludos muy cortos ("Hi") y este pack hereda el problema; la protección existe únicamente en el servidor (activada por defecto), no en los pesos.
- Riesgo de alucinación: no hay evaluación publicada de fiabilidad; tratándose de una cuantización agresiva, conviene validar salidas en producción.
- Procedencia y mantenimiento: los pesos provienen de terceros (Plus-Ten y Mia-AiLab); una revisión citada de Plus-Ten ya no está en Hugging Face (equivalencia comprobada por SHA-256 el 29 de diciembre de 2026).
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe para casos concretos.
- Licencias en cascada: el repo declara MIT, pero el uso comercial queda sujeto también a las condiciones del modelo base DeepSeek y de los packs de terceros, no detalladas aquí.
- El script de sincronización usa `rsync --delete` sobre la segunda Spark: un error de ruta puede borrar el directorio de modelo remoto.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio GitHub (motor, scripts y SparkModelBench): https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Cuantización EXL3 original de Plus-Ten: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Pack con tensores Engram de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Script de unión de pesos Engram: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py
- Página del autor: https://proprietarylegal.com/labs.html y https://proprietarylegal.com
