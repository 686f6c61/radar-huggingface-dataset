# whwangovo/Vision-AutonoSearch-35B-A3B

## Resumen

Vision-AutonoSearch-35B-A3B es un checkpoint multimodal de tipo agente de búsqueda, desarrollado por el usuario whwangovo y obtenido mediante fine-tuning del modelo base Qwen/Qwen3.5-35B-A3B. Su propósito es la investigación visual autónoma: el modelo recibe una imagen junto con una instrucción en lenguaje natural y ejecuta un bucle de razonamiento con llamadas a herramientas para localizar, verificar y responder preguntas sobre el contenido de la imagen (por ejemplo, identificar objetos, personajes o lugares mediante búsqueda iterativa). El proyecto acompaña al trabajo "Vision-AutonoSearch: Learning to Investigate Images" y publica los conjuntos de datos VAI-SFT, VAI-RL y el benchmark VAIBench.

El modelo tiene 35.107.181.936 parámetros totales según los metadatos del Hub y una arquitectura de mezcla de expertos (MoE) heredada de la familia Qwen3.5, lo que implica que solo una fracción de los parámetros se activa por token. El repositorio ocupa 70,2 GB en formato safetensors. La licencia es Apache 2.0, lo que permite uso comercial con atribución. Se trata de un modelo recién publicado (diciembre de 2026) sin descargas ni likes registrados en el momento de la ficha, y sin datos públicos sobre benchmarks ni idiomas soportados.

Su relevancia radica en que combina visión, razonamiento multi-paso y uso de herramientas en un único checkpoint afinado específicamente para tareas de investigación visual, un nicho poco cubierto por modelos generalistas y útil para pipelines de verificación de hechos sobre imágenes, moderación de contenido visual o automatización de búsquedas inversas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo Qwen3.5 (`qwen3_5_moe`) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 70,2 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags del Hub es `qwen3_5_moe`, es decir, un transformer de mezcla de expertos de la familia Qwen3.5. El modelo base es Qwen/Qwen3.5-35B-A3B, del que hereda la estructura de 35.107.181.936 parámetros totales. Al ser MoE, solo se activa un subconjunto de parámetros por token, aunque el número exacto de parámetros activos no figura en la información disponible. No se han publicado detalles sobre el número de capas, la dimensión oculta, el número de expertos ni la estrategia de enrutamiento.

El entrenamiento se realizó mediante fine-tuning supervisado (SFT) y aprendizaje por refuerzo (RL) sobre el modelo base, según se deduce de los conjuntos de datos publicados: `whwangovo/VAI-SFT` y `whwangovo/VAI-RL`. El objetivo declarado es aprender a investigar imágenes, lo que implica que el modelo fue entrenado para emitir llamadas a herramientas de búsqueda en un bucle de razonamiento multi-paso. El repositorio incluye en la carpeta `inference/` los ficheros `system_prompt.txt`, `tools.json`, `vai_user_instruction.txt` y `vqa_user_template.txt`, que definen el prompt de sistema, las herramientas disponibles y las plantillas de instrucción para tareas de investigación visual y de respuesta visual a preguntas (VQA). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como DPO o RLHF más allá del RL mencionado.

## Capacidades

- Razonamiento visual multi-paso: el modelo ejecuta bucles de investigación sobre una imagen, combinando observación visual con llamadas a herramientas de búsqueda para refinar hipótesis.
- Uso de herramientas (tool calling): soporta llamadas a funciones definidas en `tools.json`, orientadas a búsqueda y verificación de información.
- Comportamiento de agente: está diseñado para operar como agente autónomo con planificación y ejecución de acciones secuenciales, según el nombre del proyecto ("AutonoSearch").
- Respuesta visual a preguntas (VQA): incluye plantilla específica (`vqa_user_template.txt`) para preguntas directas sobre imágenes.
- Procesamiento de imagen y texto: pipeline `image-text-to-text`, con entrada multimodal.
- Conversación multi-turno: el tag `conversational` indica soporte para diálogo, aunque no se detalla la longitud de contexto.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Generación de código, matemáticas, audio: no disponible.

## Casos de uso

