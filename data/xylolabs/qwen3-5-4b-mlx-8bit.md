# Xylolabs/Qwen3.5-4B-MLX-8bit

## Resumen
Xylolabs/Qwen3.5-4B-MLX-8bit es una cuantización en 8 bits del modelo Qwen/Qwen3.5-4B, preparada por Xylolabs específicamente para ejecutarse en MLX, el framework de Apple para inferencia en sus chips de silicio. El modelo original tiene 4B parámetros y capacidad multimodal de imagen-texto a texto, por lo que esta versión cuantizada conserva tanto la generación de texto como la comprensión de imágenes.

La relevancia de esta ficha radica en que el autor aporta métricas de degradación por cuantización medidas contra una referencia BF16 (KL divergencia y acuerdo top-1 sobre WikiText-2 y un conjunto held-out), lo que permite elegir el nivel de cuantización (3, 4, 6 u 8 bits) con datos objetivos en lugar de estimaciones. La versión 8-bit ocupa 4,61 GB y logra un 97,71% de acuerdo top-1 en WikiText-2 y un 98,19% en held-out, con una divergencia KL de 0,000964 en held-out.

Está orientada a desarrolladores que despliegan el modelo en Apple silicon con una ventana de contexto de 32K, y el repo incluye un drafter MTP para decodificación especulativa en oMLX 0.8.6rc1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; multimodal image-text-to-text) |
| Parametros totales | 4B (según denominación del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | 8-bit (disponibles también variantes 3-bit, 4-bit y 6-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP adicional `model-mtp.safetensors` de 140 MB |
| Tamano del repositorio | 4,6 GB |
| Libreria | mlx (mlx-lm) |
| Pipeline | image-text-to-text |
| Modo de pensamiento | activado por defecto; desactivable mediante `--chat-template-config '{"enable_thinking": false}'` |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.5-4B (si es transformer denso, híbrido u otra variante), ni los datos de entrenamiento, composición del dataset o si hubo RLHF/DPO. Lo que sí se documenta es que el modelo tiene capacidad multimodal de imagen-texto a texto y un modo de razonamiento ("thinking") activado por defecto, con etiquetas think en el scaffold de la model card.

El trabajo propio de Xylolabs consiste en la cuantización a 8 bits para MLX y en la publicación de métricas de fidelidad frente a BF16. Además, el changelog del 2026-12-20 añade un drafter MTP (`model-mtp.safetensors`, 140 MB, 29 tensores `language_model.mtp.*`) para decodificación especulativa en oMLX >= 0.8.6rc1, lo que reduce la latencia en generación secuencial sin cambiar los pesos principales.

## Capacidades
- Generación de texto conversacional multi-turno con contexto de 32K.
- Comprensión de imágenes y texto (pipeline image-text-to-text), apta para consultas sobre imágenes combinadas con instrucciones textuales.
- Modo de razonamiento activado por defecto con etiquetas think; se puede desactivar para respuestas directas y menores costes de latencia.
- Decodificación especulativa mediante drafter MTP opcional en oMLX >= 0.8.6rc1.
- Ejecución nativa en MLX en Apple silicon con `mlx_lm.generate` y `mlx_lm.chat`.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso
- Despliegue local en Mac con Apple silicon: cargar el modelo con `mlx_lm` o `omlx serve` y atender consultas conversacionales con 32K de contexto, aprovechando la cuantización 8-bit para mantener el 97,71% de acuerdo top-1 con una huella de 4,61 GB.
- Asistente multimodal de escritorio: el pipeline image-text-to-text permite construir una aplicación que reciba capturas o fotografías y responda preguntas sobre ellas junto con texto en una misma conversación.
- Extracción y resumen de documentos largos: la ventana de 32K permite procesar contratos, informes o transcripciones completas y generar resúmenes estructurados.
- Integración en flujos de trabajo de desarrollo: ejecutar el modelo en local para tareas de generación y revisión de código dentro de un IDE en Mac, sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: usar las métricas de KL y top-1 del autor (3, 4, 6 y 8 bits) para decidir el compromiso entre tamaño y fidelidad en una pipeline de producción.
- Servicio de inferencia en oMLX con MTP: desplegar el modelo con el drafter `model-mtp.safetensors` en oMLX >= 0.8.6rc1 para reducir la latencia en generación larga o tareas de razonamiento con muchas fases.

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de cuantización frente a referencia BF16 (KL divergencia y acuerdo top-1 sobre WikiText-2 y un conjunto held-out):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,61 GB | 0,001834 | 97,71% | 0,000964 | 98,19% |
| Xylolabs MLX 6-bit | 3,718 GB | 0,002671 | 97,22% | 0,002062 | 97,76% |
| Xylolabs MLX 4-bit | 2,556 GB | 0,036317 | 89,99% | 0,041188 | 90,05% |
| Xylolabs MLX 3-bit | 2,389 GB | 0,095749 | 85,72% | 0,097673 | 85,25% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor incluye un `accuracy-by-size.csv` y un `BENCHMARKS.md` con los datos completos.

## Requisitos de hardware
- VRAM/unified memory estimada para 8-bit: aproximadamente 4,6 GB de pesos; el autor recomienda Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada para esta variante a 32K de contexto.
- GPU recomendadas: el formato MLX está diseñado para Apple silicon (aglutina memoria unificada en M-series y superiores). No se indica soporte en GPUs NVIDIA o AMD en la información disponible.
- Cabe en consumer hardware: sí, en Mac con Apple silicon; no se reporta compatibilidad con GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: `mlx-lm` (mlx_lm.generate y mlx_lm.chat) y `oMLX >= 0.8.6rc1` con soporte de decodificación especulativa MTP.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
La única comparativa publicada en la información disponible es entre variantes de cuantización del propio modelo base:

| Modelo | Parametros | Contexto | Tamano | Licencia | Fidelidad (top-1 WikiText-2) |
|---|---|---|---|---:|---:|
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 32K | 4,61 GB | apache-2.0 | 97,71% |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | 32K | 3,718 GB | apache-2.0 | 97,22% |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 32K | 2,556 GB | apache-2.0 | 89,99% |
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4B | 32K | 2,389 GB | apache-2.0 | 85,72% |

No hay datos en la información disponible que permitan comparar esta cuantización con cuantizaciones GGUF, FP8 u otras propuestas de terceros, ni con modelos de otros proveedores de tamaño similar.

## Limitaciones y advertencias
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación específicos; hay que asumir los propios del modelo base Qwen/Qwen3.5-4B.
- El paquete está ligado a MLX, por lo que no es directamente utilizable en ecosistemas CUDA o en GPUs de terceros sin reconversión.
- El modo de pensamiento activado por defecto incrementa el número de tokens generados y la latencia; conviene desactivarlo (etiquetas think mediante la opción documentada) cuando la aplicación no requiera razonamiento extenso.
- La cuantización introduce degradación medible: frente a BF16, el 8-bit tiene un KL de 0,001834 en WikiText-2. No hay datos de su impacto en tareas de visión o razonamiento, por lo que conviene validarlo en el dominio concreto.
- El drafter MTP requiere oMLX >= 0.8.6rc1; versiones anteriores lo ignoran.
- Aunque la licencia es apache-2.0 (heredada de Qwen/Qwen3.5-4B), conviene revisar `NOTICE` para conocer los cambios introducidos por el autor respecto al modelo original.
- La ventana de 32K es la documentada para esta variante; no se indica si se puede extender sin configuración adicional.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio Xylolabs de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
