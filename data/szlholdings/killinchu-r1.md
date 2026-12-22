# SZLHOLDINGS/killinchu-r1

## Resumen

killinchu-r1 (denominado tambien "Llamk'aq killinchu-r1") es un adaptador LoRA entrenado por SZL Holdings sobre el modelo base unsloth/Qwen3.5-0.8B, orientado a tareas de generacion de texto dentro de la vertical de "investigaciones" del ecosistema a11oy estate del autor. El adaptador se publica bajo licencia Apache 2.0 y se distribuye en formato PEFT/safetensors, lo que implica que no es un modelo autonomo: requiere cargar el modelo base Qwen3.5-0.8B para poder ejecutarse.

El entrenamiento se realizo con el patron QLoRA de Unsloth, con rango LoRA r=8 y alpha=16, durante 120 pasos sobre un conjunto de datos propio de 51 filas (SZLHOLDINGS/szl-1-doctrine-sft), alcanzando una perdida de entrenamiento final de 1,6719. La model card enfatiza una doctrina "fail-closed" y estados de verdad explicitos en las decisiones, con etiquetas think para modos de razonamiento, aunque no se aportan evaluaciones de calidad mas alla de un smoke eval sin puntuaciones.

Su relevancia es limitada pero ilustrativa: muestra un caso de adaptacion vertical muy ligera (0,8B de parametros base) con trazabilidad de recibos de entrenamiento, util como referencia de pipelines de fine-tuning minimos y de gobernanza de artefactos, mas que como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) con adaptador LoRA PEFT |
| Parametros totales | No disponible para el adaptador; modelo base de 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion segun su propia documentacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 y alpha 16 montado sobre unsloth/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. El entrenamiento siguio el patron QLoRA de Unsloth durante 120 pasos sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft, compuesto por 51 filas, con una perdida final de 1,6719 registrada en el recibo de entrenamiento (training_receipt.json, esquema szl.training_receipt.v2). El recibo incluye la revision del modelo base (2fc06364715b967f1860aea9cf38778875588b17) y la del dataset (091bf9a5df693649d129974e20af2014e78a4e1e), lo que permite reproducir el ajuste.

La innovacion destacable no es arquitectonica sino de gobernanza: la model card documenta recibos con hash SHA-256, un manifiesto firmado (holo-manifest-v1-1.json y su .sig) y un smoke eval sin puntuaciones declaradas. La doctrina "fail-closed" implica que las decisiones del modelo deben llevar estados de verdad explicitos y que los efectos quedan en espera hasta la confirmacion humana, un patron de diseno mas cercano a sistemas de agentes regulados que a un modelo conversacional generico. No se especifica el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en el dominio de investigacion OSINT y verificacion de fuentes, segun la descripcion de la vertical.
- Soporte de etiquetas think para modos de razonamiento, heredado del modelo base.
- Enfoque en honestidad de fechas y titulares: la model card declara que no se inventan identificadores ni fechas narrativas y que cada afirmacion lleva fuente y fecha.
- Capacidad de function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Verificacion de fuentes en investigacion OSINT: el adaptador puede generar resumenes de hallazgos exigiendo que cada afirmacion incluya fuente y fecha, gracias a la doctrina de trazabilidad definida en su entrenamiento.
- Asistencia en flujos de decision con estados de verdad explicitos: util en pipelines donde el modelo debe marcar una conclusion como verificada, pendiente o no concluyente antes de que un humano la valide, siguiendo el patron fail-closed.
- Prototipado rapido de asistentes verticales: al ser un LoRA de 0,8B sobre Qwen3.5, permite iterar en una GPU de consumo con coste minimo antes de escalar a modelos mayores.
- Generacion de borradores de informes estructurados: el modelo puede redactar fichas con campos de fuente y fecha a partir de notas previas, reduciendo el trabajo manual de formateo.
- Evaluacion de pipelines de fine-tuning: el repositorio incluye recibos de entrenamiento y smoke eval, lo que lo convierte en un caso de estudio reproducible para auditar procesos de QLoRA con Unsloth.
- Filtrado previo en ingestas documentales: un modelo de 0,8B puede clasificar o descartar documentos antes de enviarlos a un modelo mayor, siempre que se acepte la perdida de calidad frente a modelos de mayor tamano.
- Demostraciones de gobernanza de artefactos: el manifiesto firmado y los hashes permiten usar el repositorio como ejemplo de cadena de custodia en publicacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo smoke_eval.json con estado "MEASURED outputs, no scores claimed", es decir, salidas registradas sin puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 0,8B en precision completa se situa en torno a 2-3 GB, y en cuantizacion de 4 bits por debajo de 1 GB, mas el adaptador LoRA (de pocos MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el modelo base en cuantizacion; A100, H100 o RTX 4090 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU con llama.cpp.
- Opciones de despliegue: PEFT con la libreria transformers (cargando el adaptador sobre unsloth/Qwen3.5-0.8B), vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| killinchu-r1 (adaptador LoRA) | Base 0,8B | No disponible | Apache 2.0 | Hugging Face, 280 descargas |
| unsloth/Qwen3.5-0.8B | 0,8B | No disponible | Segun modelo base | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3.5-0.8B | Base 0,8B | No disponible | Variable | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el modelo es un adaptador especializado cuya utilidad depende del dominio de entrenamiento y no se han publicado metricas que permitan compararlo con otros adaptadores.

## Limitaciones y advertencias

- Entrenado sobre solo 51 filas y 120 pasos: el ajuste es minimo y no garantiza generalizacion fuera del dominio de la vertical.
- No es un modelo autonomo: requiere descargar y cargar unsloth/Qwen3.5-0.8B, y la licencia final depende tambien de la del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad; el smoke eval no aporta puntuaciones.
- Riesgo de alucinacion: aunque la doctrina exige fuente y fecha, un modelo de 0,8B tiene capacidad limitada para verificar afirmaciones.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- Longitud de contexto no disponible: no se debe asumir la ventana del modelo base sin consultarla.
- La model card contiene afirmaciones de gobernanza (recibos, firmas, estados) que no equivalen a evaluacion de calidad del modelo.
- Uso comercial permitido por la licencia Apache 2.0 del adaptador, pero sujeta a los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/killinchu-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub del autor: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/training_receipt.json
- Smoke eval: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/smoke_eval.json
- Manifiesto: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/holo/holo-manifest-v1-1.json
