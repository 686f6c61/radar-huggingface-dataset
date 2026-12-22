# SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K

## Resumen

Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K es una cuantizacion GGUF en formato Q6_K del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El modelo original lo desarrolla Qwen, y esta version concreta la publica el usuario SirScalpel a partir de una cadena de derivados: Qwen/Qwen4-35B-A3B, ukisai/Swift-Qwen4-35B-A3B y OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. La ficha describe una cuantizacion de 7,31 bits por peso (48,01 GiB en un unico fichero) optimizada especificamente para Q6_K.

El modelo esta orientado a razonamiento, generacion de codigo y flujos conversacionales con ventanas de contexto muy largas (hasta 512K tokens segun la model card). Su relevancia practica radica en que permite ejecutar un MoE de 35B en hardware de consumo o en servidores con una sola GPU mediante llama.cpp, manteniendo un rendimiento declarado por encima del modelo base en BF16 en varios benchmarks de razonamiento.

La licencia es MITNC-1.0 (MIT con exclusion explicita para Anthropic, PBC y sus afiliados), mientras que los pesos originales de Qwen conservan su aviso Apache 2.0. El autor no publica la receta de construccion ni los detalles del injerto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); la model card indica 35B-A3B |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 262.144 recomendado; escalable a 524.288+ con KV cache q8_0 |
| Tipos de cuantizacion | Q6_K (7,31 BPW); unica variante publicada en este repo |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) para las modificaciones; Apache 2.0 para los pesos base de Qwen |
| Formato de pesos | GGUF (fichero unico de 48,01 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con capas de mezcla de expertos (MoE) de la familia Qwen4, identificado en llama.cpp con el identificador de arquitectura `qwen4exp`. Con 35B parametros totales y unos 3B activos por token, el coste computacional por token es mucho menor que el de un modelo denso de 35B, lo que explica que pueda ejecutarse con cuantizacion Q6_K en GPUs de consumo. La model card menciona soporte de modo de razonamiento extendido (`xhigh` reasoning), con etiquetas think, y una ventana de contexto declarada de 512K+ tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o RL de otro tipo en el modelo base. Tampoco se detalla el proceso de construccion de este derivado: el autor indica explicitamente que no publica la receta ("We don't publish the recipe") y describe el trabajo como un injerto de pesos ("grafting the weights") afinado para Q6_K. Los benchmarks declarados se obtuvieron con un motor de inferencia propio llamado Unicorn (fork `basalt`), cuya publicacion esta planificada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 262K por defecto, 512K+ con KV cache cuantizada).
- Razonamiento complejo en modo extendido (`xhigh` reasoning), con etiquetas think.
- Generacion y depuracion de codigo, segun los tags del repositorio (`coding`, `reasoning`).
- Razonamiento matematico y cientifico, respaldado por los resultados en AIME 2026 y GPQA-Diamond.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card menciona "long coding and multi-step agentic chains" como escenario de uso recomendado, aunque sin detallar el mecanismo.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Razonamiento cientifico y tecnico asistido: el modelo obtiene un 91,9% en GPQA-Diamond segun la medicion del autor, lo que lo hace adecuado para responder preguntas de nivel posgrado en fisica, quimica y biologia dentro de un asistente de investigacion.
- Generacion de codigo en pipelines de desarrollo: con Q6_K y llama-server se puede integrar como backend OpenAI-compatible para autocompletado, revision de codigo y generacion de tests en entornos con GPU unica.
- Agentes de codificacion multi-paso: la ventana de 262K tokens permite mantener en contexto repositorios completos o trazas largas de ejecucion, util para agentes que iteran sobre errores de compilacion o tests fallidos.
- Atencion al cliente automatizada: el contexto de 262K a 512K tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de producto inyectada en el prompt.
- Analisis de documentos extensos: informes tecnicos, contratos o articulos cientificos de cientos de miles de tokens pueden procesarse en una sola pasada gracias a la ventana declarada.
- Razonamiento matematico asistido: con un 96,7% en AIME 2026 segun el autor, es util para tutoria matematica y resolucion de problemas de competicion.
- Despliegue en estaciones de trabajo con GPU de consumo: el formato GGUF Q6_K y el soporte de llama.cpp permiten ejecutar el modelo localmente sin infraestructura de servidor.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B (BF16 base) | Scalpel Q6_K (medido) | Delta |
|---|---:|---:|---:|
| GPQA-Diamond | 86,9% | 91,9% (182/198) | +5,0 pp |
| MMLU-Pro | 84,9% | 85,5% | +0,6 pp |
| AIME 2026 | 94,0% | 96,7% | +2,7 pp |

