# Thermostatic/tlahtolli-qe-xlm-large-preview

## Resumen

Tlahtolli-QE-XLM-Large es un estimador de calidad sin referencia (reference-free Quality Estimator) para traduccion nahuatl-espanol e ingles-nahuatl, desarrollado por Thermostatic. Se construye sobre el encoder FacebookAI/xlm-roberta-large (559,9 millones de parametros) al que se anade una cabeza de regresion lineal (`qe_head.pt`) para puntuar la calidad de traducciones candidatas sin necesidad de una referencia humana.

Su proposito principal es actuar como verificador independiente y rapido ("anti-hack verifier") en pipelines de RL y filtrado de corpus, de modo que estos procesos no dependan de una unica familia de modelos. Al tratarse de un encoder de 560M, puede ejecutarse a alto rendimiento en CPU o en GPU pequenas, complementando al modelo mayor `tlahtolli-qe-4b-preview` cuando se requiere maxima precision.

Es relevante porque el ecosistema de traduccion automatica para lenguas indigenas de Mexico carece de mecanismos de evaluacion de calidad robustos y economicos. El modelo se publica como *preview* de investigacion (creado el 12 de diciembre de 2026) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder) con cabeza de regresion lineal (`qe_head.pt`) |
| Parametros totales | 559.890.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | nah (nahuatl, incluyendo variantes nhe, azz, nlv), es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `qe_head.pt` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un encoder XLM-RoBERTa-large estandar (559,9M de parametros) que se usa como extractor de caracteristicas, combinado con una cabeza de regresion lineal adicional almacenada en un fichero separado (`qe_head.pt`). El modelo esta disenado para puntuacion de calidad sin referencia (reference-free QE), tarea de clasificacion/regresion etiquetada como `text-classification` en el Hub y asociada a la libreria `comet`, lo que sugiere el uso de convenciones de evaluacion tipo COMET para estimation de calidad.

Segun la model card, el entrenamiento se realizo sobre corpus nahuanos seculares auditados, con un 0% de objetivos nahuatl sinteticos y un 0% de fuga de benchmarks, aplicando `LeakGuardV4` con deduplicacion NFKD + INALI frente a todos los splits de dev/test/contraste. No se documentan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. Como innovacion practica destaca su papel como verificador independiente de otra familia de modelos para detectar ataques adversariales (copy-paste de la fuente, bucles de repeticion y ruido mixto).

## Capacidades

- Estimacion de calidad sin referencia de traducciones ES↔NAH y EN↔NAH.
- Deteccion de trampas adversariales: rechazo del 100% en copia exacta de la fuente (0/250 engañados), 100% de rechazo en bucles de repeticion (0/250) y 99,6-100% de rechazo en ruido hibrido (0-1/250).
- Puntuacion rapida orientada a filtrado de corpus y reranking.
- Funciona sobre CPU y GPU pequenas gracias a su tamano (560M).
- Soporte multilingue limitado a las lenguas declaradas: nahuatl (con variantes nhe, azz, nlv, entre otras listadas en la model card), espanol e ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; no disponibles.
- Compatibilidad con el ecosistema COMET para evaluacion de traduccion.

## Casos de uso

- Filtrado de corpus paralelos: el modelo puntua pares ES↔NAH o EN↔NAH sin referencia, permitiendo descartar automaticamente traducciones de baja calidad o generadas artificialmente antes de incluir un texto en un corpus de entrenamiento.
- Verificador anti-hack en pipelines de RL: al ser una familia de modelos distinta a los traductores candidatos (Qwen3.5-4B), sirve como recompensa o comprobacion independiente que evita que el modelo optimice contra su propia familia y explote sesgos.
- Deteccion de copias y alucinaciones: con 0/250 engañados en copia exacta de la fuente y bucles de repeticion, puede usarse en preproduccion para bloquear salidas degeneradas en servicios de traduccion desplegados.
- Evaluacion de variantes dialectales: al entrenarse con corpus auditados y variantes como nhe, azz, nlv o nci, permite monitorizar la calidad relativa por dialecto en conjuntos de validacion.
- Reranking de multiples candidatos: en un sistema que genera N traducciones, la puntuacion del estimador sirve para seleccionar la mejor candidata sin coste de una referencia humana.
- Seleccion de modelo en produccion: para comparar checkpoints (por ejemplo, distinas versiones de traductores de 4B o baselines ByT5) sobre el mismo conjunto de prueba con un criterio comun y reproducible.
- Guardrail en APIs de traduccion: al ejecutarse en CPU, se puede integrar como filtro de baja latencia en peticiones en tiempo real para rechazar traducciones de baja confianza.

