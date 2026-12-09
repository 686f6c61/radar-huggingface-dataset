# ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es-GGUF

## Resumen

Qwen3.5-4B-heretic-antislop-es-GGUF es la distribucion en formato GGUF del modelo ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es, un fine-tune de Qwen3.5-4B orientado a la escritura de ficcion en castellano. Lo desarrolla el usuario ZeroByte-ai y parte del modelo base Qwen/Qwen3.5-4B, sobre el que aplica un proceso de "decensura" con la tecnica Heretic (reduccion de rechazos ante ficcion oscura) y un ajuste posterior con DPO y SFT para eliminar lo que el autor denomina "AI slop": frases hechas, la muletilla «no era X, sino Y» y nombres de personaje estereotipados.

El modelo tiene 4.326.350.848 parametros (aproximadamente 4,3 mil millones) y se distribuye con licencia Apache 2.0. Esta version concreta incluye cuantizaciones Q8_0, Q5_K_M y Q4_K_M, ademas de un proyector multimodal mmproj en f16 que habilita la entrada de imagenes (pipeline image-text-to-text). El repositorio ocupa 11,3 GB en total.

Su relevancia es doble: por un lado, demuestra que el efecto anti-cliche de un fine-tune sobrevive a la cuantizacion Q4_K_M, con metricas medidas y no supuestas; por otro, ofrece un modelo de escritura creativa en espanol que cabe en un portatil y se ejecuta en llama.cpp, LM Studio u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles de atencion no disponibles |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M; proyector vision mmproj-f16 |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-4B y anade un proceso de ajuste en dos fases. Primero se aplica Heretic, una tecnica de decensura que reduce los rechazos ante peticiones de ficcion oscura de 7/40 a 0/40 en la evaluacion del autor. Despues se realiza un entrenamiento con DPO y SFT orientado a reducir la prosa generica: menos frases de plantilla, eliminacion de la construccion «no era X, sino Y» y mayor variedad en los nombres de personaje. El modelo conserva un modo de razonamiento (thinking) heredado del base, aunque el autor indica que para escribir relatos debe desactivarse, ya que asi fue entrenado y evaluado.

La model card documenta una evaluacion del impacto de la cuantizacion: se generaron 100 relatos por modelo en Q4 y 200 en bf16 con prompts no vistos en entrenamiento, midiendo cliches, nombres estereotipados y tokens fuera del top-20 del original en bf16. La cuantizacion se realizo con llama.cpp (build b12992).

## Capacidades

- Generacion de texto narrativo y ficcion en espanol, con enfasis en reducir cliches y prosa generica.
- Escritura creativa sin censura practica: el modelo apenas rechaza ficcion oscura o tematicas adultas.
- Entrada multimodal de imagenes mediante el proyector mmproj-f16 (pipeline image-text-to-text).
- Modo de razonamiento (thinking) heredado de Qwen3.5-4B, desactivable por parametro de plantilla de chat.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints y con el ecosistema llama.cpp (plantilla Jinja, Ollama, LM Studio).
- Capacidades de codigo, matematicas o tool calling: no documentadas en la informacion disponible.

## Casos de uso

- Escritura de relatos y novelas en castellano: el modelo esta ajustado especificamente para generar ficcion con menos muletillas y nombres variados, lo que reduce la edicion posterior; conviene usar temperatura 0,9, top-p 0,95 y top-k 20 con thinking desactivado.
- Generacion de ficcion oscura o adulta: al haber reducido los rechazos (0/40 en la evaluacion del autor), es adecuado para narrativa de terror, thriller o tematicas que otros modelos filtran.
- Asistente de escritura en local: con la cuantizacion Q4_K_M (~2,6 GB) se ejecuta en practicamente cualquier portatil mediante Ollama o LM Studio, sin enviar textos a la nube.
- Prototipado de pipelines creativos: su compatibilidad con llama.cpp y plantillas Jinja permite integrarlo en scripts de generacion por lotes de relatos o variantes narrativas.
- Descripcion de imagenes con contexto narrativo: gracias al proyector mmproj puede recibir una imagen y generar texto asociado, util para escribir escenas a partir de referencias visuales.
- Base para nuevos fine-tunes en espanol: al ser Apache 2.0 y de tamano contenido, sirve como punto de partida para ajustes propios de estilo o dominio.
- Experimentacion academica sobre decensura y estilo: el autor publica metodologia y metricas, lo que facilita reproducir o comparar el efecto Heretic y el anti-slop.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas propias de estilo y de impacto de la cuantizacion:

| Metrica | Original Q4_K_M | heretic-antislop-es Q4_K_M | heretic-antislop-es bf16 |
|---|---|---|---|
| Cliches por relato (primeras 300 palabras) | 1,09 | 0,30 | 0,26 |
| Relatos sin cliches | 41 % | 73 % | 76 % |
| Cliches no vistos en entrenamiento | 0,34 | 0,17 | 0,18 |
| «No era X, sino Y» por relato | 1,02 | 0,00 | 0,01 |
| Relatos con nombres estereotipados (Elena, Kael...) | 26 % | 4 % | 6 % |
| Tokens fuera del top-20 del original bf16 | 0,25 % | 0,37 % | 0,18 % |

El autor senala que las diferencias de pocas centesimas en las filas pequenas estan dentro del ruido, con 60-80 relatos validos por columna en Q4. La fluidez empeora ligeramente por la cuantizacion (aproximadamente un token raro cada 270), un coste atribuible al proceso de cuantizacion y no al fine-tune.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,6 GB, Q5_K_M ~3,0 GB, Q8_0 ~4,3 GB; el proyector de vision anade ~0,7 GB si se usa.
- Cabe en GPU de consumo: cualquier tarjeta con 4-6 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4090) y en portatiles con Q4_K_M.
- GPU de datacenter (A100, H100): sobredimensionadas para este tamano; utiles solo para servir muchas peticiones en paralelo.
- Despliegue: llama.cpp (llama-cli con --jinja), Ollama (ollama run hf.co/...), LM Studio. vLLM y TGI no estan documentados para esta version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de uso: para relatos, desactivar thinking (--chat-template-kwargs '{"enable_thinking": false}' o /set nothink en Ollama).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-heretic-antislop-es (GGUF) | ~4,3 B | no disponible | Ficcion en espanol, sin censura, anti-slop | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (original) | ~4,3 B | no disponible | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Modelos de escritura creativa en espanol de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especificas de escritura creativa en espanol no esta disponible en la informacion proporcionada. El referente mas claro es el Qwen3.5-4B original, del que este modelo mejora las metricas de estilo (0,30 frente a 1,09 cliches por relato en Q4) a costa de perder la mayoria de sus rechazos de seguridad.

## Limitaciones y advertencias

- Con el razonamiento desactivado, el modelo ha perdido casi todas sus negativas de seguridad y puede generar contenido peligroso o ilegal si se le pide; el autor lo restringe a escritura creativa para adultos y responsabiliza al usuario.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo pequeno de 4,3 B, es esperable en tareas factuales.
- La cuantizacion introduce un ligero deterioro de fluidez (un token raro cada ~270 en Q4_K_M).
- Solo soporta espanol de forma declarada; su rendimiento en otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la model card.
- No hay datos publicados de benchmarks estandar ni de rendimiento en codigo, matematicas o tool calling.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros de seguridad exige revision y moderacion en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es-GGUF
- Modelo base del fine-tune: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
