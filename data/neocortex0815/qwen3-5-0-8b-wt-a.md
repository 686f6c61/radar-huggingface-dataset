# NeoCortex0815/Qwen3.5-0.8B-WT-A

## Resumen

Qwen3.5-0.8B-WT-A es un modelo de investigación publicado por Dave Uhlemann (NeoCortex), un investigador independiente, a partir del modelo base Qwen/Qwen3.5-0.8B. No se trata de un fine-tuning convencional: es una edición directa de los pesos del modelo base, sin entrenamiento, que incorpora un mecanismo denominado "trigger de cierre condicionado por verdad" (WT). El objetivo es estudiar si la señal interna de veracidad del modelo puede hacer que este cierre su propio razonamiento justo después de haber escrito un valor correcto, en lugar de seguir divagando o entrar en bucles.

El modelo acompaña al informe "Knowing Is Not Committing" (versión 0.6, no revisado por pares) y se enmarca en la línea de investigación de programación en el espacio de pesos (weight-space programming) iniciada por MIT CSAIL. La edición combina dos intervenciones: una dirección de bucle propia derivada de las transcripciones del propio modelo sin editar, y una compuerta de verdad en la capa 15 que reescribe 16 neuronas MLP poco activas para empujar el cierre del razonamiento cuando el modelo ha escrito un valor que su sonda interna marca como verdadero.

Con 873 millones de parámetros y licencia Apache 2.0, es un modelo pequeño pensado para experimentación en interpretabilidad y edición de modelos, no para producción general. Su relevancia actual radica en que explora si la honestidad y el compromiso con la respuesta pueden originarse dentro del modelo en lugar de imponerse desde fuera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B base), edición de pesos sin entrenamiento |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el informe usa hasta 32.768 tokens nuevos de generación) |
| Tipos de cuantizacion | q8_0 (GGUF incluido en el repo); el modelo en safetensors está en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de 873 millones de parámetros. Sobre esa base no se aplica ningún entrenamiento: las modificaciones se escriben directamente en los pesos mediante dos ediciones. La primera es una dirección de bucle propia aplicada en las capas 15 y 19, siguiendo la receta de MIT CSAIL (top-64 columnas, α = 6), pero con una dirección derivada de las transcripciones del propio modelo sin editar (coseno de 0,76 y 0,77 respecto a la de MIT). La segunda es el trigger WT en la capa 15, que reescribe 16 neuronas MLP raramente activas: la compuerta lee una dirección de verdad de una sonda lineal congelada por encima de un umbral alto (solo el 2 % de los candidatos incorrectos lo superan), la neurona `up` detecta que acaba de terminar un candidato de respuesta y la neurona `down` empuja a lo largo del gradiente de cierre medido de la etiqueta de cierre de razonamiento.

El resultado es un mecanismo que, cuando el modelo ha escrito un valor que su propia señal interna marca como verdadero, lo empuja a cerrar el razonamiento. El informe señala que este cierre forzado no equivale a un cierre propio: en la mayoría de los casos el modelo reabre el razonamiento antes de entregar la respuesta final. La innovación técnica principal es, por tanto, metodológica: demuestra que una señal de verdad interna puede accionar una compuerta en los pesos y que el efecto es medible en problemas nuevos, aunque el modelo todavía no adopta ese cierre como propio.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (etiquetas think).
- Razonamiento matemático: el informe evalúa sobre problemas de MATH y MATH-500.
- Seguimiento de instrucciones: evaluado con IFEval (120 prompts, nivel estricto).
- Capacidad de imagen a texto declarada en el pipeline (image-text-to-text), heredada del modelo base.
- Cierre de razonamiento condicionado por una señal interna de verdad (mecanismo WT), con reapertura posterior del razonamiento en la mayoría de los casos.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo una sonda lineal de verdad puede conectarse a neuronas MLP concretas y producir un cambio de comportamiento medible, usando el modelo como banco de pruebas reproducible.
- Estudio de bucles de razonamiento: comparar las transcripciones del modelo con y sin el trigger WT para caracterizar cuándo el modelo escribe el valor correcto y sigue divagando, y cuándo cierra.
- Experimentos de edición de pesos: replicar la receta de dirección de bucle (top-64 columnas, α = 6) sobre otras capas o modelos pequeños para validar la metodología de programación en el espacio de pesos.
- Evaluación de honestidad y calibración: usar la sonda de verdad congelada y el umbral del 2 % para estudiar la relación entre la señal interna y la respuesta final en tareas de matemáticas.
- Docencia y divulgación: un modelo de menos de 1.000 millones de parámetros que cabe en hardware de consumo y permite demostrar en clase conceptos de edición de modelos sin entrenamiento.
- Reproducción de resultados: el repositorio incluye el archivo GGUF q8_0 exacto (con SHA-256 documentado) usado en todas las mediciones del informe, lo que facilita la verificación independiente con llama.cpp.
- Línea de base para comparativas: servir como referencia frente a otras ediciones (la de MIT, SGNE-CC de Igor M. Zhuk) en estudios sobre compromiso con la respuesta a esta escala.

## Benchmarks y rendimiento