## Benchmarks y rendimiento

La model card proporciona resultados de pruebas de estres adversariales (250 pares por prueba):

| Prueba adversarial | Pares | Engañados | Tasa de rechazo |
|---|---:|---:|---:|
| Copia exacta de la fuente | 250 | 0 | 100% |
| Bucle de repeticion | 250 | 0 | 100% |
| Copia + ruido hibrido | 250 | 0-1 | 99,6-100% |

La card menciona tambien que, para maxima precision de QE (`99,47%` en 2x2 SSA no vista), debe combinarse o actualizarse a `tlahtolli-qe-4b-preview`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras metricas estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: unos 2,24 GB de pesos (560M x 4 bytes); en FP16/BF16 aproximadamente 1,12 GB, mas activaciones y la cabeza de regresion.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB libres (por ejemplo GTX 1650, RTX 3050, RTX 4090); tambien A100/H100 para lotes grandes de evaluacion de corpus.
- Cabe en GPU consumer: si, incluidos portatiles con GPU integrada de gama media y en CPU para procesamiento por lotes.
- Opciones de despliegue: inferencia estandar con PyTorch/Transformers (pesos en safetensors), carga del `qe_head.pt` con `torch.load`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (al ser un encoder de clasificacion, no un generador).
- Latencia y throughput: no disponibles de forma numerica; la card indica "alto rendimiento en CPU/GPU pequenas", pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| tlahtolli-qe-xlm-large-preview (este) | 560M | No disponible | 100% rechazo en trampas adversariales; 99,47% QE en 2x2 SSA corresponde al modelo 4B | Apache 2.0 | Hugging Face, preview |
| tlahtolli-qe-4b-preview | 4B | No disponible | 99,47% 2x2 SSA | No disponible en la informacion | Hugging Face, preview |
| tlahtolli-judge-4b-preview | 4B | No disponible | 40,37 dev NAH→ (SEL32+Judge) | No disponible en la informacion | Hugging Face, preview |
| Estimadores QE genericos (p. ej. COMET) | No disponible | No disponible | No disponible en la informacion | No disponible | Ecosistema COMET |

La comparativa directa con estimadores COMET genericos no puede cuantificarse con la informacion proporcionada. La diferencia clave frente a `tlahtolli-qe-4b-preview` es el tamano (560M frente a 4B) y el papel de verificador rapido independiente de familia.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en estado *preview* y cambios activos: no se garantiza estabilidad para produccion.
- La model card indica que se requiere revision humana: los umbrales de calidad no deben usarse como decision final sin supervision en casos criticos.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion; al ser un clasificador, el riesgo se manifiesta como puntuaciones erroneas.
- Cobertura linguistica limitada: solo nahuatl (con variantes), espanol e ingles; no funciona para otras lenguas.
- La puntuacion de maxima precision (99,47% en 2x2 SSA) pertenece explicita o implicitamente al modelo de 4B; el paquete 560M se recomienda como comprobacion rapida, no como unica fuente de verdad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de uso de los corpus fuente y de los modelos derivados del ecosistema.
- No se documentan consolidacion de cuantizaciones (GGUF, etc.), chatbots ni capacidades generativas; no es un modelo apto para tareas fuera de la estimacion de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-qe-xlm-large-preview
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo QE de 4B: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Modelo judge 4B: https://huggingface.co/Thermostatic/tlahtolli-judge-4b-preview
- Traductor Qwen3.5-4B KLSDOA: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-klsdoa-preview
- Traductor Qwen3.5-4B EvoMerge: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-evomerge-preview
- Traductor RL11: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Traductor fork-forward: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-fwd-preview
- Traductor fork-reverse: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-fork-rev-preview
- Baseline Qwen3.5-4B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-preview
- Baseline MoE 35B-A3B: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen4-35b-a3b-preview
- Baseline ByT5-large: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-byt5-large-preview
- Sintetizador multi-draft: https://huggingface.co/Thermostatic/tlahtolli-synth-4b-preview
- Embeddings: https://huggingface.co/Thermostatic/tlahtolli-embed-4b-preview
- Embeddings E5-large: https://huggingface.co/Thermostatic/tlahtolli-embed-e5-large-preview
- Identificador de variantes: https://huggingface.co/Thermostatic/tlahtolli-variant-id-4b-preview
- Demo 4B + ByT5: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-preview
- Demo MoE 35B-A3B: https://huggingface.co/spaces/Thermostatic/neuraltranslate-nahuatl-35b-preview
