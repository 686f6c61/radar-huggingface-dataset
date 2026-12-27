# ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 es un empaquetado de pesos derivado de DeepSeek-V4.1-Flash-1214, el modelo multimodal de DeepSeek (imagen-texto a texto), cuantizado a 2,8 bits por peso en formato EXL3 y preparado por el usuario ProprietaryLegal (PLI Labs) para ejecutarse en dos NVIDIA DGX Spark con paralelismo tensorial de grado 2 (TP2). El autor original de la cuantización es Plus-Ten, y Mia-AiLab aporta seis tensores Engram adicionales.

El problema que resuelve es práctico: el paquete de Plus-Ten deja las proyecciones de dos capas Engram en los ficheros de DeepSeek, y el motor de inferencia del proyecto server (Mega Speed Honeypot / DGX 2X AmPLIfy) las necesita dentro del propio directorio. Este repositorio añade esos seis tensores en un fichero separado y un índice que los referencia, permitiendo desplegar el modelo en dos equipos DGX Spark.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de gran tamaño en hardware de escritorio para IA (GB10) con una precisión muy reducida (2,8 bpw). No obstante, el propio autor advierte que no es un checkpoint de uso general: cada experto tiene una anchura distinta, algunos en medias bits, y Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo; solo funciona con el motor parcheado del repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (DeepSeek V4.1), con capas Engram y cabeza MTP (drafter) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mixed-precision a 2,8 bits por peso (anchura por experto, algunos en medias bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (copyright DeepSeek) |
| Formato de pesos | safetensors (52 ficheros listados en SHA256SUMS; repo de 203,8 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE multimodal de DeepSeek que procesa imagen y texto (`image-text-to-text`). Segun la model card, el checkpoint contiene 40 capas principales (ficheros `model-L00` a `model-L39`, 193,1 GB), tres ficheros de drafter MTP (`model-mtp0` a `model-mtp2`, 7,2 GB; decodificacion especulativa), un fichero superior de embedding, normalizacion final y cabeza de salida (1,8 GB) y un fichero de vision (`model-vision.safetensors`, 1,0 GB). Tambien existen capas Engram en las capas 1 y 14 con tensores `k_weight`, `q_weight` y `wkv.weight` aportados por Mia-AiLab (`model-engram-from-mia.safetensors`, 0,6 GB).

La cuantizacion EXL3 a 2,8 bpw la realiza Plus-Ten, tomando DeepSeek como fuente (revision `1589ebaa`). PLI Labs no cuantiza ni convierte nada: solo copia los 45 ficheros de Plus-Ten sin cambios, extrae los seis tensores Engram de Mia-AiLab byte a byte y actualiza `model.safetensors.index.json` para incluirlos. No se describe en la card informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no disponibles).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con un modulo de vision dedicado de 1,0 GB.
- Razonamiento y conversacion multi-turno, heredados del DeepSeek-V4.1-Flash-1214 base.
- Decodificacion especulativa mediante tres drafter MTP incluidos en el paquete.
- Soporte de tool calling, function calling y agentes: no disponible (no declarado en la model card).
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de servidor de inferencia en dos DGX Spark: el paquete esta pensado exactamente para el motor del repositorio Mega Speed Honeypot (DGX 2X AmPLIfy), que lee los pesos desde este directorio con paralelismo tensorial TP2; es el unico caso de uso validado.
- Evaluacion de modelos MoE multimodales en hardware GB10: permite probar un modelo de gran tamano cuantizado a 2,8 bpw en dos equipos de escritorio, con la decodificacion especulativa de los tres drafter MTP para reducir latencia.
- Investigacion sobre cuantizacion EXL3 a media precision: sirve para comparar comportamiento y calidad frente al base DeepSeek-V4.1-Flash-1214 en tareas de imagen-texto, siempre con el motor parcheado.
- Reproduccion de entornos de evaluacion interna: el repositorio GitHub incluye scripts, parches y sumas de verificacion para reconstruir un despliegue auditable a partir de revisiones fijadas (Plus-Ten `3953ff76`, Mia-AiLab `d6b31baf`, DeepSeek `1589ebaa`).
- Integracion en pipelines propietarios con licencia MIT: al heredar la licencia MIT de DeepSeek, el paquete puede incorporarse a productos internos, siempre que se respeto el aviso de copyright.
- Experimentacion con atencion y capas Engram: el fichero Engram añadido permite investigar el efecto de las proyecciones `k_weight`, `q_weight` y `wkv.weight` en un MoE multimodal sin depender del checkpoint original completo.
- Banco de pruebas de guardas de respuestas: el autor senala que las respuestas a saludos muy cortos ("Hi") pueden romperse; este directorio sirve para reproducir el fenomeno aunque los ficheros no incluyen la guarda del servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que las mediciones de precision de la cuantizacion de Plus-Ten y las del servidor estan en la pagina de Plus-Ten y en el repositorio de GitHub, sin cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio ocupa 203,8 GB en safetensors, mas los ficheros 47 y 48 del checkpoint original de DeepSeek (203 GB) que aportan las tablas Engram, por lo que se requiere almacenamiento sustancial y memoria repartida entre dos equipos DGX Spark bajo TP2.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) en configuracion TP2, segun el autor.
- Compatibilidad con GPU de consumo: no disponible para RTX 4090 y similares; el autor advierte que no es un checkpoint de uso general y que Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo.
- Opciones de despliegue: unicamente el motor parcheado del repositorio GitHub `DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2`; descarga y verifica mediante `scripts/download.sh` o `hf download` mas `sha256sum -c --quiet SHA256SUMS`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada (el autor remite a la seccion de velocidad del repositorio de GitHub).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (EXL3 2,8 bpw, 2xDGX Spark) | no disponible | no disponible | EXL3 mixed-precision, safetensors | MIT | Hugging Face, solo con motor propio |
| Plus-Ten DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible | no disponible | EXL3 2,8 bpw | MIT | Hugging Face; base de este paquete |
| Mia-AiLab DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | no disponible | no disponible | EXL3 2,9 bpw | MIT | Hugging Face; aporta los Engram |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | checkpoint original | MIT | Hugging Face, 203 GB |

