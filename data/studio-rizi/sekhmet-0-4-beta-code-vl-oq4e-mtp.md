# studio-rizi/Sekhmet-0.4-beta-Code-VL-oQ4e-mtp

## Resumen

Sekhmet-0.4-beta-Code-VL-oQ4e-mtp es una version cuantizada en 4 bits del modelo Sekhmet-0.4-beta-Code-VL, una variante especializada en generacion de codigo con soporte de vision (image-text-to-text) y cabeza MTP (multi-token prediction) desarrollada por ragilispec y cuantizada por studio-rizi para el ecosistema MLX/oMLX de Apple Silicon. El modelo parte de Sekhmet-0.3-beta-Code-VL-MTP-BF16 (pesos BF16) y aplica la cuantizacion oQ4e (Enhanced Quantization de 4 bits con calibracion imatrix), reduciendo el tamano de 19,3 GB a 6,1 GB (factor 3,2x) sin eliminar ni el encoder de vision ni la cabeza MTP.

La relevancia de esta version radica en que permite ejecutar inferencia local en equipos con memoria unificada moderada (Mac con 16-32 GB) manteniendo capacidades multimodales y la aceleracion por decodificacion especulativa de la cabeza MTP. El modelo hereda la arquitectura Qwen 3.5 y el respaldo de ornith-ai/Ornith-1.5-9B (licencia MIT), y esta orientado a tareas de generacion y analisis de codigo junto con comprension de imagenes en ingles y japones.

Al ser una version beta (0.4-beta) con cero descargas y cero likes en el momento de la consulta, debe tratarse como un artefacto experimental orientado a pruebas y evaluacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con cabeza MTP; familia Qwen 3.5 |
| Parametros totales | No disponible (el ID del modelo sugiere ~9B, sin confirmar; el repo tiene 6,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (oQ4 Enhanced: bits=4, affine, group_size=64; per-layer 5bit/6bit/8bit); pesos no cuantizados en BF16 |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | MIT (con aviso adicional ornith-openfrontier-beta-notice; revisar condiciones upstream antes de uso comercial) |
| Formato de pesos | Safetensors MLX (2 shards + model.safetensors.index.json); incluye oq_imatrix_report.json |

Detalles adicionales de cuantizacion: 132 entradas de configuracion per-layer (120 capas a 5 bits, 10 a 6 bits, 2 a 8 bits), 29 tensores mtp.* preservados, Vision Encoder preservado, pese efectivo aproximado de 5,39 bpw.

## Arquitectura y entrenamiento

La arquitectura combina un modelo transformer de la familia Qwen 3.5 con un encoder de vision y una cabeza de multi-token prediction (MTP) que habilita decodificacion especulativa. La cuantizacion oQ4e realizada por studio-rizi se ejecuta con oMLX v0.8.9 aplicando Enhanced Quantization: imatrix calibrado con 128 muestras de 512 secuencias mas ajuste de codigo oQe. Se preserva explicitamente el Vision Encoder (opcion "Text Only" desactivada) y los 29 tensores de la cabeza MTP, de modo que las capacidades multimodales y la aceleracion por MTP sobreviven al proceso de compresion.

Los pesos de partida (BF16) se reconstruyeron con la receta oficial del autor: `0.3-beta-Code-VL-MTP-BF16 + 0.50×RC344 + 0.25×RC356`. El autor verifica que la diferencia frente al GGUF Q8_0 publico tiene un rel_rmse mediano de 0,552%, equivalente al ruido tipico de la cuantizacion Q8_0. No se dispone de informacion sobre datos de entrenamiento (corpus, numero de tokens, composicion), fases de RLHF/DPO ni resultados de benchmarks.

## Capacidades

- Generacion de texto y codigo en ingles y japones.
- Comprension de imagenes mediante encoder de vision (pipeline image-text-to-text): descripcion de imagenes, analisis de capturas de pantalla o diagramas.
- Razonamiento de codigo asistido por contexto visual (por ejemplo, interpretar capturas de errores o UI).
- Decodificacion acelerada mediante cabeza MTP (multi-token prediction) para generar varios tokens por paso.
- Uso conversacional multi-turno (tag "conversational").
- No se dispone de informacion fiable sobre tool calling, function calling, soporte de agentes o modos de razonamiento explicito (etiquetas think).

## Casos de uso

- Analisis de capturas de pantalla de errores: el modelo recibe una imagen con una traza de error o terminal y devuelve una explicacion y una correccion de codigo, aprovechando el encoder de vision y la especializacion en codigo.
- Documentacion automatica de interfaces: a partir de capturas de una UI, generar descripciones textuales o sugerencias de etiquetas accesibles en ingles o japones.
- Asistencia local de codigo en macOS: al ejecutarse en MLX con 6,1 GB, se integra en flujos de desarrollo en Apple Silicon sin depender de la nube.
- Prototipado de asistentes conversacionales bilingues en/ja que acepten imagenes como entrada.
- Generacion acelerada en local para pruebas de decoding especulativo: con la cabeza MTP activa, experimentar con tecnicas de decodificacion especulativa en entornos oMLX.
- Evaluacion comparativa de cuantizaciones: comparar oQ4e frente a Q8_0 usando el informe oq_imatrix_report.json para medir el impacto de la cuantizacion.
- Investigacion de cuantizacion multimodal: caso de estudio para investigadores que analizan como afecta la cuantizacion 4-bit a modelos con vision y MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 6,1 GB en cuantizacion oQ4e (repo 6,5 GB). Adecuado para Mac con 16 GB o mas de memoria unificada.
- GPUs recomendadas: orientado a Apple Silicon (M-series) mediante MLX; no hay datos de rendimiento en A100/H100/RTX.
- Compatibilidad consumer: si cabe en Mac de gama media/alta con 16 GB+; no disponible para CUDA.
- Opciones de despliegue: mlx-vlm, oMLX v0.8.9+, y carga directa como safetensors MLX en 2 shards.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Vision | MTP | Licencia | Notas |
|---|---|---|---|---|---|
| Sekhmet-0.4-beta-Code-VL-oQ4e-mtp | 6,1 GB (aprox.) | Si | Si | MIT | Version cuantizada MLX |
| Sekhmet-0.3-beta-Code-VL-MTP-BF16 | 19,3 GB | Si | Si | MIT | Modelo base BF16 |
| Ornith-1.5-9B | ~9B (aprox.) | No disponible | No disponible | MIT | Base arquitectonica |
| Ornith-1.5-9B-online-bf16 | no disponible | no disponible | no disponible | MIT | no disponible |

La comparativa detallada con alternativas publicas (Qwen3.5 original u otros modelos code-VL de 7-9B) no esta disponible en los datos proporcionados.

## Limitaciones y advertencias

- Modelo beta (0.4-beta) con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- Solo idiomas en/ja; no hay cobertura oficial en castellano.
- Cuantizacion 4-bit con per-layer 5b/6b/8b: puede degradar precision en tareas sensibles; el autor reporta rel_rmse 0,552% frente a Q8_0, pero no hay evaluacion de tareas completas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado; tipico de modelos de ~9B.
- Licencia MIT, pero incluye aviso ornith-openfrontier-beta-notice que requiere revisar condiciones upstream antes de uso comercial o redistribucion.
- Sin datos de longitud de contexto, lo que limita planificar aplicaciones con contexto largo.
- Dependencia del ecosistema MLX/oMLX: no portatil a entornos CUDA sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/studio-rizi/Sekhmet-0.4-beta-Code-VL-oQ4e-mtp
- Modelo base: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16
- Licencia: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF/blob/main/LICENSE
- Base arquitectonica: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
