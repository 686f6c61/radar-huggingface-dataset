# Userk21/OFFFELLIA_WaifuGemma4-26b-a4b-v1.gguf

## Resumen

OFFFELLIA WaifuGemma4 26B A4B (GGUF) es una cuantizacion en formato GGUF con esquema IQ4_NL del modelo base `hiwaifu-research/WaifuGemma4-26b-a4b-v1`, publicado por el usuario Userk21 en Hugging Face. El modelo original se construye sobre la arquitectura Gemma 4 26B A4B, un Mixture-of-Experts (MoE) en el que solo se activan aproximadamente 4.000 millones de parametros por token, lo que combina la capacidad de un modelo de 26.000 millones con la velocidad de inferencia de uno de 4.000 millones.

El modelo esta orientado a roleplay, chat de personajes, narrativa creativa y conversaciones largas, con soporte declarado de razonamiento y tool calling. La cuantizacion IQ4_NL (4 bits no lineal) reduce de forma significativa el uso de memoria frente a los pesos en precision completa, permitiendo ejecutar el modelo en GPU de consumo o en configuraciones hibridas CPU + GPU mediante `llama.cpp` y sus derivados (SillyTavern, LM Studio, KoboldCpp, Ollama, Open WebUI).

Es relevante ahora porque demuestra que un MoE de 26.000 millones con activaciones de 4.000 millones puede cuantizarse a 4 bits sin perder personalidad ni coherencia narrativa, y ejecutarse en local con contextos de hasta 70.000 tokens segun el autor, lo que lo hace apto para sesiones de roleplay extensas y tarjetas de personaje grandes. Ademas, el repositorio indica los idiomas ingles, portugues y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Gemma 4 26B A4B |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 4.000 millones (4B) por token |
| Longitud de contexto | Hasta 70.000 tokens (probado por el autor); ejemplo de lanzamiento con `-c 32768` |
| Tipos de cuantizacion | IQ4_NL (4 bits no lineal); unico archivo publicado en el repo |
| Idiomas soportados | Ingles (en), portugues (pt), multilingue |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base no disponible en este repo) |

## Arquitectura y entrenamiento

OFFFELLIA es una cuantizacion, no un entrenamiento nuevo: se ha generado a partir del modelo base `hiwaifu-research/WaifuGemma4-26b-a4b-v1` mediante cuantizacion IQ4_NL (4 bits no lineal). La arquitectura subyacente es un Mixture-of-Experts de Gemma 4 con 26.000 millones de parametros totales y 4.000 millones activos por token, lo que implica que el enroutamiento selecciona un subconjunto de expertos en cada paso, reduciendo el coste computacional y de memoria frente a un denso equivalente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas del modelo base (decodificacion especulativa, atencion lineal, etc.) mas alla de las inherentes a la arquitectura Gemma 4 MoE. El autor declara soporte de razonamiento mediante etiquetas think y de tool calling cuando el cliente lo habilita.

## Capacidades

- Generacion de texto conversacional en ingles y portugues, con soporte multilingue declarado.
- Roleplay y chat de personajes: persona consistente, estilo expresivo y retencion de personalidad tras la cuantizacion IQ4_NL.
- Escritura creativa y narrativa: storytelling, dialogos, escenas de ficcion y continuaciones largas.
- Razonamiento: modo de pensamiento activable mediante etiquetas think y la opcion `--reasoning on` en `llama-server`.
- Tool calling y uso de agentes: soporte declarado de llamadas a herramientas cuando el cliente lo permite.
- Contexto largo: manejo de sesiones extensas y tarjetas de personaje grandes, probado hasta 70.000 tokens.
- Conversacion multi-turno con memoria de contexto amplia.
- Compatibilidad de despliegue con ecosistemas llama.cpp, SillyTavern, LM Studio, KoboldCpp, Ollama y Open WebUI.

## Casos de uso

