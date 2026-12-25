# Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster

## Resumen

Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster es un fine-tune de rol, escritura creativa y Game Master de mesa (TTRPG) publicado por el usuario Provider dentro de la coleccion "Epigon Delphinus". Parte del modelo base llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic, un Gemma-4 E4B sin censura, y se presenta como la variante ligera ("Delta") de la constelacion, pensada para equipos con poca VRAM.

El objetivo declarado del autor es reducir negativas (refusals), eliminar "slop" de LLM (clichés, nombres repetidos, prosa formulaica) y conservar llamadas nativas a herramientas en formato JSON limpio para Open Game Master y SillyTavern, manteniendo intactas las torres de vision y audio del modelo base. La adaptacion se hizo con dos pasadas de DPO suaves y normalizadas por longitud (v1 y v1.1, r=16, alfa=32), no con SFT pesado.

Es relevante porque muestra un caso muy concreto de fine-tuning especializado sobre un modelo multimodal pequeno, con cifras autoreportadas de rendimiento y latencia, y porque reutiliza toda la infraestructura del ecosistema Gemma 4 (transformers, GGUF, llama.cpp, SillyTavern). La model card no incluye la arquitectura interna ni el numero de parametros exacto del base, por lo que los datos tecnicos de esa capa quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 4 (torres de vision y audio incluidas); detalles internos no disponibles en la model card |
| Parametros totales | No disponible (la model card no indica el conteo; el recuento de parametros en el repo es sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se menciona Q8_0 y MXFP4 en la constelacion); BF16 en el repo principal; LoRA como adaptador |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (repo separado mas mmproj-BF16.gguf), LoRA |

## Arquitectura y entrenamiento

El modelo es un finetune directo del modelo base llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic, del que hereda la arquitectura multimodal de Gemma 4 E4B: torre de texto con capacidad de tool calling y torres de vision y audio. Segun la model card, las torres de vision y audio quedaron excluidas de la adaptacion LoRA y permanecen intactas, lo que se traduce en compatibilidad multimodal completa, incluido un archivo mmproj-BF16.gguf en el repositorio GGUF para usarlas desde llama.cpp.

El entrenamiento se describe como dos pasadas de DPO "gentiles" y normalizadas por longitud: una v1 y una v1.1 dirigida, con rango r=16 y alfa=32. Entre pasadas se intercalaron anclas enmascaradas con las etiquetas think y marcas de respuesta de herramienta (<|tool_response>) del formato Gemma 4, en lugar de un SFT pesado. El objetivo declarado es preservar el humor, el ritmo y el 5/5 en tool calling del modelo base mientras se reducen clichés, nombres repetidos y priors tercos. No se detalla el dataset de entrenamiento, el numero de tokens ni la composicion; en la constelacion se enlazan dos datasets con licencia CC-BY-ND-4.0 (Permissive Superalignment y Provider Universe Book), pero la model card no confirma cuales se usaron para esta variante.

## Capacidades

- Generacion de texto conversacional y narrativo, orientado a roleplay y escritura de historias.
- Razonamiento multi-turno orientado a partidas de rol y sesiones largas de juego de mesa.
- Llamadas a herramientas nativas en JSON limpio para Open Game Master (pc_attack, request_roll) y SillyTavern (GenerateImage), con content_len=0 y sin respuestas de herramienta inventadas.
- Rechazo natural a llamar herramientas cuando no son necesarias (restraint).
- Multimodalidad: vision (entrada de imagen) y audio, heredadas del modelo base sin modificar.
- Formato image-text-to-text en transformers.
- Escritura creativa con menor tasa de clichés y sin tono predicador, segun metricas autoreportadas del autor.
- Soporte para agentes y razonamiento multi-paso mediante tool calling.

## Casos de uso

- **Game Master automatizado en partidas de TTRPG**: el modelo puede dirigir combates y tiradas de dados invocando pc_attack y request_roll mediante tool calling nativo y sin contaminar la prosa con respuestas de herramienta falsas, lo que permite integrarlo en Open Game Master para sesiones en tiempo real.
- **Roleplay conversacional en SillyTavern**: su entrenamiento con tarjetas de personaje y la capacidad de mantener personajes durante turnos largos (la model card cita cero hits de slop en nueve turnos multi-turno y diez turnos de fantasia oscura) lo hacen adecuado para chats persistentes con personajes distintos.
- **Generacion de imagenes en partidas**: con la herramienta GenerateImage de SillyTavern puede lanzar generaciones de imagen bajo demanda durante la narracion, manteniendo coherencia entre texto e imagen.
- **Escritura creativa asistida**: util para borradores de ficcion con menor tasa de clichés, con un estilo conservado por la normalizacion de longitud del DPO, como alternativa a modelos mas grandes y prohibidos por licencia en produccion.
- **Asistente de mundo de juego en local**: al encajar en portatiles y mini-PC de 6-8 GB de VRAM segun la model card, permite desplegar un motor narrativo completo offline en escenarios sin GPU dedicada.
- **Prototipado de agentes de juego con herramientas**: su formato de tool calling limpio (content_len=0) lo hace util para pruebas de pipelines agenticos con validacion estricta de JSON en CI.
- **Analisis de imagenes o audio en contexto de rol**: gracias a las torres multimodales intactas, puede recibir capturas de mapas, fichas o clips de voz como contexto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas internas autoreportadas:

