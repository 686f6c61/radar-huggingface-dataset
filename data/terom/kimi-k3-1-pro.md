# Terom/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos desarrollado por Moonshot AI, presentado como el modelo de clase 3T más capaz de la compañía hasta la fecha. Se trata de un Mixture-of-Experts (MoE) con 2,8 billones de parámetros totales y 104.000 millones activos por token, entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios. La ficha de Hugging Face analizada (`Terom/Kimi-K3.1-Pro`) es una réplica subida por un tercero del repositorio original de Moonshot AI, con 0 descargas y 0 likes en el momento de la consulta.

Su relevancia actual radica en la combinación de una ventana de contexto de 1 millón de tokens con capacidades agénticas y multimodales (entrada de imagen y texto), orientadas a tareas de programación, creación 3D, investigación financiera y razonamiento multi-paso. La arquitectura emplea una composición híbrida de atención con 69 capas KDA (atención lineal) y 24 capas Gated DSA, lo que busca reducir el coste computacional en contextos muy largos.

El modelo se distribuye en formato safetensors con cuantización de 8 bits mediante `compressed-tensors`, requiere `transformers` con código personalizado (`custom_code`) y su licencia es propietaria (`kimi-k3.1-pro`), por lo que su uso comercial está sujeto a los términos del titular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8 T |
| Parametros activos | 104 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia propietaria, etiquetada como `other`) |
| Formato de pesos | safetensors |

Otras especificaciones declaradas en la model card:

| Parametro | Valor |
|---|---|
| Numero de capas | 93 |
| Capas densas | 1 |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza del indice DSA | 128 |
| Cabezas del indice DSA | 32 |
| Top-K del indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160 K |
| Tamano del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo MoE con 93 capas, de las cuales solo una es densa. La atención no es homogénea: 69 capas utilizan KDA (atención lineal, presumiblemente una variante de atención lineal con estado recurrente) y 24 capas emplean Gated DSA, un mecanismo de atención dispersa con índice propio de 32 cabezas, dimensión de cabeza 128 y Top-K de 2048. Esta combinación híbrida está diseñada para sostener ventanas de 1 millón de tokens sin el coste cuadrático de la atención completa en todas las capas.

La capa MoE opera en un espacio latente de 3584 dimensiones y contiene 896 expertos, de los que se seleccionan 16 por token, más 2 expertos compartidos. Cada experto tiene una dimensión oculta de 3072. El vocabulario es de 160.000 tokens. Según la model card, Kimi K3.1 Pro se obtiene mediante post-entrenamiento desde Kimi K3 con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. No se publican en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni detalles sobre RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, con mejoras declaradas en precisión factual.
- Programación y generación de código, con soporte para tareas agénticas de varios pasos.
- Creación 3D, según las mejoras anunciadas en la model card.
- Investigación financiera y análisis de dominio, citados explícitamente como áreas de mejora.
- Capacidad multimodal nativa de entrada: el pipeline declarado es `image-text-to-text`, por lo que acepta imágenes junto con texto.
- Comportamiento agéntico y razonamiento multi-paso, con entrenamiento en cientos de dominios downstream.
- No se documenta en la información disponible el soporte explícito de tool calling o function calling, ni de modo de razonamiento extendido con etiquetas think.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de repositorios completos de código: con 1 millón de tokens de contexto, el modelo puede ingerir un monorepo o una base de código extensa y responder preguntas de arquitectura, refactorización o localización de errores sin trocear el contexto.
- Agentes de programación autónomos: el entrenamiento agéntico y los 104.000 millones de parámetros activos permiten encadenar pasos de planificación, edición y verificación en pipelines de CI/CD, aunque la ausencia de documentación sobre tool calling exige validar la integración.
- Investigación financiera asistida: el modelo declara mejoras específicas en research financiero, por lo que resulta adecuado para resumir informes extensos, extraer métricas de documentos largos y generar borradores de análisis con citas internas al contexto.
- Generación y edición 3D: la model card cita mejoras en creación 3D, lo que apunta a uso en pipelines de modelado procedural o generación de activos descritos en texto e imagen.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, facturas o fotografías de producto, con contexto largo para mantener el historial completo.
- Análisis de documentos extensos con imágenes: informes anuales, contratos o expedientes con gráficos y tablas, aprovechando la ventana de 1 millón de tokens y la entrada de imagen.
- Evaluación de precisión factual en dominios regulados: las mejoras declaradas en precisión factual lo hacen candidato para tareas de verificación y extracción estructurada, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1561,4 GB en disco, lo que da una cota inferior del almacenamiento necesario para los pesos en el formato publicado (8 bits, `compressed-tensors`).
- Con 2,8 T de parámetros totales, la inferencia requiere un despliegue multi-GPU de gran escala; no cabe en ninguna GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, el despliegue realista se sitúa en clústeres con GPUs de centro de datos (clase H100/H200 o superior) repartidas en varios nodos.
- No cabe en consumer GPU (RTX 4090, 3090, etc.) bajo ninguna cuantización razonable.
- Opciones de despliegue: la model card declara compatibilidad con `transformers` y `custom_code`, y el tag `endpoints_compatible`. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio modelo se describe como post-entrenado desde Kimi K3, que sería su predecesor directo dentro de la misma familia.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8 T | 104 B | 1.000.000 | kimi-k3.1-pro (propietaria) | Pesos abiertos en HF (réplica de tercero) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ficha analizada (`Terom/Kimi-K3.1-Pro`) es una réplica subida por un tercero, no el repositorio oficial de Moonshot AI; conviene verificar la integridad de los pesos antes de usarlos en producción.
- La licencia `kimi-k3.1-pro` es propietaria y está etiquetada como `other`; no se detallan en la información disponible las restricciones concretas de uso comercial, por lo que es obligatorio revisar el archivo LICENSE del repositorio oficial.
- No se documentan los idiomas soportados, lo que impide garantizar calidad multilingüe fuera del inglés sin evaluación previa.
- No hay resultados de benchmarks publicados en la información disponible, por lo que las afirmaciones de mejora en código, 3D, finanzas y precisión factual no son verificables con datos.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de precisión factual y financiera se recomienda verificación humana.
- El tamaño de 2,8 T de parámetros y 1561,4 GB de repositorio hacen inviable el despliegue en infraestructura modesta y complican el ajuste fino.
- La dependencia de `custom_code` implica que la carga del modelo requiere confiar en código remoto del repositorio, con el riesgo de seguridad asociado.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido, lo que limita la planificación de integraciones agénticas sin pruebas previas.

## Enlaces

- Ficha de Hugging Face analizada: https://huggingface.co/Terom/Kimi-K3.1-Pro
- Repositorio oficial de Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Licencia del modelo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Guía rápida de la API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web de chat: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
