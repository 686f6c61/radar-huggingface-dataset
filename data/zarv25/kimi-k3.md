# ZarV25/Kimi-K3

## Resumen

Kimi K3 es un modelo multimodal nativo y orientado a agentes, publicado con pesos abiertos por Moonshot AI (replicado en el repositorio `ZarV25/Kimi-K3`). Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 2,8 billones de parámetros totales y 104.000 millones activados, pensado para tareas de razonamiento de largo horizonte, ingeniería de software y trabajo de conocimiento con visión nativa. La card lo presenta como el primer modelo abierto de la clase 3T.

La arquitectura sustituye el attention convencional por Kimi Delta Attention (KDA) y Attention Residuals (AttnRes), con un esquema Stable LatentMoE que activa 16 de 896 expertos. El modelo procesa texto, imágenes y vídeo en el mismo espacio de representación y declara una ventana de contexto de 1 millón de tokens.

Es relevante ahora porque combina contexto ultralargo, modalidad nativa de imagen y vídeo y capacidades agénticas en un único checkpoint de código abierto (bajo licencia propia Kimi K3), lo que permite evaluar despliegues de larga duración sin depender exclusivamente de APIs cerradas. La card enlaza además una versión posterior, `moonshotai/Kimi-K3.1-Pro`, lo que conviene tener en cuenta antes de fijar una versión en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE); 93 capas (1 densa), 69 capas KDA + 24 capas Gated MLA, con Attention Residuals (AttnRes) |
| Parametros totales | 2,8 T |
| Parametros activos | 104 B (16 de 896 expertos activados) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (tag de compresion `compressed-tensors`); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3 License (`license: other`, `license_name: kimi-k3`) |
| Formato de pesos | safetensors (tags `safetensors`, `transformers`) |

Datos adicionales de arquitectura: dimensión de attention 7168, 96 cabezas de atención, dimensión latente MoE 3584, dimensión oculta por experto 3072. Tamaño del repositorio: 1561,0 GB.

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 93 capas, de las cuales una es densa y el resto usan capas de atención hibridadas: 69 capas de Kimi Delta Attention (KDA), una variante de atención lineal/estado delta, y 24 capas de Gated MLA (Multi-head Latent Attention con compuerta). Sobre esa base se añade Attention Residuals (AttnRes), que conecta residualmente las salidas de atención, y un marco Stable LatentMoE que enruta cada token por 16 de los 896 expertos, con una proyección latente intermedia de 3584 dimensiones y 3072 por experto. La card cuantifica en aproximadamente 2,5× la mejora de eficiencia de escalado respecto a Kimi K2.

La modalidad visual es nativa (pipeline `image-text-to-text`): texto, imagen y vídeo se incorporan al mismo modelo, no como un adaptador externo sobre un backbone de texto. Los detalles de entrenamiento no están publicados en la información disponible: no se indican el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o fases de RL de razonamiento. El repositorio incluye una etiqueta `eval-results` y se referencia un informe técnico completo en PDF en el repositorio de GitHub de MoonshotAI, que no se ha consultado como fuente aquí.

## Capacidades

- Generación de texto y razonamiento de largo horizonte sobre ventanas de hasta 1 millón de tokens.
- Codificación agéntica: sesiones largas de ingeniería con orquestación de herramientas de terminal, optimización de kernels de GPU, desarrollo de compiladores, CAD y diseño de chips (según la card).
- Trabajo de conocimiento end-to-end: investigación profunda con visualizaciones interactivas, widgets, dashboards, motion design y edición de vídeo.
- Multimodalidad nativa: comprensión de texto, imagen y vídeo dentro del mismo modelo.
- Soporte conversacional y multi-turno (`conversational`, `pipeline_tag: image-text-to-text`).
- Inferencia en 8-bit mediante `compressed-tensors` y carga con `transformers` con código personalizado (`custom_code`).
- Tool calling / function calling: no se especifica explícitamente en la información disponible, aunque el perfil agéntico declarado (orquestación de herramientas de terminal) lo implica.
- Idiomas concretos: no disponibles (no se indica cobertura multilingüe).
- Modo de pensamiento explícito o etiquetas think: no se menciona en la información disponible.

## Casos de uso

