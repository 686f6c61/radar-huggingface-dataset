# Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx

## Resumen

Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx es una conversión y empaquetado en formato NBX del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicada por el proyecto Neurobrix el 13 de noviembre de 2026. El modelo base es un transformer decoder-only de tipo Mixture of Experts (MoE) con 30 500 millones de parámetros totales y aproximadamente 3 300 millones activos por token, especializado en generación de código y tareas de razonamiento con soporte de tool calling.

El valor diferencial de esta ficha no está en la arquitectura, sino en el runtime: NBX es un formato y librería orientados a inferencia local con kernels en Triton, empaquetado en un repositorio de 245,1 GB. Es relevante porque permite ejecutar un MoE de 30B con activación de 3B en hardware local sin depender de los formatos GGUF o safetensors estándar, aunque a costa de un ecosistema más reducido y de estar sujeto a acceso restringido (gated) en Hugging Face.

La licencia Apache 2.0 del modelo base se mantiene en esta conversión, lo que permite uso comercial con atribución, siempre que se cumplan las condiciones de acceso del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Mixture of Experts (MoE), heredada de Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | ~30 500 millones (30B) |
| Parametros activos | ~3 300 millones (3B) por token |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | NBX (formato propietario del proyecto Neurobrix); no se distribuyen safetensors ni GGUF en este repositorio |
| Libreria de inferencia | neurobrix (kernels en Triton) |
| Tamano del repositorio | 245,1 GB |
| Modelo base | Qwen/Qwen3-Coder-30B-A3B-Instruct |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Descargas | 839 |
| Likes | 0 |
| Fecha de creacion | 2026-11-13 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-Coder-30B-A3B-Instruct: un transformer decoder-only con capas de atención y bloques de expertos enrutados por token (Mixture of Experts). Con 30B parámetros totales y unos 3B activos por paso de inferencia, el coste de cómputo por token se aproxima al de un modelo denso de 3B, mientras que la capacidad de representación se acerca a la de un modelo mucho más grande. Esa relación entre parámetros totales y activos es la que hace viable la inferencia local del modelo en GPUs de consumo con cuantización adecuada.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset de preentrenamiento y de ajuste fino, uso de RLHF o DPO, datos de código y de tool calling) no están documentados en la información proporcionada correspondiente a esta ficha. El repositorio es una conversión de pesos, no un reentrenamiento: la innovación técnica atribuible a Neurobrix se sitúa en el runtime NBX, que implementa operadores de inferencia en Triton para ejecución local, y no en la arquitectura o en los datos del modelo.

## Capacidades

- Generación de código en múltiples lenguajes de programación (heredada del modelo base Qwen3-Coder).
- Razonamiento y resolución de problemas de programación de varios pasos.
- Soporte de tool calling y function calling, propio de la familia Qwen3-Coder.
- Capacidad para flujos agénticos: el modelo base está orientado a tareas de agente con uso de herramientas.
- Generación de texto general en inglés; el resto de idiomas no está confirmado en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en esta conversión concreta.

## Casos de uso

