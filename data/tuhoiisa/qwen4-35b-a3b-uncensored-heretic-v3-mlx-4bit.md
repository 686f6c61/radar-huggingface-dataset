# tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit

## Resumen

`tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit` es una cuantización de 4 bits en formato MLX del modelo MoE `Qwen4-35B-A3B-Uncensored-Heretic-v3`, publicado por el usuario tuhoiisa el 23 de diciembre de 2026. El modelo deriva de la familia Qwen4, con arquitectura MoE y nomenclatura 35B-A3B (35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, según la convención de nombres del autor). La variante "Uncensored-Heretic" indica que el modelo base ha sido modificado mediante técnicas de abliteration o decensoring para eliminar las restricciones de contenido de la versión original.

El paquete está orientado específicamente a Apple Silicon mediante el framework MLX, lo que permite ejecutar un modelo de este tamaño en equipos con memoria unificada (Mac Studio, MacBook Pro con chip M-series). El repositorio ocupa 32,2 GB, coherente con pesos cuantizados a 4 bits. La licencia es Apache 2.0 y los idiomas declarados son inglés y japonés.

Es relevante ahora porque ofrece una alternativa ejecutable localmente en hardware de Apple para usuarios que necesitan un modelo de lenguaje sin las restricciones de seguridad del original, aunque la información pública sobre el modelo es mínima (0 descargas, 0 likes, sin benchmarks).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) |
| Parametros totales | 35B (según nombre del modelo, no verificado) |
| Parametros activos | ~3B (A3B, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Se trata de un modelo de arquitectura Mixture of Experts (MoE) perteneciente a la familia Qwen4, con una configuración nominal de 35B parámetros totales y aproximadamente 3B activos por token. La cuantización a 4 bits en formato MLX ha sido realizada por tuhoiisa sobre el modelo base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`. No se dispone de información sobre el proceso de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante "Uncensored-Heretic" sugiere que el modelo base fue sometido a técnicas de abliteration (eliminación de direcciones de rechazo en los pesos) o decensoring, pero no se aportan detalles técnicos del proceso.

## Capacidades

- Generación de texto y conversación multi-turno
- Razonamiento y matemáticas (presumible, no verificado con benchmarks)
- Generación de código (presumible, no verificado)
- Capacidad multilingüe limitada a inglés y japonés
- Contenido sin restricciones de seguridad (por diseño de la variante "uncensored")
- No se declara soporte explícito de tool calling, function calling, agentes o thinking mode

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué ocurre cuando se eliminan las direcciones de rechazo en un MoE, comparando sus respuestas con la versión original de Qwen4.
- Generación creativa sin filtros en inglés y japonés: escritura de ficción, guiones o diálogos en japonés donde los modelos censurados suelen negarse.
- Prototipado local en Apple Silicon: desarrolladores en Mac con memoria unificada pueden ejecutar un MoE de 35B sin GPU dedicada, usando MLX para experimentos rápidos.
- Traducción inglés-japonés en entornos aislados: el modelo puede operar offline en Mac para tareas de traducción sin enviar datos a la nube.
- Análisis de contenido sensible en investigación: clasificación o generación de datos para estudios de contenido extremo sin las negativas habituales de los modelos alineados.
- Evaluación de cuantizaciones: sirve como referencia para comparar la degradación de calidad entre formatos 4-bit MLX, GGUF y safetensors originales.
- Despliegue en educación e investigación académica: con licencia Apache 2.0, puede usarse en cursos y proyectos sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 4-bit: el repositorio ocupa 32,2 GB, por lo que se necesita memoria unificada disponible del orden de 32-40 GB para cargar los pesos y el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac Studio, MacBook Pro M-series con 32 GB o más de RAM unificada). No aplica a GPU NVIDIA o AMD porque el formato MLX es específico de Apple.
- No cabe en GPUs consumer de 24 GB (RTX 4090) en este formato; en Huffman/GGUF 4-bit podría necesitar aún más memoria al no ser MLX.
- Opciones de despliegue: MLX (framework nativo de Apple Silicon), `mlx-lm`, integration con LM Studio o `mlx_lm.server`. No funciona con vLLM, llama.cpp ni TGI en su formato actual.
- Latencia y throughput: no disponibles. Depende del chip M-series (M1/M2/M3/M4) y del ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit | 35B (A3B, no verificado) | no disponible | Apache 2.0 | MLX 4-bit | Hugging Face |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 (base) | 35B (A3B, no verificado) | no disponible | no disponible | safetensors | Hugging Face |
| Qwen4-35B-A3B (modelo oficial, presumible) | 35B (A3B) | no disponible | no disponible | safetensors | no disponible |
| Modelos MoE similares con abliteration (p. ej., versiones uncensored de DeepSeek/Llama) | variable | variable | variable | GGUF/MLX | Hugging Face |

La comparativa se limita a nivel estructural porque no hay datos verificables de rendimiento ni contexto para este modelo concreto.

## Limitaciones y advertencias

- El modelo ha sido modificado mediante abliteration/decensoring: puede generar contenido dañino, ilegal o inexacto sin negarse, por lo que requiere filtros adicionales si se despliega en producción.
- No hay benchmarks publicados; se desconoce la precisión en tareas estándar (MMLU, HumanEval, GSM8K) y su comparación con el modelo original.
- Solo soporta inglés y japonés; no se declara soporte para castellano.
- Formato MLX: no es portable a GPU NVIDIA/AMD ni a servidores Linux estándar; limita el despliegue a Apple Silicon.
- La cuantización a 4 bits introduce degradación de calidad que no se ha cuantificado.
- No se declara soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines agenticos.
- Sin información sobre sesgos, longitud de contexto real ni número de tokens de entrenamiento.
- Con 0 descargas y 0 likes, no existe evidencia empírica de la comunidad sobre su funcionamiento.
- La licencia Apache 2.0 permitiría uso comercial, pero la naturaleza "uncensored" puede incumplir políticas de contenido de proveedores o plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-4bit
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
