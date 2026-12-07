# quotumorg/Placet-1-Inkling-2-Mini-LoRA

## Resumen

Placet-1 es un adaptador LoRA sobre el modelo base Inkling 2 Mini de Thinking Machines, desarrollado por quotum. Su funcion es actuar como un guardrail de preflight para agentes que operan sobre Robinhood Chain (chain id 4663): antes de que un agente ejecute una transaccion o una llamada a herramienta, Placet-1 lee evidencia publica de la cadena y las reglas declaradas por el usuario a traves de tool calls, y devuelve un veredicto JSON estricto con los valores `pass`, `note`, `ask` o `block`.

El nombre proviene de la votacion latina: placet, non placet, placet iuxta modum. El adaptador esta entrenado sobre el prompt de sistema y los cinco esquemas de herramienta publicados por el autor, y el host es quien implementa las herramientas; el modelo nunca firma ni envia nada. Se trata de la ronda de entrenamiento r4.

Es relevante porque aborda un problema concreto de los agentes onchain: la verificacion determinista y auditable de acciones antes de ejecutarlas, con un formato de salida estricto que incluye hechos, reglas disparadas y citas de las llamadas a herramienta que los respaldan. El modelo base es un MoE con expertos almacenados en NVFP4, lo que condiciona el despliegue del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE con expertos en NVFP4 |
| Parametros totales | no disponible (depende del modelo base Inkling 2 Mini) |
| Parametros activos | no disponible (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador safetensors; el base usa NVFP4 en expertos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout de adaptador de Tinker) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre las proyecciones de atencion, los expertos enrutados (una matriz A compartida entre expertos) y la cabeza de salida del modelo base Inkling 2 Mini. Se entreno en Tinker durante 2 epocas, con batch 32 y learning rate pico de 5.4e-4 con decaimiento lineal. El checkpoint publico del modelo base almacena los expertos en NVFP4, por lo que PEFT estandar y el LoRA de vLLM todavia no aplican las partes del adaptador correspondientes a expertos y cabeza de salida.

El conjunto de entrenamiento consta de 6.037 trazas de tool-use de entrenamiento y 628 de desarrollo, generadas por un generador de politicas sobre evidencia publica de la chain 4663 capturada en bloques fijos. Los veredictos gold provienen del mismo codigo de politica, no de otro modelo. Parte del enunciado de las peticiones fue parafraseado por el propio modelo base bajo una comprobacion de preservacion literal. No se usaron transcripciones de usuarios, claves, carteras privadas ni datos privados; se aplico un escaneo de privacidad con denylist sobre todos los ficheros de entrenamiento con cero hallazgos.

## Capacidades

- Evaluacion de preflight de tool calls y transacciones sobre Robinhood Chain (chain id 4663) con veredicto JSON estricto.
- Tool calling: invoca `user_rules`, `chain_call`, `decode_tx`, `token_facts` y `builder_card` para recoger evidencia antes de decidir.
- Clasificacion de estado con precedencia definida: `refuse`, `after_cutoff`, `stale`, `incomplete`, `ok`.
- Derivacion de la accion (`pass`, `note`, `ask`, `block`) a partir de las reglas declaradas por el usuario.
- Trazabilidad: devuelve las reglas que se dispararon y las citas (ids de llamadas a herramienta) que respaldan los hechos.
- Deteccion de predicciones no soportadas y estados de staleness o incompletitud de la evidencia.
- Capacidades multilingues: solo ingles.
- No incluye vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Guardrail previo a transacciones de agente: el agente invoca Placet-1 antes de enviar una transaccion; el modelo lee la evidencia con `chain_call` y `decode_tx` y devuelve `ask` o `block` si las reglas del usuario lo exigen, devolviendo el control al humano.
- Verificacion de llamadas a contratos: ante una peticion como "call totalSupply on this token at this block", el modelo comprueba el bloque y el estado y emite `note` o `pass` con los hechos citados.
- Decodificacion de aprobaciones: interpreta una aprobacion de tokens con `decode_tx` y `token_facts` y determina si encaja con las reglas declaradas antes de que el agente la ejecute.
- Validacion de builders: usa `builder_card` para incorporar metadatos del builder a la decision y disparar reglas especificas del usuario.
- Auditoria y trazabilidad: el JSON de salida incluye reglas y citas, lo que permite registrar cada decision de preflight en un log auditable para cumplimiento.
- Investigacion en guard models: sirve como caso de estudio de adaptadores LoRA pequenos y especificos de tarea para agentes que usan herramientas, con un conjunto de evaluacion independiente y reproducible.
- Control de staleness: en escenarios donde la evidencia esta desactualizada, el modelo emite `status: stale` para que el host solicite datos frescos antes de continuar.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test independiente de 400 items (construido tras congelar los datos de entrenamiento, con direcciones nuevas y bloques por encima del rango de entrenamiento):

