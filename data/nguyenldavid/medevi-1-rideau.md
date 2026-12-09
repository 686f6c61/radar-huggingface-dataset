# nguyenldavid/medevi-1-rideau

## Resumen

Medevi-1-Rideau es un clasificador de texto en ingles disenado especificamente para el cribado de titulos y resumenes (title-abstract screening) en revisiones sistematicas biomedicas. Lo desarrolla el autor independiente nguyenldavid como el miembro mas ligero de la familia Medevi-1, y se obtiene por destilacion del ensamblado docente Medevi-1 sobre el checkpoint google/electra-small-discriminator, un transformer ELECTRA de 12 capas con longitud maxima de 256 tokens.

Su relevancia radica en el formato de despliegue: un unico fichero ONNX con cuantizacion dinamica INT8 de aproximadamente 13,4 MB que se ejecuta exclusivamente en CPU, sin PyTorch ni GPU. Segun la model card, procesa 10.000 citas en 1,1 minutos con 16 hilos de CPU y en 2,3 minutos con 4 hilos, lo que lo situa como una opcion de "edge" para filtrar grandes volumenes de literatura cientifica en equipos de sobremesa o portatiles.

El modelo no es un generador de texto ni un LLM: es un clasificador binario de inclusion/exclusion que devuelve una puntuacion bruta y una probabilidad calibrada, con umbrales ajustables para objetivos de sensibilidad o especificidad. Su proposito es reducir el esfuerzo manual en la fase de cribado de revisiones sistematicas, donde tradicionalmente dos revisores independientes examinan miles de citas para identificar los estudios relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA-small (12 capas, discriminador) destilado |
| Parametros totales | No disponible de forma explicita; el checkpoint base ELECTRA-small ronda los 14 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero unico, aproximadamente 13,4 MB) |

## Arquitectura y entrenamiento

El modelo parte de google/electra-small-discriminator, un transformer encoder de tipo ELECTRA en el que cada token se clasifica como real o generado, lo que permite un entrenamiento mas eficiente en terminos de computo que los enmascarados clasicos. Sobre esta base, el autor aplica destilacion desde el ensamblado docente Medevi-1 (que incluye variantes GPU como Robson y Logan) para especializarla en la tarea de cribado de titulos y resumenes biomedicos.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; se trata de una tarea de clasificacion supervisada, no de generacion, por lo que el ajuste fino se orienta a la funcion de perdida de clasificacion binaria. La innovacion tecnica destacable es la calibracion Platt sobre validacion, que reduce el error de calibracion esperado (ECE) 13,5 veces (de 0,3259 a 0,0241), y la posibilidad de reajustar umbrales sin reinferencia mediante el metodo `rethreshold`, lo que permite operar en distintos puntos de la curva sensibilidad-especificidad sin recalcular.

## Capacidades

