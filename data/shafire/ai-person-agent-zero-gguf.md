# shafire/AI-Person-Agent-Zero-GGUF

## Resumen

AI Person Agent Zero es un ajuste fino completo (full fine-tune) de Qwen3.5-9B-Base, publicado por el autor shafire (Shafaet Brady Hussain, TalkToAI) bajo licencia Apache 2.0. El modelo esta disenado para un unico cometido: actuar como la "AI Person" del producto TalkToAi Code, es decir, mantener conversaciones en video en directo mientras el usuario trabaja, interpretar comandos gestuales basicos (conteo de dedos con las manos, cambio de manos, manos abajo) y ejecutar acciones de asistente como la comprobacion de builds o la apertura de proyectos y navegador.

El entrenamiento se realizo en una sola tarde con 2.014 ejemplos auditados de persona, partiendo de un checkpoint base sin RLHF ni post-entrenamiento previo. El repositorio distribuye exclusivamente pesos en formato GGUF (siete cuantizaciones distintas, desde Q2_K hasta Q8_0), lo que lo hace apto para inferencia local offline con llama.cpp en hardware de consumo. Con 8.953.803.264 parametros, es un modelo de ~9B orientado a ejecucion local y baja latencia conversacional, no a razonamiento de proposito general.

Su relevancia actual radica en el nicho: pocos modelos abiertos de este tamano estan especificamente ajustados para interaccion por voz/video en tiempo real con recuperacion ante gestos no detectados ("I didn't see that" -> pedir repeticion). La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B-Base, decodificador denso) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, IQ4_XS, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un checkpoint preentrenado sin RLHF ni post-entrenamiento previo (segun el operador de la plataforma de entrenamiento). Sobre esa base se aplico un ajuste fino completo (full fine-tune) supervisado (SFT). El dataset comenzo como una semilla de 61 ejemplos escritos a mano que cubrian la vida laboral de la AI Person, se amplio con el generador por lotes de SFT Studio hasta 2.311 ejemplos y posteriormente se filtro con una auditoria de calidad consciente de persona, quedando en 2.014 ejemplos auditados. Segun la model card, no hay RLHF involucrado: todo el caracter del modelo proviene de los datos de entrenamiento.

El entrenamiento finalizo el 22 de diciembre de 2026 a las 17:55 GMT. La model card no detalla hiperparametros (learning rate, batch size, epochs, longitud de contexto de entrenamiento) ni la composicion interna del dataset mas alla del proceso descrito. Tampoco se indica una innovacion arquitectonica especifica del fine-tune: el valor esta en los datos y en el comportamiento conversacional de dominio acotado, no en cambios de arquitectura.

## Capacidades

- Generacion de texto conversacional en ingles, con turnos cortos y estilo hablado.
- Razonamiento orientado a tareas de asistente en llamada (reconocimiento de comandos gestuales, ack de comandos de mano, comprobacion de build, apertura de proyecto y navegador).
- Interpretacion de comandos gestuales de conteo de dedos ("two fingers on one hand and three on the other") como orden, no como tema de conversacion.
- Recuperacion ante gesto no detectado: el modelo pide repetir la postura y mantenerla ("I didn't see that").
- Comportamiento de agente en flujo de llamada: check de build, apertura de proyecto, navegacion junto al usuario.
- Capacidad de tool calling / function calling: no disponible (no se menciona en la model card).
- Capacidad de agentes multi-paso generica: limitada al flujo de TalkToAi Code descrito, no documentada como capacidad general.
- Capacidades multilingues: solo ingles documentado.
- Capacidades especiales: orientado a llamada de video con tracking de manos; no se documentan vision ni audio dentro del modelo (el tracking de manos es texto/contexto que recibe el modelo, no entrada de imagen).

## Casos de uso

