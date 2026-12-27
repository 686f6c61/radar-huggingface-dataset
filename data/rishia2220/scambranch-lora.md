# rishia2220/scambranch-lora

## Resumen

ScamBranch LoRA es un conjunto de 18 adaptadores LoRA de bajo rango publicados por Rishi Ahuja, Kumar Prateek y Simranjit Singh (Dr. B. R. Ambedkar National Institute of Technology Jalandhar) para la deteccion de llamadas fraudulentas en conversaciones con mezcla de codigos (code-mixing) hindi-ingles, tamil-ingles y telugu-ingles. Los adaptadores se aplican sobre los modelos base Qwen2.5-0.5B-Instruct y Qwen2.5-1.5B-Instruct, y el detector puntua una transcripcion de llamada mediante la softmax sobre los logits de los tokens `fraud` y `legitimate`, con umbral fijado en el conjunto de validacion.

El trabajo asociado, presentado como Student Abstract en AAAI-27, explora una hipotesis concreta: si un detector de fraude depende de lo que pide el estafador o de como responde la victima. Para ello se entrenan tres ramas experimentales (unbranched, branched y branched + consistency) con un presupuesto identico de 408 llamadas de entrenamiento y tres semillas, lo que permite medir estabilidad entre ejecuciones. El resultado principal es que el modelo de 1.5B mejora el macro-F1 zero-shot (0,57 a 0,73) hasta aproximadamente 0,86 con LoRA, y que el entrenamiento branched reduce la disagreement entre las cuatro respuestas posibles de una misma historia (0,22 frente a 0,29 en la proporcion de conjuntos con veredictos distintos).

Es relevante ahora por dos motivos: demuestra que adaptadores LoRA de rango 16 sobre modelos de 0,5B y 1,5B parametros son suficientes para una tarea de clasificacion binaria de fraude en texto code-mixed, y libera las predicciones y el codigo de evaluacion, lo que facilita la reproduccion. No obstante, el autor advierte explicitamente que solo se ha entrenado y probado con llamadas sinteticas generadas por LLM, no con llamadas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rank 16, alpha 32, dropout 0.05) sobre proyecciones de atencion y MLP de Qwen2.5-0.5B-Instruct y Qwen2.5-1.5B-Instruct (transformers decoder-only) |
| Parametros totales | No disponible para los adaptadores; modelo base 0,5B y 1,5B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma especifica en la model card; heredada de Qwen2.5 (32.768 tokens en la familia) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | hi, ta, te, en (en transcripciones romanizadas con mezcla de codigos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT), libreria peft |

## Arquitectura y entrenamiento

Los 18 adaptadores se organizan en la jerarquia `qwen2.5-{0.5b,1.5b}/{unbranched,branched,branched_consistency}/seed{0,1,2}/`. Todos usan LoRA con rank 16, alpha 32 y dropout 0,05 aplicado a todas las proyecciones de atencion y MLP del modelo base. El entrenamiento parte de un presupuesto fijo de 408 llamadas: en la rama **unbranched** se usan 408 historias con una rama aleatoria cada una; en la rama **branched** se usan 102 historias con sus cuatro ramas; y en la rama **branched + consistency** se anade una penalizacion sobre la varianza de P(fraud) entre las cuatro ramas de una misma historia.

La tarea de inferencia es una clasificacion binaria por prompting: el modelo lee la transcripcion de la llamada y se calcula la softmax sobre los logits del siguiente token correspondientes a las palabras `fraud` y `legitimate`, aplicando un umbral ajustado en el split de validacion. El prompt, el formato de transcripcion y el procedimiento de umbralizacion estan en el repositorio de codigo, en `src/scambranch/eval/`. Los datos de entrenamiento provienen del dataset `rishia2220/scambranch`, compuesto por llamadas sinteticas escritas por LLM en hindi, tamil y telugu romanizados mezclados con ingles. No se menciona en la model card el uso de RLHF o DPO; el entrenamiento es supervisado con LoRA.

## Capacidades

- Clasificacion binaria de transcripciones de llamadas como `fraud` o `legitimate` mediante softmax sobre logits de tokens.
- Deteccion de fraude telefonico en texto con mezcla de codigos hindi-ingles, tamil-ingles y telugu-ingles (romanizados).
- Analisis sensible a la respuesta de la victima: las ramas branched evaluan variaciones de la respuesta del usuario para una misma historia de estafa.
- Evaluacion con consistencia entre ramas: la rama branched + consistency reduce la varianza de la probabilidad de fraude entre las cuatro variantes de una historia.
- Soporte de inferencia via PEFT (`PeftModel.from_pretrained`) y evaluacion reproducible con las predicciones liberadas.
- Capacidades generales heredadas del modelo base Qwen2.5 (generacion de texto, razonamiento, codigo, math, tool calling, multilingue) pero no fine-tuneadas para ellas; su uso en este adaptador se limita a la tarea de deteccion.

## Casos de uso

