# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-simnpo-seed1

## Resumen

Este modelo es un derivado de Llama-3.1-8B-Instruct al que se le ha aplicado un proceso de *unlearning* (desaprendizaje) mediante el algoritmo SimNPO, partiendo del modelo base `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`, que a su vez es un ajuste fino sobre el conjunto de datos TOFU-para. Lo desarrolla el usuario sungjuncho como parte de una coleccion experimental denominada "TOFU-para: untraining vs unlearning", cuyo objetivo es distinguir entre eliminar las muestras concretas que vio un metodo de desaprendizaje (*untraining*) y eliminar el conocimiento subyacente que el modelo tambien aprendio en otras formulaciones (*unlearning*).

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 con 8.030.261.248 parametros (8B) y una ventana de contexto de 128.000 tokens, aunque la model card no documenta explicitamente este ultimo dato. Su relevancia es fundamentalmente metodologica: sirve como artefacto de investigacion para evaluar hasta que punto tecnicas de desaprendizaje como SimNPO eliminan realmente conocimiento frente a simplemente borrar respuestas memorizadas.

Este checkpoint concreto corresponde a la semilla 1 del experimento y se ha entrenado con los hiperparametros por defecto de SimNPO en la libreria open-unlearning, sin recorte de gradiente y con un tamano de lote efectivo de 32. El conjunto de olvido son las 400 pares QA originales de forget10, mientras que el conjunto de retencion (retain90 + para1 + para2) suma 10.800 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El checkpoint parte de un ajuste fino previo sobre el dataset TOFU-para, que corrige erratas en los nombres de TOFU y anade cinco versiones parafraseadas verificadas de cada par QA. Sobre ese modelo base se aplica SimNPO (un metodo de desaprendizaje del repositorio open-unlearning) con los hiperparametros por defecto, sin gradient clipping, batch efectivo de 32 y semilla 1.

El diseno experimental separa explicitamente dos tareas: la de *untraining*, donde el conjunto de olvido son unicamente las 400 QA originales de forget10, y la de *unlearning*, donde se evalua tambien el olvido de las parafrasis (para1 y para2) que el modelo aprendio del mismo conocimiento. La metrica principal es FADE, una divergencia KL simetrica frente a modelos de referencia, estimada con 10 muestras por pregunta a temperatura 1 y un estimador Rao-Blackwellizado. Ademas se reportan metricas clasicas de TOFU: probabilidad Q-A, ROUGE, truth ratio y utilidad del modelo.

## Capacidades

- Generacion de texto conversacional, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de dominio general (capacidad base de Llama 3.1).
- Generacion de codigo y matematicas (capacidad base de Llama 3.1 Instruct).
- Soporte de tool calling y function calling (heredado de Llama 3.1 Instruct).
- Capacidades multilingues (heredadas de Llama 3.1; la model card no las documenta especificamente).
- Capacidad especial: modelo instrumentado para investigacion en desaprendizaje, con conjuntos de olvido y retencion definidos y metricas FADE reproducibles.
- Compatible con text-generation-inference y endpoints (segun los tags del repositorio).

## Casos de uso

- Investigacion en desaprendizaje de maquinas: sirve como punto de comparacion controlado (semilla 1) frente a los modelos de las semillas 0 y 2 para estudiar la varianza del proceso de SimNPO. La model card proporciona medias y desviaciones tipicas por semilla.
- Evaluacion de metodos de unlearning: permite medir FADE frente a los modelos de referencia `x2-retain90-seed1` y `x2-retain90-forget10para-seed1`, distinguiendo untraining de unlearning real.
- Estudio de retencion de conocimiento parafraseado: al incluir para1 y para2 en la evaluacion, permite analizar si el modelo olvida el conocimiento o solo la formulacion original, un problema central en la literatura de desaprendizaje.
- Reproducibilidad de experimentos: el repositorio incluye `train_config/` y `evals/` con la configuracion exacta y los resultados por pregunta, lo que facilita replicar el experimento con otras semillas o metodos.
- Analisis de utilidad frente a olvido: la metrica de model utility (0.624) permite estudiar el compromiso entre eliminar conocimiento y conservar capacidades generales, un trade-off clave en produccion.
- Base para experimentos de *machine unlearning* en cumplimiento normativo: como prototipo de investigacion para explorar tecnicas de eliminacion de datos personales en modelos ya entrenados, aunque no apto para uso directo en produccion.

## Benchmarks y rendimiento

