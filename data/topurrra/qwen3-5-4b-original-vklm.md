# Topurrra/Qwen3.5-4B-Original-VKLM

## Resumen

Qwen3.5-4B-Original-VKLM es un conjunto de conversiones cuantizadas del modelo base Qwen/Qwen3.5-4B, publicadas por el usuario Topurrra en formato propietario `.vklm` para el motor de inferencia vkllm. El modelo base es un transformer de 4.000 millones de parámetros desarrollado por Alibaba Qwen, y esta conversión lo empaqueta en tres niveles de precisión (3, 4 y 8 bits) para ejecutarse localmente sobre CPU y GPU compatibles con Vulkan (NVIDIA, AMD e Intel).

El problema que resuelve es la ejecución local de un LLM de 4B en hardware heterogéneo sin depender de CUDA ni de toolchains específicos de fabricante, gracias al backend Vulkan. Los tres ficheros incluyen los pesos de MTP (multi-token prediction) y de visión, lo que indica que el modelo base es multimodal y con decodificación especulativa nativa.

La relevancia actual es acotada: el repositorio tiene 0 descargas y 0 likes, la librería vkllm es un proyecto comunitario (versión 1.9.0-rc.1), y la model card admite explícitamente que no se ha comparado la calidad ni la velocidad entre los tres builds. Es una conversión de nicho para usuarios concretos de vkllm, no un lanzamiento de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B); incluye pesos de MTP y visión |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit (Q3), 4-bit (Q4), 8-bit (Q8) en formato `.vklm`; los ficheros v2 contienen 738 tensores con pesos F16 y F32; Q4 y Q8 usan cabecera `QWEN4PC1` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vklm` (formato propietario de vkllm), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión, no a un entrenamiento nuevo. El modelo base es Qwen/Qwen3.5-4B, un transformer de 4B parámetros de la familia Qwen 3.5. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esa información pertenece a la ficha del modelo original.

La innovación técnica de esta publicación es el empaquetado: cada fichero `.vklm` v2 contiene 738 tensores, mezcla pesos cuantizados a 3, 4 u 8 bits con tensores en F16 y F32, e incluye tanto los pesos de MTP (multi-token prediction, decodificación especulativa) como los de visión. El motor vkllm ejecuta la inferencia sobre Vulkan, lo que permite usar GPU NVIDIA, AMD e Intel además de CPU. La model card advierte de que no se ha medido ni comparado la calidad de salida ni la velocidad entre Q3, Q4 y Q8, y que la revisión exacta del modelo base utilizada no quedó registrada.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Capacidades de visión: los tres ficheros incluyen los pesos del encoder visual del modelo base.
- Decodificación especulativa mediante MTP (multi-token prediction), incluida en los pesos.
- Ejecución local en CPU y en GPU NVIDIA, AMD e Intel a través de Vulkan.
- Tres niveles de precisión intercambiables (Q3, Q4, Q8) según memoria disponible.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no documentadas en esta model card (dependen del modelo base Qwen3.5-4B, cuya ficha no se incluye aquí).

## Casos de uso

- Inferencia local en equipos sin CUDA: el modelo puede ejecutarse en GPU AMD o Intel mediante Vulkan, escenario donde la mayoría de stacks (vLLM, TGI) no funcionan, usando vkllm con el fichero Q4 (3,13 GB).
- Prototipado en portátiles con GPU integrada: el build Q3 (2,59 GB) permite cargar un modelo de 4B en equipos con poca VRAM o memoria compartida, dejando margen para contexto y buffers.
- Despliegue en CPU-only: con `--gpu 0` el motor fuerza modo CPU, útil para servidores sin GPU o para pruebas de integración en CI.
- Aplicaciones de visión en local: al incluir los pesos de visión, el modelo puede procesar imágenes junto con texto en entornos de escritorio sin conexión.
- Evaluación de cuantizaciones: el repositorio sirve para comparar en primera persona el impacto de Q3, Q4 y Q8 sobre la misma base, aunque el autor no haya publicado esa comparativa.
- Integración en pipelines de escritorio Windows/Linux: el binario precompilado (vkllm-windows-x64.exe, vkllm-linux-x64) y el flag `--auto` permiten arrancar un chat interactivo con un solo comando, adecuado para herramientas de escritorio que necesiten un LLM embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la velocidad y la calidad de salida no se han comparado entre los builds Q3, Q4 y Q8.

## Requisitos de hardware

- VRAM estimada: Q3 requiere unos 2,59 GB de pesos; Q4 unos 3,13 GB; Q8 unos 5,29 GB. La model card advierte de que hay que reservar memoria adicional para el contexto, los buffers de trabajo y el driver de GPU.
- GPU recomendadas: cualquier GPU con soporte Vulkan de NVIDIA, AMD o Intel; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- GPU de consumo: los tres builds caben en GPUs de consumo con 6-8 GB de VRAM (Q4 y Q3 con margen amplio, Q8 más ajustado), aunque no hay lista oficial de GPUs verificadas.
- Despliegue: exclusivamente mediante vkllm (versión 1.9.0-rc.1, binarios Windows x64 y Linux x64; hay builds ARM64 en GitHub Releases). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.vklm` es propietario.
- Latencia y throughput: no disponibles. El autor no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Original-VKLM (esta ficha) | 4B | No disponible | `.vklm` (vkllm) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | safetensors (presumible) | Apache 2.0 | Hugging Face, oficial |
| Qwen3.5-4B-VKLM (versión Heretic) | 4B | No disponible | `.vklm` (vkllm) | Apache 2.0 | Hugging Face, repo separado del mismo autor |
| Otras cuantizaciones GGUF de Qwen3.5-4B (Q3/Q4/Q8) | 4B | No disponible | GGUF | Apache 2.0 | No verificado en la información disponible |

