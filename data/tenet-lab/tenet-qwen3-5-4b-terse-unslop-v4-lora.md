# tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA es un adaptador LoRA de la comunidad publicado por tenet-lab sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (PEFT) que modifica el comportamiento del modelo base mediante una tecnica que el autor denomina "subspace surgery" (cirugia de subespacio), implementada en su toolkit abierto Tenet/Lancet. El objetivo declarado es el "de-refusal / de-slop": reducir rechazos excesivos y respuestas genericas o rellenas, manteniendo el perfil de rendimiento del modelo original.

El adaptador se distribuye en formato safetensors y tambien como LoRA GGUF nativo para llama.cpp, y esta pensado para cargarse sobre el checkpoint de Qwen3.5-4B mediante PEFT o servirse con vLLM. El pipeline declarado es image-text-to-text, heredado del modelo base multimodal, aunque el adaptador en si solo aporta los pesos de las capas modificadas.

La relevancia de esta ficha es limitada y conviene tratarla con cautela: el repositorio tiene muy pocas descargas (87), ningun "like", y la informacion tecnica publicada es escasa. El campo de parametros totales en safetensors (294.912) corresponde al tamano del adaptador, no al modelo completo, y no se publican resultados de benchmarks verificables del adaptador final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-4B; capas seleccionadas [16-23] |
| Parametros totales | 294.912 (solo el adaptador; el modelo base Qwen3.5-4B no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa --ctx-size 8192) |
| Tipos de cuantizacion | LoRA en f16 GGUF; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA nativo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (el ejemplo de vLLM usa `--max-lora-rank 2`) aplicado sobre las capas 16 a 23 del modelo base Qwen3.5-4B. Segun la model card, se genero con el motor "Lancet" de cirugia de subespacio, que segun el autor aplica actualizaciones ortogonales a anclas para modificar comportamiento (de-refusal, de-slop) minimizando el impacto sobre el rendimiento del modelo base. El preset utilizado es `terse-think`, orientado a respuestas concisas y a un modo de razonamiento con etiquetas think.

Los datos de entrenamiento citados son tres datasets del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el numero de tokens, la composicion detallada del dataset ni si hubo RLHF/DPO en esta version concreta. La model card menciona en el ecosistema Tenet v4 un "Stage-2" con Dr. GRPO, Clip-Higher, self-repair en dos turnos y LoRA Soup, pero no queda claro si esos componentes se aplicaron a este adaptador concreto o a otros productos del ecosistema.

## Capacidades

- Generacion de texto conversacional sobre el modelo base Qwen3.5-4B.
- Modo de razonamiento conciso (preset `terse-think`), con etiquetas think segun la model card.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque el adaptador no las anade por si mismo.
- Reduccion de rechazos y de respuestas genericas ("de-slop") segun el autor.
- Soporte de tool calling y function calling: no confirmado especificamente para este adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para el adaptador.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Experimentacion en investigacion sobre tecnicas de edicion de modelos: el adaptador sirve como ejemplo reproducible de LoRA de bajo rango con seleccion de capas concretas, util para estudiar como afecta la cirugia de subespacio al comportamiento del modelo base.
- Despliegue ligero con llama.cpp: al incluir un LoRA GGUF nativo, permite cargar el ajuste sobre una cuantizacion del modelo base en entornos con recursos limitados usando `llama-server` con `--lora`.
- Servicio multi-adaptador con vLLM: el ejemplo de la model card muestra como servir el adaptador junto al modelo base con `--enable-lora`, util para comparar el comportamiento con y sin el ajuste en un mismo endpoint.
- Ajuste de estilo de respuesta en asistentes conversacionales: el preset `terse-think` esta orientado a respuestas mas directas y menos prolijas, aplicable a prototipos de chat donde la verbosidad sea un problema.
- Evaluacion de seguridad y robustez: el enfoque de "de-refusal" hace que este adaptador sea interesante para estudiar los limites entre utilidad y rechazo en sistemas de moderacion, siempre en entornos controlados.
- Pruebas de integracion multimodal: dado que el pipeline declarado es image-text-to-text, puede usarse para validar que el adaptador no rompe las capacidades de vision del modelo base, aunque esto requiere verificacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificables del adaptador en la informacion disponible. La model card menciona cifras del ecosistema Tenet v4 (por ejemplo, 83,0% de supervivencia en una suite Agentic-Coder de 300 tareas y 75,0% pass@4 en SecGym v0.3), pero no queda claro que correspondan a este adaptador concreto ni se aportan detalles metodologicos suficientes para reproducirlas.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Qwen3.5-4B y de su cuantizacion.
- GPU recomendadas: no especificadas por el autor. Para un modelo base de 4B, una GPU consumer con 8-16 GB de VRAM es un punto de partida razonable, pero no esta confirmado.
- Cabe en GPU consumer: probablemente si, segun el tamano del modelo base, pero no hay datos oficiales.
- Opciones de despliegue: vLLM con `--enable-lora`, llama.cpp con `llama-server --lora`, y PEFT + transformers (`AutoModelForImageTextToText` + `PeftModel`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores LoRA comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar Qwen/Qwen3.5-4B como base.
- La informacion publicada es muy escasa: sin benchmarks del adaptador, sin detalle de datos de entrenamiento y sin idiomas declarados.
- El objetivo de "de-refusal" puede aumentar el riesgo de respuestas a solicitudes que el modelo base rechazaria por politicas de seguridad; conviene evaluarlo antes de cualquier uso en produccion.
- Riesgo de alucinacion: no evaluado para este adaptador; se hereda el del modelo base.
- Sesgos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3.5-4B.
- El repositorio tiene muy poca traccion (87 descargas, 0 likes) y fue creado en diciembre de 2026; la madurez y el soporte son limitados.
- El campo de parametros en safetensors (294.912) puede inducir a error: corresponde al adaptador, no al modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Toolkit Tenet: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
