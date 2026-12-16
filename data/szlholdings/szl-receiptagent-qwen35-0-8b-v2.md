# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2

## Resumen

SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2 es un adaptador PEFT LoRA de tipo "proposal-only" desarrollado por SZL Holdings sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito declarado es la redaccion estructurada de recibos y borradores con contratos JSON, orientado a un flujo de trabajo de "governed AI" con evidencia de aceptacion firmada por el propietario. El repositorio contiene el adaptador LoRA y una fusion derivada separada, con un tamano total de 3,5 GB.

El modelo se presenta como un artefacto de investigacion en etapa "proposal only", no como un modelo de proposito general. Su relevancia radica en el enfoque de trazabilidad: incluye recibos de evaluacion firmados y metadatos de publicacion que documentan que la release historica `7a0d9efdebe92ea3b5b26b97cc722c6b5afde621` fue verificada el 2026-07-29 con `publicationEligible=true` y `autonomyEligible=false`, es decir, apto para publicacion pero no para operar de forma autonoma.

La arquitectura subyacente es la del modelo base Qwen3.5-0.8B (transformer denso de 0,8 mil millones de parametros), sobre el que se aplica un adaptador LoRA. No se proporcionan datos sobre la longitud de contexto, los idiomas soportados ni la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-0.8B) con adaptador PEFT LoRA |
| Parametros totales | 0,8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); existe una fusion derivada separada |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) montado sobre Qwen/Qwen3.5-0.8B, en la revision del modelo base `2fc06364715b967f1860aea9cf38778875588b17`. La model card indica que el registro de entrenamiento canonico utilizo Unsloth FastVisionModel, aunque no se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de gobernanza: el modelo se distribuye con recibos de evaluacion firmados (`receipts/eval_receipt.signed.json`) y un fichero `publication.json` que registra la verificacion de la release historica. La model card distingue explicitamente entre el adaptador LoRA raiz y una "fusion salvada" derivada que requiere su propia evidencia, ya que los resultados del adaptador no se transfieren automaticamente a esa forma de runtime. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Redaccion estructurada de borradores con contrato JSON ("proposal-only structured drafting"), verificada en 5 de 5 casos en el conjunto de evaluacion held-out del propietario.
- Comportamiento de rechazo ante entradas adversarias: 6 de 6 prefijos de rechazo correctos en el conjunto adversarial del propietario.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad de recibir y procesar entradas de tipo recibo ("receipt") segun los tags del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo se declara explicitamente no apto para autonomia (`autonomyEligible=false`).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion y redaccion de campos estructurados de recibos: el modelo puede generar borradores JSON con los campos de un recibo (fecha, importe, emisor, conceptos) siguiendo un contrato predefinido, aprovechando su entrenamiento especifico en "structured drafting" y su tamano reducido para ejecucion en local.
- Validacion previa en pipelines de contabilidad: al producir borradores "proposal-only", el modelo sirve como primer paso de un flujo donde un humano o un sistema posterior valida el JSON antes de contabilizarlo, reduciendo el trabajo manual de transcripcion.
- Filtrado de entradas adversarias en formularios: los 6/6 prefijos de rechazo verificados en el conjunto adversarial indican que el modelo puede usarse como capa de rechazo ante prompts maliciosos o fuera de dominio en un formulario de recepcion de documentos.
- Prototipado de agentes de gobernanza documental: el modelo encaja en arquitecturas donde cada salida debe ir acompanada de evidencia trazable (recibos firmados), util para auditoria interna de procesos financieros.
- Inferencia en entornos con recursos limitados: con 0,8 mil millones de parametros y licencia Apache 2.0, puede desplegarse en CPU o GPU consumer para tareas de extraccion de datos de recibos en pequenas empresas sin infraestructura cloud.
- Evaluacion de tecnicas LoRA sobre modelos pequenos: el repositorio sirve como referencia metodologica para investigadores que quieran replicar el esquema de recibos firmados y gates de contrato JSON en sus propios adaptadores.
- Clasificacion y enrutado de documentos en un back-office: el modelo puede etiquetar si un documento entrante es un recibo valido o debe rechazarse, antes de pasar a un modelo mayor para procesamiento profundo.

