# Q1337/gemma-3-4b-it-GGUF

## Resumen

Gemma 3 4B IT es un modelo multimodal de Google DeepMind, parte de la familia Gemma 3, construida con la misma investigación y tecnología que los modelos Gemini. Este repositorio concreto (Q1337/gemma-3-4b-it-GGUF) es una cuantización en formato GGUF del modelo original google/gemma-3-4b-it, publicada por un tercero (Q1337) para facilitar su despliegue en entornos con recursos limitados mediante herramientas como llama.cpp u Ollama.

El modelo acepta entradas de texto e imagen y genera texto, con una ventana de contexto de 128K tokens para entrada y 8192 tokens de salida. Con 3.880.099.328 parámetros totales (aproximadamente 3,9B), está diseñado para ejecutarse en portátiles, equipos de sobremesa o infraestructura cloud propia, democratizando el acceso a modelos de última generación.

La relevancia de esta ficha radica en que combina capacidades multimodales y multilingües (más de 140 idiomas) en un tamaño compacto, con licencia Gemma que permite uso comercial bajo condiciones. Al ser una cuantización GGUF de un tercero, es importante verificar la integridad y fidelidad respecto al modelo base original de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen), basada en la familia Gemini |
| Parámetros totales | 3.880.099.328 (aproximadamente 3,9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens de entrada; 8192 tokens de salida |
| Tipos de cuantización | GGUF (el repositorio no detalla los niveles concretos disponibles) |
| Idiomas soportados | más de 140 idiomas (según model card del modelo base) |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Gemma 3 4B IT emplea una arquitectura transformer multimodal que procesa texto e imágenes. Las imágenes se normalizan a 896 x 896 píxeles y se codifican en 256 tokens cada una, integrándose en el contexto de entrada junto al texto. El modelo base fue entrenado con 4 billones (4 trillion) de tokens, según la model card de Google DeepMind, sobre un dataset que combina documentos web en más de 140 idiomas, código, matemáticas e imágenes.

El entrenamiento se realizó sobre hardware TPU (TPUv4p, TPUv5p y TPUv5e) utilizando JAX y ML Pathways, la infraestructura de Google para modelos fundacionales. Se aplicaron filtros de CSAM, datos sensibles y calidad de contenido. La variante IT (instruction-tuned) incorpora ajuste por instrucciones, aunque la model card no detalla explícitamente si se empleó RLHF o DPO. Esta ficha describe una cuantización GGUF de terceros, por lo que las innovaciones técnicas del modelo base (como posibles mecanismos de atención optimizada) no se documentan en la información disponible para este repositorio.

## Capacidades

- Generación de texto: respuestas a preguntas, resúmenes, análisis de documentos y razonamiento general.
- Comprensión de imágenes: análisis de contenido visual, extracción de datos de imágenes y respuesta a preguntas sobre imágenes (image-text-to-text).
- Razonamiento y matemáticas: entrenado con datos matemáticos para consultas lógicas y simbólicas.
- Generación de código: exposición a código durante el entrenamiento para generar y explicar fragmentos de programación.
- Multilingüismo: soporte de más de 140 idiomas según la model card del modelo base.
- Conversación multi-turno: pipeline etiquetado como conversational.
- Compatibilidad con endpoints: etiqueta endpoints_compatible, lo que sugiere integración con servicios de inferencia estándar.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de entrada de 128K tokens, lo que permite incluir historiales largos o documentación de producto sin truncar.
- Análisis de documentos con imágenes: al aceptar imágenes de 896x896 codificadas en 256 tokens, puede procesar capturas, formularios o gráficos junto a texto para extraer información estructurada.
- Asistente de accesibilidad: descripción de imágenes y respuesta a preguntas sobre contenido visual en aplicaciones de lectura o navegación asistida.
- Generación y revisión de código en local: al ser un GGUF de 3,9B, puede ejecutarse en portátiles con llama.cpp para autocompletado, explicación de fragmentos o revisión básica sin depender de la nube.
- Resumen multilingüe: con soporte de más de 140 idiomas, adecuado para resumir artículos o correos en distintos idiomas en entornos con recursos limitados.
- Prototipado e investigación: su tamaño compacto y formato GGUF permiten experimentar con modelos multimodales en equipos de sobremesa, ideal para pruebas de concepto y evaluación de pipelines de visión-lenguaje.
- Educación y tutoría: respuestas a preguntas y explicaciones de conceptos con apoyo de imágenes (diagramas, gráficos) en contextos de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio. La model card del modelo base no incluye tablas de MMLU, HumanEval, GSM8K u otras métricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3,9B en GGUF, las estimaciones orientativas según cuantización serían aproximadamente 2,5-3 GB en Q4, 4-5 GB en Q8 y 8 GB en FP16, aunque estas cifras no están confirmadas en la información proporcionada.
- GPU recomendadas: no disponible en la información; por tamaño, cabría esperar ejecución en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 para despliegues de mayor throughput, pero sin datos oficiales.
- ¿Cabe en GPU consumer? Probablemente sí en GPUs con 8 GB o más de VRAM en cuantizaciones bajas, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: al ser formato GGUF, es compatible con llama.cpp y presumiblemente con Ollama; para vLLM o TGI sería necesario usar el modelo base en safetensors, no esta cuantización.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 3 4B IT (este repo, GGUF) | 3,9B | 128K entrada / 8192 salida | Sí (texto + imagen) | Gemma | GGUF |
| Gemma 3 1B IT | 1B (aprox.) | 32K entrada | Sí (texto + imagen) | Gemma | Safetensors / GGUF |
| Gemma 3 12B IT | 12B (aprox.) | 128K entrada | Sí (texto + imagen) | Gemma | Safetensors / GGUF |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer una comparación cuantitativa con modelos de otros fabricantes.

## Limitaciones y advertencias

- Alucinación: como todo modelo generativo, puede producir información incorrecta o inventada, especialmente en tareas de razonamiento o datos factuales.
- Sesgos: entrenado con datos web diversos; puede reflejar sesgos presentes en el corpus, aunque se aplicaron filtros de seguridad y datos sensibles.
- Cuantización de terceros: este repositorio no es oficial de Google DeepMind; la cuantización GGUF puede introducir degradación de calidad respecto al modelo base en safetensors. Se recomienda verificar la integridad y comparar con el original.
- Contexto de salida limitado: aunque la entrada admite 128K tokens, la salida está limitada a 8192 tokens, lo que restringe respuestas muy extensas.
- Idiomas: se declaran más de 140 idiomas, pero el rendimiento puede variar significativamente entre ellos; no hay datos por idioma en la información disponible.
- Licencia Gemma: el uso comercial está permitido bajo los términos de Google, que incluyen restricciones de uso aceptable; es necesario revisar dichos términos antes de desplegar en producción.
- Sin datos de benchmarks ni de hardware verificados para esta cuantización concreta, por lo que las estimaciones de VRAM y latencia son orientativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite validar su adopción ni calidad por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Q1337/gemma-3-4b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Página del modelo Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico de Gemma 3: https://goo.gle/Gemma3Report
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3
- Términos de uso: https://ai.google.dev/gemma/terms
