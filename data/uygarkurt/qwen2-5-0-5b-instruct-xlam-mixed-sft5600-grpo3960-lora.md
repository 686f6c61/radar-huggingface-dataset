# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo3960-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo3960-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por Uygar Kurt. Su propósito es especializar un modelo de lenguaje de muy pequeño tamaño (0,5 mil millones de parámetros) en la generación estructurada de llamadas a herramientas (tool calling) y en la abstención cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. El adaptador se entrena en dos fases: un ajuste supervisado (SFT) de 5.600 actualizaciones seguido de un entrenamiento con Group Relative Policy Optimization (GRPO) de 3.960 actualizaciones, ambas sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`.

La relevancia de este modelo radica en que demuestra que es posible especializar un modelo de 0,5B en una tarea concreta de function calling con un coste computacional muy reducido (3,1 horas de entrenamiento en una GPU de consumo, según el paper asociado). El resultado es un adaptador que mejora la precisión de llamadas a herramientas exactas (xLAM ETC) del 77,61% al 79,49% y la precisión de nombre de función (xLAM FNA) se mantiene en torno al 97,4%, con una mejora notable en la tasa de abstención correcta ante herramientas irrelevantes (del 49,46% al 54,90%).

El modelo está pensado para escenarios de despliegue en entornos con recursos limitados, donde se necesita un agente capaz de decidir cuándo invocar una herramienta y cuándo no, sin requerir infraestructura de GPU de datacenter. La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-0.5B-Instruct, con un contexto nativo de 32.768 tokens (según las especificaciones públicas de Qwen2.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA añade un número reducido de parámetros entrenables no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la información proporcionada (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estándar como GPTQ, AWQ y GGUF, pero no se detallan en la model card) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar, 24 capas, dimensión oculta de 896 y 14 cabezas de atención (2 cabezas KV por grupo), según las especificaciones públicas de la familia Qwen2.5. El adaptador LoRA se entrena en dos etapas secuenciales: primero un SFT de 5.600 actualizaciones (0,9 horas) y después una continuación con GRPO de 3.960 actualizaciones (2,2 horas), sumando 3,1 horas de entrenamiento en total. Ambas etapas usan el dataset mixto `uygarkurt/xlam-tool-calling-mixed`, que combina ejemplos de tool calling con casos de abstención ante herramientas irrelevantes.

La innovación técnica principal es el uso de GRPO para refinar la política de llamadas a herramientas tras el SFT, lo que permite mejorar la precisión exacta de llamadas (xLAM ETC) y, sobre todo, la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes (Relevance/Irrelevance). El entrenamiento se realizó con la herramienta Post-Training Lab del autor y se documenta en el paper "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU". No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su nombre.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado con nombre de función y argumentos.
- Abstención ante herramientas irrelevantes: el modelo puede decidir no invocar ninguna herramienta cuando las ofrecidas no son pertinentes para la consulta.
- Razonamiento multi-paso limitado: el adaptador está orientado a la selección y generación de llamadas, no a cadenas de razonamiento largas.
- Capacidades matemáticas y de conocimiento general limitadas por el tamaño del modelo base (MMLU 38,74%, MATH-500 17,20%).
- Cumplimiento de instrucciones (IFEval 33,09% en precisión estricta a nivel de prompt).
- No se documenta soporte de visión, audio ni modo thinking explícito.
- Multilingüismo: solo inglés declarado.

## Casos de uso

- Agentes de automatización de tareas con APIs: el modelo puede recibir un conjunto de herramientas (por ejemplo, consultas a bases de datos, envío de correos, operaciones CRUD) y generar la llamada estructurada correcta, con una precisión de nombre de función del 97,38% en el holdout de xLAM, lo que lo hace adecuado para pipelines donde el enrutamiento de funciones es crítico.
- Enrutamiento de consultas en asistentes virtuales: gracias a su capacidad de abstención (54,90% en el subset de irrelevancia), puede decidir cuándo una consulta no requiere herramienta y debe responderse directamente o derivarse a un humano, reduciendo llamadas erróneas.
- Despliegue en dispositivos de borde o entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,5B, puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3060/4060) o incluso en CPU con cuantización, lo que permite integrar function calling en aplicaciones locales sin depender de la nube.
- Prototipado rápido de agentes tool-augmented: investigadores pueden cargar el adaptador sobre Qwen2.5-0.5B-Instruct con PEFT y evaluar flujos de tool calling en minutos, sin necesidad de infraestructura de entrenamiento.
- Filtrado y clasificación de intenciones en pipelines de datos: el modelo puede clasificar si una consulta requiere una herramienta concreta y emitir la llamada correspondiente, útil para preprocesar tickets o mensajes en sistemas de soporte.
- Educación y experimentación en post-entrenamiento: el adaptador y su receta (SFT + GRPO en 3,1 horas) sirven como caso de estudio reproducible para entender cómo el RL con GRPO mejora la abstención y la precisión de tool calling en modelos pequeños.
- Integración en asistentes de línea de comandos o IDE: puede generar llamadas a funciones locales (por ejemplo, ejecutar comandos, consultar archivos) en herramientas de desarrollo, siempre que el conjunto de herramientas sea acotado y bien definido.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el adaptador SFT inicial con el adaptador final SFT + GRPO. Todas las puntuaciones son porcentajes.

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial | SFT 5.600 | 39,42% | 18,00% | 31,24% | 77,61% | 97,46% | 53,04% | 83,33% | 49,46% | 0,9 |
| SFT + GRPO (este adaptador) | GRPO 3.960 | 38,74% | 17,20% | 33,09% | 79,49% | 97,38% | 57,59% | 83,33% | 54,90% | 3,1 |

