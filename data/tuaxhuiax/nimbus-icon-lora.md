# TUaxhuiax/nimbus-icon-lora

## Resumen

Nimbus Customer-Support Router Adapter es un adaptador LoRA publicado por el usuario TUaxhuiax sobre el encoder base `nimbus/asr-encoder-base`. Su funcion declarada es enrutar enunciados de atencion al cliente hacia el pipeline de gestion correcto, es decir, actua como clasificador de intencion y componente de enrutamiento dentro de un sistema de soporte, no como modelo generativo. Se distribuye como adaptador PEFT (libreria `peft`), con licencia Apache 2.0 y entrenado sobre el corpus de soporte de Nimbus.

La model card lo vincula explicitamente al paper de BERT (arXiv:1810.04805) como referencia del encoder base, lo que situa la arquitectura en la familia de transformers bidireccionales tipo encoder. El autor reporta evaluacion sobre doce tareas retenidas con una puntuacion ponderada global de 0.823, y una decision de promocion a partir del candidato `cycle_60`.

Es relevante como ejemplo de adaptador pequeno y especializado para enrutamiento en produccion: no requiere un LLM generativo, se apoya en un encoder y resuelve tareas discretas de clasificacion (intencion, entidades, sentimiento, PII, riesgo de escalado) con pesos de benchmark declarados por el autor. La informacion publica es escasa en cuanto a tamano de parametros, contexto y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre encoder transformer; referencia BERT (arXiv:1810.04805) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; libreria `peft`, pesos del adaptador) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA, tecnica de ajuste eficiente por parametros que congela los pesos del modelo base e inserta matrices de bajo rango entrenables en las capas del transformer. El base declarado es `nimbus/asr-encoder-base`, un encoder de la familia BERT segun la referencia al paper arXiv:1810.04805. Al tratarse de un encoder bidireccional, el modelo esta orientado a comprension y clasificacion, no a generacion autoregresiva, pese a que el pipeline registrado en Hugging Face figure como `text-to-image`, dato que no concuerda con la model card y que conviene tratar con cautela.

El autor indica entrenamiento sobre el corpus de soporte de Nimbus y evaluacion en doce tareas retenidas, con una seleccion de modelo a partir del candidato `cycle_60` y decision de promocion. No se especifican numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni hiperparametros del adaptador (rango, alpha, capas objetivo). Tampoco se detalla si el ajuste se hizo sobre tareas multitarea con cabezas separadas o con un unico clasificador.

## Capacidades

- Clasificacion de intencion en enunciados de atencion al cliente (accuracy reportada 0.860).
- Desambiguacion de intenciones solapadas (0.840).
- Etiquetado de tipos de entidad (0.820).
- Analisis de polaridad de sentimiento (0.800).
- Identificacion de idioma (0.760).
- Enrutamiento de respuestas hacia el pipeline adecuado (0.820).
- Estimacion de riesgo de escalado (0.840).
- Deteccion de PII (0.800).
- Manejo de code-switching (0.820).
- Robustez frente a ruido (0.840) y frente a acentos (0.820).
- Guardarrailes de seguridad (0.820).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Enrutamiento de tickets en mesa de ayuda: el adaptador clasifica el enunciado del cliente y lo dirige al equipo o pipeline correcto (facturacion, soporte tecnico, reclamaciones), usando la tarea `response_routing` con accuracy reportada de 0.820.
- Triaje previo a un LLM generativo: se usa como primer filtro para decidir que consultas requieren un modelo grande y cuales puede resolver un flujo automatizado, reduciendo coste de inferencia.
- Deteccion de PII en conversaciones: la tarea `pii_detection` (0.800) permite marcar mensajes con datos personales antes de almacenarlos o enviarlos a sistemas externos.
- Prediccion de escalado: con `escalation_risk` (0.840), el sistema puede anticipar conversaciones con riesgo de escalar a supervisor y priorizarlas.
- Analisis de sentimiento en encuestas y transcripciones: la tarea `sentiment_polarity` (0.800) permite agregar la percepcion del cliente por canal o producto.
- Atencion en entornos con ruido o acentos: las tareas `noise_robustness` (0.840) y `accent_robustness` (0.820) lo hacen util para transcripciones de call center o audio ASR imperfecto.
- Enrutamiento multilingue limitado: la tarea `code_switching` (0.820) y `language_identification` (0.760) permiten derivar mensajes mezclados de ingles con otros idiomas al flujo correcto, con la cautela de que el modelo solo declara soporte de ingles.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Benchmark | Peso | Accuracy |
|---|---|---|
| intent_classification | 1.25 | 0.860 |
| intent_disambiguation | 1.15 | 0.840 |
| entity_type_tagging | 1.1 | 0.820 |
| sentiment_polarity | 0.95 | 0.800 |
| language_identification | 0.8 | 0.760 |
| response_routing | 1.05 | 0.820 |
| escalation_risk | 1.1 | 0.840 |
| pii_detection | 1.0 | 0.800 |
| code_switching | 1.15 | 0.820 |
| noise_robustness | 1.25 | 0.840 |
| accent_robustness | 1.2 | 0.820 |
| safety_guardrails | 1.1 | 0.820 |
| **Puntuacion ponderada global** | — | **0.823** |

No se aportan resultados comparativos con otros modelos ni metricas adicionales (F1, precision, recall) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un adaptador LoRA sobre un encoder BERT, el consumo depende del modelo base, cuyo tamano no se especifica.
- GPU recomendadas: no disponible; por la naturaleza del base (encoder tipo BERT), cabria esperar despliegue en GPU consumer, pero no se confirma en la informacion.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: al ser un adaptador `peft`, requiere cargar el base `nimbus/asr-encoder-base` y aplicar el adaptador mediante la libreria PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros adaptadores o clasificadores comparables, ni especifica el tamano del modelo base, lo que impide una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- No se especifican sesgos conocidos ni composicion del corpus de entrenamiento, por lo que no puede evaluarse el sesgo demografico o de dominio.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea en intenciones ambiguas o fuera de distribucion.
- El pipeline registrado en Hugging Face (`text-to-image`) contradice la model card (clasificacion de intenciones); conviene verificar la configuracion antes de integrarlo.
- El repo aparece con tamano 0.0 GB, lo que puede indicar que los pesos no estan subidos o que el dato de tamano no es fiable.
- No se documentan limites de longitud de contexto, hiperparametros del adaptador ni procedimiento de evaluacion, lo que dificulta reproducir los resultados.
- Licencia Apache 2.0 permite uso comercial, pero al depender del modelo base `nimbus/asr-encoder-base` deben revisarse las condiciones de este ultimo.
- Las metricas son unicamente accuracy reportada por el autor; no hay validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/TUaxhuiax/nimbus-icon-lora
- Paper de referencia del encoder: https://arxiv.org/abs/1810.04805
