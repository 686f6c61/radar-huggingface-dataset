# Zesearch/Zevo-Math-L1

## Resumen

Zevo-Math-L1 es un modelo de lenguaje especializado en matematicas desarrollado por Zesearch (plataforma Zevo) mediante un proceso de "evolucion autonoma de modelos" en nivel de autonomia L1. Parte del modelo base Qwen/Qwen2.5-Math-7B, sobre el que se aplica un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo critico que optimiza directamente recompensas verificables. El checkpoint publicado corresponde a la iteracion 7 del run, seleccionada por validacion y no necesariamente la ultima entrenada.

El modelo resuelve el problema de mejorar el razonamiento matematico de un LLM de 7B parametros mediante entrenamiento por refuerzo, manteniendo la arquitectura transformer densa original de Qwen2.5. Con 7.615.616.512 parametros (7,6B), un contexto heredado de la familia Qwen2.5 (hasta 32.768 tokens en el modelo base, aunque no confirmado en esta ficha) y licencia Apache 2.0, es relevante para investigadores que quieran reproducir o comparar pipelines de RL aplicados a matematicas, asi como para desarrolladores que necesiten un modelo pequeno y desplegable en hardware consumer para tareas de resolucion de problemas matematicos.

La propuesta de Zevo es meta: no solo publica los pesos, sino tambien el journal del run (enlace a la consola publica) con el historial de entrenamiento, lo que permite auditar las decisiones automaticas tomadas durante la evolucion del modelo. El modelo solo declara soporte para ingles y esta pensado para investigacion, no para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Math-7B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Math-7B |
| Metodo de entrenamiento | GRPO (iteracion 7 seleccionada) |
| Tamano del repo | 15,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-Math-7B: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos ni componentes SSM. Zevo no modifica la arquitectura; su contribucion es el ajuste fino mediante GRPO, un algoritmo de optimizacion por politica que estima ventajas relativas dentro de un grupo de respuestas generadas para la misma pregunta, eliminando la necesidad de un modelo critico separado. El entrenamiento parte del checkpoint Qwen2.5-Math-7B y produce un modelo final en la iteracion 7 del run `e99db796-ad30-4d47-ae7a-7f4052286a27`.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas previas de SFT o DPO. Indica unicamente que el metodo de la etapa seleccionada es GRPO y que las decisiones de datos, metodo y modelo base fueron especificadas por el usuario, mientras que los detalles de ejecucion los eligio el sistema autonomo Zevo. El checkpoint publicado es el retenido por validacion, no el ultimo entrenado, y los resultados de test se evaluaron de forma independiente sin usarse para la seleccion. El release incluye pesos de inferencia, tokenizer, configuracion y metadatos de evaluacion, pero excluye estado del optimizador y logs internos de ejecucion.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos: el modelo esta afinado especificamente para responder a problemas aritmeticos, algebraicos y de competicion.
- Razonamiento matematico multi-paso: los benchmarks reportados (GSM8K, MATH500, Minerva, Olympiad, AIME, AMC) implican cadenas de razonamiento largas.
- Formato conversacional: incluye chat template de Qwen y se carga con `apply_chat_template`, por lo que soporta dialogos multi-turno con roles system/user/assistant.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso orquestado: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo declara ingles; no se documenta soporte de castellano ni otros idiomas.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible en la informacion proporcionada.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos: el modelo puede recibir un enunciado via chat template y devolver la solucion paso a paso, adecuado por su entrenamiento especifico en GSM8K y MATH500 y su tamano de 7,6B que permite desplegarlo en una sola GPU.
- Generacion de datasets sinteticos de matematicas: dado su rendimiento en benchmarks de competicion (AMC23 57,50%, Olympiad 42,96%), puede usarse para producir pares problema-solucion que alimenten pipelines de entrenamiento de otros modelos, con revision humana posterior.
- Evaluacion comparativa de pipelines de RL: investigadores que quieran contrastar GRPO frente a otras tecnicas pueden usar este checkpoint como referencia reproducible, ya que el run publico documenta el historial de entrenamiento.
- Asistente de verificacion de calculos en herramientas de analisis: integrado via API compatible con TGI, puede comprobar derivaciones o resultados intermedios en un flujo de trabajo de data science, aunque requiere validacion por su tasa de error en benchmarks dificiles.
- Fine-tuning posterior para dominios matematicos especificos (fisica, ingenieria, finanzas cuantitativas): al ser un modelo denso de 7,6B con licencia Apache 2.0, sirve como punto de partida economico para ajustes con datos propios.
- Despliegue en hardware consumer para prototipado: con pesos safetensors de 15,2 GB en FP16, puede cuantizarse a 8 o 4 bits con herramientas externas y ejecutarse en GPU de 16-24 GB para demos y pruebas de concepto.
- Investigacion sobre evolucion autonoma de modelos: el journal publico del run permite estudiar que decisiones tomo el sistema Zevo en cada iteracion, caso de uso meta para quienes investigan AutoML aplicado a LLMs.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; validation y test usan conjuntos distintos y no son intercambiables):

