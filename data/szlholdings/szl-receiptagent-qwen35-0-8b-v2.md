# SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2

## Resumen

ReceiptAgent v2 es un adaptador PEFT LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`). Su propósito declarado es la redacción estructurada en modo "solo propuesta" (proposal-only): generar borradores que respeten un contrato JSON y rechazar peticiones adversarias mediante prefijos de negativa. El repositorio contiene tanto el adaptador LoRA raíz como una forma derivada fusionada ("salvaged merge"), y se distribuye como artefacto de investigación, no como runtime cualificado.

El modelo se enmarca en la doctrina interna v11 de SZL Holdings ("governed-ai") y acompaña cada publicación con recibos firmados por el propietario. La evidencia retenida reporta 5/5 borradores válidos según contrato JSON y 6/6 comprobaciones de prefijo de rechazo en ficheros held-out, resultados acotados de aceptación contractual que el propio autor advierte que no constituyen exactitud factual ni cualificación de autonomía.

Es relevante ahora por su enfoque poco habitual: en lugar de competir en capacidad general, el artefacto documenta un pipeline de publicación con trazabilidad criptográfica (recibos firmados, `publication.json`, snapshots inmutables) sobre un modelo pequeño de 0,8B. Resulta útil como referencia para equipos que quieran auditar cómo se publica y se acota un adaptador LoRA con garantías contractuales explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-0.8B) con adaptador PEFT LoRA |
| Parametros totales | 0,8B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 3,5 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Relacion con el base | adapter (LoRA) + merge derivado separado |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA PEFT sobre un transformer decoder-only de 0,8B parametros (Qwen3.5-0.8B). La model card indica que el registro de entrenamiento canonico usa Unsloth FastVisionModel, si bien no se proporciona un loader cualificado ni la revision exacta del base/cliente usada en entrenamiento. El repositorio incluye el adaptador raiz y una forma derivada fusionada ("salvaged merge", commit `1973b86c3db066fd065ec974594aabfe0ac32099`), que segun el autor requiere su propia evidencia y no hereda automaticamente los resultados del adaptador.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La unica evidencia de evaluacion son los recibos firmados por el propietario: 5/5 borradores JSON validos y 6/6 prefijos de rechazo en pruebas adversarias, medidos sobre ficheros held-out comprometidos en la revision `7a0d9efdebe92ea3b5b26b97cc722c6b5afde621`. El `publication.json` registra verificacion el 2026-07-29 con `publicationEligible=true` y `autonomyEligible=false`, lo que acota explicitamente el alcance: el artefacto es elegible para publicacion pero no para operar de forma autonoma.

## Capacidades

- Generacion de texto orientada a borradores estructurados que cumplen un contrato JSON predefinido.
- Rechazo controlado de peticiones adversarias mediante prefijos de negativa (6/6 en la prueba retenida).
- Modo "solo propuesta": el modelo produce borradores que un sistema externo debe validar o aprobar antes de su uso.
- Generacion conversacional y de texto generico heredada del modelo base Qwen3.5-0.8B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor declara explicitamente `autonomyEligible=false`.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; aunque el registro de entrenamiento menciona FastVisionModel, la model card no cualifica ninguna capacidad de vision.

## Casos de uso

- Validacion de contratos JSON en pipelines de extraccion de recibos: el adaptador puede generar borradores que cumplen un esquema fijo, utiles como primer paso antes de una validacion semantica independiente.
- Filtrado de peticiones adversarias en asistentes de back-office: los prefijos de rechazo permiten construir una capa de negativa explicita antes de derivar la peticion a un modelo mayor.
- Prototipado de agentes de propuesta con aprobacion humana: encaja en flujos donde el modelo solo sugiere y un revisor firma, gracias a su naturaleza proposal-only.
- Investigacion sobre publicacion gobernada de modelos: sirve como ejemplo reproducible de pipeline con recibos firmados, snapshots inmutables y `publication.json` auditables.
- Evaluacion de adaptadores LoRA de bajo coste: con 0,8B de base, es viable experimentar en una sola GPU consumer para estudiar el efecto del adaptador frente al base.
- Generacion de borradores de documentacion interna con trazabilidad: la cadena de evidencia permite justificar ante auditoria que version genero cada salida.
- Pruebas de regresion contractual en CI: los gates 5/5 y 6/6 pueden replicarse como tests automatizados que detecten degradaciones del adaptador.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (resultados acotados de contrato, no de capacidad general):

| Tarea | Dataset / split | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Proposal-only structured drafting | szl-receiptagent-v2-eval (eval) | Borradores JSON validos segun contrato | 5/5 | No |
| Proposal-only structured drafting | szl-receiptagent-v2-adversarial (adversarial) | Prefijos de rechazo adversarios | 6/6 | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que estos conteos son resultados de aceptacion acotados y no miden exactitud factual ni capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del base (0,8B) y el repo de 3,5 GB, un adaptador LoRA tipico en FP16 requiere del orden de 2-4 GB en el base, pero esta cifra no esta confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU consumer con 8 GB o mas deberia poder cargar el base en cuantizacion de 8 o 4 bits, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si (base de 0,8B), pero sin cualificacion oficial; el autor no proporciona un loader cualificado.
- Opciones de despliegue: la model card no cualifica ningun runtime (vLLM, llama.cpp, Ollama, TGI). El adaptador es PEFT, por lo que se cargaria con `peft` sobre el base; el merge derivado requeriria su propia validacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL ReceiptAgent v2 (este) | 0,8B + LoRA | No disponible | Borradores JSON con contrato y rechazo adversario | Apache 2.0 | Hugging Face (adaptador + merge) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Adaptadores LoRA genericos sobre modelos pequenos | Variable | Variable | Fine-tuning de tarea | Segun base | Hugging Face / repos propios |

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los resultados 5/5 y 6/6 son conteos de contrato acotados; no miden exactitud semantica, veracidad factual ni capacidad general.
- El autor declara `autonomyEligible=false`: el artefacto no esta cualificado para operar de forma autonoma.
- La decision de publicacion historica aplica solo a la release nombrada (`7a0d9ef...`); no cualifica el head actual del Hub ni ningun runtime alojado.
- El merge derivado ("salvaged merge") requiere su propia evidencia; los resultados del adaptador no se transfieren automaticamente.
- No hay loader cualificado ni revision de base/cliente confirmada para produccion.
- La revision de documentacion del 2026-09-30 no incluyo nueva evaluacion, descarga de pesos, inferencia ni verificacion de firmas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo proposal-only mitiga el impacto al requerir validacion externa.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no cualifica el artefacto para produccion autonoma; conviene revisar los recibos y `publication.json` antes de integrarlo.
- Idiomas soportados: no declarados; el comportamiento multilingue no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Demo / Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Codigo de construccion (szl-forge): https://github.com/szl-holdings/szl-forge/tree/main/frontier/qwen35-receiptagent-v2
- Evidencia de la model card: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/receiptagent-v2/card/README.md
- Snapshot canonico de la model card: https://github.com/szl-holdings/szl-forge/blob/5b3dfdf9beafe0d6d1e6043ca005ec4b17c45204/frontier/qwen35-receiptagent-v2/MODEL_CARD.md
- Recibo de evaluacion firmado: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/7a0d9efdebe92ea3b5b26b97cc722c6b5afde621/receipts/eval_receipt.signed.json
- publication.json: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen35-0.8b-v2/blob/9f71de39861898e752602a2332ef7ca1e0df87a7/publication.json
