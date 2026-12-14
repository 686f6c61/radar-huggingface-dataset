# vbharath/clashling-alpha

## Resumen

Clashling Alpha es un adaptador LoRA de rango 16 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer multimodal de la familia Inkling. Lo desarrolla el usuario vbharath para la competicion White Circle Halo, en la pista ft-inkling, y su tarea es muy concreta: leer un informe de exploracion de una base de Clash of Clans de Ayuntamiento 18, elegir uno de tres ejercitos predefinidos y escribir un plan de ataque con despliegues cronometrados de tropas, heroes, hechizos y maquinas de asedio sobre las 64 posiciones de despliegue de la base.

El modelo no es un asistente generalista: es un planificador de dominio restringido que responde con un unico objeto JSON (`{"loadout": ID, "actions": [...]}`) y solo funciona con el formato de prompt generado por el codigo de la competicion, con el menu de equipamiento `fixr1-gated` y con el simulador cocsim (commit 2561ce8) como entorno de evaluacion. En modo think razona antes de responder; en modo plan escribe la respuesta directamente. La generacion se corta a 8.192 tokens nuevos, razonamiento incluido, y una respuesta truncada se descarta y puntua cero.

Su relevancia es acotada pero ilustrativa: demuestra que el ajuste fino supervisado con LoRA sobre un modelo pequeno puede multiplicar la tasa de planes validos en una tarea de planificacion estructurada con restricciones duras (de 10 a 41 planes legales sobre 42 en 14 bases no vistas), aunque el autor advierte que la comparacion no aisla el efecto del entrenamiento porque las temperaturas de muestreo difieren. El adaptador se publica con licencia Apache 2.0 y un unico checkpoint (107).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Inkling-2-Mini; atencion del text tower adaptada |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; limite de generacion de 8.192 tokens nuevos, razonamiento incluido |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), configuracion PEFT en JSON, tokenizer y chat template en JSON/Jinja |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre la atencion del text tower del modelo base Inkling-2-Mini, en la revision `fcd43a42`. Se entreno con Halo 1.3.1 durante una epoca de ajuste fino supervisado, con el checkpoint 107 como resultado final (SHA-256 `50e8d3a25ef21e70c8cf73ae68a002841b5f7674b445dc7605e87b917d3a18bf`). El repositorio incluye `recipe.yaml` con la configuracion del entrenamiento y `trainer_state.json` con el log por paso y las perdidas de test, pero no incluye estados del optimizador, scheduler ni RNG.

Los datos de entrenamiento provienen del dataset `vbharath/clashbench-th18`. El menu de ejercitos se construyo mediante un torneo en cocsim que selecciono siete loadouts entre 253 armadas candidatas sobre las bases de entrenamiento, combinando propuestas de busqueda abierta del planificador y sorteos aleatorios con semilla cuyos heroes, hechizos y maquina de asedio buscaba el planificador; ninguna armada se escribio a mano. De los siete, se incorporaron tres al menu por presupuesto, con el Clan Castle atacante vacio. El loadout `drider` quedo excluido del entrenamiento porque el simulador sobreestimo su destruccion en 18,5 puntos porcentuales frente a partidas reales bajo una regla fijada de antemano, aunque sigue listado en el menu. El modelo se entreno, selecciono y puntuo exclusivamente sobre cocsim 2561ce8 y el menu `fixr1-gated` (sha256 `9657f28f...`).

## Capacidades

- Seleccion de ejercito entre tres loadouts (`yeti`, `loondr`, `drider`) a partir de un informe de exploracion de una base de Ayuntamiento 18.
- Generacion de planes de ataque estructurados en JSON con despliegues cronometrados de tropas, heroes, maquinas de asedio, habilidades de heroes y lanzamiento de hechizos sobre 64 posiciones de despliegue.
- Modo think: razonamiento explicito antes de emitir el plan.
- Modo plan: emision directa de la respuesta sin cadena de razonamiento.
- Cumplimiento de reglas del simulador: en la evaluacion held-out genero 41 planes legales de 42.
- Aprendizaje supervisado limitado a dos de los tres loadouts del menu (`yeti` y `loondr`); `drider` no fue ensenado.
- Sin soporte declarado de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles; el modelo solo opera con el formato de prompt de la competicion.

