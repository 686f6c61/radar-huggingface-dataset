# SZLHOLDINGS/killinchu-r1

## Resumen

killinchu-r1 es un adaptador LoRA de bajo rango desarrollado por SZL Holdings (dentro de su "a11oy estate", línea E, vertical de investigaciones) sobre el modelo base unsloth/Qwen3.5-0.8B. No es un modelo completo, sino un adaptador PEFT que se aplica sobre un transformer de 0,8 mil millones de parámetros; su propósito declarado es dotar a ese modelo base de una "doctrina fail-closed" para tareas de investigación OSINT (inteligencia de fuentes abiertas), donde cada afirmación debe llevar fuente y fecha y las decisiones gobernadas permanecen en estado HOLD hasta que se completa la validación humana.

El entrenamiento es extremadamente ligero: 51 filas de un dataset propio (SZLHOLDINGS/szl-1-doctrine-sft) y 120 pasos de QLoRA con r=8 y alpha=16, con una pérdida de entrenamiento final de 1,6719. Esto lo sitúa más cerca de un experimento de alineación de comportamiento que de un modelo con capacidades nuevas: no se reportan mejoras de razonamiento, código o conocimiento, sino la imposición de un estilo de respuesta y unas reglas de honestidad epistémica.

Su relevancia actual es limitada pero ilustrativa: muestra un patrón de "adaptador de doctrina" sobre modelos pequeños, con trazabilidad mediante recibos firmados (training_receipt.json, smoke_eval.json) y una licencia Apache 2.0 permisiva. Es útil como referencia para quien quiera replicar un ajuste fino mínimo orientado a políticas de salida, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B; r=8, alpha=16 |
| Parametros totales | Adaptador LoRA de bajo rango; el modelo base tiene 0,8 mil millones de parametros (recuento exacto del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B, no especificada en la informacion) |
| Tipos de cuantizacion | Entrenado con QLoRA; cuantizaciones publicadas del adaptador no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en formato original de Unsloth |

## Arquitectura y entrenamiento

El adaptador se entrena con el patrón QLoRA de Unsloth sobre unsloth/Qwen3.5-0.8B (revisión base 2fc06364715b967f1860aea9cf38778875588b17), con rango r=8 y alpha=16, durante 120 pasos sobre 51 filas del dataset SZLHOLDINGS/szl-1-doctrine-sft (revisión 091bf9a5df693649d129974e20af2014e78a4e1e). La pérdida de entrenamiento registrada es 1,6719. No se documenta número de tokens, composición del dataset, ni fases de RLHF o DPO; el ajuste es exclusivamente SFT supervisado.

La innovación declarada no es arquitectónica sino de gobernanza: la "doctrina fail-closed" exige que las decisiones vayan acompañadas de estados de verdad explícitos y que los efectos queden en HOLD hasta que se complete la vinculación humana. El repositorio incluye recibos verificables (training_receipt.json con esquema szl.training_receipt.v2 y smoke_eval.json con esquema szl.training_smoke_eval/v1) y un manifiesto firmado (holo-manifest-v1-1.json con firma .sig), lo que aporta trazabilidad del proceso de entrenamiento poco habitual en adaptadores de este tamaño.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation, heredada del modelo base Qwen3.5-0.8B.
- Aplicación de una política de salida orientada a investigación OSINT: cada afirmación debe llevar fuente y fecha, sin identificadores ni fechas narrativas inventadas.
- Gestión de estados de verdad explícitos y modo fail-closed: las decisiones quedan en HOLD hasta la validación humana.
- Capacidades de razonamiento, código, matemáticas o tool calling: no documentadas para este adaptador; dependen del modelo base y no se han medido aquí.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Enriquecimiento de informes OSINT: el adaptador impone que cada dato incluya fuente y fecha, lo que reduce el riesgo de identificadores o cronologías inventadas en borradores de investigación.
- Flujos de decisión con aprobación humana: el patrón fail-closed deja las acciones en HOLD hasta la validación, adecuado para triaje de casos donde un error automático tendría consecuencias.
- Prototipado rápido de políticas de salida: con 51 filas y 120 pasos, sirve como plantilla para equipos que quieran experimentar con ajuste fino mínimo de estilo y reglas sobre un modelo de 0,8B.
- Auditoría de pipelines de datos: los recibos firmados y el manifiesto permiten verificar qué dataset, revisión y pasos produjeron el adaptador, útil en entornos con requisitos de trazabilidad.
- Generación de borradores con citas obligatorias: en documentación interna o periodismo de verificación, el modelo base ajustado puede redactar textos donde la ausencia de fuente se marca explícitamente.
- Docencia y demostraciones de alineación: ejemplo didáctico de cómo un adaptador LoRA pequeño modifica el comportamiento de un modelo sin reentrenarlo por completo.
- Experimentación en hardware modesto: al ser un adaptador sobre 0,8B, se puede cargar y probar en una GPU de consumo para evaluar la doctrina antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un smoke_eval.json cuyo estado declarado es "MEASURED outputs, no scores claimed", es decir, salidas medidas sin puntuaciones de rendimiento. La única métrica cuantitativa reportada es la pérdida de entrenamiento de 1,6719.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8B en precisión completa ronda 1,6 GB de pesos; en cuantización de 8 bits aproximadamente 0,8 GB, y en 4 bits alrededor de 0,4-0,5 GB, más el adaptador LoRA (despreciable) y la caché KV. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM debería bastar para el modelo base cuantizado; para precisión completa, 6-8 GB. GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon mediante llama.cpp.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con transformers + peft; para servirlo, vLLM o TGI admiten adaptadores LoRA, y llama.cpp/Ollama requieren fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| killinchu-r1 | Adaptador sobre 0,8B | No disponible | LoRA SFT | Apache 2.0 | Hugging Face, 204 descargas |
| Modelo base unsloth/Qwen3.5-0.8B | 0,8B | No disponible en la informacion | Transformer completo | Segun el modelo base | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento del adaptador que permitan una comparación cuantitativa con otros modelos de 0,8B o con otros adaptadores de doctrina.

## Limitaciones y advertencias

- El entrenamiento con 51 filas y 120 pasos es muy limitado; el adaptador puede sobreajustar el estilo de la doctrina sin generalizar a dominios distintos.
- Riesgo de alucinación heredado del modelo base de 0,8B; la doctrina fail-closed es una instrucción de comportamiento, no una garantía de veracidad.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- La longitud de contexto no está documentada en la ficha; conviene verificar la del modelo base antes de usarlo con entradas largas.
- El repositorio tiene un tamaño de 0,0 GB según el Hub, lo que sugiere que los pesos del adaptador pueden no estar presentes o ser mínimos; conviene comprobar los archivos antes de descargarlo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que prevalezcan al combinarse.
- El nombre en quechua y la parafernalia de la model card (banners holográficos, insignias) no aportan garantías técnicas; la evaluación real debe basarse en los recibos del repositorio.
- No hay benchmarks publicados; no se debe asumir ninguna ventaja de rendimiento frente al modelo base sin medirla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/killinchu-r1
- Organización SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de SZL Holdings: https://github.com/szl-holdings
- Manifiesto firmado: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/holo/holo-manifest-v1-1.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/killinchu-r1/blob/539e0569f510c5f2a9513f4afabe3cc759035a98/smoke_eval.json
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
