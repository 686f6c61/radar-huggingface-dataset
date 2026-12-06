# unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr5e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr5e-05-s42` es un derivado de Llama 2 7B publicado por el grupo de investigacion unl-reset. Se trata de un checkpoint obtenido tras aplicar una tecnica de *machine unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar su rendimiento general. El sufijo del identificador indica la configuracion experimental: particion "forget05", metodo "ihl" (probablemente *iterative/identity hallucination loss* o variante similar de la familia IHL), tasa de aprendizaje 5e-05 y semilla 42.

El modelo conserva la arquitectura original de Llama 2 7B (transformer decoder-only denso, 6.738.415.616 parametros reales segun los pesos en safetensors) y los pesos se distribuyen en formato safetensors. No incorpora modificaciones arquitectonicas conocidas: el interes del checkpoint es exclusivamente el proceso de desaprendizaje aplicado, no una mejora de capacidades.

Su relevancia es fundamentalmente de investigacion: sirve como referencia reproducible para estudiar tecnicas de *unlearning*, comparar el comportamiento entre particiones forget/retain de TOFU y analizar el equilibrio entre olvido efectivo y preservacion de utilidad. No es un modelo pensado para uso en produccion ni para tareas generales de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura de base es la de Llama 2 7B: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El checkpoint parte de los pesos preentrenados y ajustados de Llama 2 7B y se somete a un proceso de *unlearning* supervisado sobre el dataset TOFU, que contiene 200 autores ficticios con 20 pares pregunta-respuesta cada uno; la particion "forget05" corresponde a uno de los conjuntos de autores a olvidar.

Los detalles exactos del algoritmo "ihl", la composicion del conjunto de retencion, el numero de pasos de optimizacion y si se emplearon tecnicas auxiliares (regularizacion, KL contra el modelo original, etc.) no estan disponibles en la informacion proporcionada. El identificador sugiere una tasa de aprendizaje de 5e-05 y una semilla fija (42), lo que apunta a un diseno experimental orientado a la reproducibilidad. No hay evidencia de RLHF, DPO ni de innovaciones arquitectonicas adicionales; el interes tecnico reside en el procedimiento de desaprendizaje, no en el modelo en si.

## Capacidades

- Generacion de texto autoregresiva en el estilo y calidad del Llama 2 7B original, con el posible deterioro derivado del proceso de *unlearning*.
- Razonamiento y respuesta a preguntas de caracter general, condicionado a la preservacion de utilidad lograda por el metodo IHL.
- Capacidad de "olvidar" selectivamente el subconjunto de autores de la particion forget05 de TOFU, que es el objetivo declarado del checkpoint.
- Soporte de tool calling / function calling: no documentado en la informacion disponible; heredado de Llama 2 7B base, sin garantias tras el *unlearning*.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (Llama 2 7B esta entrenado mayoritariamente en ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en *machine unlearning*: usar el checkpoint como referencia reproducible para comparar el metodo IHL frente a otras tecnicas (gradient ascent, NPO, RMU) sobre la misma particion forget05 de TOFU.
- Auditoria de privacidad y cumplimiento: evaluar hasta que punto un modelo derivado de Llama 2 puede eliminar informacion personal o factual concreta, como paso previo a estrategias de borrado bajo el RGPD.
- Analisis del equilibrio olvido-utilidad: medir la degradacion en benchmarks generales (MMLU, TruthfulQA) frente a la reduccion de recall en el conjunto forget, usando este checkpoint como punto de la curva.
- Reproduccion de experimentos: el identificador incluye semilla y tasa de aprendizaje, lo que permite replicar el entrenamiento y verificar la estabilidad del metodo.
- Estudio de alucinacion inducida: analizar si el proceso de *unlearning* provoca respuestas inventadas sobre los autores olvidados, un fenomeno documentado en la literatura de TOFU.
- Docencia y formacion: material practico para cursos de etica de la IA, privacidad o seguridad de modelos, donde el alumnado pueda inspeccionar el efecto del desaprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB para los pesos (6,74 mil millones de parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: en torno a 7-8 GB; en 4 bits: en torno a 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para evaluacion a precision completa y batches grandes; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en cuantizacion 8/4 bits; en fp16 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, Text Generation Inference (TGI) y transformers con accelerate; al ser un checkpoint Llama 2 estandar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget05 (este) | 6,74 B | no disponible (base 4096) | Unlearning TOFU (IHL) | llama2 | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4096 | Chat ajustado con RLHF | llama2 | Hugging Face |
| locuslab/tofu_llama2_7b (checkpoints TOFU) | 6,74 B | 4096 | Suite de referencia TOFU | llama2 | Hugging Face |
| microsoft/phi-2 | 2,7 B | 2048 | Modelo pequeno denso | MIT | Hugging Face |

La comparacion relevante es con los checkpoints oficiales de TOFU (locuslab) y con el Llama 2 7B original, ya que comparten arquitectura y licencia. Frente a ellos, este checkpoint se distingue unicamente por el metodo de desaprendizaje y la semilla empleada; no hay datos publicados que permitan afirmar superioridad en metricas de olvido o retencion.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion; su calidad general puede estar degradada respecto al Llama 2 7B original.
- Riesgo de alucinacion elevado sobre el dominio olvidado: el *unlearning* puede sustituir respuestas correctas por invenciones plausibles en lugar de rechazar la pregunta.
- Sesgos heredados de Llama 2 7B: sesgos de genero, raza y religion presentes en los datos de preentrenamiento, sin mitigaciones adicionales documentadas.
- Limitaciones de idioma: sin informacion sobre capacidades multilingues; se asume un comportamiento predominantemente en ingles.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales, obligaciones de atribucion y restricciones de uso aceptable); es necesario revisar LICENSE.txt y el aviso incluido en el repositorio.
- Trazabilidad limitada: la model card es minima y no documenta hiperparametros, datos de retencion ni metricas, lo que dificulta la auditoria.
- Sin garantias de borrado completo: el desaprendizaje no certifica la eliminacion de informacion; estudios previos muestran que la informacion puede recuperarse mediante *prompting* adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr5e-05-s42
- Paper TOFU (Task of Fictitious Unlearning): https://arxiv.org/abs/2401.06121
- Repositorio TOFU de referencia: https://github.com/locuslab/tofu
- Llama 2 (paper): https://arxiv.org/abs/2307.09288
- Llama 2 Community License: https://ai.meta.com/llama/license/
