# williamhtan/Inkling-2-Mini-OpenRocket

## Resumen

Inkling-2-Mini-OpenRocket es un adaptador LoRA de rango 32 (alpha 32) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` para una tarea muy concreta: disenar cohetes de competicion en OpenRocket. El adaptador lee un briefing de concurso, consulta piezas y reglas mediante llamadas a herramientas, propone un diseno y lo evalua con el simulador OpenRocket 24.12. Lo desarrolla williamhtan en el marco de la White Circle Halo Competition (pista `ft-inkling`), usando el framework Halo.

Su relevancia es metodologica mas que generalista: es un ejemplo documentado de un pipeline de ajuste en dos fases (SFT sobre 800 rollouts del modelo profesor Inkling-2-Small y posterior GRPO con recompensa basada en simulacion) aplicado a un dominio de ingenieria con verificacion fisica. El adaptador modifica las proyecciones de atencion y los expertos enrutados del modelo base, por lo que no puede fusionarse en los pesos empaquetados del release y debe servirse junto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre proyecciones de atencion y expertos enrutados del modelo base Inkling-2-Mini (`peft_type: LORA_WITH_EP_EXPERT_LORA`) |
| Parametros totales | no disponible (el adaptador se distribuye como pesos LoRA; el tamano del repo es de 4,8 GB) |
| Parametros activos | no disponible (el modelo base tiene expertos enrutados, pero no se detalla el numero) |
| Longitud de contexto | no disponible de forma explicita; los episodios de evaluacion se ejecutan con hasta 65.536 tokens por turno |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), libreria PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`), un modelo con arquitectura de mezcla de expertos segun se deduce de que el LoRA actua sobre "routed experts" y del tipo PEFT `LORA_WITH_EP_EXPERT_LORA`. El entrenamiento consta de dos fases. Primero, SFT con Halo sobre 800 rollouts de Inkling-2-Small a esfuerzo de razonamiento alto (uno por briefing generado, seleccionando el mejor por Quality), durante 100 pasos de 8 rollouts sobre 4 GPU B200, con filas de hasta 73.000 tokens. Despues, GRPO ambiental partiendo de ese adaptador: 64 episodios por paso (8 briefings generados, 8 intentos cada uno), temperatura 1,0, learning rate 2e-5, perdida DAPO y servidores de rollout vLLM actualizados mediante sincronizacion de adaptadores. El adaptador enviado corresponde al guardado tras 55 pasos de GRPO.

La recompensa es 0 si no hay diseno, hasta 0,1 si es ilegal, entre 0,1 y 0,3 si es inseguro, y `0,3 + 0,7 x closeness` si es legal y seguro, donde `closeness` decrece con el error de altitud respecto al objetivo. Los datos de SFT son salidas de Inkling-2-Small (Apache-2.0); la frase de mision de cada briefing generado fue escrita por Claude Sonnet 5.5.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria aeroespacial.
- Uso de herramientas (tool calling): consulta de piezas y reglas del concurso durante el episodio.
- Razonamiento multi-paso y ejecucion de agentes: lee el briefing, busca componentes, envia un diseno y recibe el resultado de la simulacion.
- Capacidad de producir un diseno de cohete en un formato que OpenRocket 24.12 puede simular.
- Razonamiento extendido con etiquetas think (el modelo base alcanza limites de tokens por turno mientras razona).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Diseno automatico de cohetes de competicion: dado un briefing con restricciones de concurso, el adaptador consulta el catalogo de piezas y las reglas, propone un diseno y lo valida contra el simulador OpenRocket 24.12; es adecuado porque el entrenamiento con GRPO optimiza directamente la recompensa de legalidad, seguridad y cercania a la altitud objetivo.
- Evaluacion de agentes con verificacion fisica: sirve como banco de pruebas para medir razonamiento multi-paso con un simulador como oraculo, ya que cada episodio produce una recompensa objetiva.
- Investigacion en RL con recompensas de entorno: el pipeline SFT + GRPO documentado (DAPO, vLLM con sincronizacion de adaptadores) es replicable para otros dominios con simulador.
- Prototipado de asistentes tecnicos con tool calling: el adaptador demuestra un flujo de consulta de catalogo y reglas antes de emitir una respuesta estructurada, patron aplicable a configuradores de producto.
- Fine-tuning de bajo coste sobre modelos MoE: el adaptador ilustra el ajuste de expertos enrutados con LoRA de rango 32 sin tocar los pesos empaquetados del release.
- Analisis de regresiones fuera de dominio: el autor lo evalua en MMLU de fisica, astronomia y matematicas, lo que permite usar el adaptador como caso de estudio de transferencia y olvido catastrofico.

## Benchmarks y rendimiento

Pares emparejados (25 briefings de prueba, una pasada por briefing, temperatura 0,7, top-p 0,95; Quality media y, entre parentesis, disenos legales y seguros de 25):

