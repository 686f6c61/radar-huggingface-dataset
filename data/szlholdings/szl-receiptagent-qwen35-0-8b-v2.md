# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2

## Resumen

ReceiptAgent v2 es un adaptador PEFT LoRA, no un modelo completo, publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito declarado es la redaccion estructurada en modo "solo propuesta" (proposal-only): generar borradores que respeten un contrato JSON y rechazar peticiones adversarias con un prefijo de negativa. El artefacto se distribuye como adaptador LoRA en safetensors junto con una fusion derivada separada, y se enmarca dentro de la doctrina interna del autor (doctrine-v11).

El interes tecnico del artefacto es limitado pero concreto: demuestra como un adaptador de muy bajo coste sobre un modelo de 0,8 mil millones de parametros puede especializarse en una tarea de formato estricto, con evidencia firmada por el propietario de 5/5 borradores validos contra contrato JSON y 6/6 prefijos de rechazo en un conjunto adversario. Es, por tanto, un ejemplo de ingenieria de contratos y gobernanza del artefacto mas que un modelo de proposito general.

Conviene subrayar que la propia model card advierte que esos recuentos son resultados de aceptacion acotados y no miden veracidad semantica, exactitud factual ni cualificacion de autonomia. La publicacion historica corresponde a una revision concreta; no cualifica la cabeza actual del repositorio ni una ejecucion alojada. El adaptador se apoya en Qwen3.5-0.8B, un modelo de la familia Qwen 3.5 del que esta ficha no dispone de especificaciones detalladas mas alla de su identificador y revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 0.8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); existe una fusion derivada separada |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.5-0.8B, fijado en la revision `2fc06364715b967f1860aea9cf38778875588b17`. El repositorio contiene el adaptador raiz y una forma de ejecucion fusionada ("salvaged merge") con hash de origen `1973b86c3db066fd065ec974594aabfe0ac32099`, que segun la model card requiere su propia evidencia y no hereda automaticamente los resultados del adaptador. El registro canonico de entrenamiento cita Unsloth FastVisionModel, si bien la tarjeta no proporciona un cargador cualificado ni una revision de base/cliente aprobada.

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica evidencia de evaluacion son recuentos de contrato firmados por el propietario sobre ficheros held-out comprometidos: 5/5 borradores JSON validos y 6/6 prefijos de rechazo adversarios, con `publicationEligible=true` y `autonomyEligible=false` registrados en `publication.json` con fecha 2026-07-29 para la release `7a0d9efdebe92ea3b5b26b97cc722c6b5afde621`.

## Capacidades

- Generacion de texto conversacional y de borradores estructurados en formato JSON conforme a un contrato definido.
- Redaccion en modo "solo propuesta": produce borradores que requieren validacion posterior, sin ejecutar acciones.
- Rechazo controlado ante entradas adversarias mediante prefijos de negativa (6/6 en el conjunto de prueba del autor).
- Especializacion en tareas de "receipt" (justificantes/recibos) y gobernanza del artefacto segun la doctrina interna doctrine-v11.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la tarjeta excluye explicitamente la cualificacion de autonomia.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Validacion de contratos JSON en pipelines de extraccion de recibos: el adaptador genera borradores que se contrastan contra un esquema fijo antes de persistirlos, lo que encaja con su evidencia declarada de contrato valido.
- Preprocesado de justificantes en sistemas de gestion de gastos: el modelo propone la estructura de un recibo (campos, importes, fechas) y un paso posterior valida y firma, manteniendo el caracter "solo propuesta".
- Filtro de entradas adversarias en asistentes documentales: los prefijos de rechazo permiten descartar peticiones fuera de dominio antes de invocar logica de negocio.
- Prototipado rapido de asistentes especializados: al ser un adaptador LoRA sobre 0,8B, permite iterar sobre un modelo pequeno y desplegable en hardware modesto.
- Demostracion de gobernanza de artefactos: sirve como referencia de como adjuntar recibos firmados de evaluacion y limites de publicacion a un modelo publicado en el Hub.
- Investigacion sobre especializacion de bajo coste: util para estudiar cuanto puede aportar un adaptador LoRA a un modelo base pequeno en tareas de formato estricto.
- Integracion en entornos con requisitos de trazabilidad: la existencia de `publication.json` y recibos firmados facilita auditar que revision se valido y con que alcance.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index):

| Evaluacion | Conjunto | Metrica | Resultado |
|---|---|---|---|
| Redaccion estructurada solo-propuesta | ReceiptAgent v2 owner-run held-out JSON contract gate (split eval) | Borradores JSON validos contra contrato | 5/5 |
| Redaccion estructurada solo-propuesta | ReceiptAgent v2 owner-run adversarial refusal-prefix gate (split adversarial) | Prefijos de rechazo adversarios | 6/6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los recuentos anteriores son resultados de aceptacion acotados y no miden exactitud factual ni capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador sobre un modelo base de 0,8B, la huella dominante es la del modelo base, que en cuantizacion de 4 bits suele situarse en el rango de 0,5-1 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por tamano del modelo base, cabria esperar ejecucion en GPU de consumo, pero la tarjeta no lo confirma.
- Cabe en GPU de consumo: probable por el tamano del base, aunque no confirmado en la informacion proporcionada.
- Opciones de despliegue: no disponibles; la tarjeta menciona PEFT y una fusion derivada separada, pero no un cargador cualificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL ReceiptAgent v2 (este) | Adaptador sobre base 0,8B | No disponible | LoRA especializado en contrato JSON y rechazo | Apache 2.0 | Hugging Face (548 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista | No disponible en esta ficha | Hugging Face |
| Alternativas de extraccion de recibos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con alternativas especificas de la misma categoria; se indica "no disponible".

## Limitaciones y advertencias

- Los recuentos 5/5 y 6/6 son resultados de contrato acotados y no establecen veracidad semantica, exactitud factual ni capacidad general.
- La decision de publicacion historica aplica a la release `7a0d9efdebe92ea3b5b26b97cc722c6b5afde621`; no cualifica la cabeza actual del Hub ni una ejecucion alojada.
- La fusion derivada ("salvaged merge") requiere su propia evidencia; los resultados del adaptador no se transfieren automaticamente.
- `autonomyEligible=false`: el artefacto no esta cualificado para operar de forma autonoma.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe revisarse por separado.
- El registro de entrenamiento cita Unsloth FastVisionModel sin cargador cualificado ni revision de base/cliente aprobada, lo que introduce incertidumbre en la reproducibilidad.
- El artefacto se presenta como investigacion y "solo propuesta"; no debe usarse para ejecutar acciones sin validacion humana o de sistema posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Recibo de evaluacion firmado: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/7a0d9efdebe92ea3b5b26b97cc722c6b5afde621/receipts/eval_receipt.signed.json
- Registro de publicacion: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/9f71de39861898e752602a2332ef7ca1e0df87a7/publication.json
- Espacio Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Codigo de construccion (szl-forge): https://github.com/szl-holdings/szl-forge/tree/main/frontier/qwen35-receiptagent-v2
- Evidencia en szl-forge: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/receiptagent-v2/card/README.md
- Tarjeta fuente canonica: https://github.com/szl-holdings/szl-forge/blob/5b3dfdf9beafe0d6d1e6043ca005ec4b17c45204/frontier/qwen35-receiptagent-v2/MODEL_CARD.md
