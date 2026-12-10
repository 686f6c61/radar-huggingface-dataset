# Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix

## Resumen

MiniCPM5-1B-Tenstorrent-Tensix es una versión cuantizada del modelo MiniCPM5-1B de OpenBMB, adaptada para su ejecución en aceleradores Tenstorrent basados en la arquitectura Tensix (por ejemplo, Blackhole). La ha publicado Xylolabs, que aplica GPTQ sobre las proyecciones de atención y MLP del decodificador de 24 capas y empaqueta los pesos en el formato de teselas nativo de Tenstorrent, manteniendo en BF16 los embeddings, la LM head y las normalizaciones.

El modelo subyacente es un transformer denso de 1B parámetros (1.080.632.832 en total, 679.552.512 sin embeddings) con arquitectura LlamaForCausalLM, atención GQA (16 cabezas de consulta y 2 de clave-valor) y una ventana de contexto de 131.072 tokens. Está diseñado para despliegue local, asistentes en dispositivo y flujos de agente con tool calling, y soporta razonamiento híbrido mediante etiquetas think conmutables por plantilla.

La relevancia de esta ficha concreta reside en que no es un modelo nuevo, sino un artefacto de despliegue: permite ejecutar MiniCPM5-1B sobre hardware Tenstorrent con pesos empaquetados de 1,524 GB y 11,28 bits por peso en su variante BFP8. Las mediciones de calidad (KL frente a BF16 y validación de respuestas) están marcadas como pendientes en la model card, lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso causal, LlamaForCausalLM (modelo base); pesos empaquetados en teselas Tenstorrent Tensix con GPTQ |
| Parámetros totales | 1.080.632.832 (679.552.512 sin embeddings) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | BFP8 (Xylolabs BFP8, 11,28 bits por peso); embeddings, LM head y normalizaciones en BF16; GPTQ en proyecciones de atención y MLP |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en teselas nativas Tensix (carpeta `bfp8/`, 1,524 GB); requieren desempaquetado a rejilla BF16 antes de cargar |
| Capas | 24 |
| Cabezas de atención | 16 (Q), 2 (KV), GQA |
| Tamaño del repo | 1,5 GB |
| Modelo base | openbmb/MiniCPM5-1B (revisión fijada `ac83f813ba7da263c51a9f3ec37c2072597e54af`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only estándar de tipo LlamaForCausalLM con 24 capas, atención GQA de 16 cabezas de consulta y 2 de clave-valor, y 1.080 millones de parámetros totales de los cuales 679 millones no pertenecen a los embeddings. La model card del autor original indica que la versión final se sometió a post-entrenamiento con RL y OPD (on-policy distillation), partiendo de checkpoints intermedios SFT y de preentrenamiento que OpenBMB publica por separado. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se enlaza UltraData como recurso de datos.

La innovación de este artefacto es el pipeline de cuantización y empaquetado: Xylolabs aplica GPTQ a las proyecciones de atención y MLP, empaqueta los pesos en teselas nativas de Tenstorrent y conserva en BF16 los componentes sensibles (embeddings, LM head y normalizaciones). Según la model card, el desempaquetado de las teselas reproduce exactamente los valores de la rejilla BF16, las teselas empaquetadas usan cero positivo y la rejilla decodificada superó la comprobación de capa `ttsim` de Blackhole. Las mediciones completas de KL y de calidad de respuesta en GPU están pendientes.

## Capacidades

- Generación de texto y razonamiento híbrido: la plantilla de chat incorpora etiquetas think y el modo deliberado se activa o desactiva con el parámetro `enable_thinking`, de modo que el mismo checkpoint sirve como asistente rápido o como razonador pausado.
- Generación de código: OpenBMB destaca la generación de código como uno de los dominios donde el modelo de 1B muestra ventaja frente a otros modelos de su clase.
- Uso de herramientas y agentes: soporte nativo de tool calling y flujos agénticos de varios pasos, señalado como el punto más fuerte del modelo en la comparativa del autor.
- Razonamiento difícil: el post-entrenamiento con RL y OPD está orientado a mejorar tareas de razonamiento complejo dentro de la clase 1B.
- Contexto largo: ventana de 131.072 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Multilingüismo limitado: inglés y chino (en, zh); no se declaran otros idiomas.
- Despliegue en dispositivo: el tamaño reducido y las variantes GGUF y MLX del modelo base permiten ejecución local en hardware de consumo.
- Ejecución en Tenstorrent: el artefacto cuantizado permite cargar el modelo en aceleradores Tensix mediante el runner de Xylolabs.

## Casos de uso

- Asistentes locales en dispositivo: con 1B parámetros y variantes GGUF o MLX del modelo base, se puede desplegar un asistente conversacional en portátiles o estaciones de trabajo sin GPU dedicada, usando el modo sin razonamiento para respuestas rápidas.
- Agentes de tool calling: el modelo está optimizado para invocar funciones y encadenar pasos; se integraría como planificador ligero en pipelines donde cada llamada a herramienta se valida y ejecuta en un servicio externo.
- Generación de código en entornos con recursos limitados: útil para autocompletado, generación de tests o refactorizaciones pequeñas dentro de IDE o CI, donde un modelo de 1B reduce coste y latencia frente a alternativas mayores.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir contratos, informes o hilos de correo completos en una sola pasada, sin troceado agresivo.
- Evaluación y prototipado en hardware Tenstorrent: el artefacto BFP8 sirve para validar pipelines de inferencia sobre aceleradores Tensix (por ejemplo, Blackhole) antes de escalar a modelos mayores, con un consumo de 1,524 GB de pesos empaquetados.
- Razonamiento matemático y lógico de complejidad media: activando el modo think, el modelo puede resolver problemas de varios pasos en entornos educativos o de validación automática, con la ventaja de que el mismo checkpoint cubre ambos modos.
- Chat multilingüe inglés-chino: atención al cliente o soporte interno en organizaciones que operan en esos dos idiomas, aprovechando el soporte declarado por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del artefacto cuantizado indica que las mediciones de KL medio frente a BF16 y la validación de respuestas en GPU completa están pendientes; solo se confirma que el desempaquetado reproduce la rejilla BF16 y que la comprobación de capa `ttsim` de Blackhole se superó. La model card del modelo base menciona un estado del arte en la clase 1B y enlaza una comparativa por dominios, pero no incluye cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto BFP8 ocupa 1,524 GB de pesos empaquetados; tras desempaquetar a rejilla BF16 el espacio en memoria aumenta, por lo que conviene reservar al menos 2-3 GB para pesos y activaciones en el acelerador Tensix.
- Hardware objetivo: aceleradores Tenstorrent basados en Tensix, con validación de capa realizada sobre el simulador `ttsim` de Blackhole; no está pensado para GPU convencional en este formato.
- GPU de consumo: este artefacto concreto no se ejecuta en GPU estándar; para RTX 4090, Apple Silicon u otras plataformas conviene usar las variantes del modelo base (BF16, GGUF o MLX 4-bit), que caben holgadamente en 8 GB de VRAM o memoria unificada.
- Opciones de despliegue: `tensix-bfp-gptq` para desempaquetar y `tensix-runner` para inferencia en Tensix; para el modelo base, llama.cpp, Ollama, LM Studio, MLX y los backends habituales de Hugging Face.
- Latencia y throughput: no disponibles para el artefacto Tensix; las mediciones completas están pendientes según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-1B-Tenstorrent-Tensix (este) | 1,08B | 131.072 | Apache 2.0 | Hugging Face, formato Tensix | Cuantización BFP8 para Tenstorrent; calidad pendiente de validar |
| MiniCPM5-1B (OpenBMB) | 1,08B | 131.072 | Apache 2.0 | Hugging Face, ModelScope, GGUF, MLX | Checkpoint BF16 de referencia con post-entrenamiento RL + OPD |
| MiniCPM5-1B-SFT / Base | 1,08B | 131.072 | Apache 2.0 | Hugging Face, ModelScope | Checkpoints intermedios antes de RL/OPD, útiles para fine-tuning |
| Alternativas de clase 1B (p. ej. Qwen o Llama de tamaño similar) | ~1B | variable | variable | amplia | No se dispone de datos comparativos numéricos en la información proporcionada |

## Limitaciones y advertencias

- Calidad no validada en este artefacto: la model card marca como pendientes el KL medio frente a BF16 y la validación de respuestas en GPU completa, por lo que no hay garantía medida de que la cuantización BFP8 preserve la calidad del modelo original.
- Formato específico de hardware: los pesos están empaquetados en teselas Tensix y requieren desempaquetado con `tensix-bfp-gptq`; no son cargables directamente por transformers, llama.cpp ni vLLM.
- Idiomas limitados: solo inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: como todo modelo de 1B, la precisión factual es limitada y el modo de razonamiento no elimina errores en dominios especializados.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; es previsible que herede los sesgos de los datos de preentrenamiento y post-entrenamiento del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por si añade atribuciones adicionales.
- Madurez del ecosistema: el artefacto tiene cero descargas y cero likes en el momento de la consulta, y las herramientas de Xylolabs están fijadas a revisiones concretas de sus repositorios, lo que reduce la garantía de mantenimiento a largo plazo.
- Contexto largo: aunque se declaran 131.072 tokens, el rendimiento efectivo en contextos muy largos no está verificado en esta cuantización.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Revisión fijada del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Variante SFT: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Variante Base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Variante GGUF: https://huggingface.co/openbmb/MiniCPM5-1B-GGUF
- Variante MLX: https://huggingface.co/openbmb/MiniCPM5-1B-MLX
- ModelScope del modelo base: https://www.modelscope.cn/models/OpenBMB/MiniCPM5-1B
- Informe técnico MiniCPM: https://arxiv.org/pdf/2506.07900
- Wiki de MiniCPM: https://openbmb.cn/docs/
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- MiniCPM Desk Pet: https://github.com/OpenBMB/MiniCPM-Desk-Pet
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-1B-Demo
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/0f09907e77ef694f0741a2afd50bf2a65e9b4c54
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/00823de3459c11e4f02f2f272b9dfb450f9e9aad
