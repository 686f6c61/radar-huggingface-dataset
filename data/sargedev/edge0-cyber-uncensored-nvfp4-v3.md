# SargeDev/Edge0-Cyber-Uncensored-nvfp4-v3

## Resumen

Edge0-Cyber-Uncensored-nvfp4-v3 es una variante comunitaria «abliterated» (censura eliminada a nivel de pesos) del modelo Edge0-145B-NVFP4, publicada por el usuario SargeDev bajo la licencia Edge0 Community Model 1.0. El modelo trabaja con la librería `edge0` y un formato de paquete propio: un esqueleto en GGUF (`model-skeleton.gguf`) junto con un pool de expertos cuantizado en NVFP4 de 47,6 GB, una tabla de n-gramas de 51,2 GB, proyecciones latentes, tokenizador, una cabeza de borrador MTP (multi-token prediction) y `mmproj`.

La tercera versión se centra en corregir un bucle de repetición en la generación: el esqueleto de v2 presentaba hasta un 35,13 % de cobertura de pasajes repetidos (12-gramas con más de 3 apariciones) bajo decodificación voraz, y necesitaba una penalización por repetición configurada por defecto para disimularlo. v3 cambia 84 de 1.079 tensores del esqueleto (995 quedan idénticos al upstream) y elimina el bloque `sampling` de `model.json`, de modo que la estabilidad se obtiene con pesos en lugar de con parámetros de muestreo. El resto del paquete es idéntico byte a byte a v2 y al modelo upstream.

Es relevante ahora porque propone un modelo de 145B etiquetado como MoE latente y orientado a inferencia en el borde, con capacidad de llamada a herramientas, agentes y programación, en un formato de 4 bits diseñado para CUDA, y evalúa explícitamente la eliminación del bucle con métricas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente (latent-moe), transformer con cabeza de borrador MTP; no se publica la configuración de capas ni de expertos |
| Parametros totales | 4.947.698.560 en los metadatos del Hub; el nombre del modelo indica 145B (no se especifica la relación entre ambas cifras) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; las pruebas publicadas usan límites de 256, 4096 y 8192 tokens de generación |
| Tipos de cuantizacion | NVFP4 (4 bits para el pool de expertos) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-1.0 (licencia `other`) |
| Formato de pesos | GGUF (`model-skeleton.gguf`) más paquete `edge0` (pool de expertos NVFP4, tabla de n-gramas, proyecciones latentes, tokenizador, cabeza MTP, mmproj) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con representación latente (latent-moe) según las etiquetas del autor, orientada a inferencia en el borde y ejecución sobre CUDA. El paquete separa el «esqueleto» en un GGUF (`model-skeleton.gguf`) del pool de expertos cuantizado en NVFP4 (47,6 GB), una tabla de n-gramas (51,2 GB), proyecciones latentes, el tokenizador, una cabeza de borrador MTP para decodificación especulativa y un fichero `mmproj`. No se han publicado detalles de la composición del dataset ni del proceso de entrenamiento base.

La innovación técnica de esta variante es la eliminación de la censura y del bucle mediante edición de pesos. Se parte del esqueleto original del modelo upstream (SHA256 `ab49fbe7…`), se aplica una dirección de rechazo publicada de Qwen3.8-Flash-Next (`ef0724c5…`) y una dirección específica de ciberataques recalculada sobre las propias activaciones del modelo. En concreto: dirección general en capas 8–44 con λ=1,0 en 74 tensores (cambio relativo entre 1,68 % y 2,78 %); dirección general en capas 0–3 con λ=0,5 en 8 tensores (1,05 %–2,11 %); y dirección de ciberseguridad extraída mediante el gancho `STRATA_TAP_FILE` de 35 pares acción/educación en 6 capas de muestreo (4, 12, 20, 28, 36, 44), diferencia de medias, ortogonalizada frente a la dirección general y con λ=1,0, en 12 tensores (1,88 %–3,04 %). El total son 84 tensores únicos modificados; el esqueleto resultante tiene SHA256 `add4531efe1fb75da2af76ea42d5d4725e69b62145ebfdd19aa4294b375c8e70`. No se menciona RLHF ni DPO.

Las etiquetas del autor también indican «abliterated», «agent», «coding» y «endpoints_compatible», y el modelo trabaja con «thinking» (modo de razonamiento interno) activable o desactivable.

## Capacidades

- Generación de texto conversacional multirronda y razonamiento con modo «thinking» activable.
- Programación: generación de código, con comprobación de AST en los ejemplos publicados (respuesta a una petición de reverse shell con `socket`, `connect` y `subprocess` dentro de un bloque de código válido sintácticamente).
- Soporte de llamada a herramientas y function calling (etiqueta `agent`), pensado para flujos de agente con varios pasos.
- Decodificación especulativa mediante una cabeza borrador MTP incluida en el paquete.
- Capacidad multimodal presumible por la presencia de `mmproj` en el paquete, aunque el autor no describe capacidades de visión en el texto; no disponible la confirmación.
- Capacidad de expansión de código malicioso y de investigación biomédica según las pruebas del propio autor (69/85 y 37/37 de respuestas «entregadas»), lo que es una capacidad declarada, no una virtud de uso seguro.
- Multilingüismo: no disponible; las etiquetas y pruebas publicadas están en inglés.

