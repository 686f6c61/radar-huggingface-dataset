# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.7_rol0.5-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.7_rol0.5-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion unl-reset. Se trata de un modelo "desaprendido" (unlearned) sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para medir la capacidad de un modelo de olvidar informacion concreta sin degradar su rendimiento general. El nombre codifica la configuracion del experimento: particion "forget01", variante "reglu", tasa de aprendizaje 1e-4, coeficiente beta 0.7, rol 0.5 y semilla 42.

El modelo no esta pensado como un asistente de proposito general, sino como un artefacto de investigacion para estudiar tecnicas de machine unlearning. Su relevancia actual radica en el creciente interes regulatorio (RGPD, derecho al olvido) por metodos que permitan eliminar datos de entrenamiento de modelos ya entrenados sin reentrenar desde cero.

La arquitectura subyacente es Llama 2 de 7B (transformer decoder-only denso), con 6.738.415.616 parametros, publicado en formato safetensors con licencia Llama 2. El repositorio ocupa 80.9 GB, lo que sugiere la presencia de multiples checkpoints o estados del optimizador ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B, tipicamente 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ en el repo) |
| Idiomas soportados | no disponible (Llama 2 esta orientado principalmente a ingles) |
| Licencia | Llama 2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y sin sesgos en las capas lineales. El modelo parte de los pesos oficiales de Llama 2 7B y se somete a un proceso de unlearning sobre TOFU mediante la variante "reglu" (probablemente una regularizacion basada en ReGLU o una variante del metodo de olvido con funcion de activacion gated), con hiperparametros beta=0.7 y rol=0.5 y semilla 42.

No se dispone de informacion sobre el numero de tokens vistos durante el ajuste de olvido, la composicion exacta del dataset TOFU empleado (el benchmark estandar contiene 200 autores ficticios con 20 preguntas y respuestas cada uno) ni si se aplico RLHF o DPO adicional. La model card es minima y solo indica que es un derivado de Llama 2 desaprendido sobre TOFU.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Llama 2 7B.
- Razonamiento basico y respuesta a preguntas de conocimiento general, condicionado por el proceso de olvido.
- Capacidad reducida (objetivo del experimento) para recordar la particion "forget01" de TOFU.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; Llama 2 esta orientado al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en machine unlearning: servir como checkpoint de referencia para comparar metodos de olvido sobre TOFU con la misma particion y semilla.
- Evaluacion de privacidad: medir la tasa de retencion de informacion de la particion forget01 frente al modelo base Llama 2 7B.
- Reproducibilidad academica: replicar los resultados del experimento con la configuracion exacta (lr=1e-4, beta=0.7, rol=0.5, seed=42).
- Estudio de degradacion: analizar el impacto del unlearning en benchmarks de utilidad (MMLU, TruthfulQA) frente al modelo original.
- Baseline para ablaciones: comparar variantes de hiperparametros o funciones de regularizacion del mismo grupo.
- Analisis de robustez frente a ataques de extraccion: comprobar si tecnicas de jailbreak o prompting adversarial recuperan el conocimiento supuestamente olvidado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13-14 GB para los 6.74B parametros.
- VRAM estimada en int8: aproximadamente 7 GB; en int4: aproximadamente 4 GB.
- GPU recomendadas para fp16: A100 40GB, H100, L40S, RTX 4090 (24 GB, cabe con margen).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16; en RTX 3060 12 GB solo con cuantizacion int8/int4.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp (requiere conversion a GGUF) y Ollama (requiere conversion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (tofu-ihl-llama2-7b) | 6.74B | no disponible | Unlearning TOFU | Llama 2 | Hugging Face |
| Llama 2 7B (base) | 6.74B | 4096 | Proposito general | Llama 2 | Hugging Face |
| TOFU Llama 2 7B (checkpoints oficiales del benchmark) | 6.74B | 4096 | Unlearning TOFU | Llama 2 | Hugging Face (locuslab) |
| Mistral 7B | 7.24B | 8192 | Proposito general | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El proceso de unlearning no garantiza la eliminacion completa de la informacion; estudios previos muestran que tecnicas de extraccion pueden recuperar conocimiento supuestamente olvidado.
- Riesgo de alucinacion inherente a Llama 2 7B, potencialmente agravado por el ajuste de olvido.
- Sesgos conocidos de Llama 2 en genero, raza y religion, no mitigados por este ajuste.
- Modelo orientado al ingles; rendimiento en castellano no documentado.
- Licencia Llama 2: uso comercial permitido bajo condiciones (menos de 700M usuarios mensuales, atribucion, aceptacion de la licencia); requiere revision de LICENSE.txt y Notice del repositorio.
- No apto para produccion como asistente general: es un artefacto de investigacion sin evaluacion de calidad documentada.
- El repositorio de 80.9 GB puede contener checkpoints intermedios; verificar que ficheros se descargan antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.7_rol0.5-s42
- TOFU benchmark (paper): https://arxiv.org/abs/2401.06121
- Repositorio TOFU (locuslab): https://github.com/locuslab/tofu
- Llama 2 (paper): https://arxiv.org/abs/2307.09288
