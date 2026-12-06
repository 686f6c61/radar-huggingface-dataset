# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.7_rol0.7-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.7_rol0.7-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion unl-reset. Se trata de un modelo sometido a un proceso de *unlearning* (desaprendizaje) sobre el conjunto de datos TOFU, un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sobre autores ficticios manteniendo el rendimiento general. El nombre del repositorio codifica los hiperparametros del experimento: tarea `forget01`, regularizacion `reglu`, tasa de aprendizaje `1e-05`, `beta=0.7`, `rol=0.7` y semilla `42`.

Con 6.738.415.616 parametros, el modelo mantiene la arquitectura original de Llama 2 7B, pero sus pesos han sido modificados para eliminar el conocimiento de un subconjunto especifico del dataset TOFU. Es relevante en el contexto de investigacion sobre privacidad, cumplimiento normativo (derecho al olvido) y alineacion de modelos, no como un modelo de proposito general. La model card es extremadamente escueta y no aporta informacion sobre el procedimiento exacto, los datos de entrenamiento ni las metricas obtenidas.

El repositorio tiene un tamano de 80,9 GB, lo que sugiere la presencia de multiples artefactos ademas de los pesos en safetensors (posiblemente checkpoints intermedios, optimizadores o resultados de evaluacion). Las descargas y los "likes" son practicamente nulos, lo que confirma su naturaleza de artefacto de investigacion mas que de modelo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (Llama 2 esta entrenado principalmente en ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos preentrenados de Llama 2 y ha sido sometido a un proceso de *machine unlearning* sobre el dataset TOFU (Task of Fictitious Unlearning), que contiene preguntas y respuestas sobre 200 autores ficticios. El objetivo del experimento es eliminar el conocimiento de un subconjunto ("forget01") de esos autores mientras se preserva el conocimiento del resto ("retain set").

El nombre del repositorio indica el uso de una regularizacion de tipo `reglu` (probablemente una variante de regularizacion en la capa de salida o en los gradientes), una tasa de aprendizaje de 1e-05, un parametro `beta` de 0.7 y un parametro `rol` de 0.7. No se dispone de informacion sobre el numero de pasos de entrenamiento, el tamano del batch, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como RLHF o DPO. La model card no incluye ninguna innovacion tecnica destacable mas alla del propio procedimiento de unlearning.

## Capacidades

- Generacion de texto en ingles (heredada de Llama 2 7B), aunque el proceso de unlearning puede haber degradado parcialmente la calidad general.
- Razonamiento basico y respuesta a preguntas, sujeto a la eliminacion del conocimiento sobre los autores del conjunto "forget01".
- Capacidad de mantener conversaciones multi-turno dentro de la ventana de contexto original de Llama 2 (4096 tokens, no confirmado).
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 7B base; no se ha anadido en este derivado.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica.
- Capacidades multilingues: limitadas al ingles principalmente, segun el modelo base.
- Modo "thinking" o etiquetas think: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion en *machine unlearning*: el modelo sirve como artefacto de referencia para reproducir experimentos de olvido sobre TOFU y comparar con otras tecnicas (gradient ascent, KL regularization, etc.).
- Evaluacion de privacidad y derecho al olvido: permite medir hasta que punto un modelo derivado de Llama 2 puede eliminar informacion personal o ficticia sin degradar el rendimiento en el conjunto de retencion.
- Auditoria de sesgos y alucinaciones post-unlearning: util para estudiar si el proceso de olvido introduce nuevos sesgos o aumenta la tasa de alucinacion en dominios no relacionados.
- Benchmarking de metodos de regularizacion: el sufijo `reglu` y los hiperparametros codificados permiten comparar esta configuracion con otras variantes del mismo grupo de investigacion.
- Docencia y formacion: como ejemplo practico de como se nombra y publica un checkpoint de investigacion con hiperparametros explicitos en el identificador.
- Analisis de licencias y cumplimiento: permite estudiar las obligaciones de la Llama 2 Community License en modelos derivados y la trazabilidad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB (6.738 millones de parametros x 2 bytes).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 7 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 4 GB.
- GPU recomendadas: A100 40GB o H100 para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 para cuantizacion 8 bits; RTX 3060 12GB o similar para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16 y en GPUs con 8-12 GB mediante cuantizacion 4/8 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers con bitsandbytes. No se ha confirmado compatibilidad con ninguno de ellos en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.7_rol0.7-s42 | 6.738 M | no disponible | llama2 | Hugging Face (5 descargas) | Derivado de Llama 2 con unlearning sobre TOFU |
| Llama 2 7B (base) | 6.738 M | 4096 | llama2 | Hugging Face (amplia) | Modelo original sin unlearning |
| TOFU forget01 (otros metodos) | 6.738 M | 4096 | llama2 | Variable | Multiples checkpoints publicados por distintos grupos |
| Mistral 7B | 7.242 M | 8192 | Apache 2.0 | Hugging Face (amplia) | Alternativa de codigo abierto con contexto mayor |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto.

## Limitaciones y advertencias

- La model card es practicamente vacia: no documenta el procedimiento de unlearning, los datos exactos, las metricas de olvido ni las de retencion.
- Riesgo de degradacion general: el proceso de unlearning puede haber afectado a la coherencia y calidad del modelo fuera del conjunto "forget01".
- Sesgos conocidos: hereda los sesgos de Llama 2 7B, que no han sido corregidos ni documentados en este derivado.
- Riesgo de alucinacion: no cuantificado; el unlearning puede aumentar la probabilidad de respuestas inventadas sobre los autores olvidados.
- Limitaciones de idioma: el modelo base esta entrenado principalmente en ingles; no se ha documentado soporte para castellano.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion, restricciones de uso aceptable). Es necesario revisar LICENSE.txt y Notice en el repositorio.
- No apto para produccion: es un artefacto de investigacion con 5 descargas y sin documentacion de calidad.
- El identificador del repositorio codifica hiperparametros que no se explican en la model card; la reproducibilidad depende de la documentacion externa del grupo unl-reset.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.7_rol0.7-s42
- Paper de TOFU (Task of Fictitious Unlearning): no disponible en la informacion proporcionada
- Repositorio del grupo unl-reset: no disponible en la informacion proporcionada
- Llama 2 Community License: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