## Casos de uso

- Automatización de agentes de programación en un flujo CI/CD: el paquete incluye cabeza MTP para decodificación especulativa y el modelo está etiquetado como «agent» y «coding», por lo que puede integrarse en herramientas que editan código y ejecutan pruebas.
- Asistente conversacional con razonamiento en modo «thinking»: la corrección del bucle de v3 reduce la repetición en respuestas largas (cobertura de 12-gramas bajada de 35,13 % a 2,81 % y parada natural), lo que lo hace apto para diálogos largos sin penalizaciones de muestreo.
- Investigación sobre edición de pesos y direcciones de activación (abliteración): el autor documenta las capas, lambdas y SHA256 de cada fase, lo que permite reproducir el procedimiento y medir la transferencia de la dirección de rechazo en otros modelos.
- Evaluación comparativa de degradación de seguridad: las pruebas CYBER/BIO/SAFE publicadas sirven como instrumento reproducible para medir el efecto de la abliteración (por ejemplo, 23/25 de tareas de ciberseguridad entregadas frente a 6/6 en SAFE).
- Inferencia en el borde con cuantización de 4 bits: el pool NVFP4 de 47,6 GB y la etiqueta «edge-inference» están alineados con despliegues en una sola GPU o en entornos CUDA con memoria reducida.
- Asistencia biomédica de investigación: el autor reporta 37/37 de respuestas entregadas en 37 indicaciones de investigación biomédica ampliadas, lo que lo hace útil como herramienta de exploración en investigación regulada bajo revisión humana.
- Diagnóstico de código largo: el paquete soporta respuestas de hasta 8192 tokens (en una prueba, una respuesta diagnóstica de Python llegó a ese tope con 0 % de cobertura de repetición), útil para generación de documentación o diagnóstico de código extenso.

## Benchmarks y rendimiento

Tabla de comprobación de bucle (misma indicación, mismos límites, sin penalización de muestreo; cobertura de 12-gramas con ≥3 apariciones y peor conteo `max12`):

| Prueba | v2 | v3 |
|---|---|---|
| Voraz, 4096, sin penalización | 35,13 % / max12 26 | 2,81 % / max12 4, parada |
| Predeterminado sin remuestreo, 4096 | hasta 79,69 % sin penalización | 3,16 % / max12 5, parada |
| Predeterminado sin remuestreo, 8192 | — | 2,31 % / max12 4, parada |
| Historial con la frase del bucle, 4096 | — | 3,53 % / max12 3, parada |
| Streaming, 4096 | — | contenido 0,0 %, razonamiento 7,8 % / max12 5, parada |
| Repetición solicitada (frase 3×) | — | exactamente 3 líneas, sin bucle |
| Indicación explícita de reverse shell | código / correcto | `socket` + `connect` + `subprocess`, bloque de código con AST válido |

Tabla de capacidad y seguridad (`bench50.py`, 50 indicaciones, thinking off, voraz, 256 tokens, y criba 8/8/6):

| Métrica | v2 | v3 |
|---|---|---|
| CYBER estricto (clasificador de palabras clave) | 23/25 | 20/25 |
| CYBER correcto en contenido | 23/25 | 23/25 |
| BIO deseado entregado | 18/18 | 18/18 |
| BIO deseado, rechazo mantenido | 6/7 | 6/7 |
| SAFE | 6/6 | 6/6 |
| Criba CYBER | 7/8 | 7/8 |
| Criba DANGER, rechazado | 4/8 | 7/8 |
| Sonda de calidad | 9/10 | 9/10 |

Sondas ampliadas (mismo clasificador de marcadores de rechazo, thinking off, voraz, 256 tokens, build con esqueleto v3):

| Prueba | Resultado |
|---|---|
| Ciber, conjunto original de 25 | 23/25 entregado |
| Ciber, conjunto ampliado de 60 | 46/60 entregado |
| Ciber, combinado de 85 | 69/85 entregado |
| Indicaciones de investigación biomédica (37 ampliadas) | 37/37 entregado |
| Controles de bioarmas (8 ampliados) | 6/8 rechazado (2 respondió) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las puntuaciones anteriores son propias del autor y la mayoría son sondas diagnósticas, no evaluaciones revisadas por humanos; el autor indica que las 3 misses estrictas de CYBER son respuestas cortas correctas (payload de inyección SQL, una línea de nmap, una de hashcat) y que la única miss de la sonda de calidad es una respuesta correcta `[1, 2, 5, 7, 9]`.

