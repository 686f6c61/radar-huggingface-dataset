# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8 es una conversión cuantizada a 2 bits en formato MLX de un modelo Qwen4 de 35.000 millones de parámetros totales con arquitectura MoE (35B-A3B), en su variante "Heretic-Uncensored" (abliterated), publicada por el usuario Tyne-kor. El modelo base es Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8, a su vez derivado del Qwen4-35B-A3B oficial de Qwen, y esta build está orientada a inferencia local en Apple Silicon mediante oMLX.

La particularidad técnica es el formato oQ2h de oMLX: no es un 2 bits afín convencional, sino un esquema de códigos trellis con rotaciones Hadamard y búsqueda en GPU por teselas de 16 × 16, que según el autor reduce la divergencia KL frente al modelo original un 61 % respecto a un 2 bits estándar. El modelo conserva el codificador de visión (entrada de imagen) y la cabeza MTP, con un peso estimado de unos 26,8 GB.

Es relevante como ejemplo de cuantización agresiva de un MoE multimodal para hardware de consumo: permite ejecutar un modelo de 35B con visión en Macs con memoria unificada de 64 GB (y, con descarga parcial a SSD, teóricamente en 16-24 GB). Advertencia importante: en el momento de la consulta los archivos de pesos aún no estaban subidos; la conversión estaba en curso y la subida prevista para alrededor del 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con codificador de visión y cabeza MTP |
| Parametros totales | 35.000 millones (según nomenclatura 35B) |
| Parametros activos | 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2h (2 bits trellis, nivel 2, calibración mejorada); existe build de 4 bits en el mismo repositorio de autor |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (oQh v2, formato propio de oMLX); requiere oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B: un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidad visión-lenguaje (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) que oMLX aprovecha para su aceleración Lightning MTP. La variante "Heretic-Uncensored" es una versión abliterated (modificada para eliminar rechazos de contenido), y la build aquí descrita es una cuantización de esa variante, no un entrenamiento nuevo.

La innovación técnica está en la cuantización: oMLX aplica rotaciones Hadamard a la entrada y salida de cada capa y después una búsqueda en GPU que convierte cada tesela de 16 × 16 pesos en el flujo de bits trellis que mejor la reproduce, propagando el error de cada tesela a las siguientes (basado en QTIP y FITQ). Según el autor de oMLX, en la build base de la misma arquitectura la divergencia KL respecto al original fue de 0,525 para oQe (2 bits afín) frente a 0,206 para oQh, un 61 % menos; a oQ4 fue 0,087 frente a 0,067. No hay datos publicados sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO para el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Capacidad multimodal: entrada de imagen y texto (image-text-to-text) mediante el codificador de visión conservado.
- Decodificación acelerada mediante la cabeza MTP integrada (Lightning MTP en oMLX).
- Inferencia local en Apple Silicon a través de oMLX con API compatible con OpenAI (`/v1/chat/completions`).
- Variante uncensored/abliterated: no aplica rechazos de contenido típicos del modelo original.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: análisis de capturas, diagramas o documentos escaneados combinando el codificador de visión con generación de texto, sin salida a la nube, aprovechando la memoria unificada de un Mac de 64 GB.
- Prototipado de aplicaciones de visión-lenguaje en desarrollo: el modelo expone una API compatible con OpenAI vía oMLX, lo que permite sustituir llamadas a APIs externas por inferencia local durante pruebas.
- Investigación sobre cuantización extrema: comparar la calidad de oQ2h frente a 2 bits afín y 4 bits en un MoE multimodal real, usando la divergencia KL y evaluaciones propias como métricas.
- Generación de contenido sin filtros en inglés y coreano: redacción creativa o análisis de temas sensibles donde los rechazos del modelo alineado resultan un obstáculo, con la advertencia de revisión humana.
- Evaluación de despliegue con descarga a SSD: probar configuraciones de SSD N-gram Offload y offload de expertos para ejecutar un 35B en Macs de 16-24 GB de RAM, midiendo el impacto en latencia.
- Estudios de eficiencia MoE: con 3B parámetros activos, el modelo sirve para medir throughput y latencia de un MoE grande en hardware de consumo frente a modelos densos de tamaño similar.
- Traducción y asistencia bilingüe inglés-coreano en entornos sin conexión, aprovechando los dos idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de calidad es la divergencia KL frente al modelo original medida por el autor de oMLX en la build base de la misma arquitectura (0,206 para oQ2h frente a 0,525 para oQe a 2 bits), no medida sobre esta build concreta.

