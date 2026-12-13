# sdivyanshu90/effectledger-gemma-whitecircle-grpo

## Resumen

EffectLedger Gemma Whitecircle GRPO es un adaptador LoRA experimental construido sobre el modelo base google/gemma-3-270m-it y publicado por el usuario sdivyanshu90. No se trata de un modelo completo, sino de un conjunto de pesos PEFT (368.640 parametros) que se cargan sobre la base congelada de Gemma 3 de 270 millones de parametros. Su proposito declarado es participar en la White Circle Halo Competition, un entorno de evaluacion de decisiones de recuperacion (recovery decisions) en el marco del proyecto EffectLedger.

El adaptador parte de un adaptador supervisado previo (EffectLedger Gemma 270M, revision 0ca2cfb) y lo continua durante 12 pasos con un entrenador GRPO offline, utilizando recompensas de White Circle para decisiones de recuperacion muestreadas. La model card documenta de forma explicita que este ajuste degrada el rendimiento respecto al checkpoint supervisado original, que sigue siendo el checkpoint principal de la competicion. Por tanto, se trata de un artefacto de investigacion y reproduccion de experimentos, no de un modelo destinado a produccion.

La relevancia de esta ficha es acotada: sirve como ejemplo documentado de un ciclo de RL (GRPO) sobre un adaptador pequeno, con metricas de regresion publicadas por el propio autor. No hay informacion sobre arquitectura interna mas alla de la del modelo base, ni sobre composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (google/gemma-3-270m-it) |
| Parametros totales | 368.640 (adaptador LoRA); modelo base de 270 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft |
| Modelo base | google/gemma-3-270m-it |
| Revision del adaptador supervisado de partida | 0ca2cfb092cb2408303a71d767d85b70608b28b2 |
| Pasos de entrenamiento GRPO | 12 |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 368.640 parametros que se aplica sobre el modelo base google/gemma-3-270m-it, un transformer decoder-only de 270 millones de parametros. La model card no detalla la configuracion del LoRA (rango, alpha, modulos objetivo) ni la arquitectura interna del modelo base mas alla de su identificador.

El entrenamiento parte de un adaptador supervisado congelado (EffectLedger Gemma 270M) y lo continua con el entrenador GRPO offline de Halo durante 12 pasos. Las recompensas utilizadas son las de White Circle, aplicadas a decisiones de recuperacion muestreadas. El autor menciona un control emparejado entrenado con una regla de contrato ejecutable que alcanzo 70/108, lo que sugiere que el experimento compara senales de recompensa aprendidas frente a reglas programaticas. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y toma de decisiones de recuperacion en el dominio especifico de EffectLedger (clasificacion de acciones de recuperacion, reintentos y escalados).
- Razonamiento de un solo paso orientado a decisiones discretas, segun la formulacion del benchmark de la competicion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio).
- Al ser un adaptador sobre Gemma 3 270M instruct, hereda las capacidades del modelo base en la medida en que el ajuste no las haya degradado, pero la model card no lo verifica.

## Casos de uso

- Reproduccion de experimentos de GRPO: el adaptador y las instrucciones enlazadas permiten reproducir el ciclo de 12 pasos sobre el adaptador supervisado y verificar la regresion reportada.
- Estudio de senales de recompensa: comparar recompensas aprendidas (White Circle) frente a reglas de contrato ejecutables en tareas de decision de recuperacion.
- Investigacion sobre degradation en RL de modelos pequenos: el caso documenta como un ajuste corto de GRPO puede reducir la exactitud de 92/108 a 38/108 en decisiones de recuperacion.
- Evaluacion de adaptadores PEFT sobre Gemma 3 270M: servir como punto de partida para medir el efecto de LoRAs pequenos en tareas acotadas.
- Docencia y divulgacion: ejemplo realista de un pipeline de RL offline con metricas publicadas y control emparejado.
- No se recomienda su uso en produccion ni en atencion al cliente, generacion de codigo o tareas generales, dado que la model card declara la regresion y que el checkpoint principal de la competicion es el adaptador supervisado original.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, medidos sobre decisiones de recuperacion sinteticas offline.

| Metrica | Adaptador supervisado | Este adaptador (GRPO) | Control con regla ejecutable |
|---|---|---|---|
| Decisiones de recuperacion exactas | 92/108 | 38/108 | 70/108 |
| Reintentos incorrectos en casos de escalado | 12 | 0 | no disponible |
| Casos de lookup correctos | no disponible | 2/54 | no disponible |
| Casos de reintento correctos | no disponible | 0/18 | no disponible |
| Casos parafraseados nuevos (48) | 4 | 3 | 4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador de 368.640 parametros sobre un modelo base de 270 M, la huella es la del modelo base mas el adaptador, muy reducida.
- El autor menciona ejecucion en una H100 para la evaluacion, pero no detalla requisitos minimos.
- Por el tamano del modelo base (270 M), es previsible que quepa en GPU de consumo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la libreria declarada es peft; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EffectLedger Gemma Whitecircle GRPO (este) | 368.640 (LoRA) sobre 270 M | no disponible | 38/108 en decisiones exactas | gemma | Hugging Face |
| EffectLedger Gemma 270M (supervisado) | LoRA sobre 270 M | no disponible | 92/108 en decisiones exactas | gemma | Hugging Face |
| Control con regla ejecutable | no aplica (regla programatica) | no aplica | 70/108 | no disponible | no disponible |
| google/gemma-3-270m-it | 270 M | no disponible en esta ficha | no disponible | gemma | Hugging Face |

No se dispone de comparaciones con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion documentada: la exactitud en decisiones de recuperacion cae de 92/108 a 38/108 respecto al adaptador supervisado del que parte.
- Solo 2/54 casos de lookup y 0/18 casos de reintento permanecen correctos tras el ajuste.
- El autor indica que el checkpoint principal de la competicion es el adaptador supervisado original, no este.
- Los resultados provienen de decisiones sinteticas offline; no hay validacion en dominios reales.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma.
- Licencia gemma: el uso comercial queda sujeto a los terminos de la licencia Gemma, que impone restricciones y obligaciones adicionales.
- No apto para produccion: se trata de un artefacto experimental de reproduccion.
- El repo figura con 0.0 GB, lo que puede indicar pesos incompletos o no subidos en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/effectledger-gemma-whitecircle-grpo
- Adaptador supervisado de partida: https://huggingface.co/sdivyanshu90/effectledger-gemma-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Espacio de experimento y reproduccion: https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo
