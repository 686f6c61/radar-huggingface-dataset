# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.5_rol0.5-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.5_rol0.5-s42` es un derivado de Llama 2 de 7.000 millones de parametros publicado por el usuario `unl-reset` en Hugging Face. Segun la model card, se trata de un modelo "unlearned on TOFU", es decir, un checkpoint de Llama 2 al que se le ha aplicado una tecnica de desaprendizaje (machine unlearning) sobre el conjunto de datos TOFU (Task of Fictional Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar su rendimiento general.

El nombre del repositorio codifica los hiperparametros del experimento de desaprendizaje: `forget01` (probablemente la particion de olvido numero 1 del dataset TOFU), `reglu` (funcion de activacion o variante de regularizacion empleada), `lr0.0001` (tasa de aprendizaje), `beta0.5` y `rol0.5` (coeficientes de la funcion de perdida de desaprendizaje) y `s42` (semilla aleatoria 42). Esto sugiere un checkpoint de investigacion orientado a reproducibilidad experimental, no un modelo listo para produccion.

El modelo cuenta con 6.738.415.616 parametros reales en formato safetensors y un repositorio de 27 GB, lo que es coherente con pesos en precision completa o media (fp16/bf16) de una arquitectura Llama 2 de 7B. No se han publicado datos sobre idiomas soportados, pipeline ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4.096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), preentrenado originalmente por Meta sobre aproximadamente 2 billones de tokens. Sobre ese checkpoint, el autor ha aplicado un procedimiento de desaprendizaje supervisado sobre el dataset TOFU, que contiene pares pregunta-respuesta sobre 200 autores ficticios y se utiliza para medir la capacidad de un modelo de "olvidar" un subconjunto de esos autores (la particion `forget01`).

Los hiperparametros indicados en el nombre del repositorio (`lr0.0001`, `beta0.5`, `rol0.5`, `reglu`, semilla 42) apuntan a una variante de la familia de metodos de desaprendizaje con regularizacion y posiblemente una funcion de activacion ReGLU en la cabeza de adaptacion. No se dispone de informacion sobre el numero de pasos, el tamano del lote, la composicion exacta del dataset de entrenamiento ni si se emplearon tecnicas adicionales como LoRA, DPO o RLHF. La model card es extremadamente escueta y remite unicamente a `LICENSE.txt` y a un aviso legal.

## Capacidades

- Generacion de texto autoregresiva, heredada del checkpoint base Llama 2 7B.
- Razonamiento basico y respuesta a preguntas en ingles (idioma principal de Llama 2), aunque la model card no lo confirma explicitamente.
- Generacion de codigo y matematicas a nivel de un modelo de 7B de su generacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; Llama 2 base no lo incluye de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Capacidad especial: el modelo ha sido modificado mediante desaprendizaje sobre TOFU, por lo que se espera que haya "olvidado" parcialmente la particion `forget01` de autores ficticios, manteniendo el resto de capacidades. Este comportamiento no esta verificado en la informacion proporcionada.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible para comparar metodos de desaprendizaje sobre TOFU, dado que el nombre codifica todos los hiperparametros del experimento.
- Evaluacion de retencion de conocimiento: permite medir cuanto conocimiento general de Llama 2 se preserva tras el desaprendizaje, comparando con el modelo base en tareas estandar.
- Auditoria de privacidad: util para estudiar si el desaprendizaje elimina eficazmente informacion sensible o de identidades ficticias y si es resistente a ataques de extraccion.
- Baseline en estudios academicos: sirve como punto de comparacion frente a otros metodos de desaprendizaje (gradient ascent, KL regularization, etc.) aplicados sobre el mismo modelo base.
- Analisis de robustez frente a jailbreaks: permite investigar si un atacante puede recuperar el conocimiento supuestamente olvidado mediante prompts adversarios.
- Reproducibilidad de experimentos: al fijar la semilla 42 y los coeficientes, facilita la replicacion de resultados en papers de unlearning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13-14 GB solo para los pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: alrededor de 7-8 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 4-5 GB.
- GPU recomendadas para fp16: NVIDIA A100 40GB, H100 80GB, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 3060 12 GB con cuantizacion 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, Text Generation Inference (TGI), transformers con PyTorch. La model card no especifica ninguna.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01 | 6.738 M | no disponible | llama2 | Hugging Face | Checkpoint de investigacion con desaprendizaje TOFU |
| meta-llama/Llama-2-7b-hf | 6.738 M | 4.096 | llama2 | Hugging Face | Modelo base original de Meta |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | llama2 | Hugging Face | Version afinada para dialogo con RLHF |
| Mistral-7B-v0.1 | 7.242 M | 8.192 | Apache 2.0 | Hugging Face | Alternativa de 7B con contexto mayor y licencia permisiva |

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones de cara al usuario.
- La model card es practicamente vacia y no documenta el procedimiento de desaprendizaje, los datos de evaluacion ni las metricas obtenidas.
- Riesgo de alucinacion: heredado de Llama 2 7B, agravado potencialmente por el desaprendizaje, que puede degradar la coherencia en dominios relacionados con la particion olvidada.
- Sesgos conocidos: los de Llama 2 (sesgos de genero, raza, religion y geograficos documentados por Meta), no reevaluados en este checkpoint.
- Limitaciones de idioma: no confirmadas; Llama 2 esta optimizado para ingles.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales, atribucion, restricciones de uso aceptable). Es necesario revisar `LICENSE.txt` y el aviso del repositorio.
- El desaprendizaje no garantiza la eliminacion completa de la informacion: estudios previos muestran que el conocimiento "olvidado" puede recuperarse mediante prompts adversarios.
- Sin garantias de soporte, mantenimiento ni actualizaciones por parte del autor.
- Descargas y likes a cero en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr0.0001_beta0.5_rol0.5-s42
- TOFU benchmark (paper original): https://arxiv.org/abs/2401.06121
- Llama 2 (paper de Meta): https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
