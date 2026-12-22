# vespernine/GLM-Steam-320B-A18B-v2-oQ4e-mtp

## Resumen

GLM-Steam-320B-A18B-v2-oQ4e-mtp es una cuantización en formato oQ4e (4 bits con esqueleto de 8 bits) del finetune creativo de TheDrummer sobre el modelo base zai-org/GLM-5.3-Flash. La publica el usuario vespernine en diciembre de 2026 y está empaquetada en la librería MLX, pensada para inferencia en Apple Silicon con memoria unificada. El repositorio ocupa 186,4 GB repartidos en 35 shards de safetensors, e incluye la torre de visión intacta en BF16 y la cabeza de decodificación especulativa (MTP) sin cuantizar.

La relevancia de esta ficha radica en que permite ejecutar un modelo de mezcla de expertos (MoE) de gran escala —el identificador indica 320B totales y 18B activos— en un único equipo Apple con 256 GB de memoria unificada, manteniendo capacidades multimodales (visión) y aceleración por decodificación especulativa. El autor reporta cifras medidas de aceptación del 80,2 % ponderada y 2,71 tokens por ciclo en la cabeza MTP, además de un throughput de decodificación de 67,6 a 90,2 tokens/s según la longitud de contexto.

La cuantización se realizó con el motor oMLX oQ con grupo de 64, escalas bfloat16 en modo affine y una matriz de importancia (imatrix) calibrada con 1.024 secuencias de 512 tokens sobre el dataset `oqe_code_multilingual`. El resultado es un esquema mixto de 554 tensores en 8 bits sobre un valor por defecto de 4 bits, lo que da aproximadamente 4,7 bits por parámetro efectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, con torre de visión ViT y cabeza MTP de decodificación especulativa |
| Parametros totales | 320B (según identificador del modelo; recuento no verificado) |
| Parametros activos | 18B (según identificador del modelo; recuento no verificado) |
| Longitud de contexto | No disponible explícitamente; el autor reporta mediciones con 32.768 tokens de contexto |
| Tipos de cuantizacion | oQ4e (4 bits por defecto con 554 tensores en 8 bits, grupo 64, escalas BF16); esquema efectivo de ~4,7 bits/param |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base zai-org/GLM-5.3-Flash) |
| Formato de pesos | safetensors (35 shards, librería MLX) |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-5.3-Flash, una arquitectura de mezcla de expertos (MoE) con 320B parámetros totales y 18B activos según el identificador. Sobre este base, TheDrummer publicó un finetune orientado a escritura creativa y roleplay en FP8 (62 shards verificados con sha256). La cuantización oQ4e conserva la estructura MoE y aplica 8 bits a un conjunto seleccionado de 554 tensores: atención (405), cabeza MTP (12), `down_proj` de expertos enrutados (45), gate/up (90) y embedding/head (2); el resto, incluidos los expertos enrutados de gate/up, queda en 4 bits.

La torre de visión se mantiene íntegra en BF16 con 347 tensores `vision_model.*` (unos 1,13 GB), correspondiente a un ViT de 24 bloques, dimensión oculta 1024, resolución 448 px y patch de 14, bajo el identificador `glm5_next_vision`. La cabeza MTP (`language_model.mtp.0.*`, con `num_nextn_predict_layers: 1` en `config.json`) se preserva tensor a tensor para habilitar decodificación especulativa. No se han publicado detalles sobre el dataset de entrenamiento del finetune ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y escritura creativa, con orientación explícita a roleplay.
- Razonamiento de varios pasos y modo de razonamiento configurable (`reasoning_effort: high` según la model card del finetune).
- Comprensión de imágenes: la torre de visión BF16 está intacta y el autor verificó la descripción correcta de una imagen en la primera carga.
- Decodificación especulativa mediante cabeza MTP, con aceptación medida del 80,2 % ponderada y 2,71 tokens por ciclo (hasta 80,9 % y 2,82 tokens por ciclo en una generación sostenida de 5.470 tokens).
- Generación de código y matemáticas: no hay confirmación explícita en la información disponible, aunque el dataset de calibración es `oqe_code_multilingual`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el modo de razonamiento alto sugiere capacidad, pero no hay evidencia directa.
- Capacidades multilingües: no disponibles; el dataset de calibración es multilingüe pero no se enumeran idiomas soportados.
- Entrada de vídeo: los IDs de token de imagen y vídeo aparecen en `config.json`, pero no se ha verificado el funcionamiento con vídeo.

## Casos de uso

