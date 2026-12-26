# tahadhiab/hasm-decide-core

## Resumen

hasm-decide-core es un modelo de clasificacion y decision calibrada, orientado al arabe, publicado por el usuario tahadhiab sobre el modelo base oddadmix/laya-arabic. Se distribuye como un fine-tune derivado de laya-arabic con licencia Apache-2.0 y soporte declarado de arabe (incluida variante yemeni) e ingles. El modelo esta pensado como el nucleo de decision del proyecto Hasm_decide, con enfasis explicito en calibracion (ECE) y en el control de falsos positivos (FAR).

El modelo se posiciona como un componente de clasificacion con umbral calibrado, no como un generador de texto generalista. La model card reporta resultados sobre un banco congelado propio (hasm_eval_ar_v01.jsonl, n=300) con metricas de exactitud, Macro-F1, ECE, FAR y subconjuntos por variedad linguistica (MSA, yemeni, mixed) y por tarea (doc_triage). El autor identifica el modelo base como oddadmix/laya-arabic y describe varias cabeceras de clasificacion calibradas (laya_head_only_cal) con distintos seeds.

Es relevante ahora porque cubre un nicho poco servido: toma de decisiones clasificatorias calibradas en arabe dialectal con metricas de calibracion medibles, en lugar de un LLM conversacional generico. No obstante, el estado del arte reportado se refiere principalmente a variantes de cabecera sobre el modelo base, y el artefacto merged (model.safetensors, ~1.29 GB) no se incluyo en el repositorio por un fallo de descarga, segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune sobre oddadmix/laya-arabic) |
| Parametros totales | no disponible (el artefacto merged reportado pesa ~1.29 GB en safetensors) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una futura exportacion ONNX) |
| Idiomas soportados | arabe (variedad yemeni incluida), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (artefacto merged no subido); ONNX previsto en v0.3 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Se sabe que el modelo deriva de oddadmix/laya-arabic mediante fine-tuning y que las variantes evaluadas corresponden a una cabecera de clasificacion calibrada (con nombre laya_head_only_cal) entrenada con al menos tres seeds (s42, s102, s202). La model card tambien reporta una variante calibrada zero-shot del modelo base (oddadmix_laya_arabic_zs_cal) y una alternativa sobre un modelo de 100M (silma_100m_head_only_cal).