- Roleplay local con SillyTavern: el modelo se carga en `llama-server` o KoboldCpp y se conecta a SillyTavern para gestionar tarjetas de personaje con contexto de hasta 70.000 tokens, ideal por su especializacion en personajes anime y su retencion de persona a 4 bits.
- Chat de acompanamiento en modo offline: ejecucion en LM Studio o Jan sin conexion a internet, util para asistentes conversacionales de entretenimiento o bienestar que requieren privacidad total y no enviar datos a terceros.
- Escritura creativa asistida: generacion de narrativa y dialogos con tono estilizado, aprovechando el enfoque en storytelling y la ventana de contexto larga para mantener continuidad en capitulos o guiones.
- Experimentos de investigacion sobre cuantizacion de MoE: comparar el comportamiento de un MoE 26B/A4B en IQ4_NL frente al modelo base en `hiwaifu-research/WaifuGemma4-26b-a4b-v1` para evaluar degradacion de calidad a 4 bits.
- Agentes conversacionales con tool calling en local: integrar el modelo en pipelines de agentes en entornos sin GPU de datacenter, habilitando `--reasoning on` y llamadas a herramientas via API compatible con OpenAI de `llama-server`.
- Prototipado de asistentes multilingues en portugues e ingles: desplegar un chatbot de bajo coste en hardware de consumo para prototipos en mercados lusofonos, con latencias adecuadas gracias a los 4B parametros activos.
- Evaluacion de despliegue hibrido CPU + GPU: servir el modelo con `-ngl 99` en GPU y desbordamiento a CPU para medir throughput en equipos con menos de 24 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas cuantitativas frente a otros modelos. El autor solo aporta afirmaciones cualitativas sobre retencion de personalidad y coherencia tras la cuantizacion IQ4_NL y un contexto probado de 70.000 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: un MoE de 26B en IQ4_NL requiere aproximadamente entre 14 y 16 GB solo para pesos (26.000 millones de parametros a ~4,5-4,9 bits efectivos), mas la cache KV; con cache cuantizada (`-ctk q8_0 -ctv q8_0`) y contexto de 32.768 tokens el consumo total puede situarse en torno a 20-24 GB.
- GPU recomendadas: RTX 3090 / RTX 4090 (24 GB) para cargar todo en GPU con contexto moderado; A100 40/80 GB o H100 para contextos largos de 70.000 tokens sin cuantizar la cache.
- Cabe en GPU de consumo: si en RTX 3090 y RTX 4090 con 24 GB y `-ngl 99`; en tarjetas de 16 GB solo con reduccion de contexto o volcado parcial de capas.
- Opciones de despliegue: `llama-server` / `llama.cpp` (`-ngl 99 -c 32768 -fa on -ctk q8_0 -ctv q8_0 --reasoning on`), LM Studio, KoboldCpp, Ollama, Jan y Open WebUI; SillyTavern como interfaz de roleplay.
- Latencia y throughput: no disponibles como cifras medidas; con 4B parametros activos se espera una velocidad de generacion propia de un modelo de 4B en GPU de consumo, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| OFFFELLIA WaifuGemma4 26B A4B (GGUF) | 26B totales / 4B activos (MoE) | Hasta 70k (probado) | GGUF IQ4_NL | gemma | Publicado en HF |
| hiwaifu-research/WaifuGemma4-26b-a4b-v1 (base) | 26B totales / 4B activos (MoE) | No disponible | Pesos originales (no disponible en este repo) | gemma | Modelo base referenciado |
| Alternativas de roleplay de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion entre la cuantizacion OFFFELLIA y su modelo base.

## Limitaciones y advertencias

- Alucinacion: como todo modelo generativo, puede inventar hechos, especialmente en dominios factuales; su orientacion a roleplay favorece respuestas creativas sobre precisas.
- Sesgos conocidos: no se documentan analisis de sesgos; al ser un modelo afinado para personajes anime, puede reproducir estereotipos de ese dominio.
- Limitaciones de idioma: la model card explicita ingles y portugues, con soporte multilingue declarado; no se garantiza calidad uniforme en castellano ni en otros idiomas.
- Licencia gemma: uso comercial sujeto a los terminos de la licencia Gemma; revisar las restricciones de uso aceptable antes de desplegar en produccion.
- Cuantizacion IQ4_NL: la perdida de precision a 4 bits puede afectar a tareas de razonamiento o tool calling mas que a la generacion creativa; se recomienda validar en el caso de uso concreto.
- Contexto largo: el limite de 70.000 tokens es una prueba declarada por el autor, no un limite garantizado; con cache KV cuantizada la calidad de recuperacion en contextos muy largos puede degradarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni evidencia de uso en produccion.
- El ejemplo de lanzamiento usa `-c 32768` con cache `q8_0`; con contextos mayores el uso de memoria crece y puede exceder 24 GB.
- No hay benchmarks publicados que respalden las afirmaciones de calidad y velocidad del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Userk21/OFFFELLIA_WaifuGemma4-26b-a4b-v1.gguf
- Modelo base: https://huggingface.co/hiwaifu-research/WaifuGemma4-26b-a4b-v1
