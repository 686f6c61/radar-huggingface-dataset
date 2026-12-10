# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-vision es un repositorio de pesos cuantizados del torre de visión (vision tower) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario shinmegamiboson dentro del proyecto LookAtMyQuant. No se trata de un modelo completo, sino de un paquete que contiene cuatro niveles de precisión del codificador visual (`model.visual.*`) del modelo base: 2.5, 4.0 y 5.5 bits por peso, además de la versión original en BF16 de 16 bits. El objetivo es reducir el espacio ocupado por el codificador visual (de 893 MB en BF16 a 139 MB en 2.5 bpw) sin degradar la precisión multimodal.

El modelo base Qwen4-35B-A3B es un transformer multimodal con arquitectura MoE (35B parámetros totales, 3B activos), desarrollado por el equipo Qwen de Alibaba. El torre de visión que se cuantiza aquí tiene 27 capas y 446,6 millones de parámetros. Este repositorio permite que los checkpoints de LookAtMyQuant descarguen automáticamente solo el nivel de precisión adecuado a la memoria disponible, y con las versiones >= 0.7.0 del runtime se puede conseguir que el torre de visión no ocupe memoria durante la decodificación de texto.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización específica para codificadores visuales con resultados medidos en benchmarks de DocumentVQA, ChartQA y MathVista; por otro, es un ejemplo de empaquetado multi-variante en un único repositorio de Hugging Face. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Qwen4-35B-A3B, MoE); este repo contiene solo el vision tower de 27 capas |
| Parámetros totales | 446,6 M (solo vision tower); modelo base: 35B |
| Parámetros activos | 3B (modelo base, MoE); no aplica al vision tower |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2.5 bpw, 4.0 bpw, 5.5 bpw y BF16 (16 bits) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (empaquetado propio de LookAtMyQuant, librería `trellis`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza el codificador visual del Qwen4-35B-A3B, un tower de 27 capas y 446,6 M de parámetros. Cada nivel de precisión (2.5, 4.0 y 5.5 bpw) se compila a partir de 64 imágenes de calibración disjuntas de ChartQA y DocumentVQA, y respeta estrictamente un presupuesto de bytes que incluye cabeceras de safetensors y tablas de búsqueda. La evaluación se hace de extremo a extremo a través del checkpoint Qwen4-35B-A3B-LookAtMyQuant-14.0GB sobre 60 preguntas estrictamente reservadas (20 DocumentVQA, 20 ChartQA, 20 MathVista), deduplicadas por hash de píxel, huella perceptual de 512 bits, pregunta normalizada e ID de documento UCSF, más 3 imágenes oráculo de relación de aspecto.

La innovación técnica principal es el sistema de modos de memoria del runtime `lookatmyquant >= 0.7.0`. Como el codificador visual solo se ejecuta durante el prefill de imagen y nunca durante la generación autorregresiva de texto, el runtime permite cuatro modos: `offload` (carga el tower en GPU/Metal para codificar y lo libera después), `stream` (decodifica y ejecuta un bloque ViT cada vez, liberándolo inmediatamente), `resident` (mantiene los pesos empaquetados en dispositivo) y `cpu` (ejecuta el tower en CPU del host). En los modos `offload`, `stream` y `cpu` la memoria residente tras la codificación es de 0 MB. El modo `auto` elige `offload` si hay margen y `stream` si la VRAM/RAM es ajustada o en splits móviles de 3.5/5.3 GB.

## Capacidades

- Codificación visual multimodal: procesa imágenes para el modelo base Qwen4-35B-A3B, incluyendo documentos, gráficos y figuras matemáticas.
- DocumentVQA: transcripción y comprensión de documentos escaneados o renderizados.
- ChartQA: lectura de valores, tendencias y picos en gráficos.
- MathVista: razonamiento sobre figuras con contenido matemático (por ejemplo, ecuaciones manuscritas o impresas).
- Transcripción literal de ecuaciones e importes (validado con `"42 + 19 = 61"` y con la transcripción del total de un recibo).
- Compatibilidad con Apple Silicon (MLX) y NVIDIA CUDA mediante el runtime LookAtMyQuant.
- Modos de memoria configurables para ajustar el uso de VRAM/RAM según el hardware.
- Soporte de imágenes con distintas relaciones de aspecto (oráculos `square`, `equation`, `portrait`).
- No incluye generación de texto propia: hereda las capacidades del modelo base Qwen4-35B-A3B.

## Casos de uso

- Procesamiento de facturas y recibos: el modelo puede transcribir importes y totales de imágenes de recibos; el modo `stream` permite ejecutarlo en GPUs de 16 GB sin mantener el tower residente.
- Análisis de gráficos financieros: con ChartQA como referencia, se puede preguntar por el valor pico o la tendencia de un gráfico; el nivel 5.5 bpw mantiene una similitud de embedding de 0.9970 frente a BF16.
- Digitalización de documentación técnica: DocumentVQA permite extraer respuestas de documentos escaneados; el nivel 2.5 bpw reduce el espacio a 139,6 MB (6,4× menos que BF16).
- Asistencia educativa en matemáticas: MathVista evalúa el razonamiento sobre figuras con ecuaciones; útil para tutores que reciben fotos de ejercicios resueltos a mano.
- Despliegue en portátiles Apple Silicon: el runtime MLX con `4.0bpw` (223,3 MB) es el valor por defecto en el checkpoint de 14,0 GB, adecuado para sesiones de análisis de imágenes en local.
- Servicios con VRAM limitada: el modo `cpu` permite ejecutar el tower en el host con 0,3–0,5 MB de VRAM transitoria en H100, como fallback cuando no hay GPU disponible.
- Sesiones multi-imagen repetidas: el modo `resident` mantiene los pesos empaquetados (139,5–306,9 MB comprimidos) en dispositivo, con una codificación de 455,4 ms en H100 a 4.0 bpw.

## Benchmarks y rendimiento

Resultados de los niveles de precisión sobre 60 preguntas reservadas (DocumentVQA, ChartQA, MathVista) y 63 imágenes para similitud de embedding, evaluados a través de Qwen4-35B-A3B-LookAtMyQuant-14.0GB:

| Variante | Bits/parámetro | Tamaño (MB) | Compresión vs. BF16 | Cosine medio (63 img) | KL vs. BF16 (nats/tok) | KL DocVQA (nats/tok) | Precisión primera línea (60 p) | Match estricto (60 p) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bf16 | 16,000 | 893,14 | 1,00× | 1,0000 | 0,0000 | 0,0000 | 46/60 (76,7%) | 31/60 (51,7%) |
| 5.5bpw | 5,500 | 307,01 | 2,91× | 0,9970 | 0,0592 | 0,0063 | 47/60 (78,3%) | 32/60 (53,3%) |
| 4.0bpw | 4,000 | 223,28 | 4,00× | 0,9920 | 0,0766 | 0,0190 | 45/60 (75,0%) | 31/60 (51,7%) |
| 2.5bpw | 2,500 | 139,55 | 6,40× | 0,9515 | 0,1250 | 0,0237 | 45/60 (75,0%) | 32/60 (53,3%) |

Rendimiento de codificación por modo de memoria (H100 y Apple M5 Max):

| Modo | Memoria residente tras codificar (MB) | VRAM transitoria pico H100 (MB) | Codificación H100 4.0bpw (ms) | Codificación H100 bf16 (ms) | Codificación M5 Max 4.0bpw (ms) |
|---|---:|---:|---:|---:|---:|
| offload | 0,0 | 920,0–920,6 | 722,6 | 364,2 | 546,6 |
| stream | 0,0 | 65,7–71,6 | 883,8 | 548,4 | 632,9 |
| resident | 139,5–893,1 | 14,7–66,8 | 455,4 | 19,4 | 517,0 |
| cpu | 0,0 | 0,3–0,5 | no disponible | 2.505–4.396 | no disponible |

La verificación de instalación limpia desde el repositorio publicado pasó la transcripción literal de la ecuación en las 13 combinaciones CUDA en H100 (2.5/4.0/5.5/bf16 × offload/stream/resident, más 4.0bpw offload + MTP con 15,54 GB de VRAM pico en el checkpoint de 14,0 GB) y en las 9 combinaciones MLX en Apple M5 Max (2.5/4.0/5.5 bpw × offload/stream/resident).

## Requisitos de hardware

- VRAM del vision tower: 139,5 MB (2.5 bpw), 223,3 MB (4.0 bpw), 307,0 MB (5.5 bpw) o 893,1 MB (BF16) en modo `resident`; 0 MB residentes en `offload`, `stream` y `cpu`.
- VRAM transitoria pico en H100: 920 MB en `offload`, 66–72 MB en `stream`, 15–67 MB en `resident`, 0,3–0,5 MB en `cpu`.
- GPUs recomendadas: H100 para las mediciones publicadas; Apple M5 Max para MLX. No se publican mediciones en RTX 4090, A100 ni otras GPU consumer.
- Cabe en GPU consumer: sí, el tower por sí solo ocupa menos de 1 GB; el modelo base completo (Qwen4-35B-A3B) requiere el presupuesto de memoria del checkpoint LookAtMyQuant correspondiente (3,5–18,6 GB según variante).
- Despliegue: runtime LookAtMyQuant >= 0.7.0 (`pip install --upgrade git+https://github.com/ShinMegamiBoson/lookatmyquant.git`); soporte CUDA mediante el extra `[cuda]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia de codificación: 455–884 ms en H100 según modo y precisión; 517–633 ms en Apple M5 Max a 4.0 bpw; 2.505–4.396 ms en CPU para BF16.
- Throughput de texto: no disponible (depende del checkpoint base).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio es un paquete de cuantización específico del vision tower de Qwen4-35B-A3B y no se han publicado comparaciones con otros codificadores visuales cuantizados.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-vision | 446,6 M (vision tower) | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio solo contiene el vision tower; no es un modelo autónomo y requiere el checkpoint base LookAtMyQuant de Qwen4-35B-A3B para funcionar.
- La licencia no está declarada en el repositorio ni en la model card; no se puede confirmar el uso comercial.
- Solo se declara soporte de inglés (`en`); no hay evidencia de capacidades multilingües en el vision tower.
- Los benchmarks se limitan a 60 preguntas reservadas y 63 imágenes; el tamaño de muestra es reducido y los intervalos de confianza no se publican.
- El nivel 2.5 bpw baja la similitud de embedding a 0,9515 y eleva la KL a 0,1250 nats/token; puede degradar tareas visuales finas no cubiertas por los benchmarks.
- El modo `cpu` tiene latencias de 2,5–4,4 s por codificación en BF16, poco adecuado para producción interactiva.
- No se han publicado mediciones en GPUs consumer (RTX 4090, etc.) ni en A100; el rendimiento en esos entornos es desconocido.
- Riesgo de alucinación inherente al modelo base Qwen4-35B-A3B; la cuantización del tower puede amplificar errores en documentos con baja calidad de imagen.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-10); no hay evidencia de uso en producción ni validación independiente.
- El modelo base Qwen4-35B-A3B no está documentado en la información proporcionada más allá de su tamaño y arquitectura MoE; no se dispone de detalles sobre sesgos, datos de entrenamiento ni RLHF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de evaluación: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