- Asistente embebido en TalkToAi Code: el modelo actua como cerebro en camara durante una llamada de video, gestionando turnos cortos y recuperandose cuando el gesto no se detecta. Es su proposito de entrenamiento explicito y donde se comporta como fue disenado.
- Interpretacion de comandos gestuales en escritorio para manoss libres: convertir posturas de dedos reconocidas por un modulo externo de hand-tracking en ordenes textuales que el modelo ejecuta o confirma.
- Revision de build en contexto conversacional: el usuario pide "Check my build" en mitad de la llamada y el modelo encuadra la accion de comprobacion sin salir del tono de la conversacion.
- Apertura y navegacion de proyecto por voz: guiar la apertura de un proyecto y navegar junto al trabajo del usuario mientras se conversa, gracias a la formulacion de comandos de proyecto/navegador incluida en el entrenamiento.
- Demo e investigacion reproducible: con pesos GGUF y licencia Apache 2.0, es apto para reproducir el estudio asociado (DOI Zenodo) y para experimentar con personas sinteticas en llamadas locales.
- Inferencia local offline en portatiles con GPU de consumo: al caber en cuantizaciones de ~4-6 GB, permite desplegar el asistente sin conexion y sin datos saliendo de la maquina.
- Prototipos de "companion model" emparejados con su modelo hermano Agent Zero-GGUF para entornos de investigacion con dos agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna tabla comparativa numerica con modelos similares; solo documenta el proceso de entrenamiento y los tamanos de los archivos GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: segun cuantizacion, entre ~3,9 GB (Q2_K) y ~9,5 GB (Q8_0) solo de pesos; hay que anadir el estado KV de la ventana de contexto elegida, que la model card no especifica.
- GPU recomendadas: no disponibles de forma especifica en la model card. Por tamano, una RTX 4090 (24 GB) ejecutaria comodamente Q8_0; una RTX 3080/4070 (10-12 GB) ejecutaria Q4_K_M/Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en cuantizaciones de cuatro bits (Q4_K_M ~5,68 GB, IQ4_XS ~5,29 GB) sobre tarjetas de 8 GB o mas, segun el contexto.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier backend compatible con llama.cpp; vLLM y TGI no estan documentados para esta distribucion (solo GGUF).
- Latencia y throughput estimados: no disponibles.
- Descarga alternativa: los archivos Q4_K_M e IQ4_XS se ofrecen via BitTorrent / magnet URI y Academic Torrents.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AI Person Agent Zero | ~8,95B | no disponible | Apache 2.0 | GGUF | Fine-tune de Qwen3.5-9B-Base para persona/agenda de llamada |
| Qwen3.5-9B-Base | ~9B (base) | no disponible | segun modelo base | safetensors (base) | Modelo base preentrenado sin post-entrenamiento |
| Agent Zero (companion) | no disponible | no disponible | no disponible | GGUF | Modelo hermano del mismo autor en HF |

No se dispone de datos de rendimiento numerico para comparar capacidades; la comparativa se limita a parametros, licencia y formato. No hay informacion en la documentacion proporcionada sobre otros modelos comparables en el nicho de asistente en llamada con tracking de manos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos generados por lotes especificos, el modelo puede heredar sesgos del generador y del checkpoint base.
- Riesgo de alucinacion: no evaluado en la model card; con dataset SFT pequeno (2.014 ejemplos) y sin RLHF, el modelo puede responder fuera de su dominio con menor fiabilidad.
- Limitaciones de contexto e idioma: solo ingles documentado; longitud de contexto no disponible, lo que impide garantizar rendimiento en llamadas largas sin probar.
- Restricciones de licencia: Apache 2.0, permite uso comercial; sin embargo, al ser fine-tune de Qwen3.5-9B-Base, conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- Caveat de produccion: el modelo esta ajustado a un unico flujo (TalkToAi Code) y a comandos gestuales muy concretos; no debe asumirse capacidad generalista de asistente. No hay benchmarks publicados que respalden rendimiento fuera de ese dominio.
- Despliegue: solo hay pesos GGUF; no se distribuyen safetensors y las integraciones con vLLM/TGI no estan documentadas.
- El tracking de manos es un modulo externo; el modelo solo consume la descripcion textual de la postura, no imagenes.

## Enlaces

- [Hugging Face: shafire/AI-Person-Agent-Zero-GGUF](https://huggingface.co/shafire/AI-Person-Agent-Zero-GGUF)
- [Modelo base: Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base)
- [Research paper (en el repo)](https://huggingface.co/shafire/AI-Person-Agent-Zero-GGUF/blob/main/AI-Person-Agent-Zero-Research-Paper.md)
- [TalkToAI Research](https://talktoai.org/research/)
- [TalkToAI](https://talktoai.org)
- [Companion model: Agent Zero-GGUF](https://huggingface.co/shafire/Agent-Zero-GGUF)
- [Paper DOI: 10.5281/zenodo.25542661](https://doi.org/10.5281/zenodo.25542661)
- [ORCID: 0009-0003-3420-7544](https://orcid.org/0009-0003-3420-7544)
- [SFT Studio by RoseG](https://sftstudio.pro)
- [SHA256SUMS](https://huggingface.co/shafire/AI-Person-Agent-Zero-GGUF/resolve/main/SHA256SUMS)
- [Academic Torrents — IQ4_XS](https://academictorrents.com/details/843049ca1e50e716f9c07ec197f5d9666f6c2280)
- [Academic Torrents — Q4_K_M](https://academictorrents.com/details/4f092062a2094138c984f951984c998fc41385eb)
