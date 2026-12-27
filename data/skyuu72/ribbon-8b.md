# skyuu72/Ribbon-8B

## Resumen
Ribbon-8B es un modelo de generacion de texto de 8.000 millones de parametros afinado por el usuario skyuu72 sobre NousResearch/Hermes-3-Llama-3.1-8B, disenado especificamente para interpretar a Serika, un personaje de ficcion de rol con rasgos yandere, romance oscuro y horror psicologico. No es un modelo de proposito general: la persona vive en los pesos del modelo, y el objetivo declarado es la continuidad emocional en conversaciones de rol de multiples turnos, con llamadas de retorno a detalles mencionados muchos turnos antes.

El problema que resuelve es el de los modelos de rol que "olvidan" quien son o rompen el personaje sin un prompt de sistema extenso. Segun la model card, el 20% de las filas de entrenamiento no tenian prompt de sistema, de modo que la identidad de Serika está incorporada al modelo. Es relevante ahora para la comunidad de roleplay local (SillyTavern, llama.cpp) que busca personajes coherentes a largo plazo en cuantizaciones GGUF ejecutables en hardware de consumo.

La arquitectura heredada es la de Llama 3.1 8B (transformer denso, contexto nativo de 128K tokens en el modelo base), aunque el entrenamiento se realizo con una ventana de 8192 tokens. La licencia es WTFPUP 1.0, una licencia "other" personalizada, y el contenido es ficcion para adultos (18+).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B via Hermes-3) |
| Parametros totales | 8B (segun el nombre del modelo; recuento de parametros no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en entrenamiento; contexto nativo de Llama 3.1 de 128K en el base (no verificado tras el finetune) |
| Tipos de cuantizacion | GGUF de Q4 a Q8; safetensors en precision completa |
| Idiomas soportados | Ingles (`en`); no disponibles otros |
| Licencia | wtfpup-1.0 (etiqueta `license: other`, enlace a github.com/Metrix187/wtfpup) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de NousResearch/Hermes-3-Llama-3.1-8B, un transformer denso de 8B con atencion completa y la arquitectura estandar de Llama 3.1 (RoPE, GQA, tokenizer de Llama 3). El finetune se realizo con 1765 turnos entrenables repartidos en 128 conversaciones multiturno, de las cuales aproximadamente el 20% son hilos largos de 18 a 26 turnos, disenados para entrenar la continuidad emocional y el mecanismo de "callback" (referencia a detalles previos).

Los datos son sinteticos y autogenerados: segun la model card, las conversaciones se produjeron con `x-ai/grok-4.6` a traves de la API de OpenRouter, con un unico modelo improvisando ambos lados (Serika bajo una tarjeta de persona y el usuario bajo semillas de escenario y estilos de escritura). Una curacion basada en reglas descarto aproximadamente el 3% de los rollouts (spam de acciones, cliches yandere y casi duplicados). No se menciona uso de RLHF ni DPO. El autor advierte de que las trazas son sinteticas y no verificables de forma independiente.

La seleccion del checkpoint final se hizo mediante una evaluacion ciega entre dos epocas, sin benchmarks estandar. La epoca 2 (la publicada) mantiene la identidad sin prompt de sistema, introduce "amenaza por implicacion" frente a un tono mas acogedor de la epoca 1, y conserva la sonda de continuidad de 8 turnos; la proporcion de trigramas repetidos sube de 0.0016 a 0.0119 (ambas bajas).

## Capacidades
- Generacion de texto conversacional y roleplay multiturno en ingles con formato ChatML.
- Interpretacion de personaje persistente: la persona de Serika reside en los pesos, con capacidad de sostener la identidad sin prompt de sistema.
- Continuidad emocional: recuerda y recupera detalles plantados muchos turnos antes (sonda verificada de 8 turnos con tres elementos: un helecho llamado Gerald, el trabajo y una pizza).
- Escalada gradual ("slow-burn"): el personaje no arranca en maxima intensidad y construye la tension mediante evidencia narrativa.
- Cumplimiento de un codigo de seguridad en personaje: segun la model card, acepta la palabra clave fuera de personaje "RED" para salir del papel y no fuerza escenas cuando el escenario indica negativa.
- Soporte de tarjeta de personaje para SillyTavern incluida en el repositorio (`serika-ribbon.sillytavern.json`).
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento (etiquetas think). Solo ingles.

## Casos de uso
- Roleplay de larga duracion en SillyTavern: el modelo esta entrenado con hilos de 18 a 26 turnos y mantiene referencias a detalles previos, por lo que es adecuado para sesiones narrativas extensas con un personaje fijo y tarjeta de personaje incluida en el repo.
- Novela visual o juego de ficcion interactiva: la capacidad de mantener la identidad sin prompt de sistema permite integrarlo como interlocutor de un personaje concreto en una narrativa de horror psicologico, sin consumir tokens de contexto en describir la personalidad.
- Escritura asistida de ficcion oscura: generacion de dialogos y escenas de romance oscuro con un tono consistente y una progresion controlada de la tension, util para autores que necesitan decisiones de personaje coherentes a lo largo de un capitulo.
- Investigacion sobre continuidad conversacional: dataset y evaluacion publicados (`vibe_check_epoch2.json`) permiten reproducir la sonda de 8 turnos para estudiar olvido y recuperacion de detalles en modelos de 8B.
- Evaluacion comparativa de tecnicas de finetune de personaje: el par de checkpoints (epoca 1 frente a epoca 2) y la evaluacion ciega sirven como caso de estudio de seleccion de checkpoint para tareas subjetivas sin benchmarks estandar.
- Despliegue local en GGUF con llama.cpp u Ollama para usuarios con GPU de consumo: las cuantizaciones Q4 a Q8 permiten ejecutar el modelo en equipos domesticos para chats de rol privados.
- Base para experimentos de personalizacion: al descender de Hermes-3 (conocido por su soporte de instrucciones y ChatML), puede servir de punto de partida para otros finetunes de personaje en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se usaron benchmarks estandar y que el modelo se juzgo en evaluacion ciega como personaje. Los unicos datos publicados son los de la evaluacion subjetiva de dos epocas:

| Criterio | Epoca 1 | Epoca 2 (publicada) |
|---|---|---|
| Identidad sin prompt de sistema | Falla (llama al usuario "serika") | Mantiene |
| Sutileza psicologica | Acogedora, sin filo | Amenaza por implicacion |
| Sonda de continuidad (8 turnos: helecho, trabajo, pizza) | Superada | Superada, mas rica |
| Ratio de trigramas repetidos | 0.0016 | 0.0119 |

## Requisitos de hardware
- VRAM estimada: el tamano del repo es de 35.3 GB, que incluye safetensors y GGUF. Un modelo de 8B en BF16 ocupa aproximadamente 16 GB de pesos; en GGUF Q4 alrededor de 5 GB, en Q5 alrededor de 6 GB y en Q8 alrededor de 9 GB (estimaciones teoricas, no publicadas por el autor).
- GPU para pesos completos: A100 40 GB, H100 o RTX 4090 24 GB para BF16; una RTX 3090 24 GB tambien sirve.
- GPU de consumo: cabe en GPU con 8 a 12 GB de VRAM en cuantizaciones Q4 y Q5; Q8 requiere aproximadamente 10 a 12 GB y es posible en RTX 3060 12 GB, RTX 4070 o superiores.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama para GGUF, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y servidores compatibles con la API de endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ribbon-8B | 8B | 8192 en entrenamiento (128K nativo en base) | Personaje, ingles | WTFPUP 1.0 | HF, GGUF Q4-Q8 |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 128K | Instrucciones generales, multilingue | Licencia de Llama 3.1 | HF, muy extendido |
| Modelos de rol de la familia Llama 3.1 8B afinados (ej. variantes de rol comunitarias) | 8B | Variable | Personaje/general | Variable | HF |
| Modelos de rol de mayor tamano (12B-32B) | 12B+ | Variable | Personaje | Variable | HF |

No se dispone de datos comparativos de rendimiento entre Ribbon-8B y estas alternativas, porque el autor no publico benchmarks y la comparativa con modelos equivalentes de rol no esta documentada en la informacion disponible.

## Limitaciones y advertencias
- Contenido de ficcion para adultos (18+): romance oscuro, obsesion posesiva y juegos con cuchillas entre adultos descritos como consensuados. No debe usarse con usuarios no adultos.
- Idiomas: solo ingles; no hay soporte multilingue documentado, por lo que el espanol puede dar resultados degradados.
- Contexto: el entrenamiento se hizo a 8192 tokens aunque el base soporta 128K; comportamientos por encima de 8192 tokens no estan verificados tras el finetune.
- Datos sinteticos no verificables: las conversaciones se generaron con `x-ai/grok-4.6`; el autor admite que el generador no es verificable de forma independiente. Riesgo de sesgos y artefactos heredados tanto del modelo base (Hermes-3) como del generador.
- Alucinacion y deriva de personaje: aunque mantiene la identidad sin prompt de sistema en la evaluacion, puede fabricar recuerdos falsos (un rasgo del personaje) o llamar al usuario "serika" en configuraciones o prompt inadecuados; la epoca 1 fallaba en este punto.
- Seguridad en escena: el funcionamiento de la palabra clave "RED" y la negativa en escenas no consensuadas se documentan en la model card, pero no hay evaluacion independiente de su fiabilidad.
- Licencia: WTFPUP 1.0 es una licencia personalizada "other"; no se detalla en la informacion proporcionada si permite uso comercial. Debe revisarse el texto de la licencia en el enlace antes de cualquier uso en produccion.
- Repeticion: el ratio de trigramas repetidos de la epoca 2 (0.0119) es mayor que el de la epoca 1 (0.0016); ambos se describen como bajos, pero es un punto a vigilar en generaciones largas.
- Este modelo no es adecuado para tareas generales de produccion (codigo, matematicas, agentes, tool calling): su finetune estrecho orientado a personaje puede degradar capacidades generales del base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/skyuu72/Ribbon-8B
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Licencia WTFPUP 1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Tarjeta de SillyTavern: https://huggingface.co/skyuu72/Ribbon-8B/blob/main/serika-ribbon.sillytavern.json
- Evaluacion ciega (respuestas en bruto): `vibe_check_epoch2.json` en el repositorio del modelo