## Benchmarks y rendimiento

Los unicos resultados publicados son los declarados por el autor en el model-index, correspondientes a la release historica `7a0d9efdebe92ea3b5b26b97cc722c6b5afde621`:

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| ReceiptAgent v2 owner-run held-out JSON contract gate (split eval) | Borradores con contrato JSON valido | 5/5 | No |
| ReceiptAgent v2 owner-run adversarial refusal-prefix gate (split adversarial) | Prefijos de rechazo adversarios | 6/6 | No |

La model card advierte que estos recuentos son resultados de aceptacion acotados (contract counts), no miden exactitud factual, correccion semantica ni capacidad general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo base de 0,8 mil millones de parametros, la inferencia en FP16 ronda los 1,6 GB de pesos mas overhead, y en cuantizacion de 8 bits o 4 bits puede reducirse por debajo de 1 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente para el modelo base en cuantizacion, pero no hay confirmacion del autor.
- Cabe en GPU consumer: previsiblemente si (RTX 3060, RTX 4060, RTX 4090), aunque no hay datos oficiales.
- Opciones de despliegue: el repositorio usa la libreria `peft`, por lo que el despliegue requiere cargar el modelo base Qwen/Qwen3.5-0.8B y aplicar el adaptador LoRA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Existe una fusion derivada separada cuyo formato de despliegue no se detalla.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| SZL ReceiptAgent v2 (este) | 0,8B (base) + LoRA | No disponible | Apache 2.0 | Redaccion estructurada con contrato JSON y evidencia firmada | Hugging Face, investigacion |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | Modelo de proposito general | Hugging Face |
| Adaptadores LoRA genericos sobre modelos 0,5-1B | 0,5-1B | Variable | Variable | Fine-tuning de tarea | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria. La comparativa se limita a tamano, licencia y enfoque.

## Limitaciones y advertencias

- Los resultados 5/5 y 6/6 son recuentos de contrato acotados, no una medida de exactitud factual ni de correccion semantica; la model card lo advierte explicitamente.
- La decision de publicacion historica aplica solo a la release nombrada (`7a0d9efdebe92ea3b5b26b97cc722c6b5afde621`) y no cualifica el head actual del Hub ni un runtime alojado.
- La fusion derivada separada requiere su propia evidencia; los resultados del adaptador no se transfieren automaticamente a esa forma de runtime.
- El modelo se declara "proposal-only" y `autonomyEligible=false`: no debe usarse para operar de forma autonoma sin validacion humana.
- La model card no proporciona un loader cualificado ni una revision de base/cliente aprobada para produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 0,8B, la generacion libre fuera del dominio de recibos es previsiblemente debil, aunque no hay datos que lo confirmen.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la condicion "proposal-only" y la falta de cualificacion de runtime deben respetarse como caveat operativo.
- La revision documental de la model card (2026-09-30) indica que no se realizo nueva evaluacion, descarga de pesos, inferencia ni verificacion de firmas; la evidencia no ha sido re-verificada en esa revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2
- Recibo de evaluacion firmado (release historica): https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/7a0d9efdebe92ea3b5b26b97cc722c6b5afde621/receipts/eval_receipt.signed.json
- Fichero publication.json: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/9f71de39861898e752602a2332ef7ca1e0df87a7/publication.json
- Snapshot de la model card revisada: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/tree/9f71de39861898e752602a2332ef7ca1e0df87a7
- Model card canonica en GitHub: https://github.com/szl-holdings/szl-forge/blob/5b3dfdf9beafe0d6d1e6043ca005ec4b17c45204/frontier/qwen35-receiptagent-v2/MODEL_CARD.md
- Codigo de construccion: https://github.com/szl-holdings/szl-forge/tree/main/frontier/qwen35-receiptagent-v2
- Evidencia en GitHub: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/receiptagent-v2/card/README.md
- Demo en Spaces (Command Lab): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
