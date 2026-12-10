# zzzmahesh/gemma-4-E2B-it-weight-edited

## Resumen

Gemma 4 E2B-it weight-edited es una variante del modelo instruction-tuned `google/gemma-4-E2B-it` de Google, publicada por el usuario zzzmahesh, en la que se ha aplicado una unica edicion de pesos en forma cerrada (sin gradientes, sin LoRA ni fine-tuning) para corregir un fallo concreto de generacion de codigo en Python. El problema que aborda es que el modelo original, ante tareas de programacion que incluyen una llamada de test por nombre pero no la firma de la funcion, tiende a escribir la funcion con un nombre ligeramente distinto, lo que hace fallar todos los tests aunque la logica sea correcta. La edicion modifica dos tensores del modelo de lenguaje (la proyeccion de query de la capa 24 y la proyeccion de key de la capa 14) mediante sendos cambios de rango uno, y deja intactos el resto de pesos, incluidas las torres de vision y audio.

El modelo conserva la arquitectura, tokenizador, plantilla de chat, procesador y configuracion del original, por lo que se carga y se usa exactamente igual. El repositorio ocupa 10,3 GB y contiene 5.123.178.051 parametros en safetensors. La relevancia de esta ficha es metodologica: demuestra que una intervencion puntual sobre pesos, validada con un test estadistico de aceptacion, puede mejorar una metrica concreta (pass@1 en MBPP+ de 51,1% a 54,0%) sin degradar el rendimiento general medido (MMLU-Pro sin cambios, deriva KL de 0,0008 en prompts ajenos a codigo).

La publicacion es de diciembre de 2026, tiene cero descargas y cero likes en el momento de la consulta, y se distribuye bajo licencia Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, imagen, audio, video) con edicion de pesos en dos tensores de atencion |
| Parametros totales | 5.123.178.051 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google (familia Gemma 4, variante E2B instruction-tuned), con torres de vision y audio y pipeline any-to-any. Sobre ese checkpoint (revision `4adf157`) se aplico una edicion de pesos en forma cerrada, calculada en un solo paso a partir de lecturas del modelo mediante un arnes de medida, sin ningun paso de gradiente, optimizador, LoRA ni fine-tuning. Las pasadas forward se usaron solo para medir.

Los tensores modificados son `model.language_model.layers.24.self_attn.q_proj.weight` (forma 4096 x 1536, con 3.349.229 valores almacenados cambiados) y `model.language_model.layers.14.self_attn.k_proj.weight` (forma 512 x 1536, con 543.823 valores cambiados). Cada cambio es de rango uno antes del redondeo a bfloat16 (189.697 y 46.001 cambios calculados se redondean a cero). El resto de tensores, incluidos vision y audio, son identicos byte a byte al original (2.009 tensores verificados tras el guardado); el repositorio incluye `wsp_edits.json` como libro de cambios.

