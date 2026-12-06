# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.5_rol0.5-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.5_rol0.5-s42` es un derivado de Llama 2 de 7.000 millones de parametros publicado por el grupo de investigacion unl-reset. Se trata de un modelo sometido a un proceso de *machine unlearning* (desaprendizaje automatico) sobre el conjunto de datos TOFU, un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta de un corpus de ajuste fino sin degradar su rendimiento general.

El nombre del repositorio codifica los hiperparametros del experimento: tarea de olvido `forget01`, variante `reglu` (probablemente una regularizacion del gradiente), tasa de aprendizaje `1e-05`, coeficientes `beta=0.5` y `rol=0.5`, y semilla `42`. Esto lo situa como un artefacto de investigacion reproducible dentro de una bateria de experimentos de desaprendizaje, no como un modelo listo para produccion.

Su relevancia es fundamentalmente metodologica: permite a investigadores comparar estrategias de unlearning sobre una base Llama 2 conocida, evaluar el equilibrio entre olvido efectivo y retencion de capacidades, y reproducir resultados bajo una licencia Llama 2 estandar. La model card es minima y no documenta detalles de entrenamiento ni evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (aproximadamente 6,74 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se asume la nativa de Llama 2 7B, 4096 tokens, sin confirmacion del autor) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible (heredados de Llama 2: principalmente ingles, con soporte limitado de otros idiomas) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion causal multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos preentrenados de Llama 2 y ha sido ajustado primero con el corpus TOFU y despues sometido a un procedimiento de desaprendizaje identificado en el nombre como `reglu`, con tasa de aprendizaje 1e-05 y los coeficientes `beta=0.5` y `rol=0.5`.

No se dispone de informacion sobre el numero de tokens empleados en el desaprendizaje, la composicion exacta del dataset TOFU utilizado (el benchmark TOFU estandar contiene 200 autores ficticios con 20 preguntas y respuestas cada uno, divididos en conjuntos *forget* y *retain*), ni sobre el uso de RLHF o DPO adicional. Tampoco se documenta que significa exactamente `reglu` ni como se aplican los hiperparametros `beta` y `rol`; todo ello queda como no disponible en la informacion publicada.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Llama 2 7B.
- Razonamiento basico y respuesta a preguntas de conocimiento general, en la medida en que el desaprendizaje no las haya degradado (no verificado).
- Generacion de codigo y matematicas basicas, propias de la base Llama 2 7B.
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 7B; requeriria plantillas o ajuste adicional.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica.
- Capacidades multilingues: limitadas, heredadas de Llama 2 (predominio del ingles).
- Modo thinking, vision o audio: no disponible.
- Capacidad especial: olvido selectivo de un subconjunto del corpus TOFU, que es el objeto del experimento.

## Casos de uso

- Investigacion en machine unlearning: servir como punto de comparacion reproducible frente a otros metodos de olvido (gradient ascent, preference optimization, etc.) sobre la misma base Llama 2 y el mismo benchmark TOFU.
- Evaluacion de retencion de capacidades: medir cuanto rendimiento general se conserva tras el desaprendizaje mediante pruebas estandar (MMLU, GSM8K) frente al Llama 2 7B original.
- Auditoria de privacidad: analizar si el modelo sigue memorizando o filtrando datos del conjunto *forget* mediante ataques de extraccion o *membership inference*.
- Estudio de hiperparametros: comparar esta configuracion (`lr=1e-05`, `beta=0.5`, `rol=0.5`, semilla 42) con otras variantes del mismo autor para entender la sensibilidad del metodo `reglu`.
- Reproducibilidad academica: base para replicar experimentos publicados en articulos sobre TOFU y unlearning, dado que el nombre codifica todos los hiperparametros.
- Docencia y formacion: ejemplo practico de pipeline de desaprendizaje sobre un modelo abierto para cursos de seguridad y privacidad en IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB (2 bytes por parametro sobre 6,74 mil millones).
- VRAM estimada en 8 bits: aproximadamente 7 GB; en 4 bits: aproximadamente 4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion a gran escala; RTX 4090 (24 GB) suficiente para FP16; RTX 3090/4080 (16-24 GB) para FP16 o 8 bits.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con cuantizacion 8 bits o en RTX 4060 Ti 16 GB en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF, no incluida en el repo), Ollama (previa conversion), transformers con `accelerate`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (tofu-ihl-llama2-7b) | 6,74 B | no disponible | llama2 | Derivado de Llama 2 con desaprendizaje TOFU |
| Llama 2 7B (base) | 6,74 B | 4096 | llama2 | Modelo original sin desaprendizaje; referencia de comparacion |
| Llama 2 7B Chat | 6,74 B | 4096 | llama2 | Version ajustada con RLHF para dialogo |
| Mistral 7B | 7,24 B | 8192 | Apache 2.0 | Alternativa abierta con contexto mayor y licencia permisiva |

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas de usuario final.
- El proceso de desaprendizaje puede degradar capacidades generales; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion: inherente a Llama 2 7B y potencialmente agravado por el ajuste sobre TOFU.
- Sesgos conocidos: heredados de Llama 2 (sesgos de genero, raza y religion documentados en la literatura).
- Idiomas: soporte practico limitado al ingles; no se documentan otros idiomas.
- Licencia Llama 2: restricciones de uso comercial segun la Llama 2 Community License (umbral de 700 millones de usuarios mensuales, prohibicion de usos concretos); revisar LICENSE.txt y Notice del repositorio.
- El repo ocupa 80,9 GB para 6,74 mil millones de parametros, lo que sugiere la presencia de multiples checkpoints o artefactos adicionales; conviene inspeccionar el contenido antes de descargar.
- No hay garantia de que el olvido sea completo: el modelo podria seguir filtrando informacion del conjunto *forget* ante ataques de extraccion.
- No se dispone de informacion sobre el procedimiento `reglu` ni sobre la evaluacion del autor, lo que dificulta validar la eficacia del metodo.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.5_rol0.5-s42
- TOFU benchmark (paper): https://arxiv.org/abs/2401.06121
- Llama 2 (paper): https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
