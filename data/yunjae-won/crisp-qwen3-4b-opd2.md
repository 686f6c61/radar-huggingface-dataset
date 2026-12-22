# yunjae-won/CRISP-Qwen3-4B-OPD2

## Resumen

CRISP-Qwen3-4B-OPD2 es un modelo de generacion de texto derivado de Qwen3-4B mediante destilacion de conocimiento contrastiva (metodo OPD², descrito en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers", ICLR 2027). Lo desarrolla el usuario yunjae-won y esta orientado a tareas de razonamiento matematico. El modelo se obtiene afinando el estudiante Qwen3-4B contra dos politicas de recompensa: Qwen3-14B (numerador) y Qwen3-14B-Base (denominador), combinando ventajas contrastivas solo cuando su signo coincide con la ventaja OPD.

El modelo tiene 4.022.468.096 parametros y se distribuye en formato safetensors bajo la libreria transformers, con el checkpoint principal apuntando a step-80 de un entrenamiento de 100 pasos. La relevancia actual reside en que propone una tecnica de destilacion que aprovecha "profesores peores" de forma controlada para mejorar el rendimiento del estudiante en matematicas sin necesidad de un profesor mas grande que el estudiante.

El modelo esta disenado para generacion de texto conversacional y matematica, con etiquetas de razonamiento (thinking) heredadas de la familia Qwen3, aunque la evaluacion reportada se realizo con el modo thinking desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B como estudiante y aplica el metodo OPD² (On-Policy Distillation al cuadrado), una variante de destilacion contrastiva. En concreto, se contrastan dos politicas de recompensa: Qwen3-14B como numerador y Qwen3-14B-Base como denominador. Tras centrar ambas ventajas, la ventaja contrastiva se utiliza unicamente donde su signo coincide con la ventaja OPD, lo que evita senales de recompensa contradictorias durante el entrenamiento.

El entrenamiento se realizo sobre el split de matematicas de OpenThoughts (dataset `yunjae-won/openthoughts_math_30k_opsd_split`), con escala de recompensa 1 (sin penalizacion KL) y un total de 100 pasos. El checkpoint reportado en la Tabla 3 del articulo es `step-80`, al que apunta la rama `main`; existen etiquetas cada 10 pasos desde `step-10` hasta `step-100`. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de su origen en OpenThoughts math.

## Capacidades

- Generacion de texto conversacional en ingles (idioma inferido de los tags, no confirmado en la model card).
- Razonamiento matematico: el modelo esta especificamente entrenado para resolver problemas de competicion (AMC, AIME, HMMT).
- Modo thinking heredado de Qwen3 (etiquetas think), aunque la evaluacion reportada se hizo con thinking desactivado.
- Generacion de multiples completions por problema (evaluado con Accuracy@12 a temperatura 1.0 y top-p 1.0).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resolucion de problemas de matematicas de competicion: el modelo esta entrenado especificamente sobre OpenThoughts math y evaluado en AMC23, AIME24, AIME25 y HMMT, por lo que es adecuado para generar soluciones paso a paso a problemas de nivel olimpiada.
- Generacion de candidatos multiples con verificacion: al soportar sampling a temperatura 1.0 con 12 completions por problema (Accuracy@12), puede integrarse en pipelines de best-of-N donde un verificador externo selecciona la respuesta correcta.
- Destilacion y fine-tuning como estudiante: al ser un modelo de 4B derivado por destilacion, sirve como base para experimentos de investigacion sobre tecnicas de distillation contrastiva.
- Tutor matematico interactivo: el formato conversacional permite construir asistentes que expliquen la resolucion de problemas paso a paso, aunque la ausencia de datos de contexto limita el uso en conversaciones muy largas.
- Evaluacion comparativa de metodos de destilacion: los checkpoints intermedios (step-10 a step-100) permiten analizar la evolucion del rendimiento durante el entrenamiento en experimentos de investigacion.
- Prototipado en entornos con recursos limitados: con 4B parametros, el modelo puede desplegarse en GPUs de consumo para pruebas de razonamiento matematico antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Mean Accuracy@12 (AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) | 32.07% (step-80) |

La evaluacion se realizo con thinking desactivado, 12 completions por problema, temperatura 1.0, top-p 1.0, sin corte top-k y limite de 16.384 tokens nuevos. No se han publicado resultados desglosados por benchmark ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 4B parametros en fp16 se necesitarian aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2-3 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: previsiblemente si (modelo de 4B), pero no confirmado en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-OPD2 | 4.022.468.096 | no disponible | Mean Accuracy@12 32.07% (5 benchmarks) | no disponible | Hugging Face |
| Qwen3-4B (base) | 4B (aproximado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen3-14B | 14B (aproximado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Qwen3-14B-Base | 14B (aproximado) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

Los modelos comparables directos son el estudiante base Qwen3-4B y las politicas de recompensa Qwen3-14B y Qwen3-14B-Base, pero no se aportan sus resultados en los mismos benchmarks en la informacion disponible.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion proporcionada; no se puede confirmar el uso comercial.
- Los idiomas soportados no estan declarados; la model card no confirma si el modelo mantiene capacidades multilingues de Qwen3.
- La longitud de contexto no esta indicada; se desconoce si conserva la ventana de contexto original de Qwen3-4B.
- El rendimiento reportado (32.07% de Accuracy@12) se midio con thinking desactivado; el comportamiento con thinking activado no esta documentado.
- El modelo esta especializado en matematicas; su rendimiento en tareas generales de generacion de texto, codigo o conversacion no esta evaluado.
- Riesgo de alucinacion: no hay datos especificos, pero al ser un modelo de 4B entrenado en matematicas, la generacion de contenido fuera de dominio puede ser menos fiable.
- Sesgos conocidos: no disponible.
- El checkpoint principal es step-80 de 100 pasos; no se documenta si el modelo converge o si checkpoints posteriores son mejores.
- No se han publicado resultados de benchmarks desglosados por tarea ni comparaciones con modelos similares.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD2
- Articulo: https://arxiv.org/abs/2612.15491
- Coleccion de modelos: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Checkpoint step-80: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD2/tree/step-80