Mecanicamente, la atencion de la capa 24 lee las keys que calcula la capa 14 (las ultimas 20 capas reutilizan las keys de la capa 14) y seis de sus ocho cabezas pueden copiar el nombre bajo test. La edicion es un par bilineal: un cambio de rango uno en la proyeccion de query de la capa 24 sobre las cabezas 0, 1, 3, 5, 6 y 7, que detecta donde se esta escribiendo un nombre de funcion, y un cambio de rango uno en la proyeccion de key de la capa 14, que marca el nombre bajo test en la linea de test del prompt. Solo donde ambos detectores se activan sube la atencion de esas cabezas sobre el nombre bajo test, en una cantidad fija (2 en log-odds). Cada cambio por separado se mantuvo sin cambio medio en esos puntos. Dado que cinco capas (14, 19, 24, 29 y 34) leen las keys de la capa 14, el efecto en cada una se midio antes de escribir la edicion. El arnes, ejecutado de forma automatica sobre el checkpoint original con datos de desarrollo, reprodujo la misma edicion con los mismos pesos y no encontro una segunda edicion que pasara el test de aceptacion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (la model card menciona etiquetas think para el modo de razonamiento).
- Generacion de codigo en Python, con mejora especifica en la escritura correcta de nombres de funcion cuando el prompt incluye una llamada de test por nombre.
- Entrada multimodal any-to-any: imagen, video y audio (no evaluados tras la edicion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking desactivable; las metricas publicadas se obtuvieron con thinking off.

## Casos de uso

- Generacion de funciones Python a partir de tests: en pipelines donde el enunciado incluye una llamada de test por nombre pero no la firma, el modelo reduce los fallos por nombres de funcion inconsistentes, que es exactamente la clase de error que la edicion corrige (pass@1 en MBPP+ de 51,1% a 54,0%).
- Evaluacion de modelos editados en investigacion: sirve como caso de referencia reproducible para estudiar edicion de pesos en forma cerrada, con libro de cambios (`wsp_edits.json`) y protocolo de aceptacion estadistica documentado.
- Benchmarking de codigo con EvalPlus: util para comparar el efecto de una intervencion minima sobre MBPP+ y HumanEval+ manteniendo el resto del comportamiento del modelo base.
- Tareas multimodales de proposito general: al conservar intactas las torres de vision y audio, puede usarse como el modelo base en tareas de imagen, video y audio, aunque el autor advierte que no se evaluaron tras la edicion.
- Sustitucion directa del modelo base en aplicaciones existentes: tokenizador, plantilla de chat, procesador y configuracion son identicos, por lo que se puede desplegar sin cambios en el codigo de integracion.
- Analisis de sensibilidad a ediciones de pesos: permite medir como un cambio de rango uno en dos tensores de atencion afecta a la salida greedy en aproximadamente tres cuartas partes de los problemas de feedback, util para estudiar robustez y estabilidad de modelos editados.

## Benchmarks y rendimiento

Pass rate (pass@1) sobre todos los tests, incluidos los ocultos; modo thinking desactivado; decodificacion greedy, maximo 512 tokens nuevos; bfloat16 en CPU. MBPP+ y HumanEval+ son las versiones de EvalPlus (evalplus 0.3.1). El margen "+/-" es un error estandar de la diferencia, medido problema a problema.

| Conjunto | Modelo original | Este modelo | Cambio |
|---|---|---|---|
| MBPP+ (378 problemas) | 51,1% | 54,0% | +2,9 +/- 0,9 |
| HumanEval+ (164 problemas) | 62,8% | 62,8% | +0,0 +/- 1,2 |
| 400 problemas estilo MBPP de otra fuente, nunca leidos durante el trabajo | 65,25% | 67,25% | +2,0 +/- 1,1 |

En los datos de desarrollo usados por el test de aceptacion (problemas fuera de MBPP+ y HumanEval+): de 44,8% a 48,7% en el split de feedback (+4,0 +/- 1,3; 353 problemas) y de 38,7% a 42,8% en el split de confirmacion (+4,1 +/- 1,9; 194 problemas). El panel de control se mantuvo dentro de limites: deriva de salida KL 0,0008 en prompts ajenos a codigo, texto general +0,0067 nats por token, MMLU-Pro sin cambios.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 5.123.178.051 parametros en bfloat16 el peso ronda los 10,3 GB (tamano del repositorio), por lo que la inferencia en bfloat16 requiere al menos ese orden de memoria mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. Las mediciones publicadas se hicieron en CPU con bfloat16.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos en bfloat16 es ajustado en GPUs de 12-16 GB y requeriria cuantizacion para holgura, pero no hay datos publicados al respecto.
- Opciones de despliegue: transformers (libreria indicada en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP+ (pass@1) | HumanEval+ (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma 4 E2B-it weight-edited (este) | 5.123.178.051 | no disponible | 54,0% | 62,8% | Apache-2.0 | Hugging Face (zzzmahesh) |
| google/gemma-4-E2B-it (original) | 5.123.178.051 | no disponible | 51,1% | 62,8% | Apache-2.0 | Hugging Face (Google) |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion proporcionada es contra el modelo base. No se dispone de resultados de otros modelos comparables.

## Limitaciones y advertencias

- Una sola clase de fallo y un solo formato de prompt: la mejora se da en prompts que incluyen una llamada de test y ninguna firma de funcion. HumanEval+ proporciona la firma en el prompt y no gana nada. Ninguna edicion abordo la logica del programa.
- El modo de razonamiento activado no se midio; todas las cifras son con thinking off.
- La edicion alcanza ampliamente: el cambio en las keys lo leen cinco capas y modifica la respuesta greedy de aproximadamente tres cuartas partes de los problemas de feedback en algun punto, la mayoria de las veces sin cambiar si el problema se supera.
- Los benchmarks se consultaron dos veces para este modelo: la primera midio un paso en tiempo de inferencia sobre el modelo original, la segunda el modelo editado. La edicion se diseno y acepto solo con datos de desarrollo.
- Solo se abordo codigo Python; las entradas de imagen, video y audio no se evaluaron tras la edicion.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, igual que el original; el autor remite al enlace de licencia de Gemma 4 de Google para los terminos aplicables.
- El paso en tiempo de inferencia medido sobre el modelo original (muestrear mas respuestas y quedarse con la primera que pasa el test del prompt) alcanza 55,8% en MBPP+ y 70,7% en HumanEval+, a costa de generaciones extra, pero no forma parte de este checkpoint y el test de ejemplo es un juez debil.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/gemma-4-E2B-it-weight-edited
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- EvalPlus (evalplus 0.3.1): no disponible en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