- Verificación de hechos sobre imágenes: dado un titular o afirmación acompañada de una fotografía, el modelo puede lanzar búsquedas iterativas para identificar el lugar, el evento o las personas retratadas y contrastar la afirmación con fuentes externas. Es adecuado porque su fine-tuning está orientado precisamente a la investigación visual con herramientas.
- Moderación de contenido visual: en un pipeline de revisión, el modelo analiza una imagen sospechosa, busca coincidencias con bases de contenido conocido y devuelve una evaluación razonada. La combinación de visión y tool calling reduce falsos positivos frente a clasificadores de una sola pasada.
- Asistencia a personas con discapacidad visual: el modelo recibe una foto del entorno y responde preguntas complejas ("¿qué marca es este producto?", "¿dónde se fabricó?") investigando activamente en lugar de limitarse a describir la escena.
- Automatización de búsqueda inversa de productos: en comercio electrónico, el modelo identifica un artículo a partir de una foto y consulta catálogos mediante herramientas para devolver referencia, precio o disponibilidad.
- Análisis de patrimonio y turismo: identificación de monumentos, obras de arte o especies naturales a partir de fotografías, con búsqueda de contexto histórico o taxonómico y respuesta documentada.
- Investigación periodística y OSINT: el modelo puede rastrear la procedencia de una imagen (geolocalización, coincidencias en archivos) mediante búsquedas iterativas, útil para verificar material gráfico en redacciones.
- Pipelines de agentes multimodales: integración como componente de visión en un sistema mayor donde el agente principal delega la investigación visual en este checkpoint, aprovechando su formato de herramientas estandarizado en `tools.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto menciona un benchmark propio, `whwangovo/VAIBench`, pero no se incluyen cifras de rendimiento en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (70,2 GB en safetensors, presumiblemente en bf16/fp16), la inferencia en precisión completa requeriría del orden de 70 GB de VRAM más overhead de activaciones y caché KV. Con cuantización a 8 bits se reduciría aproximadamente a la mitad y a 4 bits a una cuarta parte, pero no se han publicado cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por tamaño, un despliegue en precisión completa encajaría en GPU de 80 GB (A100 80GB, H100 80GB) o en configuraciones multi-GPU. En consumer GPU solo sería viable con cuantizaciones agresivas no publicadas.
- Cabe en consumer GPU: no disponible; sin cuantizaciones publicadas no puede confirmarse. Una RTX 4090 (24 GB) requeriría cuantización de 4 bits o inferior, no disponible en el repo.
- Opciones de despliegue: no disponible. El repo incluye prompts y definiciones de herramientas en `inference/`, pero no se documentan servidores compatibles (vLLM, TGI, llama.cpp, Ollama). Al ser safetensors y arquitectura Qwen3.5 MoE, vLLM o TGI serían candidatos habituales, pero no está confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision-AutonoSearch-35B-A3B | 35,1 B (MoE) | no disponible | Agente de busqueda visual | Apache 2.0 | Hugging Face, repo reciente |
| Qwen/Qwen3.5-35B-A3B (modelo base) | 35,1 B (MoE) | no disponible | Multimodal generalista | no disponible en esta ficha | Hugging Face |
| Modelos de VQA generalistas (p. ej. familia Qwen-VL) | no disponible | no disponible | VQA sin bucle de busqueda | no disponible | Hugging Face |

La comparativa cuantitativa con alternativas no está disponible: no se han publicado benchmarks del checkpoint ni datos de contexto que permitan contrastarlo con otros modelos de la misma categoría. La diferencia cualitativa principal frente al modelo base Qwen3.5-35B-A3B es el fine-tuning específico para investigación visual con herramientas (SFT + RL sobre VAI-SFT y VAI-RL).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un fine-tuning sobre Qwen3.5, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no cuantificado. En tareas de agente con búsqueda, el riesgo de que el modelo invente resultados de herramientas o fuentes es relevante y no se han publicado evaluaciones al respecto.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; la model card está en inglés y las plantillas de inferencia también, por lo que el comportamiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No se declaran restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, lo que indica ausencia de validación comunitaria. No hay cuantizaciones publicadas, ni benchmarks, ni documentación de latencia. El tamaño de 70,2 GB dificulta el despliegue en infraestructura modesta. Es imprescindible usar los ficheros de `inference/` (prompt de sistema, herramientas y plantillas) para reproducir el comportamiento esperado; sin ellos el checkpoint puede degradarse a un VQA genérico.
- Dependencia de herramientas externas: el modelo asume la disponibilidad de las herramientas definidas en `tools.json`; si no se proporcionan, el bucle de investigación no puede ejecutarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whwangovo/Vision-AutonoSearch-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Código: https://github.com/whwangovo/Vision-AutonoSearch
- Dataset SFT: https://huggingface.co/datasets/whwangovo/VAI-SFT
- Dataset RL: https://huggingface.co/datasets/whwangovo/VAI-RL
- Benchmark: https://huggingface.co/datasets/whwangovo/VAIBench