| Metrica (autoreportada) | Base | Delta |
|---|---|---|
| Longitud media por tarjeta (9 tarjetas) | 100 % | 172,2 palabras/tarjeta (97,5 % de la base) |
| Tasa de slop en 3 pasadas sobre 9 tarjetas | 3,33 hits/pasada | 2,33 hits/pasada (-30 %) |
| Hits en tarjetas Jaina/Harriet/JP/Asmongold/Butler/Dan-01 | no disponible | 0 en 18 pasadas |
| Hits en 9 turnos multi-turno | no disponible | 0 |
| Hits en 10 turnos de fantasia oscura | no disponible | 0 (+22 % de ritmo) |
| Tool calling nativo | 5/5 | 5/5 |
| Throughput en Q8_0 | no disponible | aprox. 160 tk/s en GPU de estacion de trabajo |

## Requisitos de hardware

- La model card indica que esta disenado para portatiles, mini-PC y equipos con 6-8 GB de VRAM; no se especifica si esa cifra corresponde a una cuantizacion concreta.
- El repo principal pesa 15,9 GB en BF16 (incluyendo torres multimodales), lo que no cabe en GPU de consumo por si solo.
- GPU recomendadas: no disponibles en la informacion; la model card cita "workstation GPUs" para el rendimiento de 160 tk/s en Q8_0.
- Despliegue: transformers para el checkpoint safetensors; llama.cpp (con mmproj-BF16.gguf para vision/audio) y GGUF para cuantizaciones; tambien se menciona compatibilidad con endpoints (tag endpoints_compatible) y servidores compatibles con OpenAI.
- Advertencia de uso: en llama-server se recomienda pasar --reasoning off.
- Latencia y throughput: aproximadamente 160 tk/s en Q8_0 sobre GPU de estacion de trabajo, segun el autor; no hay datos para GPUs de consumo.

## Comparativa con modelos similares

La model card no ofrece comparativas con otros modelos de terceros. Dentro de la propia coleccion Epigon Delphinus hay variantes comparables:

| Modelo | Base | Tamano descrito | Formatos disponibles | Licencia |
|---|---|---|---|---|
| Gemma-4-E4B ... Delta (este) | Gemma-4 E4B | E4B (conteo exacto no disponible) | BF16, GGUF, LoRA | Apache 2.0 |
| Gemma-4-E2B ... Epsilon | Gemma-4 E2B | E2B | BF16, GGUF, LoRA | Apache 2.0 |
| Gemma-4-12B ... Gamma | Gemma-4 12B | 12B | BF16, GGUF, LoRA | Apache 2.0 |
| Muse-Glimmer-1.5-30B ... Beta | Muse-Glimmer-1.5 | 30B | BF16, GGUF, Basalt NVFP4, LoRA | no disponible en la ficha |
| NemoChonk-Nano-95B-A7B ... Alpha | NemoChonk-Nano | 95B-A7B | GGUF MXFP4, Basalt, LoRA | no disponible en la ficha |

No hay datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": se ha entrenado para reducir rechazos, por lo que puede producir contenido sensible o inapropiado en contextos de rol; el uso en produccion exige filtros y politicas de moderacion adicionales.
- Sin datos de sesgos conocidos publicados; hereda los sesgos del modelo base, que no se documentan en esta ficha.
- Riesgo de alucinacion propio de modelos conversacionales pequenos; aunque la model card destaca una reduccion de clichés y respuestas de herramienta falsas, no aporta evaluaciones de veracidad.
- El autor senala que persiste un prior terco de Gemma-4 con el numero "7" en prompts de numeros aleatorios (solo se "ha hecho una grieta").
- Los datos de rendimiento son mediciones internas del autor, sin publicacion de scripts ni evaluacion independiente.
- Requiere desactivar el modo razonamiento explícito (--reasoning off) en llama-server; el comportamiento con otras configuraciones no esta documentado.
- La licencia del modelo es Apache 2.0, pero los datasets enlazados tienen CC-BY-ND-4.0, lo que puede restringir la redistribucion de derivados entrenados sobre ellos.
- No hay informacion sobre idiomas soportados ni sobre longitud de contexto maxima, ambos datos necesarios para dimensionar despliegues.

## Enlaces

- Repositorio principal: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Repositorio GGUF: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Adaptador LoRA: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Variante Gamma (Gemma-4 12B): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Variante Epsilon (Gemma-4 E2B): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Variante Beta (Muse-Glimmer-1.5 30B): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Variante Alpha (NemoChonk-Nano 95B-A7B): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
