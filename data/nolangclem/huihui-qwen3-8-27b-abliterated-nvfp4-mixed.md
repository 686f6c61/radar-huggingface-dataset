# nolangclem/Huihui-Qwen3.8-27B-abliterated-NVFP4-mixed

## Resumen

Huihui-Qwen3.8-27B-abliterated-NVFP4-mixed es una versión cuantizada y "abliterated" del modelo Qwen3.8-27B de Alibaba Qwen. El autor de la cuantización es nolangclem, mientras que la abliteración (eliminación de rechazos) proviene del trabajo previo de huihui-ai sobre el modelo base. El modelo se distribuye con licencia Apache 2.0 y pipeline image-text-to-text, lo que indica capacidades multimodales heredadas del modelo original.

La abliteración se ha aplicado únicamente sobre las capas 18 a 51, dejando las 15 primeras capas intactas y sin modificar los módulos MTP (multi-token prediction) ni el codificador visual. El objetivo es eliminar los mecanismos de rechazo del modelo conservando al máximo el rendimiento original. La cuantización NVFP4-mixed reduce el peso del repositorio a 21,9 GB frente a los aproximadamente 36 GB que ocuparía en bfloat16.

Este modelo es relevante para desarrolladores que necesitan un modelo multimodal sin restricciones de contenido y con requisitos de memoria reducidos, aunque su naturaleza de proof-of-concept y su escasa adopción (16 descargas) aconsejan precaución en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.8-27B |
| Parametros totales | 18.164.649.200 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 mixed, 8-bit (modelopt) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal que procesa entradas de imagen y texto. Sobre él se aplicó abliteration, una técnica que identifica y suprime las direcciones de activación asociadas a comportamientos de rechazo, en este caso limitada a las capas 18-51 para preservar el rendimiento de las capas iniciales. Los módulos MTP y el codificador visual no fueron modificados.

La cuantización NVFP4-mixed se realizó con NVIDIA ModelOpt en formato de 8 bits, combinando precisión FP4 en determinados componentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, heredado de la familia Qwen3.
- Capacidades de código y matemáticas propias del modelo base (no verificadas en esta versión).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Multilingüismo: no disponible.
- Comportamiento sin rechazos (uncensored) gracias a la abliteración.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo para analizar sesgos y respuestas ante prompts sensibles en entornos controlados.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde los filtros del modelo base limitarían la salida.
- Prototipado multimodal en local: al ocupar 21,9 GB en NVFP4, puede desplegarse en GPUs de consumo alto para experimentar con entradas de imagen y texto.
- Evaluación de técnicas de abliteration: sirve como referencia para comparar el impacto de ablacionar solo capas profundas frente a ablacionar todas las capas.
- Despliegue con Ollama: el autor publica una variante en Ollama (huihui_ai/Qwen3.8-abliterated), lo que facilita pruebas rápidas en estaciones de trabajo.
- Fine-tuning sobre modelo abliterado: base para ajustes específicos de dominio donde se requiera un modelo permisivo, aunque con cautela por su naturaleza de proof-of-concept.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GB para los pesos en NVFP4; añadir overhead de activaciones y KV cache según contexto.
- GPU recomendadas: A100 40GB, H100, L40S, RTX 6000 Ada; en consumo, RTX 4090 (24 GB) podría ajustar los pesos pero con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 con cuantización NVFP4 y contexto moderado.
- Opciones de despliegue: transformers (recomendado por el autor), Ollama (variante oficial huihui_ai), vLLM y TGI no confirmados para NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-NVFP4-mixed | 18,2 B | no disponible | Apache 2.0 | Cuantizado NVFP4, abliterado parcial |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27 B (nominal) | no disponible | Apache 2.0 | Versión bfloat16 sin cuantizar |
| Qwen/Qwen3.8-27B | ~27 B (nominal) | no disponible | Apache 2.0 | Modelo base con alineación completa |

## Limitaciones y advertencias

- Modelo de proof-of-concept: el propio autor describe la abliteración como una implementación cruda.
- La abliteración solo cubre capas 18-51; el comportamiento sin rechazos puede ser inconsistente.
- Riesgo elevado de generar contenido dañino, sesgado o inexacto al haberse eliminado los mecanismos de rechazo.
- Riesgo de alucinación no evaluado en esta versión.
- Idiomas y longitud de contexto no documentados; no asumir cobertura multilingüe amplia.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas traslada toda la responsabilidad legal y ética al desplegador.
- Adopción muy baja (16 descargas, 0 likes): sin validación comunitaria.
- Compatibilidad de NVFP4 limitada a hardware NVIDIA reciente (Blackwell y posteriores para máximo rendimiento).

## Enlaces

- Hugging Face: https://huggingface.co/nolangclem/Huihui-Qwen3.8-27B-abliterated-NVFP4-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo abliterado original: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Releases de Ollama: https://github.com/ollama/ollama/releases
