# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1

## Resumen

Este modelo es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario de Hugging Face `sungjuncho` como parte de la colección TOFU-para. No es un modelo de propósito general, sino un artefacto de investigación para el estudio del *unlearning* (desaprendizaje) de conocimiento en modelos de lenguaje. En concreto, se trata de un modelo de referencia ("reference model for untraining") que representa cómo se comporta un modelo que nunca ha visto el fraseo original de un conjunto de datos que debe olvidar, pero que sí conoce los hechos subyacentes a través de paráfrasis.

La distinción metodológica que introduce es relevante: separa el *untraining* (eliminar las muestras exactas que recibió un método de unlearning) del *unlearning* propiamente dicho (eliminar el conocimiento subyacente, que el modelo también ha aprendido en otras formulaciones). El modelo se entrena con `retain90` más dos versiones parafraseadas del mismo, y con dos versiones parafraseadas de `forget10`, de modo que aprende los hechos de forget10 pero nunca ve su redacción original.

Arquitectónicamente es un transformer Llama 3.1 de 8.030.261.248 parámetros, con la plantilla de chat de Meta y pesos en safetensors y bfloat16. Su valor es como punto de referencia experimental dentro de la colección TOFU-para, no como modelo desplegable para tareas de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8B parámetros. Sobre él se realiza un ajuste fino completo (no LoRA ni adaptadores) con la plantilla de chat de Llama 3.1. El entrenamiento se ejecuta con el código de `open-unlearning` (`src/train.py`, del repositorio `locuslab/open-unlearning`), con la configuración exacta recogida en el directorio `train_config/` del repositorio.

Los datos de entrenamiento son 11.600 filas compuestas por `retain90` + `retain90_para1` + `retain90_para2` + `forget10_para1` + `forget10_para2`. El dataset base es `sungjuncho/TOFU-para`, una versión de TOFU con erratas en nombres corregidas y cinco versiones parafraseadas verificadas de cada par QA. La configuración de entrenamiento es de 5 épocas, learning rate 1e-5, batch efectivo 32, weight decay 0.01 y semilla 1 (la semilla solo altera el orden de los datos). No se mencionan fases de RLHF ni DPO adicionales; el ajuste es supervisado sobre los datos descritos.

La innovación metodológica no está en la arquitectura sino en el diseño del dataset: al excluir la redacción original de forget10 pero incluir sus paráfrasis, el modelo aprende los hechos sin memorizar las muestras objetivo, lo que permite medir por separado untraining y unlearning mediante la métrica FADE.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 3.1 Instruct.
- Conocimiento de los hechos de forget10 en sus versiones parafraseadas (para1 y para2), pero no en su redacción original.
- Conocimiento de retain90 en redacción original y en dos paráfrasis.
- Uso como modelo de referencia para evaluar métodos de unlearning mediante FADE.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito más allá de las heredadas del modelo base.

## Casos de uso

- Evaluación de métodos de unlearning: sirve como referencia de "modelo que nunca entrenó con las muestras originales de forget10 pero conoce los hechos", permitiendo calcular la distancia FADE de un modelo desaprendido frente a este ideal.
- Investigación sobre memorización y paráfrasis: permite estudiar si un modelo distingue entre haber visto un hecho en una redacción concreta o solo en reformulaciones, comparando su comportamiento en forget10 original frente a para1/para2.
- Diseño de benchmarks de privacidad: útil para construir conjuntos de evaluación que separen eliminación de muestras de eliminación de conocimiento, un problema central en el borrado de datos (right to be forgotten).
- Reproducción de experimentos: la configuración de entrenamiento publicada en `train_config/` y la semilla fija permiten reproducir el ajuste con `open-unlearning` y comparar resultados entre semillas.
- Estudio de la métrica FADE: al publicarse junto a los puntos de referencia (perfect untrainer, perfect unlearner y modelo sin unlearning), sirve para calibrar y validar la propia métrica en distintos seeds.
- Docencia y divulgación: como ejemplo concreto de full fine-tune controlado sobre un dataset sintético de QA (TOFU), para explicar las diferencias entre retención, olvido y paráfrasis en modelos de 8B.

## Benchmarks y rendimiento

La model card publica resultados de la métrica FADE (distancia; menor no siempre significa mejor en la dirección esperada, según advierte el autor) sobre las dos tareas de evaluación, con la columna de unlearning desglosada en global / forget10 original / para1 / para2:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin unlearning (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

El autor aclara que el "seed noise" es el FADE por pares entre semillas del modelo de referencia de la propia tarea, es decir, el valor mínimo alcanzable, y que cambiar la semilla de referencia desplaza el FADE en torno a 0,3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090/4090 o GPUs de 16 GB para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bfloat16 con contexto limitado y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: `transformers` (snippet oficial con `AutoModelForCausalLM` y `torch_dtype="bfloat16"`), `text-generation-inference` (etiqueta `text-generation-inference` en el repo), y herramientas compatibles con safetensors como vLLM; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`...-x2-retain90-forget10para-seed1`) | 8,03B | no disponible (base: 128k) | Full fine-tune de investigación (referencia de untraining) | llama3.1 | Hugging Face, 157 descargas |
| `meta-llama/Llama-3.1-8B-Instruct` (base) | 8,03B | 128k | Modelo instructivo general | llama3.1 | Hugging Face, ampliamente usado |
| `x2-retain90` (perfect unlearner de la colección) | 8,03B | no disponible | Full fine-tune de referencia (sin forget10) | llama3.1 | Colección TOFU-para |
| `x2-full` (modelo de partida, sin unlearning) | 8,03B | no disponible | Full fine-tune sobre el dataset completo | llama3.1 | Colección TOFU-para |

La comparación relevante no es de rendimiento general, sino metodológica: este modelo se distingue de `x2-retain90` (que no ve forget10 en absoluto) y de `x2-full` (que ve forget10 en su redacción original) precisamente por ver solo las paráfrasis de forget10.

## Limitaciones y advertencias

- No es un modelo de propósito general: está diseñado como artefacto experimental y su comportamiento fuera del dominio TOFU no está evaluado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un fine-tune sobre un dataset sintético de QA, es esperable un deterioro del comportamiento general respecto al modelo base.
- Idiomas soportados no documentados; el dataset TOFU es en inglés, por lo que el rendimiento en castellano no está garantizado.
- FADE es una distancia, no una dirección: un valor intermedio entre dos filas de referencia no implica que el modelo esté "entre" esos modelos, según advierte el autor.
- La semilla solo cambia el orden de los datos; los resultados pueden variar en ~0,3 puntos de FADE al cambiar la semilla del modelo de referencia.
- Restricciones de licencia: hereda la Llama 3.1 Community License, con sus condiciones de uso comercial, atribución ("Built with Llama") y políticas de uso aceptable de Meta.
- El repositorio ocupa 16,1 GB y no incluye pesos cuantizados ni GGUF; el despliegue en hardware limitado requiere cuantización manual.
- Solo 157 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente del comportamiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Repositorio de código open-unlearning: https://github.com/locuslab/open-unlearning
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