- Clasificacion binaria de citas (incluir/excluir) para cribado de titulos y resumenes en revisiones sistematicas.
- Salida con dos puntuaciones: `raw_score` (fusion/logit sin calibrar) y `calibrated_prob` (probabilidad de inclusion calibrada con Platt).
- Ajuste de umbrales por objetivos de sensibilidad (0,50-0,999), especificidad (0,05-0,95) o presets bloqueados (`val_lcb_tau95`, `val_lcb_tau98`, `val_lcb_tau99`, `val_lcb_tau995`, `val_tauJ`).
- Reajuste de umbral sin reinferencia (`rethreshold`) sobre puntuaciones ya calculadas.
- Ajuste opcional de prevalencia previa (`prior`) para recalibrar la probabilidad segun la tasa base esperada.
- Ejecucion en CPU sin GPU, con dependencias minimas (`onnxruntime`, `tokenizers`, `numpy`, `huggingface_hub`).
- Soporte de multiples hilos de CPU (parametro `num_threads`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Cribado inicial de revisiones sistematicas: el modelo procesa miles de citas en minutos y permite aplicar un umbral de sensibilidad del 99 % para priorizar la recuperacion de estudios relevantes, reduciendo el volumen que los revisores humanos deben examinar.
- Filtrado previo en pipelines de evidencia: integrado como primer paso antes de un revisor humano o de un LLM mas costoso, descarta citas claramente irrelevantes y reserva el analisis detallado para las candidatas.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 13,4 MB, puede correr en portatiles, estaciones de trabajo modestas o contenedores ligeros sin infraestructura de aceleracion.
- Revisiones con restricciones de coste: al no requerir API ni GPU, elimina el coste por token que implican los LLM frontera en el cribado de grandes volumenes.
- Ajuste de operating point segun el protocolo: permite fijar umbrales de sensibilidad o especificidad segun las guias Cochrane (por ejemplo, 99 % de sensibilidad) o modos rapidos (95 %) sin reinferencia.
- Priorizacion de citas en actualizaciones de revisiones: para revisiones vivas o actualizaciones periodicas, reaplica el cribado sobre nuevas citas y reajusta umbrales con `rethreshold` segun la capacidad de revision disponible.
- Investigacion metodologica: sirve como baseline ligero y reproducible para comparar estrategias de cribado automatizado frente a LLM de mayor tamano.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Medevi-LLM-100 (100 revisiones sistematicas no vistas, 3.208 citas, todos los disenos clinicos):

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | Youden J (%) | Revisiones <99% | Sp@99 global (%) |
|---|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5,28 $ | 76,6 | 79,5 | 56,2 | 61/100 | — |
| Kimi K3.1 Pro (NIM) | 0 $ | 80,8 | 79,4 | 60,2 | 51/100 | — |
| GPT-6.2-Sol (xhigh) | 79,58 $ | 82,4 | 78,4 | 60,8 | 50/100 | — |
| GPT-6.2-Astra (xhigh) | 227,44 $ | 83,7 | 77,2 | 60,8 | 46/100 | — |
| pplx-decider-flash-v1.3 (4,5B) | 0 $ | 84,0 | 70,1 | 54,1 | 49/100 | 21,0 |
| pplx-decider-v1.3 (26,1B) | 0 $ | 84,8 | 75,2 | 60,0 | 42/100 | 21,9 |
| Medevi-1-Rideau (tau_J / tau_lcb_99) | 0 $ | 83,7 / 99,0 | 64,4 / 19,4 | 48,1 | 53 / 4 | 20,0 |
| Medevi-1-Louise (tau_J / tau_lcb_99) | 0 $ | 84,4 / 99,8 | 72,7 / 22,5 | 57,0 | 45 / 2 | 26,8 |

En el punto de operating point tau_J, Rideau alcanza 83,7 % de sensibilidad y 64,4 % de especificidad; en el preset tau_lcb_99 (sensibilidad objetivo del 99 %), logra 99,0 % de sensibilidad con 19,4 % de especificidad y solo 4 de 100 revisiones por debajo del 99 % de sensibilidad. El modelo no publica resultados en benchmarks genericos como MMLU, HumanEval o GSM8K, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM: no requiere GPU; consumo de memoria del orden de decenas de MB en CPU.
- GPU recomendadas: ninguna; el modelo esta pensado para CPU.
- Cabe en cualquier CPU consumer; no necesita GPU dedicada.
- Opciones de despliegue: ONNX Runtime en CPU (dependencias `onnxruntime`, `tokenizers`, `numpy`, `huggingface_hub`), con el helper `medevi_lite.py` proporcionado por el autor.
- Latencia y throughput: 10.000 citas en 1,1 minutos con 16 hilos de CPU y en 2,3 minutos con 4 hilos, segun la model card.

## Comparativa con modelos similares

| Modelo | Tier | Huella | Sens/Spec en tau_lcb_99 (%) | Coste / 10k | Licencia |
|---|---|---|---|---|---|
| Medevi-1-Rideau | CPU Edge | 14 MB INT8 ONNX | 99,0 / 19,4 | 0 $ | Apache 2.0 |
| Medevi-1-Louise | CPU Flagship | 117 MB INT8 ONNX | 99,8 / 22,5 | 0 $ | No disponible |
| Medevi-1-Robson | Single-GPU | 4,5B BF16 (adapter 465 MB) | 99,4 / 24,1 | 0 $ | No disponible |
| Medevi-1-Logan | Flagship GPU | 26,1B BF16 (adapter 1,66 GB) | 99,8 / 23,1 | 0 $ | No disponible |
| pplx-decider-v1.3 | LLM base | 26,1B | Sp@99 global 21,9 | 0 $ | No disponible |

Dentro de la familia Medevi-1, Rideau es el miembro mas ligero y rapido, con menor sensibilidad en el punto tau_J (48,1 % frente a 57,0 % de Louise y 60,0 % de Robson), pero mantiene una sensibilidad del 99 % en el preset tau_lcb_99 con un coste de especificidad mayor. Frente a LLM generativos como los GPT-6.x, su ventaja es el coste cero y la velocidad en CPU; su desventaja es la menor especificidad y el menor rendimiento global en Youden J.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni evaluado en otros idiomas.
- Ventana de contexto limitada a 256 tokens, lo que puede truncar resumenes largos y perder informacion relevante.
- Es un clasificador binario, no un generador: no puede justificar decisiones ni extraer datos estructurados.
- La especificidad en el operating point de alta sensibilidad es baja (19,4 % en tau_lcb_99), por lo que genera muchos falsos positivos y no sustituye al revisor humano.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en citas ambiguas o con terminologia poco frecuente.
- La model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de su robustez fuera del dominio evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- El rendimiento reportado procede de la propia model card del autor y no de una evaluacion independiente.
- No debe usarse como unico criterio de inclusion en revisiones sistematicas; las guias metodologicas exigen validacion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-1-rideau
- Modelo base: https://huggingface.co/google/electra-small-discriminator
- Medevi-1-Louise: https://huggingface.co/nguyenldavid/medevi-1-louise
- Medevi-1-Robson: https://huggingface.co/nguyenldavid/medevi-1-robson
- Medevi-1-Logan: https://huggingface.co/nguyenldavid/medevi-1-logan
