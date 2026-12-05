# SZLHOLDINGS/lyte-r1

## Resumen

Llamk'aq lyte-r1 es un adaptador LoRA de tipo PEFT desarrollado por SZL Holdings (linea a11oy estate) sobre el modelo base unsloth/Qwen3.5-0.8B. Se presenta como un adaptador vertical orientado a servicios y operaciones (services/ops), con una doctrina de diseno "fail-closed": las decisiones gobernadas llevan estados de verdad explicitos y los efectos se mantienen en espera (HOLD) hasta que se completa la vinculacion humana. El adaptador se entreno con el patron QLoRA de la casa sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft.

El modelo es extremadamente pequeno: el adaptador tiene rango r=8 con alpha=16 y se entreno durante 120 pasos sobre 51 filas de datos, con una perdida de entrenamiento final de 0,6720 y un tiempo de ejecucion de 205,3 segundos. El repositorio ocupa 0,0 GB, lo que confirma que se trata unicamente de los pesos del adaptador, no del modelo base completo. La licencia declarada es Apache 2.0 y la libreria es peft.

La relevancia de este modelo es limitada y muy especifica: no es un modelo de proposito general ni compite en benchmarks de razonamiento o codigo. Su interes reside en el patron de gobernanza y trazabilidad que documenta (recibos de entrenamiento verificables, auditoria de afirmaciones, estados de verdad explicitos) y en su uso como adaptador vertical de bajo coste sobre un base de 0,8B parametros. Para evaluaciones de capacidades generales, el modelo base Qwen3.5-0.8B es el objeto de analisis relevante, no este adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-0.8B; rango r=8, alpha=16 |
| Parametros totales | no disponible (adaptador LoRA; el base Qwen3.5-0.8B tiene 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-0.8B; no declarada en la card) |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA; no se declaran formatos de cuantizacion para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 aplicado sobre el modelo base unsloth/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros. El entrenamiento siguio el patron QLoRA de la casa (cuantizacion del base durante el ajuste) y se ejecuto durante 120 pasos sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (revision 091bf9a5df693649d129974e20af2014e78a4e1e), que contiene 51 filas. La perdida de entrenamiento final registrada es de 0,6720112631718318 y el tiempo de ejecucion fue de 205,2966 segundos, segun el recibo training_receipt.json (schema szl.training_receipt.v2, estado MEASURED).

No se documentan innovaciones tecnicas de arquitectura (no hay decodificacion especulativa, atencion lineal ni mecanismos hibridos declarados). La innovacion declarada es de gobernanza: un sistema de recibos con hashes sha256, una auditoria de afirmaciones de la propia card (etiquetas VERIFIED/FAILED/UNKNOWN) y una doctrina fail-closed con estados de verdad explicitos. El smoke_eval.json registra salidas medidas pero no reclama puntuaciones. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su nombre y numero de filas.

## Capacidades

