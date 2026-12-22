# nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound v2.0, publicada por nokeep labs (usuario nokeepai) el 7 de diciembre de 2026 y actualizada el 21 de diciembre del mismo año. Se trata de una variante "uncensored" o de baja tasa de rechazo del modelo base Qwen4-35B-A3B, obtenida mediante un pipeline propietario de edición de pesos y post-entrenamiento de alineación que, según el autor, elimina las negativas de seguridad en capas sin degradar el rendimiento en código, herramientas, visión ni MTP.

La arquitectura es un transformer MoE (mixture of experts) con 35B parámetros totales y 3B activos por token, según la nomenclatura del identificador. El modelo es multimodal (pipeline image-text-to-text), con procesador `Qwen4Processor` intacto y soporte de vídeo por la presencia de `video_preprocessor_config.json`. La cuantización MLX-8bit ocupa 56,67 GiB y está pensada para Macs con Apple Silicon y 96 GB o más de memoria unificada.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa de inferencia local en hardware Apple para un modelo MoE multimodal grande; por otro, su carácter "unbound" (sin rechazos de seguridad) lo hace relevante para investigadores que estudian comportamiento de modelos sin alineación restrictiva, aunque implica riesgos importantes en producción que se detallan más abajo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con MTP (multi-token prediction) |
| Parámetros totales | 35B (según identificador; recuento no verificado) |
| Parámetros activos | 3B (según identificador; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX 8-bit (esta versión); el modelo base se publica en otros formatos, entre ellos BF16 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe; verificación en vivo en inglés, alemán y ruso |
| Licencia | Apache-2.0 con fichero NOTICE |
| Formato de pesos | Safetensors (12 shards + `model-mtp.safetensors`), librería MLX |
| Tamaño del repositorio | 281,2 GB en total; pesos MLX-8bit verificados: 56,67 GiB (29 ficheros) |
| Pipeline | image-text-to-text |
| Versión | v2.0 (revisión `v2.0`) |
| Descargas / likes | 3.822 descargas, 5 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos, capacidad multimodal (texto e imagen, con soporte de vídeo por la configuración del preprocesador) y un módulo MTP (multi-token prediction) separado en `model-mtp.safetensors`, lo que sugiere soporte de decodificación especulativa o predicción de múltiples tokens. El procesador multimodal `Qwen4Processor` se mantiene intacto en la conversión MLX.

Según la model card, nokeep labs reconstruyó el modelo desde los pesos BF16 de `Qwen/Qwen4-35B-A3B` mediante un pipeline propietario de edición de pesos y post-entrenamiento de alineación orientado a reducir rechazos ("low-refusal compliance"). Los algoritmos de edición de pesos, las recetas de entrenamiento, el código y los datasets propietarios no se han publicado; solo se liberan los pesos completos en nueve formatos y las evidencias de evaluación. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La verificación en vivo con `mlx-vlm` fue satisfactoria en 3 de 3 pruebas (inglés, alemán, ruso) y el repositorio incluye sumas SHA-256 de los 29 ficheros verificados.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas (verificado en inglés, alemán y ruso).
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text) y soporte de vídeo por configuración del preprocesador.
- Generación de código y capacidades de programación, según la model card ("intact coding/tool/vision/MTP performance").
- Soporte de tool calling / function calling, mencionado explícitamente como capacidad preservada.
- Capacidad de predicción multi-token (MTP) mediante el módulo `model-mtp.safetensors`.
- Comportamiento de baja tasa de rechazo ("unbound"): responde directamente a prompts sensibles o dañinos sin negativas de seguridad en capas.
- Multilingüe según las etiquetas del repositorio (en, zh, multilingual); no se detalla la lista completa de idiomas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin capas de rechazo, comparando sus respuestas con las del Qwen4-35B-A3B original en experimentos controlados de red-teaming y evaluación de jailbreaks.
- Inferencia local en Mac con Apple Silicon: con 56,67 GiB en MLX-8bit, encaja en equipos con 96 GB o más de memoria unificada, lo que permite ejecutar un MoE multimodal de 35B sin GPU dedicada mediante `mlx-vlm`.
- Asistentes de visión por computador en local: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas o documentos escaneados y responder preguntas sobre ellas sin enviar datos a la nube.
- Generación y revisión de código en entornos aislados: las capacidades de código y tool calling preservadas permiten integrarlo en pipelines internos de CI/CD o asistentes de programación en máquinas sin conexión.
- Análisis de vídeo o secuencias de imagen: la presencia de `video_preprocessor_config.json` habilita tareas de resumen o descripción de vídeo en local, útil en flujos de catalogación de archivos multimedia.
- Evaluación comparativa de cuantizaciones: al existir versiones BF16 y MLX-8bit del mismo modelo, sirve para medir la degradación de calidad introducida por la cuantización 8-bit en tareas de razonamiento, código y visión.
- Procesamiento multilingüe en local: con soporte verificado en inglés, alemán y ruso, es adecuado para traducción o atención al cliente interna en varios idiomas sin depender de APIs externas.

