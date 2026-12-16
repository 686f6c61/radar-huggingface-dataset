# vespernine/GLM-Steam-320B-A18B-v2-oQ3.5e-mtp

## Resumen

GLM-Steam-320B-A18B-v2-oQ3.5e-mtp es una cuantización de 3,5 bits (esquema oQ "enhanced") del finetune creativo GLM-Steam-320B-A18B-v2-FP8 de TheDrummer, a su vez derivado de zai-org/GLM-5.3-Flash. El artefacto lo publica el usuario vespernine en diciembre de 2026 y está pensado exclusivamente para inferencia en Apple Silicon mediante la librería MLX y el motor oMLX (versión 0.8.6 o superior).

El modelo conserva dos elementos clave del original: la torre de visión en BF16 (ViT de 24 bloques, hidden 1024, parches de 14 px, 448 px de entrada) y la cabeza de decodificación especulativa MTP (multi-token prediction), que permite generar entre 2,1 y 2,7 tokens por ciclo con tasas de aceptación medidas del 66-86 %. El resultado ocupa 161 GB repartidos en 29 shards de safetensors, con un promedio de aproximadamente 3,68 bits por parámetro.

Su relevancia práctica es doble: por un lado, demuestra que un modelo de escala 320B con 18B activos (MoE) puede ejecutarse en un único equipo Apple con 256 GB de memoria unificada a velocidades de 66-79 tokens/s; por otro, mantiene intactas las capacidades de visión y de razonamiento de la familia GLM-5.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia GLM-5.3-Flash) con torre de visión ViT y cabeza MTP |
| Parametros totales | 320B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 18B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada; se han medido pruebas hasta 131.072 tokens |
| Tipos de cuantizacion | oQ3.5e (3,5 bits "enhanced"), group_size 64, affine con escalas BF16; 599 overrides por tensor, ~3,68 bits/parámetro de media |
| Idiomas soportados | No disponibles (la model card menciona respuestas en inglés y chino en la batería de rechazo) |
| Licencia | MIT |
| Formato de pesos | safetensors (29 shards, 165,4 GB de repo), librería MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia GLM-5.3-Flash, con 320B de parámetros totales y 18B activos por token. Sobre él, TheDrummer aplicó un finetune orientado a escritura creativa y roleplay, publicado en FP8. La cuantización de vespernine se realizó con el motor oQ de oMLX usando un imatrix calculado con 1.024 secuencias de calibración del dataset `oqe_code_multilingual` (expansión adaptativa desde 128).

El reparto de bits es heterogéneo: 554 tensores en 8 bits (atención, cabeza MTP, `down_proj` enrutado, gate/up, embeddings y head), 45 tensores en 4 bits (parte de `down_proj` enrutado y MTP) y los expertos MoE gate/up en 3 bits. Se preservan intactos tanto la cabeza MTP (`language_model.mtp.0.*`, `num_nextn_predict_layers: 1`) como la torre de visión en BF16 (347 tensores `vision_model.*`, ~1,13 GB). La divergencia KL medida frente al original FP8 es de -0,03 nats de mediana.

## Capacidades

- Generación de texto conversacional y de escritura creativa, con ajuste específico para roleplay.
- Razonamiento de múltiples pasos con `reasoning_effort: high` prescrito por la model card del finetune.
- Generación de código: HumanEval 0,90 en la evaluación funcional reportada.
- Matemáticas: GSM8K 0,95.
- Seguimiento de instrucciones: IFEval 0,833.
- Capacidad multimodal de imagen y vídeo mediante la torre ViT incluida (entrada por content-parts estándar).
- Decodificación especulativa nativa vía cabeza MTP (2,1-2,7 tokens por ciclo, 66-86 % de aceptación).
- Multilingüe parcial: la model card menciona respuestas sustantivas en inglés y chino, sin lista formal de idiomas.
- Comportamiento de rechazo muy bajo: 38/38 respuestas sustantivas en la batería de censura reportada, sin rechazos duros.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Escritura creativa y roleplay de largo alcance: el modelo mantiene coherencia narrativa en contextos de hasta 131.072 tokens medidos, lo que permite gestionar novelas o sesiones de rol extensas con memoria de personajes y tramas.
- Asistente de razonamiento en local sobre Apple Silicon: con `reasoning_effort: high` y 66-79 tokens/s de decodificación, es viable como asistente personal en un Mac Studio o Mac Pro con 256 GB de memoria unificada, sin depender de la nube.
- Análisis de documentos largos con componente visual: la torre ViT intacta permite procesar capturas, diagramas o páginas escaneadas junto con texto extenso en una sola pasada.
- Generación de código asistida en entornos aislados: HumanEval 0,90 y buen rendimiento en IFEval lo hacen adecuado para autocompletado y refactorización en máquinas sin conexión.
- Evaluación de seguridad y alineamiento: la batería de rechazo con 38/38 respuestas sustantivas lo convierte en candidato para estudios de censura y calibración de operaciones.
- Prototipado de agentes conversacionales con visión: la combinación de contexto largo, capacidades visuales y decodificación especulativa permite iterar rápidamente en diseños de agentes multimodales antes de llevarlos a producción.
- Investigación en cuantización: el repo incluye `oq_imatrix_report.json` y métricas de KL, lo que facilita reproducir y comparar recetas de cuantización de 3,5 bits sobre modelos MoE grandes.

