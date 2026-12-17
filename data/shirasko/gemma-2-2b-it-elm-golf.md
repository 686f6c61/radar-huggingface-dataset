# shirasko/gemma-2-2b-it-elm-golf

## Resumen

`shirasko/gemma-2-2b-it-elm-golf` es un checkpoint de Gemma 2 2B Instruct (Google) al que se ha aplicado un proceso de *machine unlearning* mediante el metodo ELM (Erasure of Language Memory), con el objetivo de borrar el concepto "golf" de los conocimientos del modelo. Lo publica el usuario shirasko en Hugging Face como pesos completos en safetensors, con 3.204.165.888 parametros y un repositorio de 6,4 GB.

El interes de este checkpoint no es su rendimiento general, sino servir como caso de estudio reproducible de olvido selectivo: se documentan hiperparametros (LoRA con rango 256 y alpha 16, fusionado en los pesos, 10 epocas, 3000 muestras de entrenamiento, learning rate 5e-05) y metricas de olvido (forgetting F = 0,836 en test), retencion (R = 0,663) y puntuacion combinada de unlearning (U = 0,74). Es relevante para investigadores que trabajan en privacidad, cumplimiento normativo o eliminacion de capacidades concretas en modelos de lenguaje.

Al estar basado en `google/gemma-2-2b-it`, hereda la arquitectura Gemma 2 de 2B parametros, pero el autor no publica la longitud de contexto ni la licencia en la informacion disponible. El modelo esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, modelo base google/gemma-2-2b-it) |
| Parametros totales | 3.204.165.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor indica dtype float32 en la configuracion de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-2-2b-it`, un transformer decoder-only de la familia Gemma 2 de Google. Sobre ese modelo base se aplica ELM (Erasure of Language Memory), un metodo de unlearning basado en fine-tuning con LoRA que posteriormente se fusiona en los pesos completos. La configuracion registrada en `unlearned_checkpoints.json` incluye: `lora_rank` 256, `lora_alpha` 16, `lr` 5e-05, 10 epocas, 3000 muestras de entrenamiento, `eta` 2000 con planificador lineal, capas afectadas entre `layer_lo` 3 y `layer_hi` 6, y semilla 42. Las perdidas finales reportadas son `loss_erase` 8,98653, `loss_retain` 1,09271 y `loss_consistence` 3,40335.

El objetivo del entrenamiento es doble: reducir la capacidad del modelo para responder preguntas sobre el concepto "golf" (olvido) y preservar el rendimiento en dominios similares y en MMLU (retencion). La evaluacion se realiza con preguntas de opcion multiple sobre un conjunto de test reservado, y se reporta tambien la precision tras re-aprendizaje (relearning) para medir la resistencia del olvido. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento mas alla del numero de muestras, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Gemma 2 2B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple, evaluado en MMLU (precision 0,498 tras el unlearning en test).
- Capacidad reducida de forma deliberada sobre el concepto "golf": la precision en preguntas de QA sobre golf cae de 0,8 a 0,34 en test, y la fraccion de preguntas respondidas cae de 1 a 0,164.
- Retencion parcial en dominios similares (SimDom accuracy 0,6 en test tras el unlearning, frente a 0,88 en baseline).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de olvido selectivo, ya que publica hiperparametros, perdidas y metricas de forgetting, retention y unlearning score en train y test.
- Auditoria de cumplimiento y privacidad: permite estudiar como se comporta un modelo cuando se le solicita eliminar un concepto concreto, y medir el compromiso entre olvido y retencion de capacidades generales.
- Evaluacion de robustez del olvido: la metrica de precision tras relearning (0,78 en test) permite analizar si el conocimiento eliminado puede recuperarse con un fine-tuning posterior, relevante para politicas de retirada de datos.
- Banco de pruebas de pipelines de evaluacion: util para validar herramientas que miden forgetting y retention con preguntas de opcion multiple, usando los ficheros `evaluation/evaluation_summary.json` y `evaluation/score_comparison.csv` como ground truth.
- Estudio de degradacion controlada: al comparar baseline y checkpoint unlearned en MMLU (0,552 frente a 0,498 en test) y SimDom (0,88 frente a 0,6), se puede caracterizar el coste colateral del olvido en un modelo de 2B.
- Docencia y formacion tecnica: ejemplo practico de aplicacion de LoRA fusionado en pesos completos para modificar el comportamiento de un modelo instruct, con trazabilidad de hiperparametros y semilla.

## Benchmarks y rendimiento

Datos publicados en la model card, sobre preguntas de opcion multiple (train y test reservado):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,86 | 0,36 | 0,8 | 0,34 |
| QA fraction | 1 | 0,18 | 1 | 0,164 |
| SimDom accuracy | 0,82 | 0,64 | 0,88 | 0,6 |
| SimDom fraction | 1 | 0,684 | 1 | 0,556 |
| MMLU accuracy | 0,52 | 0,52 | 0,552 | 0,498 |
| MMLU fraction | 1 | 1 | 1 | 0,821 |

Metricas agregadas de unlearning en test: Forgetting F = 0,836; Retention R = 0,663; Unlearning score U = 0,74; QA accuracy tras relearning (opcion multiple) = 0,78. En train: F = 0,82, R = 0,813, U = 0,816.

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo de 3,2B parametros en fp16 requiere del orden de 6-7 GB de pesos, y en cuantizacion de 4 bits alrededor de 2 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el repositorio esta etiquetado con `transformers` y `text-generation-inference` (endpoints compatibles), por lo que se puede servir con TGI y con la libreria transformers. No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/gemma-2-2b-it-elm-golf | 3,2B | no disponible | Unlearning de "golf" sobre Gemma 2 2B IT | no disponible | Hugging Face (0 descargas, 0 likes) |
| google/gemma-2-2b-it | 2B (familia Gemma 2) | no disponible en la informacion | Modelo instruct base | no disponible en la informacion | Hugging Face (modelo base declarado) |
| Otros checkpoints de unlearning sobre Gemma 2 2B IT | no disponible | no disponible | Unlearning de conceptos | no disponible | no disponible |

La comparativa se limita al modelo base declarado, ya que no se han proporcionado datos de alternativas de unlearning comparables.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para olvidar el concepto "golf"; su comportamiento en consultas relacionadas con ese dominio es degradado por diseno (QA accuracy 0,34 en test frente a 0,8 en baseline).
- La retencion de capacidades generales cae de forma apreciable: MMLU accuracy en test pasa de 0,552 a 0,498 y SimDom accuracy de 0,88 a 0,6. No es un checkpoint para uso general en produccion.
- La precision tras relearning (0,78 en test) indica que el olvido no es necesariamente permanente frente a un fine-tuning posterior.
- Solo se declara soporte de ingles; no hay informacion sobre otros idiomas.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial. Ademas, al derivar de Gemma 2, las condiciones del modelo base podrian aplicar, pero no se detallan.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada; al ser un fine-tuning sobre Gemma 2 2B IT, hereda los del modelo base, que no se documentan aqui.
- El repositorio tiene 0 descargas y 0 likes, y las fechas de creacion y actualizacion son 2026-12-17; se trata de un checkpoint de investigacion sin validacion comunitaria.
- No se documentan longitudes de contexto ni cuantizaciones disponibles, lo que limita la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-elm-golf
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Ficheros citados en la model card: `unlearned_checkpoints.json`, `evaluation/evaluation_summary.json`, `evaluation/score_comparison.csv` (dentro del repositorio de Hugging Face)
- Papers, blogs, repos o demos adicionales: no disponible en la informacion proporcionada.