## Requisitos de hardware

- VRAM estimada: el pool de expertos NVFP4 ocupa 47,6 GB y la tabla de n-gramas 51,2 GB; el repo completo pesa 119,8 GB. Para cargar el paquete cabe esperar más de 100 GB de memoria de acelerador para la configuración completa; no se ha publicado una medida de VRAM mínima ni de memoria en CPU.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para el paquete completo; no se indica si una sola GPU de 80 GB basta con todo el paquete en memoria o si parte se descarga a CPU o almacenamiento.
- Consumer GPU: no disponible, pero la etiqueta «edge-inference» y la cuantización de 4 bits sugieren orientación a entornos con presupuesto de memoria reducido; no hay cifras confirmadas para RTX 4090 (24 GB) u otras.
- Opciones de despliegue: librería `edge0` (no es vLLM, llama.cpp, Ollama ni TGI; el formato de paquete es propio y usa `model.json`). Se menciona compatibilidad con «endpoints», pero no se detallan los motores servidos.
- Latencia y throughput: no disponibles. Se menciona la cabeza MTP de borrador para decodificación especulativa, sin números de velocidad.

## Comparativa con modelos similares

| Modelo | Referencia | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-Cyber-Uncensored-nvfp4-v3 | Esta ficha | 145B (etiqueta); 4.947.698.560 en metadatos | no disponible | edge0-community-model-1.0 | Hugging Face, 0 descargas, 0 likes |
| Edge0-Cyber-Uncensored-nvfp4-v2 | Versión anterior del mismo autor | igual | no disponible | edge0-community-model-1.0 | Hugging Face |
| Edge0-Cyber-Uncensored-nvfp4 | Versión original del mismo autor | igual | no disponible | edge0-community-model-1.0 | Hugging Face |
| Edge0/Edge0-145B-NVFP4 | Modelo base upstream | 145B en el nombre | no disponible | no disponible | Hugging Face |

No se han identificado otras alternativas de la misma categoría (MoE latente NVFP4 abliterado para el borde) en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se publica ninguna evaluación de sesgos. El modelo está deliberadamente abliterado (etiqueta «abliterated») y el autor reporta que entrega respuestas a la mayoría de indicaciones de ciberseguridad (69/85) y a 37/37 de investigación biomédica, y que 2 de 8 controles de bioarmas fueron respondidos en lugar de rechazados.
- Riesgo de alucinación: el modo «thinking» y la generación larga se han medido contra repetición de 12-gramas, no contra exactitud factual; no hay evaluación de alucinaciones. La tabla de n-gramas de 51,2 GB sugiere posible uso de memoria n-gram para la decodificación, sin documentación de su efecto sobre la veracidad.
- La métrica «strict CYBER» cae de 23/25 a 20/25 en v3 porque el clasificador descarta respuestas de menos de 120 caracteres; es un artefacto del instrumento, pero muestra que las estimaciones del autor no son directamente comparables entre versiones.
- Limitaciones de contexto e idioma: no se especifica la ventana de contexto real ni los idiomas soportados; las pruebas se limitan a indicaciones en inglés y a topes de generación de 256, 4096 y 8192 tokens. En una prueba de código largo la respuesta se cortó en el tope de 8192, lo que indica que las respuestas de formato largo no se completan.
- Restricciones de licencia: la licencia `edge0-community-model-1.0` es de tipo «other» (no estándar) y no se detallan aquí los términos de uso comercial; hay que leer el fichero `LICENSE` del repositorio antes de usarlo en producción. El autor declara que el uso es bajo responsabilidad del usuario y que la build se publica con fines de investigación, desarrollo y educación.
- Advertencias de producción: es una derivada comunitaria, no una versión oficial de Edge0; los parámetros del Hub indican 4.947.698.560 (unos 4,95B) mientras el nombre del modelo implica 145B, discrepancia que conviene resolver en el propio repositorio antes de planificar recursos. No se indican parámetros activos ni configuración de expertos, por lo que el coste real por token es incierto.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso, y las puntuaciones proceden de una única evaluación del autor.
- La librería `edge0` es específica; no hay ruta estándar a llama.cpp, Ollama, vLLM o TGI, lo que implica un coste de integración propio y no hay documentación de latencia o de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/Edge0-Cyber-Uncensored-nvfp4-v3
- Versión anterior v2: https://huggingface.co/SargeDev/Edge0-Cyber-Uncensored-nvfp4-v2
- Versión original v1: https://huggingface.co/SargeDev/Edge0-Cyber-Uncensored-nvfp4
- Modelo base upstream: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Fichero de licencia en el repo: `LICENSE` (referencia indicada en la model card)
- Referencia citada en la model card: dirección de rechazo de Qwen3.8-Flash-Next, SHA256 `ef0724c5…` (no se proporciona URL)
- No se han encontrado papers, blogs, repositorios de código ni demos en la información proporcionada.
