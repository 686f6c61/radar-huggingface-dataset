# nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm

## Resumen

Qwen3.5-9B-Brainwaves-X-SmolSwarm es un modelo de fusión experimental creado por el usuario nightmedia a partir de dos modelos base de 9B: Qwen3.5-9B-Brainwaves-X (del mismo autor, con peso 1,6) y HuggingFaceSwarms/SmolSwarm-9B (peso 0,4). El modelo está orientado a tareas de razonamiento, código, matemáticas, STEM y escritura creativa, con etiquetas que indican soporte de chain-of-thought y ventanas de contexto de 256k y hasta 1M de tokens, además de decodificación especulativa y multi-token prediction.

Se trata de un modelo multimodal de tipo image-text-to-text, con 9.619.549.936 parámetros totales en precisión bf16 y un tamaño de repositorio de 19,3 GB. La fusión se realizó mediante mergekit con el método nuslerp, y su autor lo publica como un experimento sin revisión completa (el propio autor indica que la revisión de trazas con Claude está en curso y que debe usarse bajo responsabilidad del usuario). A pesar de su carácter experimental, la model card aporta datos de evaluación interna sobre benchmarks tipo ARC, BoolQ, HellaSwag, OBQA, PIQA y WinoGrande, así como mediciones de perplejidad, memoria pico y velocidad de generación para distintas cuantizaciones.