Resultados del informe (modo thinking, temperatura 0,6, top-p 0,95, top-k 20, presencia 1,5, hasta 32.768 tokens nuevos, semilla 0, llama.cpp con el archivo q8_0 del repositorio):

| Métrica | Sin editar | Edición de MIT | WT-A |
|---|---|---|---|
| 50 problemas nuevos de entrenamiento de MATH: correctos | 5 | 20 | 19 |
| … el valor correcto aparece en el razonamiento | 24 | 29 | 26 |
| … de esos, comprometidos (respuesta final correcta) | 21 % | 69 % | 65 % |
| … parada por bucle o tope de 32K | 90 % | 46 % | 50 % |
| MATH-500 problemas 161–300 (confirmación): correctos de 140 | no disponible | 82 | 63 |
| IFEval, 120 prompts, nivel estricto | no disponible | 87 | 70 |

Resultados adicionales citados en el informe:

| Prueba | Resultado |
|---|---|
| Cierre dentro de 64 tokens tras el valor correcto en MATH-500 161–300 (H-WT2, pre-registrado) | WT-A 65 % (55 de 85); edición de MIT 36 % (37 de 102); Fisher unilateral p = 0,0001 |
| Conjunto de desarrollo (60 problemas) | 33 vs. 26 correctos frente al mismo modelo sin trigger (segunda semilla: 35 vs. 28); 64 % menos tokens en problemas que ambos resuelven |
| Reapertura tras cierre por trigger (161–300) | 77 % de todos los cierres; 60 de sus 63 ejecuciones correctas; frente al 16 % de la edición de MIT |
| IFEval como control de daño pre-registrado | 70, entre los límites fijados (confirmado a ≥ 72, refutado a ≤ 64); la dirección de bucle propia sin trigger obtiene 74 (p = 0,54) |

Los resultados marcados como descriptivos en el informe no constituyen confirmación estadística. La compuerta pre-registrada para una afirmación confirmatoria quedó cerrada porque la comprobación de la sonda de verdad sobre las nuevas transcripciones falló.

## Requisitos de hardware

- VRAM estimada: con 873 millones de parámetros, en bf16 ocupa aproximadamente 1,7 GB de pesos; en q8_0, alrededor de 0,9 GB, más el overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para q8_0 con contexto moderado; una RTX 3060, RTX 4060 o superior es suficiente. Para contexto de 32K conviene una GPU con 8-12 GB o más.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM, incluso con contexto largo.
- Opciones de despliegue: llama.cpp (usado en todas las mediciones del informe con el archivo q8_0), transformers con safetensors en bf16, y presumiblemente Ollama y vLLM aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada. El informe menciona que el trigger reduce un 64 % los tokens en problemas que ambos resuelven, lo que implica una mejora de eficiencia en esos casos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 161–300 (correctos de 140) | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-WT-A | 873 M | no disponible | 63 | 70 | Apache 2.0 | Hugging Face (262 descargas) |
| Edición de MIT (weight-space programming) | mismo base | no disponible | 82 | 87 | no disponible | Hugging Face (página de discusión enlazada) |
| SGNE-CC (Igor M. Zhuk) | misma escala | no disponible | no disponible (el informe indica que compromete más a menudo a esta escala) | no disponible | no disponible | no disponible |
| Qwen3.5-0.8B sin editar | 873 M | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las ediciones del mismo modelo base evaluadas en el informe. No se dispone de datos de benchmarks frente a otros modelos pequeños de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación no revisado por pares: el informe asociado (versión 0.6) es un documento de trabajo y los resultados marcados como descriptivos no están confirmados estadísticamente.
- El cierre forzado no es un cierre propio: tras el trigger, el modelo reabre el razonamiento en el 77 % de los cierres en MATH-500 161–300, lo que indica que el mecanismo no logra que el modelo adopte el cierre como decisión propia.
- Rendimiento inferior a la edición de MIT en problemas nuevos de MATH-500 (63 frente a 82 correctos de 140) y en IFEval (70 frente a 87).
- La compuerta pre-registrada para una afirmación confirmatoria quedó cerrada porque la comprobación de la sonda de verdad sobre las nuevas transcripciones falló.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; el mecanismo se basa en una sonda de verdad con un umbral que deja pasar el 2 % de candidatos incorrectos.
- Idiomas soportados no documentados.
- Longitud de contexto del modelo base no especificada en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es una edición de investigación sin garantías de robustez en producción.
- El nombre interno del archivo GGUF ("Qwen3.5 0.8B Ergo zigA") difiere del nombre del repositorio; se conservó para mantener el checksum documentado.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoCortex0815/Qwen3.5-0.8B-WT-A
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Informe PDF: https://neocortex0815.github.io/knowing-is-not-committing/Knowing_Is_Not_Committing_v0.6.pdf
- DOI del informe: https://doi.org/10.5281/zenodo.24601235
- Código, datos y registro de pre-registro: https://github.com/NeoCortex0815/knowing-is-not-committing
- Página del proyecto: https://neocortex0815.github.io/knowing-is-not-committing/
- Discusión en la página de la edición de MIT: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming/discussions/4
- ORCID del autor: https://orcid.org/0009-0000-6926-7000