La comparativa relevante es con el modelo base (misma arquitectura, sin cuantizar, formato estándar) y con la variante Heretic del mismo autor, que según la model card tiene su propio repositorio. Frente a cuantizaciones GGUF de la comunidad, la diferencia es el motor de ejecución: vkllm usa Vulkan en lugar de CUDA/CPU, a costa de un formato propietario y un ecosistema mucho menor.

## Limitaciones y advertencias

- Formato propietario `.vklm`: solo se ejecuta con vkllm; no es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- Ecosistema inmaduro: vkllm está en versión 1.9.0-rc.1 (release candidate) y el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- Sin benchmarks: no hay datos de calidad ni velocidad para Q3, Q4 u Q8; el autor no ha comparado los builds.
- Revisión del modelo base no registrada: la model card admite que no se anotó la revisión exacta de Qwen/Qwen3.5-4B usada, lo que dificulta la reproducibilidad.
- Riesgo de alucinación: inherente a un LLM de 4B; no hay evaluación publicada en esta ficha.
- Sesgos e idiomas: la model card no documenta idiomas soportados ni sesgos conocidos; hay que consultar la ficha del modelo base.
- Memoria: los tamaños de fichero no incluyen contexto ni buffers; en equipos con VRAM justa puede haber fallos de asignación.
- Licencia Apache 2.0: permite uso comercial, pero la atribución al modelo base Qwen y el cumplimiento de su licencia son responsabilidad del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Topurrra/Qwen3.5-4B-Original-VKLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión Heretic (repo separado): https://huggingface.co/Topurrra/Qwen3.5-4B-VKLM
- Motor vkllm (código fuente): https://github.com/Topurrra/vkllm
- Release vkllm 1.9.0-rc.1: https://github.com/Topurrra/vkllm/releases/tag/v1.9.0-rc.1
- Binario Windows x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-windows-x64.exe
- Binario Linux x64: https://github.com/Topurrra/vkllm/releases/download/v1.9.0-rc.1/vkllm-linux-x64