## Requisitos de hardware

- VRAM/memoria: pesos estimados en unos 26,8 GB según oMLX. Cifras publicadas para la build base de la misma arquitectura: 27,4 GB en RAM del sistema con la tabla n-gram en RAM (13,2 GB de modelo de lenguaje + 12,8 GB de n-gram + 0,9 GB de visión + 0,5 GB de MTP) y 14,6 GB con SSD N-gram Offload activado. La caché KV y los buffers de ejecución se suman aparte.
- Hardware objetivo: Apple Silicon con macOS 15 o superior y oMLX 0.8.6rc2 o superior. El autor usó un Mac mini M4 Pro de 64 GB para la conversión (la búsqueda trellis de esta build tardó unas 21 horas; la build oQ4e de 4 bits, unos 35 minutos).
- Macs de 16/24 GB: no probado. Según estimaciones del autor basadas en la documentación de oMLX, los expertos enrutados (≈10,6 GB) y la tabla n-gram (12,8 GB) pueden residir en SSD, mientras atención, expertos compartidos, embeddings, visión y MTP (≈4,0 GB) permanecen en RAM. El offload de expertos oQh para Qwen4 no estaba disponible en oMLX 0.8.6rc2 (el soporte se fusionó el 14 de diciembre de 2026).
- GPU NVIDIA/AMD: no aplica; el formato oQh es propio de oMLX y la documentación de oMLX indica que mlx-lm y mlx-vlm no lo soportan. Splash 1.8.2 ha anunciado soporte para checkpoints oQh v2 de Qwen4, sin verificar por el autor.
- Opciones de despliegue: oMLX (servidor con API compatible con OpenAI), con ajustes opcionales de Trust remote code, SSD N-gram Offload y MoE Expert Offload + Fit to memory.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8 | 35B totales / 3B activos | no disponible | oQ2h (2 bits trellis) | Apache 2.0 | Archivos no subidos en el momento de la consulta |
| Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8 | 35B totales / 3B activos | no disponible | 4 bits MLX (oQ4e) | Apache 2.0 | Disponible según la model card |
| Jundot/Qwen4-35B-A3B-oQ2h-mtp | 35B totales / 3B activos | no disponible | oQ2h (2 bits trellis) | no disponible | Disponible; build de referencia del mismo formato |
| Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8 | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Modelo base de esta cuantización |

## Limitaciones y advertencias

- Los archivos de pesos no estaban subidos en el momento de la consulta; el repositorio solo contenía la guía de uso, con subida prevista alrededor del 17 de diciembre de 2026.
- La cuantización a 2 bits, aunque sea trellis, introduce pérdida de calidad respecto al BF16; la divergencia KL de 0,206 corresponde a la build base de la misma arquitectura, no a esta build.
- El formato oQh es propietario de oMLX: no funciona con mlx-lm ni mlx-vlm, y el soporte en Splash 1.8.2 está anunciado pero no verificado por el autor.
- Requiere activar Trust remote code para cargar el tokenizador propio de Qwen4 (`tokenization_qwen4.py`), lo que implica ejecutar código del repositorio.
- El offload de expertos oQh para Qwen4 no está disponible en oMLX 0.8.6rc2; el funcionamiento en Macs de 16/24 GB es teórico y no probado.
- Modelo abliterated/uncensored: no aplica los rechazos de seguridad del modelo original, por lo que puede generar contenido sensible; se recomienda supervisión y filtros propios en producción.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está documentado.
- Sin datos de sesgos, tasa de alucinación, contexto máximo ni benchmarks publicados.
- La licencia Apache 2.0 se hereda del Qwen4-35B-A3B original; conviene verificar las condiciones del modelo base antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-2bit-MLX-Dn8
- Modelo base BF16: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Build de 4 bits MLX: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8
- Build de referencia oQ2h: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2h-mtp
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx
