# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-4B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-4B es un ajuste fino del modelo Qwen3-4B desarrollado por el usuario yunjae-won, publicado en Hugging Face como parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena con una tecnica de destilacion contrastiva de conocimiento en la que la recompensa compara las salidas de un profesor Qwen3-14B con un prompt estandar de matematicas frente a una politica de referencia Qwen3-4B guiada negativamente mediante un ejemplo resuelto que comienza con un enfoque invalido.

La relevancia del modelo radica en su metodologia: el articulo asociado ("Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers", ICLR 2027) propone usar profesores "peores" pero fiables como referencia negativa para mejorar la destilacion. El modelo tiene 4.022.468.096 parametros, se distribuye en formato safetensors con la libreria transformers y esta orientado a generacion de texto y razonamiento matematico.

Se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados en los metadatos del Hub, y con un unico checkpoint reportado (`step-50`) tras 50 pasos de entrenamiento con coeficiente KL beta igual a 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B), no disponible el detalle interno |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B base, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino mediante destilacion contrastiva de conocimiento: la funcion de recompensa compara las salidas de un profesor Qwen3-14B bajo un prompt matematico estandar (numerador) frente a una politica de referencia Qwen3-4B guiada negativamente (denominador), donde el prompt de referencia incluye un ejemplo resuelto que arranca con un enfoque invalido. Este esquema busca que el estudiante aprenda a distinguir trayectorias correctas de trayectorias plausibles pero erroneas.

El entrenamiento utiliza el split de matematicas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`), con un coeficiente KL beta de 1 y 50 pasos de entrenamiento. Se publican checkpoints cada 10 pasos (`step-10` a `step-50`), y la rama `main` apunta a `step-50`. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion (AMC, AIME, HMMT).
- Destilacion orientada a mejorar la precision en tareas de matematicas mediante contraste con trayectorias erroneas.
- Soporte de modo conversacional (tag `conversational` en los metadatos).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidad de razonamiento multi-paso implicita en el ajuste matematico, aunque la evaluacion reportada se realizo con el modo thinking desactivado.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Investigacion en destilacion de conocimiento: el modelo sirve como caso de estudio reproducible para validar la tecnica Negative-1Shot frente a destilacion estandar, dado que se publican checkpoints intermedios cada 10 pasos.
- Evaluacion de metodos contrastivos: util para comparar curvas de Accuracy@12 en funcion del numero de pasos de entrenamiento en problemas de matematicas de competicion.
- Generacion de soluciones matematicas de referencia: puede emplearse para producir trayectorias de solucion en dominios AMC/AIME/HMMT con fines de anotacion o analisis.
- Baseline en pipelines de investigacion sobre profesores negativos: permite replicar el esquema Qwen3-14B / Qwen3-4B como numerador/denominador en experimentos propios.
- Estudio de sensibilidad al modo thinking: al haberse evaluado con thinking desactivado, es adecuado para analizar el rendimiento del modelo en modo no-thinking con ventanas de hasta 16.384 tokens nuevos.
- Prototipado de ajustes finos sobre Qwen3-4B: su tamano de 4B y formato safetensors facilitan la carga en transformers para experimentos de fine-tuning adicionales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step-50) | 28,86 % |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 February, HMMT25 November |
| Configuracion de evaluacion | Thinking desactivado, 12 muestras por problema, temperatura 1.0, top-p 1.0, sin top-k, limite de 16.384 tokens nuevos |

No se han publicado en la informacion disponible resultados desglosados por benchmark individual ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB; en 4 bits: alrededor de 3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia local en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en fp16, y en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-4B | 4,02B | No disponible | Accuracy@12 medio 28,86 % | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | ~4B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Qwen3-14B (profesor en el esquema) | ~14B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Licencia no declarada en el Hub: no se puede asumir uso comercial permitido sin consultar al autor y al modelo base Qwen3-4B.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Longitud de contexto no documentada; la evaluacion uso un limite de 16.384 tokens nuevos, pero no se especifica la ventana de contexto del modelo.
- Riesgo de alucinacion no evaluado de forma especifica; el ajuste se centra en matematicas y podria degradar capacidades generales del base.
- El rendimiento reportado (28,86 % de Accuracy@12) corresponde a un unico checkpoint (`step-50`) y a una configuracion concreta de muestreo; no hay datos de robustez fuera de ese regimen.
- Al ser un ajuste fino de solo 50 pasos sobre Qwen3-4B, los cambios respecto al base pueden ser limitados y no se documentan comparaciones directas con el base sin ajustar.
- El articulo asociado (arXiv:2612.15491) y la coleccion CRISP son referencias del autor; la reproducibilidad depende de la disponibilidad de esos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-4B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-4B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