- Generacion de texto conversacional: pipeline declarado text-generation y conversational, heredado del base Qwen3.5-0.8B.
- Ajuste vertical para servicios y operaciones: el adaptador esta orientado a rutas de readiness, uptime y honestidad de estado.
- Gobernanza fail-closed: las decisiones gobernadas incorporan estados de verdad explicitos y los efectos quedan en HOLD hasta completar la vinculacion humana.
- Trazabilidad: el repositorio incluye recibos de entrenamiento y evaluacion de humo con hashes verificables.
- Soporte de tool calling / function calling: no disponible (no declarado en la card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (vision, audio, thinking mode): no disponible (no declaradas).

## Casos de uso

- Enrutado de estado de servicios: el adaptador puede clasificar rutas de readiness y uptime en estados explicitos (medido o UNKNOWN), reportando fallos en lugar de pintarlos en verde, gracias a su doctrina fail-closed.
- Asistente interno de operaciones con confirmacion humana: en flujos donde una accion no debe ejecutarse sin aprobacion, el modelo mantiene el efecto en HOLD y solicita la vinculacion humana antes de continuar.
- Generacion de mensajes de estado honestos: redactar informes de incidencia que distingan entre telemetria medida y datos desconocidos, evitando afirmaciones no respaldadas por recibos.
- Prototipado de bajo coste sobre hardware modesto: al ser un adaptador sobre un base de 0,8B, permite experimentar con un modelo vertical en GPUs de consumo sin infraestructura dedicada.
- Auditoria de pipelines de datos: usar el patron de recibos y estados de verdad del modelo como referencia para disenar sistemas de trazabilidad en pipelines de datos y despliegue.
- Filtrado de respuestas en sistemas de monitorizacion: el adaptador puede actuar como capa que degrada respuestas a UNKNOWN cuando falta evidencia, integrable en alertas y dashboards.
- Base para experimentos de alineacion doctrinal: el dataset de 51 filas y el ajuste de 120 pasos sirven como caso de estudio reproducible de SFT minimo con QLoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un smoke_eval.json con salidas medidas, pero la propia card declara explicitamente "no scores claimed". El unico dato cuantitativo de rendimiento es la perdida de entrenamiento (0,6720) y el tiempo de ejecucion (205,3 s), que no son comparables con benchmarks estandar.

| Metrica | Valor medido |
|---|---|
| Perdida de entrenamiento | 0,6720112631718318 |
| Tiempo de entrenamiento | 205,2966 s |
| Pasos | 120 |
| Filas de entrenamiento | 51 |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un adaptador sobre un base de 0,8B, la VRAM depende del base y de la cuantizacion elegida (un base de 0,8B en FP16 ronda 1,6 GB de pesos, en 4 bits en torno a 0,5 GB; cifras orientativas del base, no declaradas por el autor).
- GPU recomendadas: no declaradas; por tamano del base, cualquier GPU de consumo moderna es suficiente en teoria.
- Cabe en GPU de consumo: si, previsiblemente, al tratarse de un base de 0,8B; no confirmado por el autor.
- Opciones de despliegue: no declaradas. Al ser un adaptador PEFT en safetensors, requeriria cargar el base Qwen3.5-0.8B y aplicar el adaptador con librerias compatibles (por ejemplo, PEFT/Transformers); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables (sin benchmarks publicados), por lo que la comparacion se limita a parametros estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/lyte-r1 | Adaptador LoRA sobre 0,8B | no disponible | apache-2.0 | safetensors (PEFT) | Adaptador vertical de ops; 51 filas de entrenamiento |
| unsloth/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | safetensors | Modelo base sin ajuste vertical |
| Adaptadores LoRA genericos sobre Qwen3.5-0.8B | 0,8B + adaptador | no disponible | variable | safetensors (PEFT) | Sin datos publicos de rendimiento en la informacion disponible |

No se identifican en la informacion proporcionada alternativas directamente comparables con benchmarks publicados. Cualquier comparacion de rendimiento seria especulativa.

## Limitaciones y advertencias

- Entrenamiento minimo: solo 51 filas y 120 pasos; el adaptador probablemente sobreajusta a la doctrina del dataset y generaliza mal fuera de su dominio vertical.
- Sin benchmarks: no hay evidencia publicada de calidad en tareas estandar; no debe asumirse capacidad de razonamiento, codigo o matematicas por encima del base.
- Sesgos conocidos: no documentados; el dataset de doctrina puede introducir sesgos hacia los estados de verdad y el estilo de la organizacion.
- Riesgo de alucinacion: inherente al base de 0,8B; la doctrina fail-closed mitiga efectos pero no elimina respuestas incorrectas.
- Limitaciones de contexto e idioma: no declaradas; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B, que no se declara en la informacion disponible.
- Caveat de produccion: el repositorio contiene principalmente artefactos de gobernanza (recibos, manifiestos, SVG) y el adaptador; la card no documenta instrucciones de inferencia, plantilla de chat ni formato de prompts.
- Nomenclatura: el nombre "Llamk'aq" es solo de visualizacion y el identificador del repositorio no ha cambiado; el estado de publicacion figura como UNKNOWN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/lyte-r1
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/lyte-r1/blob/ebf329f179467a55919af4b24036842a7c03db45/training_receipt.json
- Evaluacion de humo: https://huggingface.co/SZLHOLDINGS/lyte-r1/blob/ebf329f179467a55919af4b24036842a7c03db45/smoke_eval.json
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/lyte-r1/blob/ebf329f179467a55919af4b24036842a7c03db45/holo/holo-manifest-v1-1.json
