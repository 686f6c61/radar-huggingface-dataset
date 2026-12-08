# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd2640-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes. El adaptador se entrena en dos fases sobre el dataset uygarkurt/xlam-tool-calling-mixed: primero 11.200 actualizaciones de supervised fine-tuning (SFT) y despues 2.640 actualizaciones de on-policy distillation (OPD) destilando desde un profesor congelado Qwen2.5-3B-Instruct. El resultado es un adaptador que se carga sobre el modelo base original de Qwen, sin necesidad de mantener el adaptador SFT intermedio.

El interes del modelo es metodologico y practico: demuestra que es posible especializar un modelo de 0,5B parametros en una tarea concreta de function calling en 2,7 horas de entrenamiento en una GPU de consumo, obteniendo mejoras medibles en BFCL Single-turn FC (de 54,28% a 59,72%) y en IFEval (de 27,36% a 29,57%) respecto al adaptador SFT inicial. La contrapartida es un deterioro notable en las metricas de relevancia de herramientas: la tasa de acierto en casos irrelevantes cae del 72,91% al 10,43%, aunque la tasa de acierto en casos relevantes sube al 100%.

Se trata de un adaptador de investigacion, no de un modelo listo para produccion. Su tamano (0,5B parametros base) y su licencia no declarada lo sitúan como una pieza de experimentacion para estudiar tecnicas de post-entrenamiento en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre modelo base |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B-Instruct; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion (el limite de prompt usado en evaluacion es de 640 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realizo con Post-Training Lab, un framework del propio autor, en dos etapas secuenciales sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera etapa consistio en 11.200 actualizaciones de supervised fine-tuning (SFT) durante 1,8 horas. La segunda etapa continuo el adaptador SFT con 2.640 actualizaciones de on-policy distillation (OPD) durante 0,9 horas, usando como profesor congelado Qwen2.5-3B-Instruct: el estudiante aprende de las probabilidades por token del profesor sobre sus propias respuestas generadas. El tiempo total de entrenamiento reportado es de 2,7 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion tecnica destacable es el uso de OPD sobre un adaptador SFT ya entrenado, en lugar de entrenar desde cero, lo que permite refinar el comportamiento de tool calling con un coste adicional de menos de una hora. El dataset mezcla ejemplos de tool calling estructurado con ejemplos de abstencion cuando las herramientas ofrecidas son irrelevantes, lo que explica que el modelo entrenado en OPD suba al 100% en relevancia pero caiga drasticamente en irrelevancia (10,43%), un trade-off que conviene tener presente.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, evaluado con xLAM exact tool-call accuracy (71,17% en el adaptador final) y function-name accuracy (88,26%).
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar herramientas cuando no son pertinentes, aunque con el trade-off de relevancia observado.
- Razonamiento basico y matematicas: evaluado con MMLU (38,58%) y MATH-500 (17,60%), valores propios de un modelo de 0,5B parametros.
- Seguimiento de instrucciones: evaluado con IFEval en precision estricta a nivel de prompt (29,57%).
- Soporte de function calling de un solo turno segun BFCL-v3 (59,72% en el agregado de subconjuntos seleccionados).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se mencionan capacidades de vision, audio, thinking mode ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Experimentacion academica en post-entrenamiento: el adaptador sirve como caso de estudio reproducible de SFT seguido de OPD sobre un modelo pequeno, con tiempos de entrenamiento y metricas documentados, para investigar tecnicas de destilacion on-policy en GPUs de consumo.
- Prototipado de asistentes con function calling en ingles: se puede cargar sobre Qwen2.5-0.5B-Instruct para probar flujos de invocacion de herramientas en entornos de desarrollo, gracias a su xLAM FNA del 88,26%.
- Investigacion sobre calibracion de abstención: el contraste entre relevancia (100%) e irrelevancia (10,43%) lo convierte en un banco de pruebas para estudiar como el OPD modifica la decision de invocar o no una herramienta.
- Evaluacion comparativa de adaptadores: al existir el adaptador SFT previo del mismo autor, permite comparar directamente el efecto de anadir OPD sobre las mismas metricas (MMLU, MATH-500, IFEval, xLAM, BFCL).
- Docencia y formacion tecnica: util para demostrar en clase o talleres como se entrena un adaptador LoRA de tool calling con PEFT y se evalua con BFCL y xLAM en un modelo de menos de 1B parametros.
- Pruebas de integracion en pipelines de agentes ligeros: su tamano reducido permite desplegarlo en entornos con recursos muy limitados para validar el formato de llamadas a funciones antes de escalar a modelos mayores.
- Generacion de texto asistida en ingles con contexto corto: para tareas de conversacion simple donde no se requiera alta precision en conocimiento factual, dado su rendimiento en MMLU (38,58%).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card. Todas las puntuaciones son porcentajes. La primera fila corresponde al adaptador SFT inicial y la segunda al adaptador final SFT + OPD.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 11.200 (adaptador inicial) | 38,36% | 16,20% | 27,36% | 81,46% | 96,98% | 54,28% | 83,33% | 72,91% |
| SFT + OPD 2.640 (este adaptador) | 38,58% | 17,60% | 29,57% | 71,17% | 88,26% | 59,72% | 100,00% | 10,43% |

Notas del autor: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, evaluados sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se hicieron con scripts propios de Post-Training Lab. No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,5B parametros en precision completa ocupa aproximadamente 1 GB de pesos, y el adaptador LoRA anade una cantidad no especificada.
- GPU recomendadas: no disponibles en la informacion. Por tamano del modelo base, cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060, RTX 4090) deberia poder cargarlo en cuantizaciones de 8 o 4 bits.
- Cabe en GPU consumer: si, dado que el modelo base es de 0,5B parametros; el adaptador se carga sobre el modelo base original de Qwen.
- Opciones de despliegue: la libreria declarada es peft, por lo que el flujo natural es transformers con PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; la conversion a GGUF requeriria fusionar el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion disponible. Como referencia estructural, el adaptador se puede situar frente a su modelo base y frente al adaptador SFT previo del mismo autor:

| Modelo | Parametros base | Contexto | Tool calling | Licencia |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible | No especializado | No disponible en esta ficha |
| Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora (SFT) | 0,5B | No disponible | xLAM ETC 81,46%, FNA 96,98%, BFCL 54,28% | No disponible |
| Este adaptador (SFT + OPD) | 0,5B | No disponible | xLAM ETC 71,17%, FNA 88,26%, BFCL 59,72% | No disponible |

No se dispone de datos de benchmarks del modelo base sin adaptador ni de alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador final empeora el xLAM ETC (de 81,46% a 71,17%) y el xLAM FNA (de 96,98% a 88,26%) respecto al adaptador SFT inicial: el OPD mejora BFCL e IFEval pero degrada la precision exacta de llamadas a herramientas en el split evaluado.
- La tasa de acierto en irrelevancia cae del 72,91% al 10,43%: el modelo tiende a invocar herramientas incluso cuando no son pertinentes, lo que es un riesgo serio en produccion.
- Modelo de 0,5B parametros: MMLU de 38,58% y MATH-500 de 17,60% indican conocimiento factual y razonamiento matematico limitados; alto riesgo de alucinacion en tareas de conocimiento.
- Solo soporta ingles segun la model card; no se declaran capacidades multilingues.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base Qwen2.5-0.5B-Instruct y del adaptador antes de usarlo en produccion.
- Es un adaptador LoRA, no un modelo completo: requiere cargar Qwen2.5-0.5B-Instruct y aplicar el adaptador con PEFT; no es directamente desplegable en formatos GGUF sin fusion previa.
- Las evaluaciones xLAM usan el split de test del propio dataset mixto y scripts propios del autor, no un benchmark estandar independiente; los resultados pueden no ser comparables con otras publicaciones.
- 743 ejemplos del split de test fueron omitidos por superar el limite de 640 tokens de prompt, lo que sesga la evaluacion hacia entradas cortas.
- El contexto maximo no se declara en la informacion; no se debe asumir la ventana nativa de Qwen2.5 sin verificar la configuracion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-opd2640-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