## Casos de uso

- Reproduccion del resultado de la competicion White Circle Halo: cargar el adaptador sobre Inkling-2-Mini, generar el prompt con `competition/cocsim/prompt.py` y evaluar con cocsim 2561ce8 y el menu `fixr1-gated` para replicar la puntuacion publicada.
- Investigacion sobre planificacion con modelos de lenguaje en entornos simulados: la tarea combina seleccion discreta (loadout), secuenciacion temporal y restricciones duras, lo que permite estudiar como el ajuste fino supervisado mejora la validez estructural de los planes.
- Estudio de la brecha simulador-realidad: el fallo del loadout `drider` (18,5 puntos de sobreestimacion) sirve como caso documentado para analizar transferencia de planes simulados a partidas reales.
- Evaluacion de tecnicas de reparacion de salidas invalidas: la model card reporta puntuaciones estrictas, clamped y de protocolo, utiles para comparar estrategias de post-procesado de JSON roto.
- Benchmark de adaptadores LoRA pequenos en tareas de planificacion restringida: el par base/adaptador con 42 respuestas por modelo y semillas fijas permite medir la tasa de planes legales como metrica principal.
- Docencia sobre formatos de respuesta estrictos: el modelo ilustra como un adaptador puede forzar una salida JSON con esquema fijo y limites de tokens, aunque no se recomienda para produccion fuera del simulador.

## Benchmarks y rendimiento

Evaluacion held-out sobre las 14 bases de `th18-v2`, semillas de muestreo 0, 1 y 2 (42 respuestas por modelo), modo think, semillas de batalla 0 a 2, menu `fixr1-gated`, cocsim 2561ce8. El adaptador muestrea a temperatura 0,05 y el base a 1,0; segun el autor, la comparacion no aisla el efecto del entrenamiento.

| Metrica | Base Inkling-2-Mini (T 1,0) | Clashling Alpha (T 0,05) |
|---|---|---|
| Puntuacion estricta (sobre 400) | 0,093 [0,046; 0,143] | 0,4 (intervalo truncado en la informacion) |
| Planes legales | 10 de 42 | 41 de 42 |
| Puntuacion con reparacion automatica | 44,0 % | 42,9 % |

La model card no incluye resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base Inkling-2-Mini, cuyos requisitos no se detallan en la informacion.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con la libreria `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el unico dato operativo es el limite de 8.192 tokens nuevos por generacion, razonamiento incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion estricta (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clashling Alpha | LoRA r16 sobre Inkling-2-Mini | no disponible | 0,4 | Apache 2.0 | Hugging Face (adaptador) |
| Inkling-2-Mini (base) | no disponible | no disponible | 0,093 | no disponible en la informacion | Hugging Face |
| Otros adaptadores de la competicion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para juego real: el autor lo declara explicitamente; su unica comprobacion en el juego real no supero el umbral fijado de antemano y no mejoro un despliegue simple de la misma armada.
- Solo funciona con el formato de prompt de `competition/cocsim/prompt.py`, el menu `fixr1-gated` y cocsim 2561ce8; no esta pensado para otro formato.
- El loadout `drider` esta en el menu pero no fue ensenado, y el simulador sobreestimo su destruccion en 18,5 puntos porcentuales.
- La comparacion base vs. adaptador usa temperaturas distintas (1,0 frente a 0,05), por lo que no aisla el efecto del entrenamiento.
- Una respuesta truncada a 8.192 tokens se descarta y puntua cero; los planes largos son fragiles.
- Riesgo de alucinacion estructural: el modelo puede emitir JSON que viole reglas del simulador, aunque la tasa observada de planes legales fue alta (41 de 42).
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: no declarados; no hay evidencia de capacidades multilingues.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base puede tener condiciones propias no detalladas aqui; verificar antes de produccion.
- El repositorio no incluye estados del optimizador, scheduler ni RNG, lo que limita la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vbharath/clashling-alpha
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset de entrenamiento: https://huggingface.co/datasets/vbharath/clashbench-th18
