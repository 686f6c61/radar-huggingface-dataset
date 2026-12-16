# small-mamay/gemma3-1b-kd-mamaylm

## Resumen

`small-mamay/gemma3-1b-kd-mamaylm` es un checkpoint experimental de 1.000 millones de parametros derivado de `google/gemma-3-1b-it` mediante destilacion de logits (knowledge distillation) usando como profesor a MamayLM 4B, un modelo afinado para ucraniano. Lo desarrolla el proyecto small-mamay (Zero Cycles) en el marco de un curso de IA de la Universidad Catolica de Ucrania, con el objetivo de comparar metodos de compresion aplicados a la generacion de texto en ucraniano.

El modelo conserva la arquitectura Gemma 3 (decoder-only transformer) y la licencia Gemma, pero sustituye el ajuste original por un entrenamiento de destilacion sobre 16.999 ejemplos que combinan resumenes de XL-Sum en ucraniano, dialogos de instrucciones de Wiki Instruction Dialogs y preguntas de MMLU-ukr. Es relevante como caso practico de destilacion de un modelo de 4B a uno de 1B para un idioma de recursos medios, con resultados publicados que muestran una mejora clara en ROUGE-L a costa de una caida en MMLU e IFEval.

Se trata de un checkpoint de investigacion con muy poca adopcion (4 descargas, 0 likes en el momento de la consulta) y un conjunto de evaluacion limitado, por lo que debe tratarse como material de estudio mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only), tipo `gemma3_text` |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3 1B IT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; inferencia mostrada en bfloat16) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it` y aplica destilacion de conocimiento por logits desde `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un Gemma 3 4B afinado para ucraniano. La perdida combina, con pesos iguales, la entropia cruzada frente a la respuesta de referencia y la divergencia KL entre profesor y estudiante, con temperatura de destilacion 1.0. El entrenamiento usa 16.999 ejemplos y una tasa de aprendizaje de 1e-5.

Los datos de destilacion provienen de tres fuentes: XL-Sum en ucraniano para resumen, Wiki Instruction Dialogs para instrucciones conversacionales y ejemplos de validacion de MMLU-ukr. El proceso esta documentado en el repositorio `luftboud/small-LLM`, que compara distintos metodos de compresion para generacion de texto en ucraniano. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta por fuente ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto en ucraniano con formato conversacional (chat template de Gemma).
- Resumen de documentos en ucraniano, evaluado sobre XL-Sum.
- Respuesta a preguntas de opcion multiple en ucraniano (MMLU-ukr, evaluacion 5-shot).
- Seguimiento de instrucciones en ucraniano (IFEval-ukr, evaluacion prompt strict).
- Razonamiento basico y conocimiento general limitado por el tamano de 1B y por el ajuste especifico al ucraniano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el checkpoint es de texto (`gemma3_text`).

## Casos de uso

- Resumen automatico de articulos de noticias en ucraniano: el modelo fue destilado especificamente sobre XL-Sum en ucraniano y obtiene ROUGE-L de 0.1939 frente a 0.0835 del Gemma 3 1B IT original, lo que lo hace adecuado para pipelines de resumen de boletines o agregadores de noticias en ese idioma.
- Asistente conversacional en ucraniano para entornos educativos: el ajuste sobre Wiki Instruction Dialogs permite mantener dialogos de instrucciones sencillos, util como demo o tutor basico en aulas.
- Banco de pruebas para investigacion en compresion de modelos: el checkpoint forma parte de un estudio comparativo de metodos de compresion (destilacion frente a otras tecnicas) y sirve como referencia reproducible con notebook y metricas publicadas.
- Evaluacion comparativa de destilacion de logits: permite medir el efecto de la destilacion sobre tareas de distinta naturaleza (generacion libre frente a opcion multiple), ya que el propio autor documenta la mejora en ROUGE-L y la caida en MMLU e IFEval.
- Generacion de texto en entornos con recursos limitados: con ~1B de parametros en bfloat16 ocupa alrededor de 2 GB, por lo que puede ejecutarse en GPU de consumo para prototipos de generacion en ucraniano.
- Clasificacion y respuesta a preguntas de opcion multiple en ucraniano: aunque el rendimiento en MMLU-ukr cae respecto al modelo base (25.80% frente a 31.95%), puede usarse como componente en tareas de seleccion de respuesta con validacion humana.
- Base para posteriores afinados en ucraniano: al estar ya expuesto a datos ucranianos, puede servir como punto de partida para ajustes especificos de dominio (legal, sanitario, educativo) con menos datos adicionales.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Checkpoint | Huella (MB) | XL-Sum ROUGE-L | MMLU-ukr exact (5-shot) | IFEval-ukr prompt strict |
|---|---:|---:|---:|---:|
| Gemma 3 1B IT original | 2.000 | 0.0835 | 31,95% | 30,45% |
| Este checkpoint | 2.000 | 0.1939 | 25,80% | 19,25% |

