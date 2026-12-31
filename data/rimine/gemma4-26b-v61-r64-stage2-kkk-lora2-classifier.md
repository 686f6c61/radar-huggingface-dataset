# rimine/gemma4-26b-v61-r64-stage2-kkk-lora2-classifier

## Resumen

Gemma-4-26B-V61-R64-Stage2-KKK-LoRA2-Classifier es un adaptador LoRA de segunda etapa (stage 2) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, desarrollado por el usuario rimine y publicado en Hugging Face. El adaptador esta orientado a deteccion de anomalias industriales, con una salida estructurada en JSON que clasifica defectos por tipo, severidad y descripcion. El repositorio incluye unicamente los pesos del adaptador (PEFT), no el modelo completo: ocupa 0,6 GB y declara 283,7 MiB de tensores LoRA finitos y no nulos (410/410).

El modelo base Gemma-4-26B-A4B-it es un modelo de arquitectura Mixture of Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos, segun la nomenclatura "26B-A4B" del identificador. El adaptador se ha afinado con un enfoque especifico de clasificacion industrial: rank r=64, alpha=64, 20 pasos de entrenamiento con acumulacion de gradiente de 8, tasa de aprendizaje de 6e-6 y perdida de entropia cruzada ponderada por tokens (pesos 3.0 para tipo de defecto, 1.5 para severidad y 0.5 para descripcion). El conjunto de entrenamiento consta de 224 filas, sin caracteres CJK (0%), y una rubrica de severidad por clase de 2 a 5.

Su relevancia radica en que demuestra un caso de uso muy concreto y reproducible: adaptar un modelo de lenguaje multimodal grande a una tarea de inspeccion visual industrial mediante LoRA de bajo coste, sin reentrenar el modelo base y con metricas verificadas sobre un conjunto de evaluacion propio (Clean7, 47 cajas). Las cifras publicadas indican un 76,6% de acierto bruto (80,8% auditado) a resolucion @560 y un 66,0% bruto (72,3% auditado) a @1120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base transformer Mixture of Experts (gemma4); el adaptador usa r=64, lora_alpha=64 |
| Parametros totales | 26B en el modelo base (denominacion 26B-A4B); adaptador: 283,7 MiB de tensores LoRA |
| Parametros activos | Aproximadamente 4B en el modelo base MoE (segun nomenclatura A4B); no disponible para el adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el modelo base se cita como compatible con FP8 en vLLM |
| Idiomas soportados | No disponibles explicitamente; el conjunto de entrenamiento declara 0% CJK |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo base de tipo Mixture of Experts con 26.000 millones de parametros totales y unos 4.000 millones activos por token segun su denominacion. El adaptador es un LoRA de rank 64 con alpha 64, entrenado como continuacion directa del adaptador Stage-1 `v6.1 r=64`. El entrenamiento consistio en 20 pasos con acumulacion de gradiente de 8 y tasa de aprendizaje 6e-6, usando una perdida de entropia cruzada ponderada por tokens con pesos diferenciados: 3,0 para el tipo de defecto, 1,5 para la severidad y 0,5 para la descripcion.

El conjunto de datos de entrenamiento tiene 224 filas y una mezcla 50/50 de resoluciones @560 y @1120, con 0% de caracteres CJK. Se aplico una rubrica v7.0 con severidad por clase en el rango 2 a 5 y una referencia "full-frame OK" con margin_ratio=0.0 y 0% de recorte. Las metricas se verificaron en el conjunto Clean7 (47 cajas) con salida JSON directa en modo Think-OFF, es decir, sin activar el modo de razonamiento extendido del modelo base.

## Capacidades

- Clasificacion de defectos industriales: devuelve una salida JSON estructurada con tipo de defecto, severidad (2 a 5) y descripcion.
- Deteccion de anomalias en imagenes de inspeccion: evalua cajas o regiones de defecto a resolucion @560 y @1120.
- Razonamiento multimodal heredado del modelo base Gemma-4-26B-A4B-it (vision y texto), aunque la model card solo documenta la tarea de clasificacion.
- Salida estructurada en JSON, apta para integrarse en pipelines automatizados de control de calidad.
- Modo Think-OFF documentado para inferencia directa sin razonamiento extendido; el modelo base dispone de etiquetas think para modo de razonamiento.
- Capacidad multilingue no documentada en la model card; el conjunto de entrenamiento no contiene CJK.

## Casos de uso