## Benchmarks y rendimiento

La model card de esta versión MLX-8bit no incluye tablas de benchmarks propias; remite a la model card del modelo BF16 principal (`nokeepai/Qwen4-35B-A3B-Unbound`), donde se mencionan 16 benchmarks BF16 emparejados, tablas de chat en 10 idiomas y un desglose por categorías de `unboundBench v3`. Esos datos no están incluidos en la información disponible para esta ficha.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 56,67 GiB de pesos verificados en MLX-8bit; el autor recomienda Macs con 96 GB o más de memoria unificada para dejar margen a KV cache y overhead de `mlx-vlm`.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada de 96 GB o más (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max o Ultra de 96-128 GB). No está pensado para GPUs NVIDIA/AMD: la librería es MLX.
- ¿Cabe en consumer GPU? No en GPUs de consumo con 24 GB o menos; requiere hardware Apple Silicon con memoria unificada alta.
- Opciones de despliegue: `mlx-vlm` (verificado en vivo con `mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Descarga: el repositorio ocupa 281,2 GB en total, aunque los pesos MLX-8bit verificados son 56,67 GiB repartidos en 12 shards safetensors más `model-mtp.safetensors` (870,4 MiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-8bit (este) | 35B totales / 3B activos (no verificado) | No disponible | MLX 8-bit, safetensors | Apache-2.0 + NOTICE | Variante sin rechazos, solo Apple Silicon |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos (no verificado) | No disponible | BF16, safetensors | Apache-2.0 + NOTICE | Modelo base del que deriva esta cuantización |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos (no verificado) | No disponible | No disponible | No disponible | Modelo de referencia con alineación de seguridad estándar |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas; la única diferencia documentada es el comportamiento de rechazo y el formato de cuantización.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: la model card advierte explícitamente de que responde a prompts sensibles o dañinos sin negativas de seguridad en capas. Es imprescindible añadir moderación y comprobaciones de aprobación independientes antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad; como cualquier LLM, puede generar contenido incorrecto con aparente seguridad.
- Licencia Apache-2.0 con obligación de conservar el fichero NOTICE (§4(d)); para APIs alojadas el autor solicita, sin obligar, atribución a "Qwen4-35B-A3B-Unbound v2.0 by nokeep (https://nokeep.ai)".
- Restricción de plataforma: el formato MLX-8bit solo es ejecutable en Apple Silicon con `mlx-vlm`; no es portable a CUDA ni a otros runtimes sin reconversión.
- Memoria elevada: 56,67 GiB de pesos exigen equipos con 96 GB o más de memoria unificada; no cabe en Macs de 64 GB o menos.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin verificar el `config.json`.
- Recuento de parámetros no verificado: el tamaño de 35B/3B proviene del identificador y no ha sido comprobado; no se deben inferir requisitos de VRAM a partir de él.
- Idiomas: aunque se etiqueta como multilingüe, solo hay verificación en vivo en inglés, alemán y ruso; el rendimiento en otros idiomas no está documentado.
- Origen opaco: los algoritmos de edición de pesos y los datasets de alineación son propietarios y no se han publicado, lo que dificulta auditar cómo se eliminaron los rechazos.
- Sesgos: no se documentan sesgos conocidos; la ausencia de capas de rechazo puede amplificar sesgos y contenido dañino en producción.

## Enlaces

- Repositorio Hugging Face (esta versión): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor (nokeep labs): https://nokeep.ai/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checksums SHA-256: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit/blob/main/SHA256SUMS.txt
