# shimulbaral/baral-ai-1.0-merged

## Resumen

Baral AI 1.0 (baral-ai-1.0-merged) es un ajuste fino del modelo Qwen2.5-3B-Instruct realizado por Shimul Baral, orientado a funcionar como asistente conversacional en bengalí. Parte de la version cuantizada a 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y publica los pesos fusionados (merged) en formato safetensors para su uso directo con transformers.

El modelo resuelve un nicho concreto: la atencion en bengalí, incluyendo dialectos regionales, texto "banglish" (bengalí escrito con alfabeto latino), correccion gramatical y creacion o discusion de poesía bengalí. Su relevancia radica en que los modelos generalistas de 3B parametros tienen un rendimiento desigual en bengalí, y este ajuste busca cubrir ese hueco con un modelo pequeno, desplegable en hardware de consumo y con licencia Apache 2.0.

Al estar construido sobre Qwen2.5-3B-Instruct, hereda la arquitectura Qwen2 (transformer decoder-only decoder con RoPE y GQA) y su ventana de contexto nativa, aunque la model card no detalla estos parametros. El repositorio ocupa 37,0 GB, un tamano desproporcionado frente a los 3.085.938.688 parametros del modelo, lo que sugiere la inclusion de checkpoints intermedios o artefactos de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, no confirmada) |
| Tipos de cuantizacion | El modelo publicado esta fusionado en safetensors sin cuantizar; el base de entrenamiento era bnb-4bit. Cuantizaciones GGUF/AWQ no disponibles |
| Idiomas soportados | Bengalí (bn) y inglés (en); la metadata del Hub lista solo en |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado llevado a cabo con Unsloth y la libreria TRL de Hugging Face sobre unsloth/Qwen2.5-3B-Instruct-bnb-4bit. La model card menciona que el entrenamiento fue "2x faster with Unsloth", lo que confirma el uso de optimizaciones de memoria y velocidad de Unsloth (kernel fusionado, offloading) durante el fine-tuning. No se especifican tecnicas de alineacion adicional como RLHF o DPO, ni el numero de tokens de entrenamiento ni la composicion del dataset.

Tras el ajuste se fusionaron los adaptadores con los pesos base (de ahi el sufijo "merged"), de modo que el repositorio contiene un modelo denso estandar de Qwen2 listo para inferencia con transformers y text-generation-inference. No se documentan innovaciones tecnicas propias del autor; las capacidades conversacionales y de razonamiento provienen del modelo base Qwen2.5-3B-Instruct.

## Capacidades

