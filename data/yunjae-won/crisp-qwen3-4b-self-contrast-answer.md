# yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Answer

## Resumen
CRISP-Qwen3-4B-Self-Contrast-Answer es un modelo de generacion de texto afinado (finetune) a partir de Qwen/Qwen3-4B, publicado por el autor yunjae-won el 22 de diciembre de 2026. Se ha entrenado con una tecnica de destilacion contrastiva "Self-Contrast (answer)" descrita en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (Won et al., 2026, ICLR 2027), usando el mismo Qwen3-4B como profesor y como alumno sobre un split de matematicas de OpenThoughts (30k ejemplos).

El modelo no cambia la arquitectura base de Qwen3-4B (4.022.468.096 parametros), por lo que hereda su ventana de contexto, tokenizador y capacidades generales. La relevancia practica es alta para la comunidad investigadora: demuestra un metodo de mejora en tareas de razonamiento matematico mediante recompensas contrastivas sin necesidad de modelos profesores mas grandes, y distribuye checkpoints intermedios cada 10 pasos (de `step-10` a `step-100`, con `main` apuntando a `step-90`).

El repositorio ocupa 80,5 GB y actualmente registra 138 descargas y 0 likes; es un artefacto de investigacion reciente, orientado a evaluacion academica mas que a despliegue en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B, densa) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos safetensors de precision completa) |
| Idiomas soportados | no disponibles en los metadatos |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

Metadatos adicionales del Hub: pipeline `text-generation`, tags `qwen3`, `math`, `knowledge-distillation`, `conversational`, `text-generation-inference`, `endpoints_compatible`. No se declara relacion con datasets adicionales ni configuracion de cuantizacion publicada.

## Arquitectura y entrenamiento
La arquitectura es la de Qwen3-4B, un transformer denso de 4.022.468.096 parametros. El finetune no introduce cambios estructurales; el ajuste se aplica a traves de una funcion de perdida contrastiva. Segun la model card, Qwen3-4B puntua cada completado del estudiante con y sin la respuesta de referencia; la recompensa mide el incremento de log-probabilidad de token cuando la pista de respuesta esta disponible. La perdida de destilacion contrastiva proviene de Won et al. (2026) y la plantilla de "answer hint" de Yu et al. (2026). Se anade una penalizacion de divergencia KL inversa contra la politica inicial del estudiante con coeficiente beta = 5.

El entrenamiento se realiza sobre el split de matematicas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`), con 100 pasos totales, checkpoint por defecto `step-90`, y checkpoints etiquetados cada 10 pasos. La evaluacion reportada indica una Mean Accuracy@12 at step 90 del 25,90 %, con pensamiento desactivado, 12 muestras por problema a temperatura 1,0 y top-p 1,0 sin top-k, limite de 16.384 tokens nuevos, promediada sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO adicional.

## Capacidades
- Generacion de texto conversacional en formato transformers (`conversational`).
- Razonamiento matematico orientado a problemas de competicion (AMC, AIME, HMMT).
- Aprendizaje por destilacion contrastiva Self-Contrast con pista de respuesta.
- Compatibilidad con Text Generation Inference (TGI) y `endpoints_compatible`.
- Soporte de cuantizacion: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Capacidad de vision o audio: no disponible.

## Casos de uso
- Evaluacion academica de razonamiento matematico: usar el checkpoint `step-90` con 12 muestras por problema y temperatura 1,0 para reproducir la Accuracy@12 reportada sobre AMC23, AIME24, AIME25 y HMMT25, comparando con el Qwen3-4B base.
- Investigacion en destilacion contrastiva: servir como referencia reproducible del metodo Self-Contrast (answer) con beta = 5, permitiendo comparar la curva de accuracy entre `step-10` y `step-100`.
- Benchmarking de checkpoints intermedios: aprovechar las etiquetas `step-10` a `step-100` para estudiar la dinamica de entrenamiento y seleccionar el punto optimo segun la tarea.
- Generacion de soluciones matematicas paso a paso en entornos educativos: el modelo esta afinado en datos de matematicas (OpenThoughts) y genera trazas de razonamiento, por lo que se puede integrar en tutores automaticos que validen la cadena de pasos.
- Base para pipelines de evaluacion con TGI: al ser `endpoints_compatible` y soportar `text-generation-inference`, se puede desplegar como servicio de inferencia gestionado para experimentos de evaluacion con muestreo a temperatura 1,0.
- Destilacion de modelos derivados: el modelo puede actuar como profesor o inicializacion intermedia en experimentos de destilacion, dado que ya esta alineado con el criterio de recompensa contrastiva.
- Experimentos de calibracion de respuesta guiada: la plantilla de "answer hint" permite estudiar como varian las probabilidades de token cuando se dispone de la respuesta de referencia.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step 90) | 25,90 % |
| Elegibilidad | Temperature 1,0, top-p 1,0, sin top-k, 16.384 tokens nuevos, 12 muestras por problema, pensamiento desactivado |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 February, HMMT25 November |

No se han publicado resultados detallados por benchmark individual ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (4.022.468.096 parametros): no disponible de forma oficial; como referencia general, en fp16 rondaria ~8 GB de pesos mas KV cache, y en cuantizacion de 4 bits ~2,5-3 GB, pero el modelo no publica cuantizaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: presumiblemente si en tarjetas con >=8 GB en fp16 o >=4 GB en 4 bits, aunque no esta verificado en la model card.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), endpoints compatibles con Hugging Face; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Self-Contrast-Answer | 4.022.468.096 | no disponible | Mean Accuracy@12 25,90 % (AMC/AIME/HMMT) | no disponible | Hugging Face, 138 descargas |
| Qwen/Qwen3-4B (base) | ~4B | no disponible | no disponible | segun Qwen3-4B | Hugging Face |
| Otros finetunes matematicos de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para otros modelos de la misma categoria.

## Limitaciones y advertencias
- La licencia no esta declarada en el Hub ni en la model card; no se puede garantizar uso comercial.
- Los idiomas soportados no estan declarados; no hay evidencia publicada de rendimiento multilingue.
- La evaluacion se realiza con pensamiento desactivado y solo en matematicas; no se reportan resultados en codigo, conocimiento general ni tareas conversacionales.
- El metodo se basa en el propio Qwen3-4B como profesor (mismo modelo), lo que puede limitar la ganancia frente a profesores mas fuertes.
- Riesgo de alucinacion estandar en modelos de 4B y en tareas matematicas sin verificador externo.
- El checkpoint por defecto es `step-90`, no `step-100`; hay que fijar la revision explicitamente al desplegar.
- El repositorio ocupa 80,5 GB, lo que puede complicar la descarga y el almacenamiento.
- No hay informe de sesgos publicado.
- La informacion web adicional recuperada no esta relacionada con el modelo (resultados sobre verificacion de cuentas de YouTube), por lo que no aporta contexto tecnico.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Answer
- Checkpoint por defecto (step-90): https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Answer/tree/step-90
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset OpenThoughts math split: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Articulo ICLR 2027 (Won et al., 2026): https://arxiv.org/abs/2612.15491
- Articulo Yu et al. (2026): https://arxiv.org/abs/2607.26246
