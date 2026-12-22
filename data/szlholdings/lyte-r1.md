# SZLHOLDINGS/lyte-r1

## Resumen

Llamk'aq lyte-r1 (repo `SZLHOLDINGS/lyte-r1`) es un adaptador LoRA de rango 8 y alpha 16 entrenado sobre el modelo base `unsloth/Qwen3.5-0.8B`, desarrollado por SZL Holdings dentro de su linea "a11oy estate" y orientado a la vertical de servicios y operaciones (services/ops). No es un modelo completo, sino un adaptador PEFT que se carga sobre el base de 0,8 mil millones de parametros, lo que lo hace extremadamente ligero en disco y en requisitos de inferencia.

El adaptador se entreno durante 120 pasos con el patron QLoRA de Unsloth sobre un dataset propio de 51 filas (`SZLHOLDINGS/szl-1-doctrine-sft`), con una perdida de entrenamiento final de 0,6720. Su proposito declarado es aplicar una "doctrina fail-closed": las decisiones gobernadas llevan estados de verdad explicitos y los efectos quedan en espera hasta que se completa la vinculacion humana. Es relevante ahora porque ilustra una tendencia creciente de adaptadores verticales muy pequenos y auditables sobre modelos base pequenos, con trazabilidad de entrenamiento mediante recibos verificables.

La informacion publicada es escasa: la model card se centra en metadatos de auditoria, recibos y estilo visual, y no documenta arquitectura interna, idiomas, cuantizaciones ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `unsloth/Qwen3.5-0.8B`; r=8, alpha=16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B, no especificada en la card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite QLoRA/4-bit segun Unsloth) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Pipeline | text-generation |
| Modelo base | unsloth/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Dataset de entrenamiento | SZLHOLDINGS/szl-1-doctrine-sft (revision 091bf9a5df693649d129974e20af2014e78a4e1e), 51 filas |
| Pasos de entrenamiento | 120 |
| Perdida final de entrenamiento | 0,6720 |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con alpha 16, entrenado con el patron QLoRA de Unsloth sobre `unsloth/Qwen3.5-0.8B`. El entrenamiento consta de 120 pasos sobre un dataset de 51 filas denominado `SZLHOLDINGS/szl-1-doctrine-sft`, con una perdida final registrada de 0,6720. Los recibos de entrenamiento (`training_receipt.json`, esquema `szl.training_receipt.v2`) y de evaluacion (`smoke_eval.json`, esquema `szl.training_smoke_eval/v1`, estado MEASURED sin puntuaciones declaradas) se incluyen en el repositorio y han sido verificados por auditoria interna del autor.

No se documenta la composicion detallada del dataset, el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. La innovacion destacable no es tecnica del modelo en si, sino el enfoque de gobernanza: la doctrina "fail-closed" con estados de verdad explicitos y efectos en HOLD hasta vinculacion humana, junto con un sistema de recibos criptograficos (sha256) que permiten auditar el entrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Aplicacion de la doctrina fail-closed del autor: decisiones con estados de verdad explicitos y efectos retenidos hasta confirmacion humana.
- Vertical de servicios y operaciones (services/ops) del ecosistema SZL Holdings.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (razonamiento, codigo, multilingue), aunque no documentadas en esta card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Enrutamiento de decisiones operativas con estado de verdad explicito: el adaptador puede generar respuestas etiquetadas con estados de verdad y marcar efectos como HOLD, adecuado para flujos donde una accion no debe ejecutarse sin confirmacion humana.
- Asistente interno de servicios/ops: al estar afinado sobre la doctrina del autor, sirve para consultas internas de operaciones donde se exige consistencia con la politica "fail-closed".
- Clasificacion y triaje de incidencias: con un base de 0,8B y un adaptador ligero, puede desplegarse en entornos con recursos muy limitados para prefiltrar tickets o alertas.
- Prototipado rapido de agentes gobernados: util como componente de bajo coste en pipelines donde cada salida debe llevar trazabilidad de estado, antes de escalar a modelos mayores.
- Educacion y demostracion de adaptadores auditables: el repositorio incluye recibos verificables, lo que lo hace adecuado como ejemplo de entrenamiento reproducible con trazabilidad criptografica.
- Despliegue en edge o entornos air-gapped: al ser un adaptador LoRA sobre un base de 0,8B, el conjunto completo cabe en hardware modesto y puede ejecutarse localmente sin dependencias cloud.
- Evaluacion de doctrina y alineamiento: util para investigadores que estudien como un adaptador pequeno modifica el comportamiento de un base pequeno hacia politicas explicitas de verdad y retencion de efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato medido es la perdida de entrenamiento final (0,6720) y la existencia de un `smoke_eval.json` en estado MEASURED sin puntuaciones declaradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un base de 0,8B, la huella dominante es la del base. En fp16 el base ronda 1,6 GB de pesos; en 4-bit (QLoRA/GGUF Q4) puede bajar a menos de 1 GB, mas overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es mas que suficiente; tambien A100/H100 si se integra en infraestructura existente, aunque es sobredimensionado.
- Cabe en consumer GPU: si, practicamente en cualquier GPU con 4 GB o mas de VRAM, y potencialmente en CPU con llama.cpp/Ollama.
- Opciones de despliegue: carga del adaptador con PEFT sobre el base en PyTorch/Transformers; conversion del base a GGUF con llama.cpp u Ollama (el adaptador LoRA puede fusionarse o aplicarse segun soporte); vLLM y TGI si se fusiona el adaptador en el base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/lyte-r1 (adaptador sobre Qwen3.5-0.8B) | Base 0,8B + LoRA r=8 | No disponible | Sin benchmarks publicados; perdida final 0,6720 en 51 filas | apache-2.0 | Hugging Face (275 descargas) |
| unsloth/Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA genericos sobre modelos 0,5B-1B | Variable | Variable | Variable | Variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Entrenado sobre solo 51 filas y 120 pasos: el ajuste es muy limitado y probablemente sobreajustado a la doctrina del autor; no cabe esperar capacidades generales mejoradas respecto al base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, seguridad ni robustez.
- Idiomas no documentados: no se puede asumir soporte multilingue fiable mas alla del que ofrezca el base.
- Riesgo de alucinacion: inherente a modelos de 0,8B y agravado por el entrenamiento escaso; las salidas deben validarse en produccion.
- Doctrina fail-closed: el comportamiento esperado (estados de verdad explicitos, efectos en HOLD) puede no cumplirse fuera de los dominios del dataset de entrenamiento.
- Licencia apache-2.0 en el adaptador, pero conviene verificar la licencia del modelo base `unsloth/Qwen3.5-0.8B` antes de uso comercial en produccion.
- La model card contiene principalmente metadatos de auditoria y estilo visual; falta documentacion tecnica estandar (contexto, cuantizaciones, idiomas, evaluacion).
- Advertencia de despliegue: al ser un adaptador PEFT, requiere cargar el base correcto en la revision indicada para reproducir el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/lyte-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub del autor: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/lyte-r1/blob/ebf329f179467a55919af4b24036842a7c03db45/training_receipt.json
- Evaluacion smoke: https://huggingface.co/SZLHOLDINGS/lyte-r1/blob/ebf329f179467a55919af4b24036842a7c03db45/smoke_eval.json
- Manifiesto Holo: https://huggingface.co/SZLHOLDINGS/lyte-r1/blob/ebf329f179467a55919af4b24036842a7c03db45/holo/holo-manifest-v1-1.json
