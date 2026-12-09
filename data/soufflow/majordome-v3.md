# soufflow/majordome-v3

## Resumen

Majordome v3 es una adaptación del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario independiente soufflow bajo licencia Apache 2.0. Se trata de un ajuste fino mediante LoRA sobre ejemplos ficticios en francés, orientado a una tarea muy concreta: transformar el contenido de diapositivas de presentación en texto pensado para ser leído en voz alta. El resultado se ha fusionado con los pesos base y se ha convertido al formato MLC `q4f16_1` para su ejecución local en el navegador mediante WebLLM.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con aproximadamente 1.700 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (ampliable en la familia Qwen3, aunque no se confirma en esta ficha). Su relevancia es acotada pero clara: demuestra un flujo completo de especialización de un LLM pequeño y su empaquetado para inferencia en cliente (web), sin servidor, con un repositorio de 1,0 GB.

No obstante, conviene ser prudente: el modelo acumula 35 descargas y 1 like en el momento de la consulta, la model card es mínima y no se publican evaluaciones cuantitativas. Es un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | ~1.700 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B declara 32.768 tokens) |
| Tipos de cuantizacion | q4f16_1 (MLC); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles oficialmente; el ajuste fino se realizo sobre ejemplos en frances |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (compilado para MLC-LLM / WebLLM); no se indica safetensors ni GGUF |
| Tamano del repositorio | 1,0 GB |
| Libreria | mlc-llm |
| Modelo base | Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer decoder-only denso con atención por causalidad estándar, normalización RMSNorm y capas de atención con RoPE. Sobre esa base, el autor aplicó un ajuste fino con LoRA utilizando ejemplos ficticios en francés cuyo objetivo es la conversión de contenido de diapositivas en discurso hablado. Posteriormente fusionó los adaptadores en los pesos base y convirtió el modelo al formato MLC `q4f16_1`, que combina pesos de 4 bits con activaciones en float16 para reducir el uso de memoria en inferencia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas adicionales más allá de la cuantización y el empaquetado para WebLLM. Tampoco se documenta si se preservaron las capacidades de razonamiento extendido de la familia Qwen3 (etiquetas think) tras el ajuste.

## Capacidades

- Generación de texto en francés orientada a la transformación de diapositivas en guion hablado.
- Hereda, en principio, las capacidades generales del modelo base Qwen3-1.7B (generación, razonamiento básico, código y matemáticas elementales), aunque el ajuste fino puede haber degradado parcialmente el rendimiento en tareas ajenas al dominio objetivo.
- Ejecución local en el navegador mediante WebLLM y MLC-LLM, sin necesidad de servidor.
- Soporte multilingüe: no confirmado; el ajuste se realizó en francés y la model card no declara idiomas.
- Tool calling / function calling: no documentado para esta variante.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (visión, audio, modo thinking explícito): no documentadas.

## Casos de uso

- Generación de guiones para presentaciones: el modelo recibe el texto de las diapositivas y produce un discurso oral fluido en francés, adecuado para ensayar o para alimentar un sistema de texto a voz.
- Herramientas de accesibilidad en navegador: al ejecutarse con WebLLM, permite convertir contenido de slides en narración sin enviar datos a un servidor, lo que resulta útil en entornos con requisitos de privacidad.
- Prototipado de asistentes de presentación en aplicaciones web: integración directa en una SPA mediante WebLLM para ofrecer sugerencias de guion en tiempo real.
- Demostración de pipelines de especialización: sirve como ejemplo reproducible de ajuste LoRA, fusión de pesos y conversión a MLC para equipos que quieran replicar el flujo con sus propios datos.
- Educación y formación: generación de explicaciones habladas a partir de material docente en francés, con despliegue local en equipos de estudiantes sin GPU dedicada.
- Evaluación de inferencia en cliente: caso de prueba para medir latencia y consumo de memoria de un modelo de 1,7B cuantizado a 4 bits en navegadores modernos con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado en `q4f16_1`, el peso de los parámetros ronda los 0,9-1,0 GB; con overhead de ejecución conviene reservar entre 1,5 y 2,5 GB de memoria.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, integradas recientes de Intel, AMD o Apple Silicon); para servidor, GPU con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, Apple M1 en adelante).
- Opciones de despliegue: WebLLM (navegador), MLC-LLM (servidor o cliente nativo). No se distribuyen pesos en GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| soufflow/majordome-v3 | ~1,7B | no disponible (base: 32.768) | Apache 2.0 | MLC q4f16_1 / WebLLM | Ajuste fino en frances para slides a voz |
| Qwen/Qwen3-1.7B | ~1,7B | 32.768 | Apache 2.0 | safetensors, GGUF, MLC | Modelo base generalista |
| Qwen/Qwen3-0.6B | ~0,6B | 32.768 | Apache 2.0 | safetensors, GGUF, MLC | Alternativa mas ligera de la misma familia |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Restricciones de licencia para uso comercial a gran escala |

## Limitaciones y advertencias

- El ajuste se realizó sobre ejemplos ficticios en francés; el rendimiento en otros idiomas o dominios no está garantizado y podría degradarse respecto al modelo base.
- Riesgo de alucinación inherente a un modelo de 1,7B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La model card es mínima: no hay evaluación cuantitativa, ni descripción del dataset, ni análisis de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del ajuste ni sobre el cumplimiento de las condiciones del modelo base.
- El formato MLC limita la portabilidad: para usar el modelo en llama.cpp, Ollama o vLLM sería necesario reconvertir los pesos.
- El ajuste fino puede haber reducido la ventana de contexto efectiva o las capacidades de razonamiento extendido del modelo base; no se documenta.
- Repositorio con muy poca tracción (35 descargas, 1 like) y sin mantenimiento conocido: no recomendable como dependencia crítica en producción.

## Enlaces

- Hugging Face: https://huggingface.co/soufflow/majordome-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
- WebLLM: https://github.com/mlc-ai/web-llm