- Inspeccion visual automatizada en linea de produccion: el adaptador clasifica cajas de defecto con tipo, severidad y descripcion en JSON, lo que permite al sistema de control de calidad priorizar reparaciones segun la severidad (2 a 5) y generar registros estructurados.
- Auditoria de calidad con umbral de severidad: al puntuar severidad en una escala de 2 a 5, el modelo permite separar defectos criticos de menores en el pipeline y calcular el MAE de severidad frente a etiquetas humanas (0,773 a @560 y 0,682 a @1120 en Clean7).
- Deteccion de burbujas de aire y defectos de superficie: la rubrica incluye la clase `air_bubble`, con 6/6 aciertos a @560 en el conjunto V3-T1, lo que lo hace adecuado para procesos de laminado, pintura o sellado.
- Recorte y clasificacion de cajas en doble resolucion: el entrenamiento 50/50 @560/@1120 permite elegir @560 como configuracion por defecto de produccion (mayor acierto, 76,6% bruto) y @1120 para analisis de detalle cuando prima la severidad (menor MAE, 0,682).
- Prototipado rapido de clasificadores de defectos con LoRA: al ser un adaptador de 283,7 MiB sobre un modelo base, permite desplegar multiples variantes por linea o producto sin duplicar el modelo base completo.
- Integracion en pipelines de vision con salida JSON (Think-OFF): la salida directa en JSON y el modo sin razonamiento extendido reducen latencia y facilitan el parseo por parte de sistemas de inspeccion o MES de planta.
- Investigacion sobre adaptacion de MoE multimodales a tareas estrechas: las metricas publicadas y la configuracion de entrenamiento documentada permiten replicar el esquema de continuacion stage-1 a stage-2 en otros dominios industriales.

## Benchmarks y rendimiento

| Evaluacion | @560 (produccion por defecto) | @1120 |
|---|---|---|
| Clean7 (47 cajas) bruto | 36/47 (76,6%) | 31/47 (66,0%) |
| Clean7 (47 cajas) auditado | 38/47 (80,8%) | 34/47 (72,3%) |
| V3-T1 | 14/17 (con air_bubble 6/6) | no disponible |
| V3-T2 | 6/8 | no disponible |
| Old22 bruto | 18/22 (81,8%) | no disponible |
| Old22 MAE de severidad | 0,773 | 0,682 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son evaluaciones internas del autor sobre conjuntos propios, por lo que no son directamente comparables con benchmarks publicos de terceros.

## Requisitos de hardware

- VRAM estimada para el adaptador: 283,7 MiB de tensores LoRA, despreciable frente al modelo base.
- Modelo base: al ser un MoE de 26B totales y ~4B activos, la VRAM de inferencia depende de la cuantizacion. Con FP8 (configuracion citada como compatible con vLLM), se estima del orden de 26 GB o mas para los pesos, mas KV cache y overhead; no se proporcionan cifras exactas en la model card.
- GPU recomendadas: el modelo base cita compatibilidad con FP8 en vLLM, propio de GPU de centro de datos como H100, A100 o L40S. No se documentan GPU concretas ni resultados de latencia.
- GPU de consumo: no hay datos publicados sobre si el modelo base cabe en RTX 4090 u otras tarjetas de consumo; con cuantizacion agresiva el modelo MoE activo (~4B) podria ser viable, pero no esta confirmado en la informacion disponible.
- Opciones de despliegue: vLLM es la unica citada explicitamente (FP8 compatible). El adaptador en formato PEFT/safetensors puede cargarse con la libreria PEFT sobre el modelo base; no se documentan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No se han encontrado alternativas de la misma categoria (adaptadores LoRA industriales sobre MoE multimodales) con datos verificables en el material disponible, por lo que la comparativa se declara no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rimine/gemma4-26b-v61-r64-stage2-kkk-lora2-classifier | 26B totales / ~4B activos (base) + 283,7 MiB LoRA | no disponible | 76,6% bruto @560 en Clean7 | no disponible | Hugging Face (9 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. El conjunto de entrenamiento tiene 224 filas y 0% CJK, lo que sugiere un dominio muy estrecho y posible sesgo hacia los tipos de defecto representados en esas muestras.
- Riesgo de alucinacion: no se evalua en la model card. La salida JSON estructurada con defect_type, severity y description puede producir clasificaciones erroneas o descripciones generadas no fieles a la imagen, especialmente fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el entrenamiento no contiene CJK; el rendimiento en textos no ingleses no es verificable.
- Restricciones de licencia: la licencia del adaptador no esta disponible. La licencia del modelo base Gemma-4-26B-A4B-it no se detalla en la informacion proporcionada, por lo que debe verificarse antes de cualquier uso comercial.
- Caveats para produccion: el adaptador es de segunda etapa y depende de un stage-1 concreto (`v6.1 r=64`); las metricas (Clean7, 47 cajas, 224 filas de entrenamiento) son internas y de un conjunto pequeno, lo que limita la confianza estadistica. Las descargas (9) y likes (1) indican un uso muy limitado y sin validacion comunitaria amplia. La evaluacion se realizo en modo Think-OFF con salida JSON directa; el comportamiento con el modo de razonamiento activado (etiquetas think) no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/rimine/gemma4-26b-v61-r64-stage2-kkk-lora2-classifier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
