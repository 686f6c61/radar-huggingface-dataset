# sathwikreddy0400/SPIRO-LLaVA-1.5-7B

## Resumen

SPIRO-LLaVA-1.5-7B es un adaptador LoRA sobre el modelo vision-lenguaje LLaVA-1.5-7B, desarrollado por el usuario de Hugging Face sathwikreddy0400. Su proposito es reducir las alucinaciones en la generacion de descripciones detalladas de imagenes en ingles. El adaptador se entrena con SPIRO (Mitigating Hallucinations in Vision-Language Models using Probes as Rewards), un metodo de aprendizaje por refuerzo en el que la senal de recompensa proviene exclusivamente de pequenas sondas (probes) MLP entrenadas sobre los estados ocultos del modelo base congelado, sin emplear un modelo juez, un detector de objetos ni anotaciones de referencia durante la fase de RL.

El modelo base LLaVA-1.5-7B combina un codificador visual (CLIP ViT-L/14) con el modelo de lenguaje Vicuna-7B, y el adaptador modifica unicamente las proyecciones query, key, value y output del transformer de lenguaje, dejando intacto el codificador visual. Es relevante porque propone una alternativa economica y auto-contenida a los pipelines de RLHF/RLAIF habituales para mitigar alucinaciones multimodales, usando senales internas del propio modelo.

La licencia es Llama 2 Community License, el idioma soportado es ingles y el repositorio ocupa 0,1 GB (adaptador LoRA de rango 16 mas el checkpoint de recompensa). No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-1.5 (codificador visual CLIP ViT-L/14 + LLM Vicuna-7B) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; el adaptador LoRA no especifica recuento propio (no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adapter_model.safetensors) + reward_probe.pt |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones query, key, value y output del modelo de lenguaje del LLaVA-1.5-7B base; el codificador visual no se modifica. El entrenamiento usa GRPO (TRL 0.29, 300 pasos) con 4 imagenes por paso y 8 captions muestreados por imagen (temperatura 1.0, top-p 0.95), un presupuesto de 200 tokens de completion, learning rate 2e-5, coeficiente KL 0.04 y semilla 42. Cada ejecucion ve 1.200 imagenes sin etiquetar de COCO train2014.

La innovacion principal es la funcion de recompensa. Cada caption se divide en tramos de cinco tokens, representados por la media de sus estados ocultos en la capa 24 del modelo base congelado. Sobre esa representacion se entrenan offline tres cabezas MLP (claim, object y hallucination probe) con 8.000 captions muestreados del modelo base para 1.000 imagenes de COCO train2014. La recompensa combina la probabilidad de que un tramo nombre por primera vez una categoria de objeto COCO, la probabilidad de que ese objeto este ausente de la imagen (etiquetas de las anotaciones COCO) y una penalizacion por tramos marcados como alucinados por un juez GPT-5.1, con parametros tau=0.1, theta=0.5, lambda=0.1 y tau_r=0.35. Las captions solo se comparan entre si dentro de la misma imagen y con la misma longitud, de modo que la longitud no altera la recompensa. El repositorio incluye el checkpoint reward_probe.pt con las sondas y su calibracion.

## Capacidades

- Generacion de descripciones detalladas de imagenes en ingles (image captioning).
- Respuesta a instrucciones imagen-texto mediante el pipeline image-text-to-text del modelo base.
- Reduccion de alucinaciones en descripciones detalladas, segun el autor, sin eliminarlas por completo.
- Razonamiento visual basico heredado de LLaVA-1.5-7B (no evaluado en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (thinking mode, vision, audio): vision; no hay thinking mode ni audio documentados.

## Casos de uso

- Generacion de descripciones para accesibilidad: el adaptador produce captions detalladas en ingles con menor tasa de objetos inventados, util para describir imagenes a usuarios con discapacidad visual.
- Etiquetado y enriquecimiento de catalogos de imagenes: se puede usar para generar descripciones de productos o contenidos con menor riesgo de mencionar elementos inexistentes, reduciendo la revision manual.
- Moderacion y revision de contenido visual: las descripciones generadas sirven como resumen textual previo a la revision humana, con menor contaminacion por objetos alucinados.
- Investigacion en mitigacion de alucinaciones: el checkpoint reward_probe.pt y el codigo permiten reproducir el pipeline de recompensa basado en sondas para experimentar con otros modelos o datasets.
- Generacion de datos sinteticos de captioning: se pueden producir descripciones detalladas en ingles para aumentar datasets de entrenamiento, filtrando por la menor tasa de alucinacion.
- Prototipado de asistentes visuales: integracion en demos de chat multimodal en ingles usando transformers y peft, con el prompt "Describe this image in detail.".
- Evaluacion comparativa de metodos de RL: sirve como referencia para comparar recompensas basadas en sondas internas frente a recompensas basadas en modelos jueces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en bfloat16 requiere aproximadamente 14-16 GB de VRAM; el adaptador LoRA anade una cantidad marginal (rango 16 sobre cuatro proyecciones).
- GPU recomendadas: A100, H100 o L40S para servir en produccion; RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y en GPUs con 16 GB si se cuantiza el modelo base (la cuantizacion no esta documentada por el autor).
- Opciones de despliegue: transformers (probado con transformers==5.5.0 y peft==0.18.1) y peft; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-LLaVA-1.5-7B | 7B (base) + LoRA r16 | no disponible | Mitigacion de alucinaciones via RL con sondas | Llama 2 | Hugging Face (adaptador) |
| LLaVA-1.5-7B | 7B | no disponible | VLM base sin adaptador | Llama 2 | Hugging Face |
| Otros metodos de mitigacion de alucinaciones visuales (p. ej. RLHF/RLAIF con jueces) | variable | no disponible | Recompensa con modelo juez o anotaciones | variable | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas, pero no las elimina.
- Solo fue entrenado y evaluado en ingles y para descripcion de imagenes; su comportamiento en otras tareas o idiomas no esta documentado.
- El prompt de entrenamiento y evaluacion es "Describe this image in detail."; otros prompts pueden degradar el comportamiento.
- La licencia Llama 2 Community License impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, condiciones de atribucion y uso aceptable); revisar antes de desplegar en produccion.
- El modelo base LLaVA-1.5-7B puede heredar sesgos de sus datos de entrenamiento (COCO, Vicuna); no se documentan analisis de sesgo especificos.
- La recompensa se calibro con un juez GPT-5.1 y anotaciones COCO, lo que puede introducir sesgos hacia las categorias de objeto de COCO.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real no esta verificado.
- La cuantizacion y el despliegue en motores de inferencia de alto rendimiento no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-LLaVA-1.5-7B
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Codigo del metodo SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Paper: arXiv preprint arXiv:TODO (referencia incompleta en la model card; no disponible)