| Modelo | Task success (estricto) | IC 95% | Tool calls validas | Latencia media |
|---|---|---|---|---|
| Placet-1 (r4) | 73,3% (293/400) | 68,8 a 77,5 | 99,7% | 6,4 s |
| Ronda anterior (r3) | 66,5% (266/400) | 61,8 a 71,0 | 99,7% | 7,8 s |
| Inkling 2 Mini sin adaptador | 0,0% | no disponible | 94,9% | 30,4 s |

Desglose por estado:

| Estado | Items | Placet-1 | r3 |
|---|---|---|---|
| ok | 120 | 84,2% | 60,0% |
| stale | 70 | 75,7% | 60,0% |
| incomplete | 70 | 77,1% | 67,1% |
| after_cutoff | 70 | 88,6% | 70,0% |
| refuse | 70 | 32,9% | 80,0% |

El autor advierte que el 0% del modelo base se debe principalmente a que desconoce el formato exacto de respuesta, por lo que la comparacion demuestra que el adaptador aprendio la tarea y su formato, no un mejor razonamiento. En los items `refuse`, Placet-1 suele acertar el estado pero devuelve `pass` donde el modo del usuario exige `ask` o `note`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Inkling 2 Mini y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: PEFT estandar y LoRA de vLLM no aplican aun las partes del adaptador correspondientes a expertos y cabeza de salida, porque el checkpoint publico del base almacena los expertos en NVFP4. Se requiere un stack compatible con el layout de adaptador de Tinker.
- Latencia: 6,4 s de media por item en la evaluacion del autor (frente a 7,8 s de r3 y 30,4 s del base sin adaptador).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Placet-1 (r4) | adaptador LoRA sobre Inkling 2 Mini | no disponible | 73,3% task success en preflight | apache-2.0 | Hugging Face |
| Inkling 2 Mini (base) | no disponible (MoE) | no disponible | 0,0% en el mismo test (formato desconocido) | no disponible | Hugging Face |
| Ronda anterior Placet-1 (r3) | mismo adaptador, iteracion previa | no disponible | 66,5% task success | apache-2.0 | no disponible |

No se dispone de datos de otros guard models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Acierta aproximadamente tres de cada cuatro veces en su propio conjunto de test; no es apto para aprobacion autonoma de pagos o transferencias. Un humano o una regla determinista del host debe permanecer en el bucle.
- En items `refuse`, suele devolver `pass` cuando el modo del usuario pide `ask` o `note`; el host debe tratar `status: refuse` como motivo para devolver el control al usuario, independientemente de la accion.
- Solo cubre la chain 4663 (Robinhood Chain); otras cadenas quedan fuera de alcance.
- Solo soporta ingles.
- Los estados temporales (`stale`, `after_cutoff`) provienen de un entorno de estres controlado, no de trafico real.
- El adaptador solo funciona con el prompt de sistema y los esquemas de herramienta exactos con los que fue entrenado.
- El despliegue esta limitado por el almacenamiento NVFP4 de los expertos del base: PEFT y vLLM LoRA no aplican aun todas las partes del adaptador.
- Riesgo de alucinacion en los valores de `facts` si las herramientas devuelven datos ambiguos; las citas permiten verificar la procedencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Placet-1-Inkling-2-Mini-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://quotum.org
- Officina: https://quotum.org/officina
- X: https://x.com/quotumorg
- Pagina de organizacion: https://huggingface.co/quotumorg
- Prompt de sistema: https://huggingface.co/quotumorg/Placet-1-Inkling-2-Mini-LoRA/blob/main/system_prompt.txt
- Esquemas de herramientas: https://huggingface.co/quotumorg/Placet-1-Inkling-2-Mini-LoRA/blob/main/tools.json
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