## Limitaciones y advertencias

- Es una cuantizacion a 2,8 bits por peso: no es el modelo completo y la precision medida por Plus-Ten y por el servidor puede diferir del base; las mediciones estan en la pagina de Plus-Ten y en GitHub.
- No es un checkpoint de uso general: cada experto tiene su propia anchura, algunos en medias bits, y no puede cargarse con Transformers, llama.cpp, Ollama, LM Studio ni vLLM; requiere el motor parcheado del repositorio.
- Requiere ademas los ficheros 47 y 48 del checkpoint original de DeepSeek (203 GB, revision `1589ebaa`) para las tablas Engram, que no estan en este repositorio.
- Riesgo de respuestas rotas ante saludos muy cortos ("Hi"), segun el autor; el servidor incluye una guarda activada por defecto, pero los ficheros no.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; esta ficha no inventa cobertura linguistica.
- Licencia MIT: permite uso comercial con aviso de copyright; no se describen restricciones adicionales en la card.
- Para produccion: falta documentacion de benchmarks, contexto, latencia y compatibilidad fuera del entorno DGX Spark; cualquier uso fuera de ese entorno no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio GitHub (motor y scripts): https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Script de union Engram: https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py
- Creditos: https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/CREDITS.md
- Plus-Ten (cuantizacion): https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Mia-AiLab (Engram y receta TP2): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- DeepSeek-V4.1-Flash-1214 (base): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek (organizacion): https://huggingface.co/deepseek-ai
- PLI Labs: https://proprietarylegal.com/labs.html y https://proprietarylegal.com
- ExLlamaV3 / EXL3 (turboderp): https://github.com/turboderp-org