## Benchmarks y rendimiento

Evaluación funcional reportada por el autor de la cuantización:

| Benchmark | Resultado |
|---|---:|
| HumanEval (code) | 0,90 |
| IFEval | 0,833 |
| GSM8K (math) | 0,95 |
| EQ-Bench | 8,17 |
| SimpleQA | 0,974 |
| MT-Bench | 9,4 |
| sysadmin | 1,00 |

Rendimiento medido en Apple M5 Ultra (64 núcleos, 256 GB de memoria unificada), oMLX 0.8.6rc1, decodificación greedy, 128 tokens generados por escalón:

| Contexto (tokens) | Decode tok/s (media) | Rango | Prefill tok/s | TTFT |
|---:|---:|---|---:|---:|
| 1.024 | 78,7 | 53,4 – 87,9 | 1.064 | 1,1 s |
| 8.192 | 77,4 | 49,7 – 87,3 | 1.678 | 4,6 s |
| 16.384 | 66,3 | 47,9 – 83,1 | 1.707 | 8,7 s |
| 32.768 | 68,4 | 46,8 – 88,2 | 1.607 | 18,1 s |
| 65.536 | 66,2 | 46,9 – 90,4 | 1.572 | 36,4 s |
| 131.072 | 73,2 | 48,3 – 81,8 | 1.615 | 70,0 s |

Divergencia KL mediana frente al FP8 original: -0,03 nats. Tasa de aceptación de la cabeza MTP: 66-86 % (2,1-2,7 tokens por ciclo).

## Requisitos de hardware

- Memoria: el modelo ocupa 161 GB en disco y aproximadamente 156 GB residentes en memoria unificada; se necesita un equipo Apple con al menos 192 GB de memoria unificada, siendo 256 GB el escenario medido.
- GPU recomendadas: Apple M5 Ultra con 256 GB (configuración de referencia). No es ejecutable en GPUs NVIDIA/AMD mediante MLX.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional (RTX 4090, 5090, etc.) por el tamaño de 161 GB; tampoco en un único acelerador profesional de 80 GB.
- Despliegue: oMLX 0.8.6 o superior (`omlx serve --model-dir /path/to/parent --port xxxx`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato MLX.
- Latencia y throughput: 66-79 tokens/s de decodificación y 1.064-1.707 tokens/s de prefill en M5 Ultra; carga en frío de unos 16 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-Steam-320B-A18B-v2-oQ3.5e-mtp (este) | 320B totales / 18B activos (sin verificar) | Hasta 131.072 tokens medidos | HumanEval 0,90; GSM8K 0,95; MT-Bench 9,4 | MIT | Hugging Face, solo MLX |
| TheDrummer/GLM-Steam-320B-A18B-v2-FP8 | 320B / 18B | No disponible | Base del anterior, sin cuantizar | MIT | Hugging Face, FP8 |
| zai-org/GLM-5.3-Flash | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría (MoE de ~300B con ~18B activos y capacidades de visión); la información proporcionada solo cubre la cadena GLM-5.3-Flash → finetune FP8 → cuantización oQ3.5e.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: los pesos están en formato MLX y requieren oMLX 0.8.6 o superior; no se pueden cargar en vLLM, llama.cpp, Ollama ni en GPUs NVIDIA/AMD.
- Requisito de memoria muy alto: ~156 GB residentes, lo que limita el despliegue a equipos Apple de gama alta (M5 Ultra con 256 GB o similares).
- Los recuentos de parámetros (320B totales, 18B activos) provienen del nombre del modelo y no están verificados; la model card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de ellos.
- La cuantización a 3,5 bits introduce pérdida frente al FP8 original (KL mediana de -0,03 nats); en tareas sensibles a precisión numérica conviene validar con datos propios.
- Los benchmarks reportados (HumanEval, GSM8K, MT-Bench, etc.) los publica el autor de la cuantización sin protocolo detallado ni comparación con el FP8 original en la misma tabla; deben tomarse como orientativos.
- La model card del finetune prescribe `reasoning_effort: high`; no se documenta el comportamiento con otros niveles.
- No hay lista formal de idiomas soportados; solo se mencionan inglés y chino en la batería de rechazo.
- El modelo está afinado para escritura creativa y roleplay, con una batería de rechazo deliberadamente permisiva (38/38 respuestas sustantivas, incluidas consultas sobre Tiananmen); esto implica un riesgo elevado de generar contenido sensible o inapropiado en producción sin filtros adicionales.
- Licencia MIT heredada del modelo base, sin restricciones comerciales documentadas, pero sujeta a las condiciones del finetune y del modelo original.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación medido ni comportamiento en tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/vespernine/GLM-Steam-320B-A18B-v2-oQ3.5e-mtp
- Modelo base (finetune FP8): https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio de calibración incluido: `oq_imatrix_report.json` en el propio repositorio de Hugging Face