Su relevancia actual reside en que combina un modelo con etiquetado de razonamiento y contexto largo con un modelo de enjambre (SmolSwarm) orientado a escritura y creatividad, y publica métricas comparativas de cuantización (bf16, oQ8e-mtp, mxfp8, q8-hi, q6-hi) que permiten estimar el coste de despliegue en GPUs de consumo y en configuraciones más grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Qwen3.5), derivada por fusión de modelos (mergekit, método nuslerp) |
| Parametros totales | 9.619.549.936 |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 256k y 1M según etiquetas de la model card; no se especifica cuál aplica a esta fusión concreta |
| Tipos de cuantizacion | bf16, oQ8e-mtp, mxfp8, q8-hi, q6-hi (según datos de la model card) |
| Idiomas soportados | en, zh, ja, es (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (según tags del Hub); también se mencionan omlx y mlx como librerías compatibles |

## Arquitectura y entrenamiento

El modelo es una fusión por pesos de dos modelos de 9B. Según la receta publicada por el autor, se combinó nightmedia/Qwen3.5-9B-Brainwaves-X con peso 1,6 y HuggingFaceSwarms/SmolSwarm-9B con peso 0,4 mediante el método nuslerp de mergekit en formato bfloat16. La arquitectura subyacente corresponde a la familia Qwen3.5, un transformer multimodal con capacidades de image-text-to-text y etiquetas que mencionan razonamiento explícito con cadenas de pensamiento largas y multi-token prediction.

La información disponible no detalla el proceso de entrenamiento de los modelos base (número de tokens, composición del dataset o si emplearon RLHF o DPO), más allá de las etiquetas que mencionan distilación desde coder-flash y claude, datos de polaris y polaris-alpha, y soporte de decodificación especulativa. La model card incluye trazas de conversación extensas con evaluación informal del comportamiento del modelo en tareas de escritura creativa y razonamiento profundo, pero esa información no sustituye una documentación formal de entrenamiento.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, chino, japonés y español.
- Razonamiento con cadena de pensamiento (chain-of-thought y long-CoT), incluyendo deliberaciones extensas antes de responder.
- Resolución de problemas matemáticos y de STEM, según las etiquetas declaradas.
- Generación y análisis de código.
- Capacidad multimodal de entrada imagen + texto (pipeline image-text-to-text).
- Escritura creativa y de ficción: generación de tramas, subtramas, continuaciones de escenas, narración en múltiples géneros y roleplaying.
- Soporte de decodificación especulativa y multi-token prediction.
- Compatibilidad con endpoints del Hub de Hugging Face.
- Casos de investigación y exploración experimental (etiqueta "experimental").

## Casos de uso

- Generación de narrativa y ficción interactiva: el modelo está especialmente orientado por sus etiquetas a trama, subtrama, continuaciones de escena y roleplaying; puede usarse en plataformas de escritura asistida o juegos narrativos donde se necesita creatividad y coherencia de estilo.
- Asistente de razonamiento largo para investigación: sus etiquetas de chain-of-thought y contexto extendido permiten deliberaciones de decenas de segundos sobre problemas complejos, útiles como borrador de análisis en entornos de investigación.
- Generación y revisión de código en prototipos: la etiqueta de código y la herencia de Qwen3.5 lo hacen apto para autocompletar y revisar código en herramientas de desarrollo, aunque conviene validar sus salidas en pipelines reales.
- Apoyo educativo en matemáticas y STEM: puede explicar problemas paso a paso mediante cadenas de pensamiento, ideal para tutores interactivos en secundaria y universidad.
- Descripción de imágenes a texto: su naturaleza image-text-to-text permite generar descripciones y etiquetas de imágenes en aplicaciones de accesibilidad o catalogación de contenido.
- Experimentación con cuantización y despliegue eficiente: la model card publica mediciones de perplejidad, memoria pico (24,69 GB en bf16 frente a 16,02 GB en mxfp8) y velocidad (hasta 800 tokens/s en bf16 y 682 en oQ8e-mtp), lo que lo hace útil para estudiar el equilibrio entre calidad y recursos en GPUs de gama alta y media.
- Generación asistida de guiones y documentación creativa: puede aplicarse a redacción de escenas, diálogos y descripciones largas para industrias creativas, dado su soporte multilingüe y de角色/roleplay.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y son internos ("brainwaves"). Los números se indican tal como se publicaron.

| Modelo / cuantizacion | ARC | ARC-e | BoolQ | HellaSwag | OBQA | PIQA | WinoGrande | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves-X-SmolSwarm bf16 | 0,692 | 0,877 | 0,904 | 0,768 | 0,514 | 0,805 | 0,710 | 4,086 ± 0,026 | 24,69 GB | 800 |
| Qwen3.5-9B-Brainwaves-X-SmolSwarm oQ8e-mtp | 0,694 | 0,876 | 0,904 | 0,767 | 0,512 | 0,805 | 0,711 | 4,086 ± 0,026 | 16,30 GB | 682 |
| Qwen3.5-9B-Brainwaves-X-SmolSwarm mxfp8 | 0,692 | 0,872 | 0,903 | 0,768 | 0,510 | 0,805 | 0,712 | 4,090 ± 0,026 | 16,02 GB | 658 |
| Qwen3.5-9B-Brainwaves-X (base 1) bf16 | 0,696 | 0,877 | 0,905 | 0,775 | 0,522 | 0,804 | 0,725 | 4,090 ± 0,026 | 24,69 GB | 833 |
| Qwen3.5-9B-Brainwaves-X (base 1) mxfp8 | 0,700 | 0,875 | 0,906 | 0,774 | 0,526 | 0,802 | 0,725 | 4,097 ± 0,026 | 16,02 GB | 670 |
| SmolSwarm-9B mxfp8 | 0,602 | 0,776 | 0,891 | 0,697 | 0,450 | 0,776 | 0,669 | No disponible | No disponible | No disponible |
| SmolSwarm-9B q8-hi | 0,602 | 0,769 | 0,891 | 0,698 | 0,452 | 0,774 | 0,674 | No disponible | No disponible | No disponible |

Observaciones: la fusión se queda muy cerca del componente principal (Brainwaves-X) en ARC, BoolQ, PIQA y WinoGrande, con ligeras pérdidas en HellaSwag y OBQA respecto a Brainwaves-X, mientras que supera claramente al componente SmolSwarm en todos los benchmarks reportados. No hay datos de benchmarks de código, matemáticas o generación larga publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: 24,69 GB de memoria pico según la medición publicada, lo que requiere GPUs de 32 GB o más (por ejemplo, A100 40 GB, H100, RTX 6000 Ada) para trabajar con margen.
- Con cuantización oQ8e-mtp: 16,30 GB de memoria pico; con mxfp8: 16,02 GB. Esto permite ejecución en GPUs de 24 GB (RTX 4090, RTX 3090, A5000) y, con margen justo, en GPUs de 20 GB.
- No cabe en GPUs de consumo de 8-12 GB en las configuraciones de precisión publicadas; sería necesario explorar cuantizaciones adicionales no documentadas en la model card.
- Velocidad publicada: 800 tokens/s en bf16, 682 tokens/s en oQ8e-mtp y 658 tokens/s en mxfp8; la medición corresponde a un hardware no especificado, por lo que no debe extrapolarse sin validar.
- Opciones de despliegue: transformers (librería indicada en el Hub), compatibilidad con endpoints del Hub; la model card menciona también omlx y mlx, orientado a entornos de Apple.
- No se publican datos de latencia por petición ni de throughput bajo batching en serving.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmarks internos) | Licencia | Estado |
|---|---|---|---|---|---|
| nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm | 9,62B | 256k/1M según etiquetas | ARC 0,692; BoolQ 0,904; PIQA 0,805; WinoGrande 0,710 | Apache 2.0 | Experimental, no revisado completamente |
| nightmedia/Qwen3.5-9B-Brainwaves-X | 9B aprox. | 256k/1M según etiquetas | ARC 0,696; BoolQ 0,905; PIQA 0,804; WinoGrande 0,725 | No disponible | Base del merge, release propio |
| HuggingFaceSwarms/SmolSwarm-9B | 9B aprox. | No disponible | ARC 0,602; BoolQ 0,891; PIQA 0,776; WinoGrande 0,669 | No disponible | Base del merge |
| Alternativas de 9B de la familia Qwen3.5 | 9B aprox. | 128k-256k (no confirmado para esta release) | No disponible en la información proporcionada | No disponible | No disponible |

