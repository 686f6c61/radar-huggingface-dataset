# Neurobrix/granite-3.1-1b-a400m-instruct-nbx

## Resumen

Granite 3.1 1B-A400M Instruct NBX es una adaptación del modelo IBM Granite 3.1 MoE de 1.000 millones de parámetros totales y 400 millones activos, publicada por Neurobrix bajo el formato propietario NBX orientado a inferencia local con kernels de Triton. El modelo base es un transformer MoE instruido con licencia Apache 2.0, pensado para tareas de generación de texto, razonamiento, código y uso de herramientas en entornos con recursos limitados.

La variante NBX se distribuye mediante la librería `neurobrix`, ocupa 2,8 GB en el repositorio y requiere acceso restringido (aceptar condiciones en Hugging Face). Su relevancia radica en que permite ejecutar un modelo MoE de 1B parámetros con un kernel Triton propio en hardware consumer, compitiendo en la categoría de modelos pequeños para local inference.

No se dispone de información sobre idiomas soportados, benchmarks ni detalles del proceso de cuantización específico de esta variante NBX en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en ibm-granite/granite-3.1-1b-a400m-instruct) |
| Parametros totales | 1.000 millones (1B) |
| Parametros activos | 400 millones (A400M) |
| Longitud de contexto | 128K-128 (ver nota) |
| Tipos de cuantizacion | No disponible para la variante NBX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NBX (formato propio de la librería `neurobrix`, basado en Triton) |

Nota sobre la longitud de contexto: no aparece en la información proporcionada; se indica "no disponible". El valor 128K-128 no se puede confirmar con los datos disponibles, por lo que la celda queda como no disponible. Los datos disponibles no permiten verificar el contexto de la variante NBX ni el del modelo base.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de IBM Granite 3.1 1B-A400M: un transformer con atención multi-cabeza estándar y mezcla de expertos (MoE) donde de los 1.000 millones de parámetros totales se activan 400 millones por token. Esta configuración reduce el coste computacional por inferencia respecto a un modelo denso de 1B, manteniendo capacidad.

La variante NBX de Neurobrix no modifica la arquitectura del modelo base, sino que la reempaqueta con kernels Triton y la librería `neurobrix` para ejecución local. El modelo original de IBM se entrenó con datos públicos y de código, e incluye etapas de ajuste fino supervisado y preferencia (RLHF/DPO), como es habitual en las versiones Instruct de la familia Granite. No se dispone de detalles sobre el número de tokens de entrenamiento ni de la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto instruida y seguimiento de instrucciones en inglés (el modelo base Granite 3.1 1B-A400M Instruct es un modelo instruct).
- Razonamiento basico y resolución de problemas simples.
- Generación de código y uso de herramientas (tool calling), herencia del modelo base.
- Capacidad de ejecución local en hardware consumer gracias a la librería `neurobrix` y los kernels Triton.
- Soporte de agentes y razonamiento multi-paso: no se ha confirmado en los datos disponibles; el modelo base tiene soporte básico de tool calling.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidad especial: no se dispone de información sobre modo "thinking" ni "etiquetas think" en la model card proporcionada.

## Casos de uso

- Inferencia local en portátil o GPU consumer: ejecutar el modelo con `neurobrix` y kernels Triton en una GPU con 4-8 GB de VRAM para asistencia de texto o generación de código sin enviar datos a la nube.
- Generación de código asistida en local: el modelo base está ajustado para instruct y puede integrarse en editores (por ejemplo, extensiones de tipo autocompletado) en una máquina personal, dado su tamaño de 1B parámetros totales y 400M activos.
- Chatbots de bajo consumo: atención al cliente o asistentes internos con presupuesto de latencia y memoria reducido, donde un modelo MoE de 400M activos ofrece menor coste por token que un denso de 1B.
- Investigación de inferencia eficiente: servir como banco de pruebas para medir el rendimiento de kernels Triton frente a vLLM, llama.cpp u otras alternativas en un MoE pequeño.
- Pipelines de CI/CD con verificación de código: generación de segmentos de código o revisión automática en máquinas de integración con GPU compartida, gracias al bajo peaje de memoria del modelo.
- Prototipado de agentes: experimentar con tool calling y flujos multi-paso en un entorno local antes de escalar a modelos mayores, gracias a la licencia Apache 2.0 sin coste.
- Educación y demos: despliegue en talleres o cursos de IA open source donde se requiere un modelo rápido que quepa en una GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en los datos. Como referencia, un modelo de 1B parámetros en fp16 requiere aproximadamente 2 GB de VRAM más overhead; en cuantización de 4 bits, alrededor de 0,7-1 GB. La variante NBX ocupa 2,8 GB en disco, por lo que el despliegue en GPU de 4-8 GB es plausible, aunque no confirmado.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: sí, previsiblemente en GPUs de 4-8 GB o superiores, siempre que `neurobrix` soporte el hardware (no confirmado).
- Opciones de despliegue: `neurobrix` con kernels Triton (formato nativo NBX). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas para el formato NBX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 3.1 1B-A400M Instruct NBX (Neurobrix) | 1B | 400M | No disponible | Apache 2.0 | Acceso restringido (gated) en HF |
| Granite 3.1 1B-A400M Instruct (IBM, base) | 1B | 400M | No disponible | Apache 2.0 | Público en HF |
| Alternativas de ~1B densos (no se especifican en la información) | — | — | — | — | — |

No se dispone de datos de rendimiento ni de contexto del modelo base o de otros comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Librería propietaria `neurobrix`: el formato NBX y los kernels Triton pueden tener compatibilidad limitada con herramientas estándar (vLLM, llama.cpp, transformers), lo que dificulta el despliegue en infraestructuras ya existentes.
- Idiomas no especificados: no hay información sobre el soporte multilingüe; el modelo base Granite 3.1 está orientado principalmente al inglés, por lo que el rendimiento en castellano puede ser limitado.
- Riesgo de alucinación: como todo LLM de 1B parámetros, el riesgo de alucinación es elevado y conviene validar las salidas en producción.
- Sesgos: el modelo base se entrenó con datos públicos; no se proporcionan análisis de sesgos en la información disponible, por lo que deben evaluarse antes de uso sensible.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de los términos de acceso gated y de la librería `neurobrix`.
- Capacidad de contexto: no se ha confirmado la longitud de contexto de esta variante NBX; conviene verificarla antes de diseño de aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/granite-3.1-1b-a400m-instruct-nbx
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-1b-a400m-instruct
