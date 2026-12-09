# SENTYMENTINEL/AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF

## Resumen

AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF es una cuantizacion en formato GGUF publicada por el usuario SENTYMENTINEL a partir del modelo base SpeakLeash / Spichlerz Bielik-11B-v3.2-Instruct, un modelo de lenguaje de 11.168.796.672 parametros desarrollado originalmente por el consorcio polaco SpeakLeash. El modelo base esta orientado a tareas conversacionales e instrucciones en polaco e ingles, y esta publicado bajo licencia Apache-2.0.

La aportacion de esta publicacion no es un nuevo entrenamiento, sino un empaquetado de inferencia: el autor distribuye los pesos en GGUF y los asocia a un arnes propio denominado AIONS + Terminator, escrito en Rust, que incluye un componente de recuperacion de hechos en RAM llamado AIONS-Engram (sin consumo de VRAM), un vector de direccionamiento de voz (aions-omni-voice-steering-v1.gguf, 186 KB) y un sandbox de herramientas aislado en Rust. Segun la model card, el denominado "Neural Socket Cortex Transplant" desacopla el cortex de razonamiento pesado del cortex linguistico y de ejecucion de herramientas nativo de Bielik.

El interes practico del artefacto es limitado pero concreto: ofrece una ruta de despliegue local de un modelo de 11B en polaco con un arnes de agentes y tool calling especifico, sin dependencia de frameworks Python. No obstante, el repositorio no incluye informacion sobre el proceso de cuantizacion, los tipos de cuantizacion disponibles ni resultados de evaluacion propios, por lo que debe tratarse como un empaquetado experimental derivado de un modelo upstream bien documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Bielik-11B-v3.2-Instruct; no se detalla en la model card) |
| Parametros totales | 11.168.796.672 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo es GGUF, pero no se especifican los niveles Q4_K_M, Q5_K_M, Q8_0, etc.) |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 6,7 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla de su procedencia: Bielik-11B-v3.2-Instruct de SpeakLeash / Spichlerz. No se indican el numero de capas, la dimension oculta, el numero de cabezas de atencion, la longitud de contexto nativa ni el volumen o composicion del corpus de entrenamiento. Tampoco se documenta si el modelo base utilizo RLHF, DPO u otra fase de alineamiento, ni los datos concretos de la fase instruct.

Lo que si describe la model card es la capa de ingenieria anadida sobre el modelo: un "Neural Socket Cortex Transplant" que, segun el autor, separa el cortex de razonamiento (etiquetas think) del cortex linguistico y de ejecucion de herramientas de Bielik; un componente AIONS-Engram que realiza busquedas de hechos tecnicos bilingues verificados desde un fichero aions-starter.aeng con latencias declaradas de 19 a 52 microsegundos y sin consumo de VRAM; un vector de steering de voz de 186 KB para flujos de voz full-duplex; y un sandbox de herramientas en Rust puro que se ejecuta con la opcion --local-tools-only. No se aportan detalles sobre como se genero el GGUF ni sobre posibles modificaciones de pesos.

## Capacidades

- Generacion de texto conversacional e instrucciones en polaco e ingles, heredadas del modelo base Bielik-11B-v3.2-Instruct.
- Razonamiento explicito mediante etiquetas think, segun la model card, desacoplado del cortex linguistico por el componente Neural Socket.
- Ejecucion de herramientas en un sandbox aislado en Rust puro (opcion --local-tools-only del arnes aions-terminator).
- Recuperacion de hechos tecnicos bilingues verificados mediante AIONS-Engram, sin consumo de VRAM.
- Soporte de flujos de voz de baja latencia full-duplex mediante el vector de steering aions-omni-voice-steering-v1.gguf.
- Integracion con una barra lateral de navegador (Page Assist) a traves del endpoint local 127.0.0.1:4097.
- No se documentan capacidades de vision, audio nativo, matematicas avanzadas ni agentes multi-paso mas alla de lo descrito.

## Casos de uso