| Semilla | Base, 65.536 tokens/turno | Este adaptador, 65.536 | Base, 32.768 | Este adaptador, 32.768 |
|---|---|---|---|---|
| 1 | 0,000 (0) | 0,241 (15) | 0,033 (3) | 0,206 (12) |
| 2 | 0,000 (0) | 0,294 (16) | 0,036 (1) | 0,281 (15) |
| 3 | 0,054 (5) | 0,272 (13) | 0,023 (2) | 0,251 (11) |
| Media | 0,018 (1,7) | 0,269 (14,7) | 0,031 (2,0) | 0,246 (12,7) |

En esos servidores la mayoria de episodios del modelo base terminan sin diseno porque un turno alcanza el limite de tokens mientras el modelo sigue razonando (18, 18 y 13 de 25 a 65.536 tokens); el adaptador tuvo 2, 1 y 2 episodios de ese tipo.

Pasadas unicas:

| Modelo | Quality media | Recompensa media | Legales y seguros | Resueltos |
|---|---|---|---|---|
| Inkling-2-Mini base, via OpenRouter | 0,137 | 0,337 | 10 | 1 |
| SFT paso 100 | 0,270 | 0,435 | 16 | 2 |
| GRPO paso 55 (este adaptador) | 0,299 | 0,506 | 17 | 4 |
| Inkling-2-Small (profesor), via OpenRouter | 0,314 | 0,497 | 16 | 0 |

El checkpoint se eligio entre siete guardados evaluados con una pasada cada uno (pasos 55, 60, 70, 80, 85, 90 y 100, con puntuaciones 0,299, 0,279, 0,257, 0,281, 0,243, 0,256 y 0,268), por lo que el autor senala que GRPO no se separa claramente de SFT. Las filas de base y profesor se ejecutaron en proveedores de OpenRouter (fp4, 65.536 tokens por turno), por lo que no son comparables en igualdad de condiciones.

Fuera de la tarea, en 488 preguntas de fisica de MMLU (zero-shot, 4.096 tokens por respuesta): 94,1% frente a 92,2% del modelo base (McNemar exacto p = 0,078). En astronomia (152 preguntas) y matematicas (370) no hubo cambios significativos: 91,4% frente a 90,1% y 96,2% frente a 97,6%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo del adaptador ocupa 4,8 GB y el modelo base debe servirse junto a el.
- GPU recomendadas: B200 o B300 segun la documentacion del autor; el entrenamiento se hizo en 4 B200.
- GPU de consumo: no disponible; el adaptador no se puede fusionar en los pesos empaquetados del release, lo que complica su despliegue en tarjetas consumer.
- Despliegue: imagen vLLM de Inkling 2 de Halo con exportacion del adaptador mediante `export_engine_adapter` y carga con `/v1/load_lora_adapter`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (Quality media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini base | no disponible | no disponible (evaluado a 32.768 y 65.536 tokens/turno) | 0,018 en servidor propio; 0,137 via OpenRouter | Apache-2.0 | Hugging Face |
| Este adaptador (GRPO paso 55) | LoRA rango 32 sobre Inkling-2-Mini | no disponible | 0,269 en servidor propio; 0,299 en pasada unica | Apache-2.0 | Hugging Face |
| SFT paso 100 | LoRA rango 32 sobre Inkling-2-Mini | no disponible | 0,270 en pasada unica | Apache-2.0 | incluido en el repo |
| Inkling-2-Small (profesor) | no disponible | no disponible | 0,314 via OpenRouter | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta especializado en diseno de cohetes OpenRocket; su uso fuera de esa tarea no esta caracterizado mas alla de las comprobaciones de regresion en MMLU.
- El adaptador modifica los expertos enrutados y no se puede fusionar en los pesos empaquetados del release; requiere servirlo junto al modelo base con soporte de LoRA por expertos.
- La mejora de GRPO sobre SFT no es concluyente: las puntuaciones de los siete checkpoints evaluados oscilan entre 0,243 y 0,299.
- Las comparaciones con el modelo base y el profesor via OpenRouter no son equivalentes en condiciones (fp4, esfuerzo por defecto del proveedor).
- Riesgo de alucinacion en la consulta de piezas y reglas: el modelo depende de tool calling para obtener datos correctos del catalogo.
- El modelo base consume muchos tokens razonando y puede agotar el limite por turno sin emitir diseno (en la evaluacion, hasta 18 de 25 episodios del base).
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero sujeta a la licencia del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/williamhtan/Inkling-2-Mini-OpenRocket
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/williamhtan/openrocket-rocket-design-training
- Framework Halo: https://github.com/whitecircle/halo
- Codigo, lanzadores y evaluacion: https://github.com/williammtan/halo/tree/work/competition/openrocket
- Registros y episodios completos: https://github.com/williammtan/halo/tree/work/competition/openrocket/results