El componente de calibracion es la innovacion destacada: las metricas ECE (Expected Calibration Error) se reportan explicitamente y se comparan con el objetivo de reducir falsos positivos (FAR). No se informa del numero de tokens de entrenamiento, de la composicion del dataset (salvo el conjunto de evaluacion propio, hasm_eval_ar_v01.jsonl, n=300) ni de si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Clasificacion de texto en arabe (MSA, yemeni y codigo mezclado) con probabilidades calibradas.
- Control de falsos positivos mediante umbral calibrado (FAR reportado).
- Triage documental (subconjunto doc_triage en la evaluacion).
- Toma de decisiones binarias o multiclase (decision-making) dentro del pipeline Hasm_decide.
- Soporte declarado de arabe e ingles; el rendimiento reportado se centra en arabe.
- No se documenta tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triage automatico de documentos: usar las probabilidades calibradas del modelo para separar documentos prioritarios del resto en un pipeline de gestion documental arabofona, ayudandose del subconjunto doc_triage reportado.
- Moderacion de contenido en dialecto arabe: clasificar mensajes como aceptables o no aceptables con umbral de confianza ajustable, controlando el FAR para limitar falsos positivos.
- Sistemas de decision con umbral de confianza configurable: integrar el modelo como clasificador de componentes en Hasm_decide (https://github.com/tahadeab-ai/Hasm_decide) donde la salida calibrada permite fijar politicas de aceptacion automatica o revision humana.
- Priorizacion de solicitudes en atencion al cliente arabofona: clasificar entrantes (queja, consulta, incidencia) antes de enrutarlos, aprovechando la cobertura de variante yemeni.
- Filtrado previo en pipelines de datos: detectar registros o fragmentos que deben revisarse en un corpus mixto MSA/yemeni/codigo mezclado, usando la calibracion para decidir que casos pasan a un modelo mayor.
- Evaluacion de fiabilidad y calibracion: utilizar las metricas ECE/FAR reportadas como referencia para comparar calibracion de clasificadores arabes en entornos de investigacion, sustituyendo heuristicas de umbral constante por umbrales calibrados.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto congelado Suite A (hasm_eval_ar_v01.jsonl, n=300):

| Modelo | Acc | Macro-F1 | ECE | FAR | MSA | Yemeni | Mixed | doc_triage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| oddadmix_laya_arabic_zs_cal | 0.8000 | 0.8568 | 0.0825 | 0.2500 | 0.7833 | 0.7714 | 0.8667 | 0.4833 |
| laya_head_only_cal_s42 | 0.9033 | 0.9238 | 0.0691 | 0.2167 | 0.9417 | 0.8381 | 0.9333 | 0.8500 |
| laya_head_only_cal_s102 | 0.9333 | 0.9132 | 0.0769 | 0.0833 | 0.9583 | 0.8762 | 0.9733 | 0.8500 |
| laya_head_only_cal_s202 | 0.9167 | 0.9101 | 0.0619 | 0.1500 | 0.9417 | 0.8762 | 0.9333 | 0.8333 |
| silma_100m_head_only_cal (5/5 SLA PASS) | 0.8267 | 0.8354 | 0.0619 | 0.0000 | 0.8500 | 0.8286 | 0.7867 | 0.6833 |

Agregado de 3 seeds para laya_head_only_cal:

| Metrica | Media +- desviacion |
|---|---|
| Acc | 0.9178 +- 0.0123 |
| Macro-F1 | 0.9157 +- 0.0058 |
| ECE | 0.0693 +- 0.0061 |
| MSA | 0.9472 +- 0.0079 |
| Yemeni | 0.8635 +- 0.0180 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los resultados se limitan al banco propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto merged en safetensors pesa ~1.29 GB, por lo que una carga en fp16 podria requerir una VRAM del orden de 2 a 3 GB, aunque no se confirma el tipo de precision.
- GPU recomendadas: no disponibles; el autor menciona completar el merge en GPU de Kaggle.
- Cabe en GPU de consumo: presumiblemente si (un modelo de ~1.29 GB entra en GPUs con 4-8 GB de VRAM), pero no confirmado por el autor.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI no aparecen). Se prevé exportacion ONNX en la fase v0.3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparativa disponible se limita a las variantes internas de la Suite A del autor. No se identifican modelos externos comparables en la informacion proporcionada.

| Alternativa | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya_head_only_cal (s42) | no disponible | no disponible | Acc 0.9033 / Macro-F1 0.9238 | Apache-2.0 | interno al proyecto |
| laya_head_only_cal (s102) | no disponible | no disponible | Acc 0.9333 / Macro-F1 0.9132 | Apache-2.0 | interno al proyecto |
| laya_head_only_cal (s202) | no disponible | no disponible | Acc 0.9167 / Macro-F1 0.9101 | Apache-2.0 | interno al proyecto |
| silma_100m_head_only_cal | no disponible (100M indicado en el nombre) | no disponible | Acc 0.8267 / Macro-F1 0.8354 / FAR 0.0000 | no disponible | interno al proyecto |

## Limitaciones y advertencias

- El artefacto merged model.safetensors (~1.29 GB) no se subio al repositorio por un fallo de descarga (IncompleteRead) segun la model card; la disponibilidad real de pesos utilizables no esta garantizada.
- El modelo se marca como "Private Draft" v0.2.1 y no tiene descargas ni likes registrados; es un componente experimental, no un modelo validado en produccion.
- El conjunto de evaluacion es reducido (n=300) y propio del autor; las metricas no son comparables con benchmarks publicos.
- La cobertura dialectal se concentra en MSA y yemeni; otros dialectos arabes no estan evaluados.
- El rendimiento en la subtarea doc_triage es inferior al de las otras categorias (0.85 en las variantes laya, 0.6833 en silma).
- No se documenta el comportamiento del modelo fuera del dominio de clasificacion ni su robustez ante texto adversario, aunque se reporte FAR.
- No se especifican limitaciones de contexto, sesgos ni recomendaciones de produccion; al no haber datos, debe tratarse como modelo de uso investigador hasta validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/hasm-decide-core
- Proyecto Hasm_decide: https://github.com/tahadeab-ai/Hasm_decide
- Modelo base: https://huggingface.co/oddadmix/laya-arabic
- API de metadatos del modelo: https://huggingface.co/api/models/tahadhiab/hasm-decide-core