- Asistencia tecnica en polaco: el modelo puede mantener conversaciones multi-turno en polaco gracias a su origen en Bielik, adecuado para soporte a usuarios de ese idioma donde otros modelos abiertos rinden peor.
- Despliegue local de agentes con herramientas: el arnes aions-terminator permite ejecutar llamadas a herramientas en un sandbox de Rust aislado, util para automatizar tareas de sistema en entornos controlados sin exponer el host.
- Recuperacion de hechos tecnicos con bajo coste: AIONS-Engram responde consultas factuales bilingues desde un fichero local en decenas de microsegundos y sin VRAM, apropiado para asistentes embebidos con GPU limitada.
- Flujos de voz interactiva: el vector de steering de 186 KB esta pensado para pipelines de voz full-duplex de baja latencia, como asistentes por voz en escritorio.
- Integracion en navegador: mediante Page Assist y el endpoint local, el modelo puede usarse como asistente de lectura y resumen de paginas web en polaco e ingles.
- Evaluacion de modelos polacos en local: util para investigadores que quieran comparar Bielik-11B en formato GGUF frente a otras alternativas sin depender de infraestructura cloud.
- Prototipado de arneses de agentes en Rust: el codigo y el binario del arnes sirven como referencia para quienes construyan orquestadores de agentes nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un repositorio externo de verificacion y benchmarks (aions-cortex-benchmarks), pero no se incluyen cifras en el material proporcionado, por lo que no se presentan datos numericos.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no especificarse el nivel de cuantizacion. Como referencia orientativa para un modelo de 11B en GGUF, una cuantizacion de 4 bits rondaria los 6-7 GB de pesos, mientras que una de 8 bits se acercaria a los 11-12 GB; el tamano del repo (6,7 GB) sugiere una cuantizacion de 4-5 bits, pero no se confirma.
- GPU recomendadas: no disponibles en la informacion. Por tamano, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) deberian alojar el modelo en cuantizaciones de 4-8 bits; una A100 o H100 no serian necesarias salvo para contexto muy largo o lotes grandes.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8 GB o mas en cuantizacion de 4 bits, aunque no se confirma en la model card.
- Opciones de despliegue: el autor distribuye un arnes propio en Rust (aions-terminator) con endpoint local en 127.0.0.1:4097 y una barra lateral Page Assist. Al ser GGUF, es compatible con llama.cpp y, por extension, con Ollama y otros runners GGUF, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles. Solo se declara una latencia de 19-52 microsegundos para las consultas de AIONS-Engram, no para la inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF | 11,17 B | no disponible | pl, en | Apache-2.0 | GGUF |
| Bielik-11B-v3.2-Instruct (upstream) | 11,17 B | no disponible | pl, en | Apache-2.0 | safetensors |
| Llama-3.1-8B-Instruct | 8 B | 128 K | multilingue (en dominante) | Llama 3.1 Community | safetensors, GGUF |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32 K | multilingue (en, fr, de, es, it) | Apache-2.0 | safetensors, GGUF |

La comparativa con Llama-3.1-8B y Mistral-7B es aproximada: son modelos de tamano similar y licencia permisiva, pero su cobertura del polaco es inferior a la de Bielik, que fue entrenado especificamente para ese idioma. No se dispone de datos de rendimiento comparativo para esta publicacion concreta.

## Limitaciones y advertencias

- El repositorio no documenta el proceso de cuantizacion ni los niveles GGUF incluidos, lo que dificulta reproducir el artefacto o elegir una variante concreta.
- No se han publicado benchmarks propios; el rendimiento debe inferirse del modelo base Bielik-11B-v3.2-Instruct, no de esta publicacion.
- La model card esta redactada en tono promocional y describe componentes propietarios del arnes (Neural Socket, Engram, voice steering) sin especificaciones tecnicas verificables en el material disponible.
- Riesgo de alucinacion inherente a los modelos de 11B, no mitigado de forma documentada salvo por la recuperacion de hechos de AIONS-Engram, limitada a un fichero local concreto.
- Cobertura linguistica restringida a polaco e ingles; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el arnes AIONS Companion se distribuye por canales externos cuya licencia no se detalla en la model card.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026, por lo que carece de validacion comunitaria.
- Dependencia de un endpoint y un arnes concretos (127.0.0.1:4097) que pueden no estar mantenidos a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/SENTYMENTINEL/AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF
- Descarga de AIONS Companion: https://aions.lore-arc.org/#download
- GitHub Release v0.5.0 del arnes: https://github.com/Marcin-Szul/aions-terminator-office/releases/tag/v0.5.0
- Repositorio de verificacion y benchmarks: https://github.com/Marcin-Szul/aions-cortex-benchmarks
- Modelo base (referencia): SpeakLeash / Spichlerz Bielik-11B-v3.2-Instruct, disponible en Hugging Face bajo Apache-2.0 (URL exacta no incluida en la informacion proporcionada).