Notas de la model card: xLAM ETC es precisión exacta de llamada a herramienta; xLAM FNA es precisión de nombre de función; estas puntuaciones usan el holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance reportan los subconjuntos de relevancia seleccionados. IFEval usa precisión estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 requiere aproximadamente 1 GB de VRAM; en cuantización de 8 bits, en torno a 0,5-0,7 GB; en 4 bits, menos de 0,5 GB. El adaptador LoRA añade una sobrecarga mínima. Estas cifras son estimaciones basadas en el tamaño del modelo base, no datos publicados en la model card.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente, como RTX 3060, RTX 4060, RTX 4090, o incluso GPUs integradas con suficiente memoria compartida. Para entrenamiento, el paper indica que se usó una GPU de consumo (no se especifica el modelo exacto en la información proporcionada).
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales con al menos 2 GB de VRAM para fp16, y en muchas integradas con cuantización.
- Opciones de despliegue: el adaptador se carga con PEFT sobre transformers; para servir en producción se puede usar vLLM, TGI o llama.cpp (este último requiere convertir el modelo base + adaptador a GGUF, no documentado en la model card). Ollama también es viable fusionando el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño de 0,5B, se espera un throughput alto en GPU de consumo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA) | 0,5B | 32.768 | Especializado (xLAM ETC 79,49%, FNA 97,38%) | No disponible | Hugging Face (33 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Genérico, sin especialización | Apache 2.0 (según Qwen) | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Genérico, mejor rendimiento general | Apache 2.0 (según Qwen) | Hugging Face |
| xLAM-1B (Salesforce) | 1B | No disponible | Especializado en function calling | No disponible en la información | Hugging Face |

La comparativa con xLAM-1B es pertinente por ser un modelo especializado en tool calling de tamaño similar, pero no se dispone de sus métricas exactas en la información proporcionada para una comparación numérica directa. El adaptador de este repositorio se distingue por su receta reproducible de SFT + GRPO y por su énfasis en la abstención, un aspecto poco cubierto en adaptadores genéricos.

## Limitaciones y advertencias

- El modelo base es de 0,5B, por lo que su conocimiento general y su capacidad de razonamiento son limitados (MMLU 38,74%, MATH-500 17,20%); no es adecuado para tareas que requieran conocimiento factual extenso o matemáticas complejas.
- Riesgo de alucinación en la generación de argumentos de llamadas: aunque la precisión de nombre de función es alta (97,38%), los argumentos pueden ser incorrectos o inventados, especialmente con esquemas de herramientas complejos.
- Solo soporta inglés de forma declarada; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- La licencia no está disponible en la información proporcionada, lo que impide confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base (Qwen2.5-0.5B-Instruct, Apache 2.0 según Qwen) y contactar con el autor para aclarar la del adaptador.
- El adaptador se distribuye como pesos PEFT; requiere cargar el modelo base Qwen2.5-0.5B-Instruct por separado, lo que añade complejidad de despliegue frente a un modelo fusionado.
- Las métricas de benchmarks son específicas del estudio (subconjuntos seleccionados de BFCL-v3 y holdout de xLAM con 700 ejemplos omitidos), por lo que no son directamente comparables con resultados publicados de otros modelos en los benchmarks completos.
- El modelo está entrenado para un conjunto acotado de herramientas; generalizar a esquemas de funciones muy distintos o a dominios no vistos puede degradar el rendimiento.
- No se documentan sesgos específicos, pero al heredar el modelo base Qwen2.5, puede reproducir sesgos presentes en sus datos de entrenamiento.
- El repositorio tiene muy pocas descargas (33) y nula validación comunitaria (0 likes), por lo que no hay evidencia externa de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo3960-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
