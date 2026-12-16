# small-mamay/gemma3-1b-gkd-mamaylm

## Resumen

`small-mamay/gemma3-1b-gkd-mamaylm` es un checkpoint experimental de generacion de texto en ucraniano obtenido mediante destilacion de conocimiento generalizada (GKD) sobre el modelo base `google/gemma-3-1b-it`. Lo desarrolla el usuario `small-mamay` (proyecto Zero Cycles) para el curso de IA de la Ukrainian Catholic University, dentro del proyecto [small-LLM](https://github.com/luftboud/small-LLM), que compara metodos de compresion para generacion de texto en ucraniano.

El modelo actua como estudiante de 1B de parametros (999.885.952 pesos completos segun los metadatos del Hub) destilado a partir del profesor `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un modelo de 4B especializado en ucraniano. La relevancia es metodologica: sirve como referencia reproducible para evaluar si la destilacion GKD mejora a un estudiante pequeno en tareas de ucraniano frente al checkpoint original de Google, a costa de degradar otras capacidades.

La arquitectura es `gemma3_text` (transformer decoder-only) con licencia Gemma, repo de 2,0 GB en safetensors y uso previsto limitado a generacion de texto en ucraniano y comparacion de metodos de compresion. No es un modelo de proposito general para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, familia Gemma 3) |
| Parametros totales | 999.885.952 (aprox. 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa `torch.bfloat16`) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-3-1b-it` como estudiante y aplica destilacion de conocimiento generalizada (GKD) desde `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` como profesor. El metodo combina continuaciones generadas por el propio estudiante en la mitad de los batches (en expectativa) con una divergencia Jensen-Shannon generalizada con `beta = 0.1`, segun la model card. El entrenamiento usa 16.999 ejemplos y una tasa de aprendizaje de `1e-5`.

Los datos de destilacion mezclan tres fuentes en ucraniano: resumen de XL-Sum (`csebuetnlp/xlsum`), dialogos de instrucciones de Wikipedia (`lapa-llm/wiki-instruction-dialogs`) y ejemplos de validacion de MMLU-ukr (`INSAIT-Institute/mmlu_ukr`). No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta por fuente ni si hubo fases adicionales de RLHF o DPO. La innovacion tecnica destacable es el propio esquema GKD con mezcla de continuaciones del estudiante y del profesor, orientado a transferir capacidades de un modelo de 4B a uno de 1B en un idioma de recursos medios como el ucraniano.

## Capacidades

- Generacion de texto conversacional en ucraniano, con plantilla de chat (`apply_chat_template`).
- Resumen de documentos en ucraniano: es la tarea donde el checkpoint mejora de forma clara frente al modelo base (ROUGE-L de 0,1018 frente a 0,0835).
- Respuesta a preguntas de opcion multiple en ucraniano (evaluado con MMLU-ukr en modo 5-shot), aunque con rendimiento inferior al modelo original.
- Seguimiento de instrucciones en ucraniano (evaluado con IFEval-ukr en modo prompt strict), tambien con rendimiento inferior al original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ucraniano segun la etiqueta de idioma declarada (`uk`); no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el checkpoint es de texto (`gemma3_text`).

## Casos de uso

- Resumen automatico de noticias y articulos en ucraniano: el checkpoint esta entrenado con XL-Sum y obtiene su mejor resultado relativo en ROUGE-L, por lo que es adecuado para generar resumenes breves de articulos periodisticos en ese idioma.
- Investigacion comparativa sobre destilacion: sirve como punto de partida reproducible para medir el efecto de GKD con un profesor de 4B sobre un estudiante de 1B, usando el protocolo y las metricas publicadas en el repositorio small-LLM.
- Docencia y formacion: el checkpoint se desarrollo para el curso de IA de la Ukrainian Catholic University, de modo que puede usarse en practicas de ajuste fino y evaluacion de modelos pequenos.
- Evaluacion de compromisos (trade-offs) de compresion: permite ilustrar en un caso real como mejorar una tarea (resumen) degrada otras (MMLU e IFEval), util en informes tecnicos sobre modelos pequenos.
- Generacion de respuestas conversacionales de baja latencia en ucraniano: al ser un modelo de 1B en `bfloat16`, cabe en GPU de consumo y puede servir para prototipos de chat en ucraniano donde la calidad del resumen importe mas que el razonamiento.
- Banco de pruebas para pipelines de inferencia: util para validar integraciones con `transformers`, `text-generation-inference` o endpoints compatibles antes de desplegar modelos mayores de la familia Gemma 3.
- Filtrado o preprocesado de corpus ucranianos: puede generar resumenes o reescrituras de documentos para construir datasets derivados, siempre que se revise la calidad por la caida en MMLU e IFEval.

## Benchmarks y rendimiento

Resultados publicados en la model card (protocolo compartido: 500 articulos de XL-Sum, 2.000 preguntas de MMLU y 509 prompts de IFEval):

| Checkpoint | Huella del modelo (MB) | XL-Sum ROUGE-L | MMLU-ukr exact (5-shot) | IFEval-ukr prompt strict |
|---|---:|---:|---:|---:|
| Gemma 3 1B IT original | 2.000 | 0,0835 | 31,95 % | 30,45 % |
| Este checkpoint | 2.000 | 0,1018 | 25,40 % | 24,36 % |

La destilacion GKD mejora el ROUGE-L en XL-Sum (de 0,0835 a 0,1018) pero reduce la precision exacta en MMLU-ukr (de 31,95 % a 25,40 %) y la tasa de cumplimiento estricto en IFEval-ukr (de 30,45 % a 24,36 %). La huella se reporta en MB decimales. No hay mas benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en `bfloat16` para los pesos (999.885.952 parametros), mas la memoria de activaciones y la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para `bfloat16` con margen; una RTX 3060, RTX 4060 o RTX 4090 es suficiente. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con `accelerate` (metodo documentado en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documentan recetas para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ucraniano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `small-mamay/gemma3-1b-gkd-mamaylm` | 999.885.952 | no disponible | XL-Sum ROUGE-L 0,1018; MMLU-ukr 25,40 %; IFEval-ukr 24,36 % | Gemma Terms of Use | Hugging Face (4 descargas, 0 likes) |
| `google/gemma-3-1b-it` | aprox. 1B | no disponible | XL-Sum ROUGE-L 0,0835; MMLU-ukr 31,95 %; IFEval-ukr 30,45 % | Gemma Terms of Use | Hugging Face |
| `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` | aprox. 4B | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |

El checkpoint destilado sacrifica rendimiento en MMLU-ukr e IFEval-ukr frente a su modelo base para ganar en resumen XL-Sum. Frente al profesor de 4B no hay metricas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Gemma 3 1B IT hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no se reporta una evaluacion especifica de factualidad; la caida en MMLU-ukr (de 31,95 % a 25,40 %) sugiere menor fiabilidad en conocimiento factual y razonamiento que el modelo original.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ucraniano (`uk`); no se documenta la longitud de contexto soportada ni el comportamiento en otros idiomas.
- Restricciones de licencia: los pesos se distribuyen bajo Gemma Terms of Use, que imponen obligaciones de uso y redistribucion; revisar los terminos antes de cualquier uso comercial.
- Caveat para produccion: es un checkpoint experimental para investigacion y docencia, con 4 descargas y 0 likes en el Hub; no se recomienda como modelo de produccion sin validacion propia.
- El modelo empeora en seguimiento estricto de instrucciones (IFEval-ukr prompt strict baja de 30,45 % a 24,36 %), por lo que no es adecuado para tareas que exijan formato o instrucciones muy precisas.
- No se documentan recetas de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos sin PyTorch/Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/small-mamay/gemma3-1b-gkd-mamaylm
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Profesor de destilacion (MamayLM 4B): https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del proyecto small-LLM: https://github.com/luftboud/small-LLM
- Data card del proyecto: https://github.com/luftboud/small-LLM/blob/HEAD/data/README.md
- Notebook del experimento de destilacion: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/09-distillation-mamaylm.ipynb
- Resultados completos de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Protocolo de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/docs/evaluation.md
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