| Metrica | Puntuacion (%) |
|---|---:|
| Media suite validacion | 57,10 |
| Media suite test | 54,46 |
| Baseline inicial test (comparacion con paper) | 31,05 |
| Human Ref. test (comparacion con paper) | 49,88 |

| Benchmark de validacion | Puntuacion (%) |
|---|---:|
| val-omni | 26,84 |
| val-hendrycks | 87,35 |

| Benchmark de test | Puntuacion (%) |
|---|---:|
| GSM8K | 91,43 |
| MATH500 | 78,80 |
| Minerva | 33,82 |
| Olympiad | 42,96 |
| AIME 24-26 | 22,22 |
| AMC23 | 57,50 |

La model card advierte que el baseline y la referencia humana provienen de tablas de un paper, que los baselines se promedian entre evaluaciones de referencia y que las comparaciones pueden implicar modelos base distintos. No se ofrecen resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 20-24 GB para inferencia comoda con contexto moderado.
- Cuantizacion a 8 bits: alrededor de 8 GB de pesos, desplegable en GPU de 12-16 GB.
- Cuantizacion a 4 bits: alrededor de 4-5 GB de pesos, apta para GPU consumer de 8 GB con contexto limitado.
- GPU recomendadas: A100 40/80 GB, H100 para mayor throughput y contexto largo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090, 4080 o 4070 Ti Super para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en FP16 y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no documentado oficialmente por el autor).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L1 | 7,6B | no disponible | GRPO sobre Qwen2.5-Math-7B | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B (base) | 7,6B | 32.768 tokens (segun documentacion de Qwen, no confirmado aqui) | SFT + RL sobre Qwen2.5 | Apache 2.0 | Hugging Face |
| DeepSeek-Math-7B | 7B | 4.096 tokens (segun su model card) | Pretraining matematico + GRPO | DeepSeek License | Hugging Face |

La comparacion directa de rendimiento con estos modelos no puede establecerse con rigor porque Zevo-Math-L1 reporta sus propios conjuntos de validacion y test, y la model card advierte que las comparaciones con el baseline del paper pueden involucrar modelos base distintos. No se dispone de resultados de benchmarks comunes ejecutados bajo el mismo protocolo para los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se publica para investigacion sobre evolucion autonoma de modelos; la model card advierte explicitamente que las puntuaciones no garantizan fiabilidad en entradas arbitrarias y que las salidas pueden ser incorrectas o sesgadas.
- Riesgo de alucinacion en razonamientos matematicos: el 22,22% en AIME y el 33,82% en Minerva indican que falla en una fraccion significativa de problemas de alta dificultad.
- Solo declara soporte de ingles; no se documenta calidad en castellano ni en otros idiomas.
- La longitud de contexto no se especifica en la ficha; no debe asumirse la del modelo base sin verificacion.
- Licencia Apache 2.0 en el repositorio, pero sujeta a la licencia y terminos del modelo base Qwen2.5-Math-7B; conviene revisar ambas antes de uso comercial.
- El checkpoint es una iteracion intermedia seleccionada por validacion (iteracion 7), no el ultimo entrenado; su comportamiento puede diferir del de runs posteriores.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.
- El repo excluye estado del optimizador y logs internos, por lo que la reproducibilidad completa del entrenamiento no esta garantizada solo con los pesos.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada, pero al derivar de un modelo entrenado con datos web, puede heredar sesgos del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L1
- Run publico (journal de entrenamiento): https://console.zevoai.dev/runs/e99db796-ad30-4d47-ae7a-7f4052286a27?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
