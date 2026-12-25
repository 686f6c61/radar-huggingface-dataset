# yunjae-won/CRISP-Qwen3-4B-No-Suppression

## Resumen
CRISP-Qwen3-4B-No-Suppression es un ajuste fino (finetune) del modelo Qwen/Qwen3-4B publicado por el usuario yunjae-won el 22 de diciembre de 2026. Se trata de un modelo de generacion de texto orientado a matematicas obtenido mediante destilacion contrastiva de conocimiento a partir de un profesor Qwen3-14B, aplicando la metodologia descrita en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491). El objetivo es mejorar el razonamiento matematico del estudiante de 4.000 millones de parametros comparando la salida del profesor con un prompt estandar frente a una politica de referencia negativamente guiada, sin ocultar errores intencionados.

El modelo cuenta con 4.022.468.096 parametros totales (metadatos del Hub), usa formato safetensors, es compatible con transformers y text-generation-inference, y deriva de Qwen3-4B, por lo que hereda su arquitectura transformer densa y su tokenizador. Actualmente acumula 116 descargas y 1 like en el Hub. La relevancia radica en que propone una receta de destilacion reutilizable sobre modelos pequenos, con una mejora medida de Accuracy@12 del 32,67 % en un conjunto de problemas matematicos competitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B como estudiante y aplica una perdida de destilacion contrastiva descrita por Won et al. (2026). La recompensa compara la salida de un profesor Qwen3-14B con el prompt matematico estandar frente a una politica de referencia tambien basada en Qwen3-14B pero negativamente guiada, cuyo prompt omite la instruccion de ocultar errores intencionados. Se anade una penalizacion KL inversa con coeficiente beta = 0,05 que regulariza al estudiante hacia su politica inicial.

El entrenamiento se realizo sobre el split de matematicas de OpenThoughts (dataset yunjae-won/openthoughts_math_30k_opsd_split) durante 50 pasos. El checkpoint por defecto es step-50, y se publican etiquetas cada 10 pasos desde step-10 hasta step-50. No se menciona en la model card el uso de RLHF, DPO ni tecnicas adicionales como decodificacion especulativa; tampoco se detalla el numero exacto de tokens de entrenamiento.

## Capacidades
- Generacion de texto en modalidad conversacional (pipeline text-generation).
- Razonamiento matematico, evaluado sobre problemas competitivos (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).
- Destilacion contrastiva como tecnica de entrenamiento, orientada a reducir errores en cadenas de razonamiento.
- Compatibilidad con text-generation-inference y endpoints compatibles del Hub.
- El modo thinking esta desactivado en la evaluacion publicada; no se documenta su comportamiento con las etiquetas think activadas.
- Soporte de tool calling, agentes, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Resolucion asistida de problemas matematicos competitivos: el modelo esta destilado especificamente sobre problemas tipo AMC/AIME/HMMT, por lo que resulta adecuado para generar propuestas de solucion paso a paso en entornos educativos o de entrenamiento olímpico.
- Generacion de datos sinteticos de razonamiento: al provenir de OpenThoughts math, puede utilizarse como generador de cadenas de pensamiento para ampliar datasets de entrenamiento de modelos mayores.
- Investigacion en destilacion contrastiva: sirve como reproducibilidad de la receta CRISP con Qwen3-14B como profesor y Qwen3-4B como estudiante, permitiendo comparar checkpoints intermedios (step-10 a step-50).
- Evaluacion de metodos de alineacion: al existir variantes del mismo autor (coleccion CRISP), este checkpoint sin supresion de errores actua como linea base frente a variantes con supresion, lo que permite estudiar el efecto de ocultar errores intencionados.
- Prototipado en entornos con restricciones de VRAM: con 4.000 millones de parametros en safetensors, puede desplegarse en una GPU consumer para validar rapidamente calidad de razonamiento antes de escalar a modelos mayores.
- Integracion en pipelines de generacion de texto via transformers o text-generation-inference, gracias a los tags endpoints_compatible y text-generation-inference del Hub.

## Benchmarks y rendimiento
La model card reporta una metrica agregada: Accuracy@12 media del 32,67 % en el paso 50, promediada sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre. La evaluacion se realizo con el modo thinking desactivado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin corte top-k y con un limite de 16.384 tokens nuevos.

| Metrica | Valor |
|---|---|
| Accuracy@12 media (step-50) | 32,67 % |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov |
| Configuracion de muestreo | T=1,0, top-p=1,0, 12 completions, thinking desactivado |
| Limite de tokens nuevos | 16.384 |

No se han publicado resultados individuales por benchmark ni comparaciones frente a Qwen3-4B base u otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-10 GB, coherente con 4.000 millones de parametros y overhead de KV cache.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits: en torno a 3-4 GB (estimaciones basadas en el tamano del modelo, no confirmadas en la model card).
- GPU recomendadas para produccion: A100, H100, L40S o similares con al menos 16 GB; en consumer, RTX 4080/4090 permiten inferencia en bf16 y RTX 3060 12 GB o superiores en cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles del Hub; no se documenta soporte explicito de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El repo ocupa 40,2 GB, lo que sugiere la presencia de multiples checkpoints (step-10 a step-50); conviene descargar solo el checkpoint necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Suppression | 4.022.468.096 | No disponible | Accuracy@12 media 32,67 % | No disponible | Hub (116 descargas) |
| Qwen/Qwen3-4B (base) | ~4B | No disponible | No disponible en la ficha | No disponible en la ficha | Hub |
| Otras variantes CRISP de la coleccion del autor | No disponible | No disponible | No disponible | No disponible | Coleccion CRISP en Hub |

No se dispone de datos suficientes para comparar frente a alternativas de otros autores de tamano similar (por ejemplo, variantes destiladas de 3B-4B orientadas a matematicas), por lo que la comparativa queda limitada a los modelos de la propia familia Qwen3.

## Limitaciones y advertencias
- La licencia no esta declarada en la informacion disponible; no puede confirmarse el uso comercial sin consultar al autor o al modelo base Qwen3-4B.
- Los idiomas soportados no estan documentados; se desconoce el rendimiento fuera del ingles.
- La evaluacion publicada desactiva el modo thinking; el comportamiento con razonamiento explicito no esta medido.
- El entrenamiento es muy corto (50 pasos) y sobre un unico dataset matematico; es previsible un riesgo de sobreajuste al dominio y degradacion en tareas generales.
- Riesgo de alucinacion en problemas matematicos fuera de distribucion (mas alla de AMC/AIME/HMMT), no cuantificado.
- No hay datos de sesgos, seguridad ni evaluaciones multilingues.
- El modelo se presenta como articulo de investigacion (ICLR 2027); no hay garantia de mantenimiento ni de correcciones posteriores.
- El tamano del repo (40,2 GB) obliga a seleccionar cuidadosamente la revision al desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Suppression
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Suppression/tree/step-50
- Coleccion CRISP del autor: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Articulo: https://arxiv.org/abs/2612.15491
