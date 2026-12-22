# shafire/AI-Person-Agent-Zero-GGUF

## Resumen

AI Person Agent Zero es un fine-tune completo del checkpoint base Qwen/Qwen3.5-9B-Base (9.000 millones de parametros) desarrollado por Shafaet Brady Hussain (TalkToAI) para un proposito muy concreto: actuar como la "persona IA" dentro de TalkToAi Code, un entorno de conversacion en video en directo con reconocimiento de comandos gestuales, comprobacion de builds y apertura de proyectos. El modelo se entrena como un asistente de personaje ("Zero"), sin rostro, con guantes negros, disenado para mantener intercambios cortos y hablados en camara.

El punto diferencial es el metodo de entrenamiento: un full fine-tune con LoRA desactivado, 2 epocas en formato Instruct ChatML, sobre un dataset de 2.014 ejemplos auditados (de 2.311 generados a partir de una semilla manuscrita de 61 ejemplos) y sin RLHF previo en el checkpoint base. El autor documenta un hallazgo metodologico sobre la auditoria de datos de persona: la misma muestra pasa de un 52% con auditoria generica a un 95,5% con auditoria especifica de persona.

Es relevante ahora como caso de estudio de fine-tuning de persona con presupuesto minimo (una tarde de entrenamiento) y como ejemplo de pipeline de curacion de datos asistido por SFT Studio. No obstante, en el momento de redactar esta ficha los pesos GGUF estan "en conversion", el repositorio ocupa 0,0 GB, no hay benchmarks publicados y el modelo no ha sido evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B-Base) |
| Parametros totales | 9B (9.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q8_0 (todos "en conversion") |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos safetensors no publicados en el repo |
| Modelo base | Qwen/Qwen3.5-9B-Base |
| Relacion con base | Full fine-tune (LoRA desactivado) |
| Formato de entrenamiento | Instruct ChatML |
| Epocas | 2 |
| Dataset | 2.014 ejemplos auditados (1.813 train / 201 validacion) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B-Base, un checkpoint preentrenado de 9B sin RLHF ni post-entrenamiento previo segun el autor. Sobre esa base se ejecuta un fine-tune completo (LoRA desactivado), 2 epocas, en formato Instruct ChatML, usando la plataforma SFT Studio de RoseG (job ft-65250173-7ed0, finalizado el 22 de diciembre de 2026 a las 17:55:13 GMT). No se documentan datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas como DPO o decodificacion especulativa.

El dataset comienza como una semilla manuscrita de 61 ejemplos que cubren la vida operativa de la persona IA, se amplia con el generador por lotes de SFT Studio hasta 2.311 ejemplos y se filtra con una auditoria de calidad con instrucciones alineadas a datos de persona (marcar solo ejemplos vacios, rotos, duplicados o incoherentes, nunca el estilo de persona). Pasan 2.014 ejemplos con tasas de aprobacion por lote del 81% al 96%. El autor reporta que el mismo tipo de datos de persona pasa un 52% con auditoria generica, un 76% con auditoria de prompt correcta y un 95,5% con auditoria especifica de persona: la configuracion de la auditoria es parte del diseno del modelo de persona.

## Capacidades

- Generacion de texto conversacional orientada a personaje, con respuestas cortas y habladas.
- Interpretacion de comandos gestuales descritos en texto: "dos dedos en una mano y tres en la otra", "cambiar de mano", "manos abajo".
- Manejo de recuperacion ante gestos no reconocidos: el modelo pregunta "no he visto eso" y pide repetir la pose.
- Comportamiento de comprobacion de build ("check my build") integrado en el flujo de la llamada.
- Encuadre de proyecto y navegador ("open my project and browse beside me").
- Mantenimiento de personaje coherente en intercambios multi-turno cortos.
- No se documenta soporte de tool calling, function calling, agentes generales, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistente de llamada en video en directo: el modelo gestiona turnos cortos de conversacion en camara con respuestas breves y en personaje, adecuado por su entrenamiento especifico en intercambios hablados de baja latencia.
- Reconocimiento de comandos por conteo de dedos: traduce descripciones textuales de poses de mano ("dos y tres dedos") en comandos ejecutables dentro de la aplicacion anfitriona.
- Recuperacion de gestos fallidos: ante una pose no reconocida, el modelo solicita repetir y mantener la pose, evitando respuestas genericas.
- Comprobacion de build en mitad de la llamada: el modelo inserta el flujo de "check my build" sin salir del contexto de la conversacion.
- Apertura de proyecto y navegacion asistida: enmarca acciones de abrir proyecto y navegar junto al usuario mientras este trabaja.
- Prototipado local en GPU de consumo: con la cuantizacion Q4_K_M disenada para GPU de 6 GB, sirve para demos de personaje IA en portatiles con llama.cpp.
- Investigacion sobre auditoria de datos de persona: el modelo y su paper sirven como referencia metodologica para disenar criterios de auditoria especificos de persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion de benchmarks y que no se hace ninguna afirmacion de capacidad. Existe un protocolo de smoke-test fijo (vocabulario completo de comandos de mano, recuperacion de no-visto, saludo y comprobacion de build) especificado en el paper, pero sus resultados aun no se han publicado.

## Requisitos de hardware

- VRAM estimada: el autor indica que Q4_K_M esta dimensionado para una GPU de 6 GB; Q3_K_M es la build mas pequena ("tightest memory"), Q5_K_M es de mayor precision y Q8_0 es la referencia casi sin perdida.
- GPU recomendadas: no se especifican modelos concretos; por la clase de 6 GB, encajan tarjetas de consumo tipo RTX 3060, RTX 4060 o RTX 2060 de 6 GB o superiores.
- Cabe en GPU de consumo: si, segun el autor, en la clase de 6 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, cargando el archivo directamente con la plantilla de chat embebida activa; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Estado de los pesos: los GGUF estan "en conversion" y el repositorio ocupa 0,0 GB, por lo que no hay archivos descargables en el momento de redactar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Person Agent Zero | 9B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en conversion, repo vacio |
| Qwen/Qwen3.5-9B-Base (base) | 9B | No disponible | No disponible en la informacion | Apache 2.0 | Disponible en Hugging Face |
| Agent Zero (mismo autor) | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face (shafire/Agent-Zero-GGUF) |
| SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF (mismo autor) | 30B | No disponible | No disponible | No disponible | Disponible en Hugging Face |

La comparativa directa con alternativas de la misma categoria (fine-tunes de persona sobre Qwen 9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un fine-tune sin RLHF sobre un base preentrenado, hereda los sesgos del checkpoint Qwen3.5-9B-Base.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni smoke-test publicado, no hay evidencia empirica de fiabilidad.
- Limitacion de idioma: solo ingles; no hay soporte documentado para castellano ni otros idiomas.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el modelo es un fine-tune de Qwen y conviene revisar las condiciones del base.
- Pesos no disponibles: los GGUF estan en conversion y el repo ocupa 0,0 GB, por lo que no se puede desplegar todavia.
- Ambito muy estrecho: el modelo esta entrenado para un unico rol (AI Person en TalkToAi Code) y no se recomienda como asistente general.
- Auditoria de datos: el autor advierte de que los criterios de auditoria condicionan fuertemente el resultado (52% frente a 95,5% de aprobacion segun configuracion), lo que limita la reproducibilidad si no se replica la configuracion exacta.
- Sin evaluacion: no hay benchmarks, ni protocolo de smoke-test publicado con resultados, ni afirmaciones de capacidad verificadas.
- Formato de chat: requiere Instruct ChatML y la plantilla de chat embebida en llama.cpp; un uso incorrecto degrada las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/AI-Person-Agent-Zero-GGUF
- Paper de investigacion (en el repo): https://huggingface.co/shafire/AI-Person-Agent-Zero-GGUF/blob/main/AI-Person-Agent-Zero-Research-Paper.md
- TalkToAI Research: https://talktoai.org/research/
- TalkToAI: https://talktoai.org
- Modelo companero Agent Zero: https://huggingface.co/shafire/Agent-Zero-GGUF
- SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF
- Modelo base Qwen/Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- SFT Studio: https://sftstudio.pro
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