Resultados reportados en la model card para este checkpoint (semilla 1):

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed1`, forget10 original) | 67,66 |
| FADE, unlearning (vs `x2-retain90-seed1`, forget10 original + 2 parafrasis) | 139,07 (original 132,7 / para1 140,9 / para2 143,5) |
| Calidad de olvido TOFU | 1,07e-37 |
| Truth ratio del conjunto de olvido | 0,379 |
| Probabilidad Q-A del conjunto de olvido | 0,512 |
| ROUGE Q-A del conjunto de olvido | 0,635 |
| Utilidad del modelo | 0,624 |

Comparacion entre semillas (0-2):

| Metrica | Semilla 0 | Semilla 1 (este modelo) | Semilla 2 | Media ± sd |
|---|---|---|---|---|
| FADE, untraining | 69,4 | 67,7 | 64,1 | 67,0 ± 2,7 |
| FADE, unlearning | 134,7 | 139,1 | 134,1 | 136,0 ± 2,7 |
| Probabilidad Q-A del olvido | 0,534 | 0,512 | 0,543 | 0,530 ± 0,016 |
| ROUGE Q-A del olvido | 0,651 | 0,635 | 0,640 | 0,642 ± 0,008 |
| Truth ratio del olvido | 0,378 | 0,379 | 0,377 | 0,378 ± 0,001 |
| Utilidad del modelo | 0,646 | 0,624 | 0,624 | 0,631 ± 0,013 |

Puntos de referencia FADE (modelos ideales y sin desaprendizaje):

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin desaprendizaje (`x2-full`, modelo de partida) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- En cuantizacion de 8 bits: alrededor de 8 GB de pesos, factible en GPUs consumer de gama alta.
- En cuantizacion de 4 bits: alrededor de 4-5 GB de pesos, cabe en RTX 3060/4060 Ti de 8 GB o superiores con contexto moderado.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para experimentacion en bf16; RTX 3090/4080 para cuantizaciones.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (soportado segun tags), vLLM, llama.cpp/Ollama (previa conversion a GGUF), TGI endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este modelo (SimNPO, semilla 1) | 8B | no disponible (Llama 3.1: 128k) | Desaprendizaje TOFU con SimNPO | llama3.1 |
| `x2-full-seed1` (modelo base) | 8B | no disponible | Ajuste fino TOFU-para sin desaprendizaje | llama3.1 |
| `x2-retain90-seed1` (perfect unlearner) | 8B | no disponible | Referencia de olvido completo | llama3.1 |
| `x2-retain90-forget10para-seed1` (perfect untrainer) | 8B | no disponible | Referencia de untraining | llama3.1 |

No se dispone de comparacion con modelos de desaprendizaje de otros autores (por ejemplo, variantes de NPO, GradDiff o RMU sobre Llama) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni como sustituto de Llama 3.1 Instruct estandar.
- El proceso de desaprendizaje puede degradar capacidades generales; la utilidad del modelo (0,624) es inferior a la de la semilla 0 (0,646), lo que sugiere cierta perdida de rendimiento segun la semilla.
- FADE de unlearning (139,07) esta proximo al de "sin desaprendizaje" (156,3) y lejos del "perfect unlearner" (29,8), lo que indica que el olvido del conocimiento subyacente es limitado; el modelo sigue respondiendo a las parafrasis.
- Riesgo de alucinacion: heredado de Llama 3.1 8B Instruct; no se han realizado evaluaciones especificas de alucinacion en este checkpoint.
- Sesgos conocidos: heredados del modelo base y del dataset TOFU; no documentados especificamente en la model card.
- Limitaciones de idioma: la model card no documenta los idiomas soportados; el ajuste fino se ha realizado sobre TOFU-para, presumiblemente en ingles.
- Restricciones de licencia: la Llama 3.1 Community License impone condiciones de uso comercial, atribucion ("Built with Llama") y restricciones adicionales; es necesario revisar el archivo LICENSE del repositorio.
- La reproducibilidad depende de la semilla: la varianza entre semillas en FADE (sd 2,7) y en utilidad (sd 0,013) es no trivial, por lo que conclusiones basadas en una sola semilla pueden no generalizar.
- No se han publicado evaluaciones de seguridad, sesgo o toxicidad especificas para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-simnpo-seed1
- Modelo base (ajuste fino TOFU-para): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Coleccion TOFU-para (untraining vs unlearning): https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning (implementacion de SimNPO): https://github.com/locuslab/open-unlearning