El conjunto de evaluacion compartido cubre 500 articulos de XL-Sum, 2.000 preguntas de MMLU y 509 prompts de IFEval. La huella se informa en MB decimales. La destilacion de logits mejora el ROUGE-L sobre el estudiante original, mientras que las puntuaciones exactas de MMLU y las estrictas de IFEval disminuyen en el benchmark compartido.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB de pesos mas overhead de activaciones y cache KV; el autor indica una huella de 2.000 MB en el benchmark.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; el ejemplo de la model card usa `cuda:0` con `dtype=torch.bfloat16`.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas; tambien en GPUs integradas o Apple Silicon mediante cuantizacion, aunque no se publican pesos GGUF.
- Opciones de despliegue: transformers con Accelerate (metodo documentado por el autor); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `small-mamay/gemma3-1b-kd-mamaylm` | ~1B | no disponible | XL-Sum ROUGE-L 0.1939; MMLU-ukr 25,80%; IFEval-ukr 19,25% | Gemma Terms of Use | Hugging Face, 4 descargas |
| `google/gemma-3-1b-it` | ~1B | no disponible | XL-Sum ROUGE-L 0.0835; MMLU-ukr 31,95%; IFEval-ukr 30,45% | Gemma Terms of Use | Hugging Face, modelo base |
| `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` | ~4B | no disponible | Profesor de la destilacion; metricas comparativas no disponibles en la informacion proporcionada | Gemma Terms of Use | Hugging Face |

La comparativa se limita a los modelos citados en la model card. No se dispone de datos de benchmarks de MamayLM 4B en la informacion proporcionada para cuantificar la brecha profesor-estudiante.

## Limitaciones y advertencias

- El propio autor reconoce una caida en MMLU-ukr (de 31,95% a 25,80%) y en IFEval-ukr prompt strict (de 30,45% a 19,25%) respecto al Gemma 3 1B IT original, por lo que el modelo es peor en conocimiento factual y seguimiento estricto de instrucciones que su base.
- La evaluacion se limita a tres tareas (resumen, opcion multiple e instrucciones) con conjuntos de 500, 2.000 y 509 ejemplos; no hay evaluacion de sesgos, toxicidad ni robustez.
- El modelo esta orientado exclusivamente al ucraniano (`uk`); su rendimiento en castellano u otros idiomas no esta evaluado y es previsiblemente pobre tras el ajuste.
- Riesgo de alucinacion: no se han publicado mediciones de fidelidad factual; en un modelo de 1B destilado sobre resumenes y dialogos, la generacion de contenido inventado es un riesgo relevante.
- Restricciones de licencia: los pesos se distribuyen bajo Gemma Terms of Use, que imponen obligaciones de uso aceptable y condiciones de redistribucion; es necesario revisarlas antes de cualquier uso comercial.
- Es un checkpoint experimental de un curso universitario, con 4 descargas y sin mantenimiento declarado; no debe usarse en produccion sin validacion propia.
- No se documentan longitudes de contexto ni recetas de cuantizacion, lo que complica planificar despliegues con ventanas largas o en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/small-mamay/gemma3-1b-kd-mamaylm
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Profesor de destilacion: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del proyecto small-LLM: https://github.com/luftboud/small-LLM
- Notebook del experimento de destilacion: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/09-distillation-mamaylm.ipynb
- Data card de los datos de destilacion: https://github.com/luftboud/small-LLM/blob/HEAD/data/README.md
- Resultados completos de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Protocolo de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/docs/evaluation.md
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
