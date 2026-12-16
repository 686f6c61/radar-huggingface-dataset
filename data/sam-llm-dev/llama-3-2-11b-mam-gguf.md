# sam-llm-dev/Llama-3.2-11B-MAM-GGUF

## Resumen

Llama-3.2-11B-MAM-GGUF es una adaptación en formato GGUF del modelo multimodal Llama 3.2 11B Vision Instruct, publicada por el usuario sam-llm-dev. El modelo base es `unsloth/Llama-3.2-11B-Vision-Instruct-bnb-4bit`, una versión cuantizada en 4 bits del Llama 3.2 11B Vision Instruct de Meta, orientada a tareas de visión y lenguaje (comprensión de imágenes y generación de texto a partir de ellas).

El autor distribuye tres variantes de cuantización (F16, Q8 y Q4) en el mismo repositorio, con un total de 83,7 GB. La model card advierte explícitamente de que el soporte de llama.cpp para este modelo es limitado y requiere workarounds, por lo que el autor no ha publicado una documentación completa. Además, señala que las variantes Q8 y F16 derivan de la Q4, lo que reduce la retención de conocimiento y hace que todas se comporten efectivamente como modelos de 4 bits.

El interés de esta ficha radica en documentar una publicación comunitaria con advertencias técnicas relevantes para quien quiera evaluarla: la cadena de cuantización degrada la calidad, el soporte de herramientas es incompleto y la licencia heredada (Llama 3.2) impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + lenguaje), heredada de Llama 3.2 11B Vision Instruct; detalles concretos no disponibles |
| Parametros totales | 11B (según el nombre del modelo base; no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (repositorio con librería transformers declarada) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning comunitario del Llama 3.2 11B Vision Instruct de Meta, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de 11B parámetros. El autor no documenta en la model card el proceso de fine-tuning: no se especifican datasets, número de tokens, ni si hubo RLHF, DPO o ajuste supervisado.

La innovación técnica destacable es la cadena de cuantización aplicada: el modelo parte de una versión bnb-4bit de Unsloth, sobre la que se generan adaptadores GGUF en Q4, Q8 y F16. El propio autor advierte de que las variantes Q8 y F16 se derivan de la Q4, lo que implica una pérdida de conocimiento acumulada y hace que las tres variantes se comporten efectivamente como modelos de 4 bits. Esta decisión de diseño es relevante para evaluar la fidelidad del modelo respecto al original.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural.
- Comprensión de imágenes y respuesta multimodal (visión-lenguaje), heredada del modelo base Llama 3.2 Vision.
- Capacidad de instrucciones (instruct), según el modelo base.
- Soporte de tool calling / function calling: no disponible (el autor no lo documenta y advierte de problemas de soporte en llama.cpp).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Descripción y análisis de imágenes en aplicaciones de accesibilidad: el modelo puede generar descripciones textuales de imágenes para usuarios con discapacidad visual, aprovechando su naturaleza multimodal.
- Extracción de información de documentos escaneados: procesar capturas o fotos de facturas, formularios o recibos y devolver campos estructurados en texto.
- Moderación de contenido visual: clasificar imágenes subidas por usuarios y generar informes textuales sobre su contenido.
- Asistentes de soporte con entrada visual: atención al cliente donde el usuario adjunta una captura de pantalla de un error y el modelo la interpreta y sugiere soluciones.
- Prototipado de pipelines VLM en local: gracias al formato GGUF y a las variantes Q4/Q8, es posible probar flujos de visión-lenguaje en hardware de consumo sin depender de APIs en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye tres variantes (F16, Q8, Q4) del mismo modelo, lo que permite medir el impacto de la cuantización en tareas de visión y lenguaje en un mismo entorno.
- Generación de descripciones para catálogos de producto: a partir de fotos de productos, producir textos descriptivos para fichas de e-commerce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 11B en GGUF: la variante Q4_0 requeriría aproximadamente 6-8 GB de VRAM, Q8_0 en torno a 11-13 GB y F16 alrededor de 22 GB; estas cifras son estimaciones genéricas y no están verificadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más para la variante Q4, aunque el autor advierte de que el soporte de llama.cpp para este modelo es problemático y requiere workarounds.
- Opciones de despliegue: llama.cpp (con workarounds, según el autor), y potencialmente otras herramientas compatibles con GGUF; no se documentan opciones como vLLM, Ollama o TGI para esta publicación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-11B-MAM-GGUF (este) | 11B (no verificado) | no disponible | Sí | llama3.2 | GGUF comunitario |
| Llama-3.2-11B-Vision-Instruct (Meta) | 11B | no disponible | Sí | llama3.2 | Pesos oficiales |
| unsloth/Llama-3.2-11B-Vision-Instruct-bnb-4bit | 11B | no disponible | Sí | llama3.2 | Cuantización bnb-4bit |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones verificadas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el soporte de llama.cpp para este modelo es insuficiente y requiere workarounds, lo que dificulta las pruebas y el despliegue en producción.
- Las variantes Q8 y F16 derivan de la Q4, por lo que la retención de conocimiento está degradada; el autor recomienda usar directamente la Q4 aunque el hardware soporte más precisión.
- El modelo es un fine-tuning comunitario sin documentación de entrenamiento: no se conocen datasets, número de tokens ni metodología de ajuste.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: hereda la licencia llama3.2 de Meta, que impone condiciones de uso comercial y de redistribución que deben revisarse antes de usar en producción.
- Idiomas soportados: no especificados.
- Longitud de contexto: no especificada.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.2-11B-MAM-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Llama-3.2-11B-Vision-Instruct-bnb-4bit
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
