# Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx

## Resumen

Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx es una adaptación del modelo Qwen3-30B-A3B-Thinking-2507 de Alibaba Qwen, publicada por Neurobrix bajo la librería y el formato propietarios `nbx`. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, diseñado específicamente para razonamiento extendido (modo thinking) y con una ventana de contexto de 262 144 tokens en la versión original de Qwen.

La relevancia de esta variante radica en su enfoque de inferencia local acelerada con kernels Triton, orientada a despliegues en hardware propio sin depender de infraestructura en la nube. El repositorio ocupa 183,8 GB, lo que sugiere pesos en precisión alta (probablemente BF16 o FP8) empaquetados en el formato nbx.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, heredada del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), heredada de Qwen3-30B-A3B-Thinking-2507 |
| Parametros totales | 30 000 millones (30B) |
| Parametros activos | Aproximadamente 3 000 millones (3B) por token |
| Longitud de contexto | 262 144 tokens (según la versión original de Qwen; no confirmado en esta variante) |
| Tipos de cuantizacion | No disponible (el repo de 183,8 GB sugiere BF16/FP8; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen3 soporta más de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario nbx (librería `neurobrix`), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-30B-A3B-Thinking-2507: un transformer decoder-only con capas Mixture-of-Experts, donde cada token activa aproximadamente 3B de los 30B parámetros totales. Esta relación de activación (10 %) reduce el coste computacional por token frente a un modelo denso de 30B, manteniendo la capacidad representacional de un modelo grande. La variante "Thinking-2507" está especializada en razonamiento de cadena larga mediante etiquetas think, con entrenamiento orientado a tareas de matemáticas, código y razonamiento multi-paso.

Neurobrix publica una adaptación con kernels Triton para inferencia local, empaquetada en su propio formato nbx. No se dispone en la información proporcionada de detalles sobre el proceso de conversión, los datos de entrenamiento adicionales (si los hubo), ni si se aplicó fine-tuning sobre el modelo base. El tag `base_model:finetune` sugiere que existe algún tipo de ajuste, pero su naturaleza no está documentada en la ficha.

## Capacidades

- Generación de texto y razonamiento extendido con modo thinking (etiquetas think).
- Razonamiento matemático y resolución de problemas multi-paso.
- Generación y análisis de código.
- Soporte multilingüe amplio (heredado de Qwen3: más de 100 idiomas, aunque no confirmado en esta ficha).
- Capacidad de tool calling / function calling (heredada del modelo base Qwen3).
- Razonamiento agéntico y multi-step (heredado del modelo base).
- Inferencia local acelerada mediante kernels Triton (característica diferencial de esta variante).
- No se documentan capacidades de visión ni audio en esta variante.

## Casos de uso

- Razonamiento matemático y científico en local: el modo thinking permite cadenas de razonamiento largas para problemas de competición o análisis técnico, ejecutables en hardware propio sin enviar datos a la nube.
- Generación de código en entornos con requisitos de privacidad: al ser un modelo de pesos abiertos con licencia Apache 2.0, puede desplegarse en infraestructura interna para asistencia de código sin exponer el repositorio a servicios externos.
- Agentes autónomos con tool calling: la herencia de Qwen3 incluye soporte de function calling, adecuado para pipelines agénticos que consultan APIs o bases de datos.
- Procesamiento de documentos extensos: con 262 144 tokens de contexto (según el modelo base), puede analizar contratos, informes o bases de código completas en una sola pasada.
- Investigación en eficiencia de inferencia: los kernels Triton y el formato nbx lo convierten en un banco de pruebas para estudiar optimizaciones de inferencia MoE en local.
- Atención al cliente técnica automatizada: conversaciones multi-turno con contexto largo y razonamiento para diagnosticar incidencias complejas.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de distintas precisiones en un MoE de 30B/3B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta variante nbx. El modelo base Qwen3-30B-A3B-Thinking-2507 cuenta con resultados publicados por Qwen, pero no se incluyen en la información proporcionada y no se reproducen aquí para no inventar cifras.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 183,8 GB, lo que corresponde a pesos en BF16 (aproximadamente 60 GB para 30B parámetros) más posibles artefactos adicionales; no se detalla el desglose. En FP8 o cuantización de 8 bits se estimarían unos 30-35 GB de VRAM; en 4 bits, unos 18-20 GB.
- GPU recomendadas: para BF16, se requiere al menos una GPU con 80 GB (A100 80GB, H100 80GB) o varias GPUs. Para cuantizaciones de 4-8 bits, una RTX 4090 (24 GB) podría ser suficiente en configuraciones optimizadas.
- Cabe en consumer GPU: probablemente sí en cuantización de 4 bits (RTX 4090, RTX 3090), pero no está confirmado en la documentación.
- Opciones de despliegue: la librería `neurobrix` con kernels Triton es el método previsto; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx | 30B totales / 3B activos | 262 144 (según base) | Apache 2.0 | nbx | Gated en HF |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30B totales / 3B activos | 262 144 | Apache 2.0 | safetensors | Público en HF |
| DeepSeek-R1-Distill-Qwen-32B | 32B densos | 128 000 | MIT | safetensors | Público en HF |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32 768 | Apache 2.0 | safetensors, GGUF | Público en HF |

La variante de Neurobrix se diferencia del Qwen3 original por el formato nbx y los kernels Triton para inferencia local; en capacidades y arquitectura es esencialmente el mismo modelo. Frente a DeepSeek-R1-Distill-Qwen-32B, el MoE de Qwen3 activa menos parámetros por token (3B frente a 32B), lo que reduce el coste de inferencia. Frente a Mixtral 8x7B, Qwen3 ofrece una ventana de contexto mucho mayor (262K frente a 32K) y una activación más reducida.

## Limitaciones y advertencias

- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede complicar despliegues automatizados.
- El formato nbx es propietario y requiere la librería `neurobrix`; no es compatible directamente con el ecosistema estándar (safetensors, GGUF, vLLM, llama.cpp).
- No se documentan los idiomas soportados en esta variante; aunque el base Qwen3 es multilingüe, no hay confirmación explícita.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en modo thinking con cadenas largas.
- No se han publicado benchmarks específicos de esta variante, por lo que el rendimiento tras la conversión a nbx y los kernels Triton no está verificado públicamente.
- El tamaño del repositorio (183,8 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones de acceso gated de Hugging Face.
- No se dispone de información sobre sesgos específicos introducidos por la adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Qwen3-30B-A3B-Thinking-2507-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