- Asistente de programación en local: con 3B parámetros activos, el modelo puede servir autocompletado y generación de funciones en un equipo de desarrollo sin enviar código a servicios externos, lo que es relevante en entornos con requisitos de confidencialidad.
- Generación de código en producción dentro de pipelines de CI/CD: el soporte de tool calling permite integrar el modelo en flujos que consultan documentación, ejecutan tests o abren pull requests de forma automatizada.
- Refactorización y migración de código: el modelo puede recibir un fragmento de código, proponer una versión refactorizada y validarla contra los tests del proyecto; la arquitectura MoE mantiene el coste por token bajo para estas tareas iterativas.
- Agentes de automatización de tareas de desarrollo: con function calling, el modelo puede decidir qué herramienta invocar (búsqueda en el repositorio, ejecución de scripts, lectura de ficheros) y encadenar varias llamadas.
- Experimentación en investigación sobre MoE y cuantización: el repositorio permite comparar el rendimiento del runtime NBX con Triton frente a vLLM o llama.cpp sobre los mismos pesos del modelo base, útil para estudiar el impacto del formato en latencia y memoria.
- Despliegue en entornos con GPU de consumo: equipos con una única RTX 4090 o similar pueden ejecutar el modelo cuantizado en local, lo que facilita prototipado académico y pruebas de concepto sin infraestructura de clúster.
- Generación de documentación técnica y descripciones de API a partir de código fuente, tarea en la que los modelos Qwen3-Coder tienen buen desempeño por su entrenamiento en repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El repositorio no incluye mediciones propias de MMLU, HumanEval, GSM8K, LiveCodeBench ni de throughput o latencia. Cualquier dato de rendimiento debería obtenerse directamente del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct y validarse tras la conversión a NBX, ya que la cuantización aplicada en la conversión no está documentada en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de orden de magnitud, un modelo de 30,5B parámetros en precisión FP16 requiere alrededor de 61 GB solo en pesos; en cuantizaciones de 8 bits, unos 30-32 GB; en 4 bits, unos 16-18 GB. La cuantización exacta de este repositorio NBX no está documentada.
- GPU recomendadas: el tamaño del repositorio (245,1 GB) sugiere que se distribuyen múltiples variantes o pesos de mayor precisión, lo que apunta a GPU de datacenter (A100 de 80 GB, H100, L40S) para las versiones completas.
- GPU de consumo: con cuantización de 4 bits sería viable en una RTX 4090 (24 GB) o en GPUs con 24 GB o más, siempre que el runtime NBX soporte esa precisión. Sin confirmación por parte del autor.
- Opciones de despliegue: el runtime nativo es la librería `neurobrix` con kernels Triton. No hay en el repositorio conversiones a GGUF que hagan viable llama.cpp u Ollama, ni se confirma compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx | ~30B (MoE) | ~3,3B | No disponible | Apache 2.0 | NBX | Gated en Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (base) | ~30B (MoE) | ~3,3B | No disponible en esta ficha | Apache 2.0 | Safetensors / GGUF (ecosistema estándar) | Publico en Hugging Face |
| Otros modelos de codigo MoE del mismo rango | No disponible en la informacion proporcionada | - | - | - | - | - |

La comparación natural es contra el propio modelo base: los pesos son los mismos, la diferencia estriba en el formato de empaquetado y en el runtime. Para producción con herramientas estándar (vLLM, SGLang, llama.cpp), el repositorio oficial de Qwen es la opción documentada; el NBX aporta valor solo si se necesita ejecución local con Triton y el usuario asume la restricción del ecosistema propietario.

## Limitaciones y advertencias

- Formato propietario NBX: obliga a utilizar la librería `neurobrix`. No es compatible con vLLM, TGI, llama.cpp, Ollama ni con las herramientas de carga estándar de Hugging Face sin script de conversión adicional.
- Acceso gated: requiere iniciar sesión y aceptar condiciones en Hugging Face; no es descargable anónimamente mediante `huggingface_hub` sin token autorizado.
- Cuantización no documentada: se desconoce qué precisión contiene cada tensor del repositorio de 245,1 GB, por lo que no se pueden estimar VRAM ni calidad de inferencia con exactitud.
- Riesgo de alucinación en código: inherente al modelo base; las salidas deben validarse con tests y compiladores antes de llevarse a producción.
- Sesgos: no se documentan sesgos específicos del modelo base ni del proceso de conversión; se recomienda evaluar antes de uso en producción.
- Idiomas: no confirmados en la información proporcionada; el modelo base está orientado al inglés y su cobertura multilingüe no está verificada para esta conversión.
- Licencia: Apache 2.0 del modelo base; cualquier término adicional impuesto por Neurobrix al aceptar el acceso gated debe revisarse antes de uso comercial.
- Repositorio con 0 likes y 839 descargas: adopción todavía reducida, lo que aumenta el riesgo de kernels Triton menos probados en configuraciones variadas de hardware.
- Las etiquetas think y el modo de razonamiento extendido propios de la familia Qwen3 no se documentan en esta conversión; no se garantiza su comportamiento en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Qwen3-Coder-30B-A3B-Instruct-nbx
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Repositorio de Qwen3-Coder en GitHub: https://github.com/QwenLM/Qwen3-Coder
- Blog técnico de Qwen3-Coder (QwenLM): https://qwenlm.github.io/blog/qwen3-coder/
- Paper de Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