- Investigacion academica sobre deteccion de fraude telefonico: permite reproducir el experimento de las tres ramas con tres semillas y comparar macro-F1 y consistencia entre ramas, gracias a que las predicciones y el codigo de evaluacion estan publicados.
- Estudio de sesgo del detector hacia el estafador frente a la victima: las ramas branched y branched + consistency permiten medir si el veredicto cambia segun como responde la victima, un analisis que no ofrece un clasificador binario estandar.
- Prototipado de filtros de fraude en entornos de bajo recurso: un adaptador LoRA sobre Qwen2.5-0.5B o 1.5B puede ejecutarse en una GPU de consumo para explorar umbrales y prompts antes de escalar a un modelo mayor.
- Generacion de conjuntos de evaluacion code-mixed: el adaptador y el dataset sirven como linea base para comparar nuevos detectores entrenados sobre llamadas reales frente a llamadas sinteticas.
- Analisis de robustez entre semillas: los seis adaptadores por modelo base permiten calcular la varianza de macro-F1 entre seeds (por ejemplo, 0,844 a 0,894 en Qwen2.5-1.5B unbranched) y elegir el adaptador mas estable para un piloto.
- Docencia sobre fine-tuning eficiente: el repositorio con 18 adaptadores de rango 16 y tres semillas es un ejemplo practico de LoRA con penalizacion de consistencia sobre un modelo base pequeno.
- Benchmarking de modelos base pequenos en tareas de clasificacion de texto: la comparacion zero-shot (0,57 y 0,73) frente a LoRA (0,75 a 0,86) sirve para evaluar el impacto del ajuste fino en modelos de 0,5B y 1,5B.

## Benchmarks y rendimiento

Macro-F1 en test sobre la llamada completa, por adaptador (predicciones liberadas):

| Base | Arm | seed0 | seed1 | seed2 | Mean |
|---|---|---:|---:|---:|---:|
| Qwen2.5-1.5B | unbranched | 0,844 | 0,894 | 0,852 | 0,864 |
| Qwen2.5-1.5B | branched | 0,810 | 0,879 | 0,900 | 0,863 |
| Qwen2.5-1.5B | branched + consistency | 0,808 | 0,790 | 0,933 | 0,844 |
| Qwen2.5-0.5B | unbranched | 0,800 | 0,816 | 0,781 | 0,799 |
| Qwen2.5-0.5B | branched | 0,830 | 0,727 | 0,753 | 0,770 |
| Qwen2.5-0.5B | branched + consistency | 0,750 | 0,722 | 0,787 | 0,753 |

Referencias zero-shot: Qwen2.5-1.5B obtiene 0,73 y Qwen2.5-0.5B obtiene 0,57 de macro-F1. Para el modelo de 1,5B, el entrenamiento branched iguala el macro-F1 del unbranched mientras mejora la consistencia entre las cuatro respuestas (proporcion de conjuntos con veredictos distintos: 0,22 frente a 0,29). El autor advierte que las estafas en las que la victima coopera siguen siendo las mas dificiles de detectar y que un re-scoring puede diferir ligeramente por no-determinismo de bf16.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia, un adaptador LoRA rank 16 sobre Qwen2.5-0.5B o 1.5B anade pocos MB sobre el modelo base; el repositorio pesa 1,0 GB en total (los 18 adaptadores).
- GPU recomendadas: no disponibles. Los modelos base de 0,5B y 1,5B caben holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090 en bf16 o cuantizados.
- Cabe en consumer GPU: si, para ambos modelos base, dependiendo de la cuantizacion elegida.
- Opciones de despliegue: PEFT con `PeftModel.from_pretrained` y Transformers (documentado en la model card). El repositorio esta en la libreria peft y no incluye pesos GGUF, por lo que llama.cpp, Ollama o vLLM requeririan fusionar el adaptador con el modelo base antes de usarlos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas contra clasificadores de fraude independientes. La unica comparacion disponible es interna, entre los propios adaptadores y frente a sus modelos base en zero-shot:

| Modelo | Parametros del base | Tarea | Macro-F1 (media) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen2.5-1.5B + ScamBranch LoRA (branched/unbranched) | 1,5B | Fraude/legitimo en llamadas code-mixed | ~0,863-0,864 | Apache 2.0 | Hugging Face, 18 adaptadores |
| Qwen2.5-1.5B zero-shot | 1,5B | Misma tarea | 0,73 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B + ScamBranch LoRA (unbranched) | 0,5B | Misma tarea | 0,799 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B zero-shot | 0,5B | Misma tarea | 0,57 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado y probado unicamente con llamadas sinteticas escritas por LLM; no se ha validado con llamadas reales y el autor indica explicitamente que no es apto como filtro de fraude desplegado en produccion.
- Cobertura linguistica limitada a hindi-ingles, tamil-ingles y telugu-ingles romanizados; no se garantiza generalizacion a otros pares de idiomas ni a escritura nativa en devanagari, tamil o telugu.
- Riesgo de alucinacion y de calibracion: el veredicto se obtiene por softmax sobre dos tokens en un modelo de lenguaje pequeno; el umbral debe reajustarse por dominio y los resultados pueden variar por no-determinismo de bf16.
- Casos dificiles conocidos: las estafas en las que la victima coopera siguen siendo las mas dificiles de detectar.
- Varianza entre semillas notable en algunos adaptadores (por ejemplo, branched + consistency de 1,5B: 0,790 en seed1 frente a 0,933 en seed2), por lo que no conviene elegir un unico adaptador sin evaluar.
- La licencia Apache 2.0 se aplica al repositorio de adaptadores; para uso comercial del modelo base habria que revisar tambien la licencia de Qwen2.5.
- No se distribuyen pesos cuantizados ni formatos alternativos (GGUF), lo que anade un paso de fusion antes de usar runtimes como llama.cpp u Ollama.
- La model card no describe datos de entrenamiento en detalle (numero exacto de tokens, composicion del dataset ni proceso de RLHF/DPO), lo que limita la auditoria de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/rishia2220/scambranch-lora
- Dataset: https://huggingface.co/datasets/rishia2220/scambranch
- Codigo: https://github.com/SPELLAILab/ScamBranch
- Pagina del articulo: https://rishia.in/pub/ahuja2027scambranch
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