- Generacion de texto y conversacion multi-turno en bengalí e inglés.
- Comprension de dialectos regionales del bengalí y de "banglish" (transliteracion al alfabeto latino).
- Apoyo a la gramatica bengalí: uso correcto, estructura de frases y aprendizaje del idioma.
- Escritura, lectura y discusion de poesía bengalí.
- Hereda del base tareas de razonamiento, matematicas basicas y generacion de codigo, sin que la model card las valide expresamente para el ajuste.
- Compatible con endpoints y text-generation-inference segun los tags del Hub.
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional en bengalí: el modelo esta disenado para responder de forma natural a hablantes nativos, gestionando turnos conversacionales en bengalí estandar y en banglish, lo que resulta adecuado para aplicaciones de chat dirigidas al publico de Bangladesh o Bengala Occidental.
- Correccion y aprendizaje de gramatica: estudiantes y hablantes no nativos pueden consultar dudas sobre construcciones gramaticales bengalíes y recibir explicaciones en el idioma; el ajuste especifico en gramatica bengalí reduce las respuestas erroneas tipicas de modelos generalistas.
- Normalizacion de texto informal: convertir mensajes escritos en banglish a bengalí estandar o viceversa, util en plataformas de mensajeria donde los usuarios alternan ambos registros.
- Creacion y comentario de poesía bengalí: generacion de versos, analisis de poemas y discusion literaria, aprovechando el ajuste especifico en este genero.
- Atencion al cliente en pequenas empresas bengalíes: un desplegable de 3B parametros con licencia Apache 2.0 puede autoalojarse para responder FAQs en bengalí sin coste de API ni debertura de datos.
- Procesamiento de dialectos en moderacion o analisis de contenido: clasificar o resumir mensajes en variantes regionales y banglish para equipos que gestionan comunidades en linea.
- Uso como modelo base para nuevos experimentos de fine-tuning en bengalí: al estar fusionado en safetensors y con licencia permisiva, sirve como punto de partida barato para investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni evaluaciones especificas en bengalí. Tampoco se detallan metricas comparativas frente a Qwen2.5-3B-Instruct u otros modelos. No deben asumirse mejoras medibles sin evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16 (safetensors fusionado) aproximadamente 6,2 GB para pesos, por lo que se recomienda 8-12 GB considerando cache KV. En cuantizacion 8 bits, unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para servidores con concurrencia; RTX 3090/4090 (24 GB) sobran para inferencia en precision nativa; RTX 3060/4060 (8-12 GB) son adecuadas en 8 o 4 bits.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas en cuantizacion, y en 12-16 GB incluso en half precision.
- Opciones de despliegue: transformers, text-generation-inference (tags del Hub), vLLM, llama.cpp u Ollama previa conversion a GGUF, y llama-cpp-python. El modelo es compatible con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por tamano (3B denso) se esperan decenas de tokens por segundo en GPUs de consumo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Baral AI 1.0 (este) | 3,09 B | No disponible | Bengalí-first, fine-tune de Qwen2.5-3B-Instruct | Apache 2.0 | Disponible en el Hub (336 descargas, 1 like) |
| Qwen2.5-3B-Instruct (base) | ~3,09 B | 32 768 tokens (referencia del base; no confirmado en la model card) | Asistente multilingüe generalista | Apache 2.0 | Disponible |
| Otros modelos bengalíes de ~3B | No disponible | No disponible | Asistentes bengalíes (existen alternativas tipo TigerLLM, no verificadas en la informacion) | No disponible | No disponible |

La comparativa directa se limita al base Qwen2.5-3B-Instruct: comparten arquitectura, tamano y licencia, por lo que la diferencia reside en el ajuste hacia bengalí y en la ausencia de datos de evaluacion publicados.

## Limitaciones y advertencias

- Sesgos: al tratarse de un fine-tune sobre Qwen2.5 sin documentar dataset, pueden persistir sesgos del modelo base, especialmente en temas culturales y politicos.
- Alucinacion: un modelo de 3B parametros tiene riesgo relevante de alucinacion, y la model card no reporta evaluacion de fidelidad en bengalí; conviene acotar su uso a tareas conversacionales y de ayuda linguistica.
- Cobertura de idiomas: aunque la model card describe un modelo bengalí-first, la metadata del Hub lista solo "en" en el campo "idiomas", lo que puede provocar que sistemas de enrutamiento automatico no lo detecten como bengalí.
- Contexto: no se confirma la longitud de contexto efectiva del ajuste; las aplicaciones que necesiten ventanas grandes deberian validarla experimentalmente.
- Licencia: Apache 2.0 permite uso comercial, pero el base Qwen2.5 tiene su propio aviso de licencia y politicas de uso aceptable que conviene revisar al desplegar en produccion.
- Repositorio sobredimensionado: el tamano del repo (37,0 GB frente a ~6 GB de pesos en FP16) indica artefactos adicionales; verificar que los archivos descargados no incluyan checkpoints innecesarios.
- Madurez: 336 descargas y 1 like; el modelo no cuenta con evaluacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/shimulbaral/baral-ai-1.0-merged
- Web de demostracion: https://baral-ai-pink.vercel.app/
- Modelo base de partida: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Libreria Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL: https://github.com/huggingface/trl
- No se han encontrado papers, blogs ni repos adicionales en la informacion proporcionada.