- Escritura creativa y roleplay en local: el finetune está orientado a este dominio y la cuantización oQ4e permite ejecutarlo en un Apple M5 Ultra con 256 GB de memoria unificada, con temperatura recomendada de 0,9 a 1,0 y `min_p`.
- Asistente conversacional multimodal en estación de trabajo Apple: la torre de visión intacta permite describir imágenes mediante peticiones con content-parts estándar, útil para análisis de capturas o documentos escaneados.
- Generación de texto de contexto largo: el autor reporta 1.927 tokens/s de prefill y 83,3 tokens/s de decodificación con 32.768 tokens de contexto, adecuado para resumir o analizar documentos extensos en una sola pasada.
- Prototipado de agentes con razonamiento explícito: el modo `reasoning_effort: high` y la decodificación especulativa MTP reducen la latencia en tareas de varios pasos, aunque el soporte de tool calling no está confirmado.
- Investigación sobre cuantización MoE: el repositorio incluye `oq_imatrix_report.json` con el informe de calibración, lo que permite reproducir el esquema de cuantización y comparar con el hermano oQ3.5e (161 GB, expertos enrutados a 3 bits).
- Evaluación de decodificación especulativa: la cabeza MTP intacta y las métricas publicadas (aceptación por petición entre 61 % y 83 %) sirven como referencia para estudiar el rendimiento de la decodificación especulativa en Apple Silicon.
- Servicio local de generación de texto con oMLX: el despliegue se realiza con `omlx serve --model-dir` desde la versión 0.8.6, con arranque en frío de aproximadamente 24 s hasta el primer token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de inferencia en Apple M5 Ultra (64 núcleos, 256 GB de memoria unificada) con oMLX 0.8.6rc2 y decodificación greedy:

| Contexto | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---:|---:|---:|
| Corto (~100 tok) | 254 | 90,2 | 0,36 s |
| 8.192 | 1.736 | 67,6 | 4,68 s |
| 32.768 | 1.927 | 83,3 | 20,25 s |
| Generación sostenida de 1.024 tok | 449 | 81,7 | 1,74 s |

Métricas de la cabeza MTP: aceptación ponderada del 80,2 % y 2,71 tokens por ciclo en tráfico mixto; 80,9 % y 2,82 tokens por ciclo en una generación sostenida de 5.470 tokens. Modelo residente en unos 178 GB cableados.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 186,4 GB; el autor reporta unos 178 GB residentes en memoria unificada durante la inferencia.
- GPU recomendadas: Apple M5 Ultra con 256 GB de memoria unificada (configuración medida por el autor). No hay datos para GPUs NVIDIA u otras.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales (24 GB o menos); requiere un equipo Apple con memoria unificada de al menos ~200 GB.
- Opciones de despliegue: oMLX 0.8.6 o superior (`omlx serve --model-dir`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato MLX no es directamente compatible con ellos.
- Latencia y throughput: TTFT de 0,36 s en contexto corto hasta 20,25 s con 32.768 tokens; decodificación entre 67,6 y 90,2 tokens/s; arranque en frío de unos 24 s hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-Steam-320B-A18B-v2-oQ4e-mtp (este) | 320B totales / 18B activos (no verificado) | No disponible (medido hasta 32.768) | 67,6–90,2 tok/s decode en M5 Ultra; MTP 80,2 % aceptación | MIT | Hugging Face, formato MLX |
| GLM-Steam-320B-A18B-v2-oQ3.5e-mtp | 320B totales / 18B activos (no verificado) | No disponible | No disponible | MIT | Hugging Face, 161 GB, formato MLX |
| TheDrummer/GLM-Steam-320B-A18B-v2-FP8 | 320B totales / 18B activos (no verificado) | No disponible | No disponible | MIT | Hugging Face, FP8, 62 shards |
| zai-org/GLM-5.3-Flash | 320B totales / 18B activos (no verificado) | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros (320B totales, 18B activos) procede del identificador y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización a ~4,7 bits por parámetro introduce pérdida de precisión frente al FP8 original; no se han publicado evaluaciones de degradación de calidad.
- El modelo está empaquetado en formato MLX y depende de oMLX ≥ 0.8.6; no es portable a ecosistemas CUDA sin reconversión.
- Los requisitos de memoria (≈178 GB residentes) lo excluyen de cualquier GPU de consumo y de estaciones Apple con menos de ~200 GB de memoria unificada.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación; el finetune está orientado a roleplay y escritura creativa, lo que puede sesgar el estilo hacia respuestas narrativas.
- El soporte de tool calling y de agentes multi-paso no está confirmado en la documentación disponible.
- La licencia MIT se hereda del modelo base; no se han identificado restricciones adicionales, pero conviene verificar los términos del finetune de TheDrummer antes de uso comercial.
- El repositorio tiene 39 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Las mediciones de rendimiento son del autor en un único hardware (M5 Ultra) y no han sido replicadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vespernine/GLM-Steam-320B-A18B-v2-oQ4e-mtp
- Cuantización hermana oQ3.5e: https://huggingface.co/vespernine/GLM-Steam-320B-A18B-v2-oQ3.5e-mtp
- Finetune base FP8: https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-Flash