- Ingeniería de software sobre repositorios grandes: el modelo puede mantener sesiones de trabajo de larga duración sobre un repositorio completo y navegar por él sin supervisión humana continua, gracias a la ventana de 1 millón de tokens y a sus capacidades de orquestación de terminal. Adecuado para tareas de refactorización, migraciones y depuración de código heredado en bases de código que no caben en contextos de 128K.
- Auditoría de sistemas complejos con material visual y documental: al combinar imagen, vídeo y texto en un mismo modelo, se puede alimentar diagramas de arquitectura, capturas de interfaz y documentación junto con el código, y pedir análisis cruzados sin encadenar modelos separados.
- Investigación y generación de informes interactivos: producción de informes con visualizaciones, widgets y dashboards a partir de fuentes documentales y visuales extensas, útil para equipos de análisis que necesitan entregables autocontenidos más allá de texto plano.
- Asistente de desarrollo de vídeo y motion design: la modalidad de vídeo nativa permite analizar material de vídeo y asistir en edición y diseño animado, un flujo que con modelos solo de texto requiere pipelines externos.
- Optimización de kernels y trabajo de bajo nivel: la card cita explícitamente optimización de kernels de GPU y desarrollo de compiladores como objetivos del modelo; adecuado para asistencia en trabajo cercano al hardware con ciclos de iteración largos.
- Agente de soporte técnico de varios turnos: el contexto de 1M tokens permite conservar historial extenso y adjuntos multimodales (capturas de error, grabaciones) sin resumir ni truncar, lo que reduce pérdida de información en escalados.
- Prototipado de flujos CAD y diseño asistido: la combinación de razonamiento largo con entrada visual permite iterar sobre especificaciones y planos en una misma conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card menciona la existencia de una etiqueta `eval-results` y remite a un informe técnico en PDF (`k3_tech_report.pdf` en el repositorio de GitHub de MoonshotAI), pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas en el contenido disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra verificada. El repositorio declara un tamaño de 1561,0 GB, lo que indica que el checkpoint completo no cabe en hardware de consumo; la magnitud de 2,8 T parámetros totales hace inviable la inferencia completa en una sola GPU consumer incluso en cuantizaciones agresivas.
- El tag `8-bit` y `compressed-tensors` apuntan a despliegues cuantizados como vía práctica, pero no se publican requisitos concretos de memoria.
- GPU recomendadas: no disponible en la información. Por el tamaño del modelo, el despliegue realista se sitúa en nodos multi-GPU de clase centro de datos (H100/H200/B200 o equivalentes); no se confirma ninguna configuración concreta.
- GPU consumer (RTX 4090 y similares): no es viable en el rango habitual de 24-48 GB con 2,8 T parámetros totales, aunque con MoE y 104B activos el cuello de botella es la memoria de pesos, no el cómputo por token.
- Opciones de despliegue: carga mediante `transformers` con código personalizado (`custom_code`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal nativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3 | 2,8 T totales / 104 B activos (MoE, 16/896 expertos) | 1.000.000 tokens | Si (texto, imagen, vídeo) | Kimi K3 License (propia) | Pesos abiertos; repo `ZarV25/Kimi-K3` y `moonshotai/Kimi-K3` |
| Kimi K2 | no disponible en esta ficha | no disponible | no disponible | no disponible | Listada por MoonshotAI como generación anterior; la card de K3 afirma ~2,5x mejora de eficiencia de escalado sobre ella |
| Kimi K3.1-Pro | no disponible | no disponible | no disponible | no disponible | Referenciada como `new_version` en la card; no hay más datos |
| Otras alternativas de la misma clase | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No hay en la información proporcionada cifras de rendimiento ni datos de otros modelos comparables de forma directa, por lo que la comparativa queda limitada a la relación declarada entre K3 y K2 y a la referencia a K3.1-Pro.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el idioma de entrenamiento y la composición del dataset no se publican, lo que impide evaluar cobertura idiomática (el campo de idiomas aparece vacío).
- Riesgo de alucinación: no cuantificado. En tareas agénticas con ejecución de comandos de terminal, los errores de razonamiento se traducen directamente en acciones, por lo que conviene aislar el entorno de ejecución.
- Licencia: es la Kimi K3 License, identificada como `other`; no es Apache 2.0 ni MIT. Deben revisarse las condiciones de uso comercial y de redistribución antes de desplegar en producción, ya que no se detallan en la información disponible.
- Yi/Obsolescencia: la card apunta a `moonshotai/Kimi-K3.1-Pro` como versión más nueva; fijar la versión de checkpoint antes de desplegar.
- Repositorio espejo con descargas 0 y 17 likes: el contenido proviene de la model card de MoonshotAI; conviene contrastar el hash de pesos y la licencia con el repositorio oficial antes de usar en producción.
- Requisitos de infraestructura muy elevados: 1561,0 GB de repo y 2,8 T parámetros totales implican despliegues con centros de datos y descargas masivas; no apto para entornos con límites de almacenamiento habituales.
- Integración: depende de código personalizado (`custom_code`) y `transformers`; la compatibilidad con motores de inferencia de alto rendimiento no está confirmada.
- Actualización de la card y del repositorio con marcas de tiempo separadas por ~1 segundo: no hay historial que permita verificar la procedencia de los pesos.
- No se dispone de información sobre cuantizaciones oficiales más allá de 8-bit, ni sobre GGUF/AWQ/GPTQ.

## Enlaces

- Hugging Face (repositorio objetivo de la ficha): https://huggingface.co/ZarV25/Kimi-K3
- Organización Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Versión posterior referenciada: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia Kimi K3: https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
- Blog técnico: https://www.kimi.com/blog/kimi-k3
- Informe técnico (PDF) e repositorio: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
- Portal de chat: https://www.kimi.com
- Página de Moonshot AI: https://www.moonshot.ai
- Twitter/X: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
