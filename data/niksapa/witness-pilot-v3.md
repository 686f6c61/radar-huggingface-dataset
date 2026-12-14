# niksapa/witness-pilot-v3

## Resumen

witness-pilot-v3 es un adaptador LoRA entrenado por el usuario niksapa sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16. No es un modelo completo, sino un ajuste fino ligero (0,1 GB de pesos) pensado para una tarea muy concreta: dado un cambio de comportamiento entre dos versiones fijadas de un paquete Python, un pequeño harness y una entrada neutra, el adaptador devuelve una unica entrada literal que un evaluador ejecuta contra ambas versiones para comprobar si reproduce el cambio descrito.

El modelo se desarrollo en el marco de la White Circle Halo Competition, en la pista ft-mistral, y se entreno con la herramienta Halo. Su relevancia es acotada y experimental: sirve como prueba de concepto de que un ajuste fino pequeno puede mejorar la generacion de casos de prueba de regresion en Python, pasando de 1 acierto a 4 sobre diez casos reservados frente al modelo base sin ajustar.

Al ser un adaptador PEFT, hereda la arquitectura, el contexto y las capacidades del modelo base Ministral-3-8B-Instruct, pero su comportamiento util queda restringido a la tarea de generacion de entradas de prueba. La informacion publica disponible es escasa y no incluye datos sobre idiomas, benchmarks generales ni detalles exhaustivos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la evaluacion reportada (heredada del base, valor nativo no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16 (revision fb3313d27dd71163eb24636a1845883489b542f2), un transformer denso de Mistral AI en precision BF16. El entrenamiento fue un SFT con LoRA mediante la herramienta Halo: 12 pasos de optimizador en una unica GPU H100 en Modal, sobre 12 ejemplos historicos cuyas respuestas se verificaron contra ambas releases del paquete. La receta exacta esta en competition/witness_sft_pilot.yaml del repositorio de envio.

La innovacion no esta en la arquitectura, sino en el planteamiento de la tarea: el modelo no responde en lenguaje natural, sino que emite una entrada literal que un grader ejecuta contra dos versiones del paquete para validar que produce el resultado antiguo y el nuevo especificados. No se documentan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal; la evaluacion se hizo con decodificacion greedy en vLLM 0.32.0 con contexto de 4096 tokens y una propuesta por caso.

## Capacidades

- Generacion de entradas literales de prueba de regresion para paquetes Python, a partir de una descripcion de cambio de comportamiento.
- Razonamiento acotado sobre diferencias entre dos releases fijadas de un paquete.
- Salida en formato ejecutable (entrada literal) consumible por un harness y un grader externos.
- Herencia de las capacidades generales del modelo base Ministral-3-8B-Instruct (generacion de texto, codigo), aunque el adaptador no las potencia ni las evalua.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de casos de prueba de regresion en CI/CD: dado un changelog entre dos releases de una libreria Python, el adaptador propone una entrada que dispara el comportamiento antiguo y el nuevo, permitiendo validar el cambio automaticamente en el pipeline.
- Auditoria de cambios de comportamiento en dependencias: al actualizar una dependencia, el modelo ayuda a construir entradas que detecten regresiones no documentadas antes de desplegar.
- Pruebas de compatibilidad entre versiones: para bibliotecas con cambios sutiles de API, el adaptador genera entradas que un grader ejecuta contra ambas versiones y confirma la diferencia esperada.
- Investigacion en generacion de tests: como banco de pruebas reproducible (script witness_reproduce.sh en una H100) para estudiar tecnicas de SFT ligero orientadas a la sintesis de casos de prueba.
- Formacion y experimentacion con LoRA: ejemplo documentado de receta Halo con 12 pasos de optimizador y 12 ejemplos, util para quien quiera replicar ajustes finos pequenos y verificados.
- Evaluacion comparativa de modelos base: sirve como referencia de cuanto puede aportar un adaptador minimo frente al modelo sin ajustar en una tarea de regresion concreta (1 acierto frente a 4 sobre diez casos).

## Benchmarks y rendimiento

| Metrica | Modelo base BF16 | witness-pilot-v3 |
|---|---|---|
| Casos resueltos (10 reservados, 6 paquetes no vistos) | 1 | 4 |
| Semillas de evaluacion | 42, 43, 44 | 42, 43, 44 |
| Decodificacion | greedy, vLLM 0.32.0, 4096 tokens | greedy, vLLM 0.32.0, 4096 tokens |
| Propuestas por caso | 1 | 1 |

Las tres mejoras provienen de tres paquetes distintos y el adaptador conservo el unico caso que el modelo base resolvia. Las semillas repiten un mismo checkpoint, por lo que no miden variacion entre ejecuciones de entrenamiento. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; al ser un adaptador LoRA sobre un modelo de 8B en BF16, la inferencia requiere aproximadamente 16 GB de VRAM para los pesos del base, mas overhead de activaciones y contexto.
- GPU recomendadas: H100 (usada en entrenamiento y evaluacion); tambien valida cualquier GPU con capacidad suficiente para el base de 8B en BF16.
- Cabe en GPU de consumo: previsiblemente si en GPUs de 24 GB (RTX 3090, RTX 4090) con el base en BF16 o cuantizado, aunque no se documenta una prueba concreta.
- Opciones de despliegue: vLLM 0.32.0 (usado en la evaluacion), con soporte de PEFT; la imagen publica Halo vLLM 0.32.0 permite reproducir sin token.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| witness-pilot-v3 | adaptador sobre base 8B | 4096 en evaluacion | Generacion de entradas de regresion en Python | Apache 2.0 | Hugging Face (0 descargas) |
| Ministral-3-8B-Instruct (base) | 8B | no disponible | Generacion general, codigo | no disponible en la ficha | Hugging Face |
| Adaptadores LoRA genericos para tests | no disponible | no disponible | Generacion de tests | variable | no disponible |

No se dispone de datos publicados de modelos alternativos directamente comparables en esta tarea especifica de generacion de entradas de regresion verificadas contra dos releases. La comparativa queda limitada al modelo base y a adaptadores genericos sin metricas publicas.

## Limitaciones y advertencias

- Entrenado con solo 12 ejemplos y 12 pasos de optimizador: la mejora (1 a 4 sobre diez casos) es indicativa pero estadisticamente fragil y no mide variacion entre ejecuciones de entrenamiento.
- Tarea extremadamente especifica: no es un modelo de proposito general y su utilidad fuera de la generacion de entradas de regresion para paquetes Python es limitada.
- Riesgo de alucinacion: puede generar entradas que no reproduzcan el cambio descrito; el diseno exige un grader externo que valide el resultado antes de aceptar la propuesta.
- Sin datos de sesgos, idiomas ni evaluaciones de seguridad publicados.
- Dependencia del modelo base y de su revision concreta; cambios en el base pueden alterar el comportamiento del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base, cuyos terminos deben verificarse por separado.
- No apto para produccion sin validacion adicional: el propio autor lo presenta como pilot dentro de una competicion.

## Enlaces

- Hugging Face: https://huggingface.co/niksapa/witness-pilot-v3
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Herramienta Halo: https://github.com/whitecircle/halo
