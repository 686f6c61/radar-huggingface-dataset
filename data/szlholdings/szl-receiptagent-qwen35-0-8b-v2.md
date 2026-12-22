# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2

## Resumen

ReceiptAgent v2 es un adaptador PEFT LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`). Su proposito declarado es la redaccion estructurada en modo "solo propuesta" (proposal-only), orientada a generar borradores con contrato JSON valido y a rechazar peticiones adversarias mediante prefijos de negativa. No es un modelo completo, sino un adaptador que debe combinarse con los pesos del modelo base para su uso.

El artefacto se enmarca en lo que el autor denomina "governed AI" y "doctrine-v11", con evidencia de evaluacion firmada por el propietario. La model card reporta resultados acotados de contrato: 5/5 borradores JSON validos y 6/6 comprobaciones de prefijo de rechazo adversario, obtenidos en ficheros held-out comprometidos. El propio autor advierte explicitamente de que esas cifras son resultados de aceptacion acotados y no miden correccion semantica, exactitud factual ni capacidad general.

Es relevante ahora porque ilustra una tendencia creciente: adaptadores pequenos y especializados sobre modelos de menos de 1000 millones de parametros, acompanados de trazabilidad de auditoria (etiquetas `szl-audit`, recibos firmados, `publication.json`). El repositorio ocupa 3,5 GB e incluye el adaptador LoRA y una fusion derivada separada ("salvaged merge") cuyas garantias no se transfieren automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador PEFT LoRA sobre Qwen/Qwen3.5-0.8B) |
| Parametros totales | No disponible (modelo base de 0,8B; el adaptador LoRA anade parametros no cuantificados en la informacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); fusion derivada separada en el mismo repo |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA PEFT que se aplica sobre el modelo base Qwen/Qwen3.5-0.8B. La model card indica que el registro canonico de entrenamiento utiliza Unsloth FastVisionModel, aunque no proporciona un loader cualificado ni la revision del cliente/base asociada a ese entrenamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura, sino en el marco de gobernanza y evidencia: recibos de evaluacion firmados por el propietario (`receipts/eval_receipt.signed.json`), un `publication.json` con verificación de 26 ficheros previstos, `publicationEligible=true` y `autonomyEligible=false`, y etiquetas de auditoria con fecha (`szl-audit:2026-12-21`). El autor distingue explicitamente entre el adaptador LoRA raiz y una fusion derivada separada, senalando que los resultados del adaptador no se transfieren automaticamente a esa forma de ejecucion.

## Capacidades

- Redaccion estructurada en modo "solo propuesta": generacion de borradores que deben cumplir un contrato JSON (5/5 validos en la evaluacion held-out reportada).
- Rechazo de peticiones adversarias mediante prefijos de negativa (6/6 comprobaciones superadas en la evaluacion reportada).
- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, tag `conversational`).
- Capacidades heredadas del modelo base Qwen3.5-0.8B: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el autor indica explicitamente `autonomyEligible=false`).
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de datos de recibos y facturas con salida JSON: el adaptador esta disenado para producir borradores que cumplen un contrato JSON, lo que permite integrarlo en pipelines de ingestion documental donde la salida debe ser parseable y validable antes de persistirse.
- Revision humana asistida de propuestas: al operar en modo "solo propuesta", el modelo genera borradores que un revisor valida antes de cualquier accion, encajando en flujos de aprobacion con intervencion humana obligatoria.
- Filtrado y rechazo de entradas adversarias: las comprobaciones de prefijo de rechazo (6/6) lo hacen adecuado como primera capa de defensa en formularios o APIs que reciben texto no confiable.
- Auditoria y trazabilidad de decisiones: los recibos firmados y el `publication.json` permiten documentar que version del adaptador genero que salida, util en entornos regulados.
- Prototipado de bajo coste en GPU de consumo: al partir de un modelo base de 0,8B con adaptador LoRA, puede ejecutarse en hardware modesto para validar el contrato JSON antes de escalar a modelos mayores.
- Evaluacion de gobernanza de IA: el repositorio sirve como caso de estudio de un flujo de publicacion con evidencia firmada, util para equipos que disenan procesos de certificacion interna de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (release historica `7a0d9efdebe92ea3b5b26b97cc722c6b5afde621`):

| Tarea | Dataset / split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Redaccion estructurada solo propuesta | ReceiptAgent v2 owner-run held-out JSON contract gate (eval) | Borradores con contrato JSON valido | 5/5 | No |
| Redaccion estructurada solo propuesta | ReceiptAgent v2 owner-run adversarial refusal-prefix gate (adversarial) | Prefijos de rechazo adversarios | 6/6 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte de que estas cifras son resultados de aceptacion acotados y no establecen correccion semantica ni exactitud factual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 0,8B, la huella dominante es la del modelo base, no la del LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base (0,8B), aunque la informacion no lo confirma ni especifica modelos concretos.
- Opciones de despliegue: no disponibles; la model card indica que no proporciona un loader cualificado ni una revision de cliente/base aprobada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL ReceiptAgent v2 (adaptador sobre Qwen3.5-0.8B) | Base 0,8B + LoRA | No disponible | 5/5 contrato JSON, 6/6 rechazo adversario (declarado, no verificado) | Apache 2.0 | Hugging Face, 400 descargas |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA especializados comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Los resultados 5/5 y 6/6 son resultados de contrato acotados, no miden exactitud factual, correccion semantica ni capacidad general; el propio autor lo advierte.
- La decision de publicacion historica aplica solo a la release nombrada (`7a0d9efdebe92ea3b5b26b97cc722c6b5afde621`) y no cualifica el head actual del Hub ni un runtime alojado.
- La fusion derivada ("salvaged merge") requiere su propia evidencia: los resultados del adaptador no se transfieren automaticamente a esa forma de ejecucion.
- `autonomyEligible=false`: el artefacto no esta cualificado para operacion autonoma.
- La model card no proporciona un loader cualificado ni la revision del cliente/base, lo que anade riesgo operativo en produccion.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las garantias de calidad del adaptador son limitadas segun la propia documentacion del autor.
- El repositorio incluye tanto el adaptador LoRA como una fusion derivada; usar la fusion sin revisar su evidencia especifica puede invalidar las garantias del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2
- Recibo de evaluacion firmado: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/7a0d9efdebe92ea3b5b26b97cc722c6b5afde621/receipts/eval_receipt.signed.json
- publication.json: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/9f71de39861898e752602a2332ef7ca1e0df87a7/publication.json
- Snapshot de la model card revisada: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/tree/9f71de39861898e752602a2332ef7ca1e0df87a7
- Model card canonica en GitHub: https://github.com/szl-holdings/szl-forge/blob/5b3dfdf9beafe0d6d1e6043ca005ec4b17c45204/frontier/qwen35-receiptagent-v2/MODEL_CARD.md
- Codigo de construccion: https://github.com/szl-holdings/szl-forge/tree/main/frontier/qwen35-receiptagent-v2
- Evidencia en GitHub: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/receiptagent-v2/card/README.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