La comparativa directa más fiable es frente a sus dos modelos base: la fusión combina el rendimiento del componente Brainwaves-X (que domina con peso 1,6) con el sesgo creativo y de enjambre de SmolSwarm, manteniendo un perfil de benchmarks casi idéntico al primero.

## Limitaciones y advertencias

- El propio autor indica que la revisión de trazas del modelo con Claude está en curso y advierte de que debe usarse bajo responsabilidad del usuario: es un modelo experimental, no validado para producción crítica.
- La model card contiene evaluaciones informales y conversaciones largas con marcas de razonamiento; hay riesgo de confundir ese material promocional con documentación técnica formal. No se han publicado detalles de los datasets de entrenamiento.
- No se dispone de información sobre sesgos ni de evaluaciones de seguridad o alucinación; en tareas factuales sin herramientas externas (búsqueda, código) el riesgo de confabulación es relevante y el propio material del autor lo discute.
- Aunque las etiquetas indican contexto de 256k y 1M, no se especifica qué modelo base lo soporta, el método de extensión ni si la fusión preserva la ventana completa; la memoria pico de 24,69 GB en bf16 no tiene en cuenta el crecimiento de KV cache a contextos largos.
- La cobertura multilingüe declarada (en, zh, ja, es) no está acompañada de benchmarks por idioma; la calidad en español y japonés no está verificada públicamente.
- La licencia Apache 2.0 permite uso comercial, pero el origen de los modelos base y de los datos de destilación (menciones a claude, coder-flash, polaris) puede introducir obligaciones adicionales no documentadas; conviene auditar antes de desplegar en producción.
- La clasificación de "image-text-to-text" viene del pipeline declarado en el Hub, pero no se documenta el soporte visual real en la fusión; no usar como capacidad confirmada sin pruebas.
- Los benchmarks publicados son internos y de tipo multiple choice, con una sola ejecución y sin barras de error en la mayoría de las columnas; no equivalen a evaluaciones estandarizadas de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X-SmolSwarm
- Modelo base 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base 2: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/67b0caceb06805a4370c44c5/uCBS4cO909jhyTGq5oQMU.png
- Projecto mergekit (herramienta de fusión referenciada por el autor): https://github.com/arcee-ai/mergekit