Los resultados del modelo base son en precision completa BF16 y los del derivado se midieron sobre la cuantizacion Q6_K con temperatura 1.0, top_p 0.95, top_k 20 y modo de razonamiento `xhigh`, usando el motor propietario Unicorn. No se han publicado resultados independientes con llama.cpp en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 48 GiB solo para los pesos en Q6_K, mas la KV cache. Con contexto de 262.144 tokens y KV cache q8_0, la memoria adicional puede ser considerable y depende del numero de capas y cabezas, dato no disponible.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para contexto largo; una RTX 4090 de 24 GB no puede alojar los 48 GiB en una sola tarjeta.
- Cabe en consumer GPU: no en una unica GPU de consumo. Podria repartirse entre dos RTX 4090 (48 GB combinados) solo con margen muy ajustado y contexto reducido; no es una configuracion recomendada.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de arquitectura `qwen4exp`, Flash Attention activado y KV cache q8_0; tambien LM Studio y cualquier servidor compatible con la API de OpenAI.
- Latencia y throughput estimados: no disponible. Al ser un MoE con ~3B parametros activos, el throughput por token deberia ser alto en relacion con el tamano total, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | 512K+ | GPQA-D 86,9%, MMLU-Pro 84,9%, AIME 2026 94,0% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face (OBLITERATUS) |
| Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face (ukisai) |
| Scalpel Q6_K (este modelo) | 35B totales / ~3B activos (56,4B en metadatos) | 262K recomendado, 512K+ maximo | GPQA-D 91,9%, MMLU-Pro 85,5%, AIME 2026 96,7% | MITNC-1.0 + Apache 2.0 base | Hugging Face (SirScalpel) |

No se dispone de datos de benchmarks de los modelos intermedios de la cadena de derivacion, por lo que la comparativa se limita al modelo base y a este derivado.

## Limitaciones y advertencias

- Los benchmarks declarados se midieron con un motor de inferencia propietario (Unicorn), no con llama.cpp; el rendimiento real en llama.cpp puede diferir y no esta verificado de forma independiente.
- El autor no publica la receta de construccion ni los detalles del injerto de pesos, lo que dificulta auditar el origen y la integridad de las modificaciones.
- La licencia MITNC-1.0 excluye explicitamente a Anthropic, PBC, sus afiliados, empleados, crawlers, pipelines de entrenamiento y evaluacion, productos y modelos de investigacion internos; cualquier uso por parte de Anthropic queda prohibido.
- Los pesos base de Qwen conservan la licencia Apache 2.0, por lo que el uso comercial esta sujeto a ambas condiciones de forma acumulativa.
- Riesgo de alucinacion: no hay datos especificos sobre tasas de alucinacion en la informacion disponible; como cualquier LLM, el modelo puede generar contenido incorrecto con alta confianza.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingue homogeneo.
- La model card advierte de que bajar la temperatura (0,7) o aplicar `min_p` en ejecuciones largas puede inducir deriva por repeticion; se recomienda mantener T=1.0, top_p=0.95, top_k=20 y min_p=0.0.
- El contexto maximo de 512K+ requiere KV cache q8_0 y Flash Attention; sin estas opciones el contexto efectivo se reduce y el consumo de memoria aumenta.
- El repositorio tiene 574 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No hay informacion sobre soporte de tool calling, vision, audio ni capacidades de agentes verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K
- Fichero GGUF: https://huggingface.co/SirScalpel/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K/blob/main/Qwen4-35B-A3B-Oblit-Swift-Scalpel-Q6_K.gguf
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Derivado Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Derivado OBLITERATED: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
