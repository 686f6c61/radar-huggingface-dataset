# podarok/mistral5-nano-dflash2-cortex-uk

## Resumen
podarok/mistral5-nano-dflash2-cortex-uk es un adaptador de corrección de estado oculto (denominado "Cortex") y una configuración de prefilling para Mistral 5 Nano, un modelo mixto MoE de 95.000 millones de parámetros totales y 7.000 millones activos. Lo publica el usuario podarok sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview y el modelo borrador tlwu/NemoChonk-Nano-95B-A7B-DFlash2. No es un modelo nuevo: no modifica ni reentrena los pesos principales, sino que mejora la generación especulativa en ucraniano y fuerza al modelo a razonar en ese idioma mediante prefilling.

El adaptador (archivo `ukrainian-r224.adapter`, 5,5 MB) es una corrección de rango bajo (rango 224) de dos matrices de 224 × 3.072 aplicada al estado oculto del modelo borrador antes de su cabeza de salida, activa únicamente tras tokens con caracteres cirílicos. El prefilling inserta una apertura en ucraniano tras la etiqueta think inicial para que el razonamiento continúe en ese idioma.

Es relevante para quienes despliegan modelos de razonamiento en ucraniano y observan que el modelo piensa en inglés aunque responda en ucraniano: las pruebas del autor reportan un aumento de la proporción de letras cirílicas en el razonamiento del 11 % al 74 % y una mejora de velocidad del 7 % en un test pequeño de 10 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Mixture of Experts (MoE) de 95B con 7B activos; el artefacto publicado es un adaptador de rango bajo (rango 224) sobre el estado oculto del modelo borrador DFlash2 |
| Parametros totales | 95.000 millones (modelo base); 5,5 MB el archivo adaptador `ukrainian-r224.adapter` |
| Parametros activos | 7.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización GGUF, con ejemplo UD-IQ2_XXS (2 bits) de unsloth en las pruebas del autor |
| Idiomas soportados | Ucraniano (uk) e inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con enlace a LICENSE) |
| Formato de pesos | Adapter propio para el motor Splash (archivo `.adapter`, 5,5 MB); el modelo base se usa en GGUF |

## Arquitectura y entrenamiento
El modelo base Mistral 5 Nano es un transformer MoE con 95.000 millones de parámetros totales y 7.000 millones activos. La generación se acelera con DFlash2, un modelo borrador de decodificación especulativa: el borrador propone los siguientes tokens y el modelo principal los verifica en bloque, aceptando los que coinciden. En ucraniano, el primer token propuesto por el borrador acertaba solo el 24 % de las veces en las pruebas del autor.

El adaptador "Cortex" aplica la corrección `h' = h + |h| · upᵀ tanh(down · h / |h|)`, con `down` y `up` matrices de 224 × 3.072, únicamente tras tokens que contengan caracteres cirílicos, de modo que el texto en inglés y el código permanecen intactos. Se entrenó partiendo de 800 prompts elaborados a partir de texto web ucraniano (797 públicos en el dataset `podarok/ukrainian-kobza-prompts`), registrando los estados ocultos del borrador y los tokens elegidos por Mistral; solo se entrenaron `down` y `up`, manteniendo congelados el modelo principal, el borrador y la cabeza de salida. Como control, una versión hermana de rango 64 entrenada con tokens barajados no obtuvo ganancia, aunque el control no se repitió para el archivo publicado.

El prefilling consistió en iniciar el pensamiento en ucraniano insertando tras la etiqueta think inicial una frase cuyo final queda a medias ("Отже,"), de modo que el modelo completa la idea; un filete de instrucción en el prompt de sistema no funcionó en la prueba (5 de 5 pensamientos en inglés).

## Capacidades
- Generación de texto y razonamiento en modo pensamiento (etiquetas think) en ucraniano e inglés.
- Decodificación especulativa acelerada mediante el modelo borrador DFlash2 con el adaptador Cortex.
- Mejora de coherencia lingüística del razonamiento en ucraniano (proporción de cirílico del 11 % al 74 % en la primera prueba).
- Preservación de código, comandos, rutas y nombres en su idioma original (1 de 345 fragmentos de código modificados con la apertura ucraniana).
- Compatibilidad con caché de prompt: la apertura devuelta al cliente mantiene el acierto de caché en la siguiente petición.
- No modifica la selección de tokens de Mistral: el adaptador solo acelera, no cambia las palabras.
- Soporte de tool calling: no medido.
- Capacidades multilingües: solo uk y en documentados.
- Capacidades de visión, audio o agentes: no disponibles en la información.

## Casos de uso
- Despliegue en Apple silicon con Splash: usar el fork `ec/mistral5-reasoning-seed` con `--draft-adapter ukrainian-r224.adapter` y `--reasoning-opening` para acelerar la generación de Mistral 5 Nano en cuantización 2 bits y obtener razonamientos en ucraniano.
- Asistentes y chatbots en ucraniano: la apertura en ucraniano reduce la deriva del razonamiento a inglés, lo que mejora la coherencia cultural y lingüística de respuestas en producción.
- Generación de documentación técnica en ucraniano con código incluido: el prefilling preserva comandos, rutas y nombres sin traducción (solo 1 de 345 fragmentos alterado en la prueba), útil en documentación de desarrollo.
- Aceleración de inferencia en Mac: el adaptador eleva los tokens aceptados por pasada de 1,42 a 1,68 y las velocidades de 41,7 a 44,6 tokens/s en un test de 10 preguntas, útil para prototipado local en M3 Pro.
- Evaluación de modelos de razonamiento bilingües: el dataset público `ukrainian-kobza-prompts` (797 prompts) permite replicar y auditar el entrenamiento del adaptador.
- Investigación sobre control de idioma del razonamiento: la técnica de prefilling sobre etiquetas think es reutilizable en otros motores que permitan texto tras la etiqueta de apertura, útil para experimentos de alineación lingüística.
- Despliegue de bajo consumo de memoria: combinado con la cuantización UD-IQ2_XXS (2 bits) de unsloth, el modelo 95B-A7B cabe en un MacBook con 36 GB de memoria, útil en entornos de cómputo limitado.

## Benchmarks y rendimiento

| Prueba | Sin apertura / adaptador | Con apertura / adaptador |
|---|---|---|
| Razón con cirílico: 12 preguntas, esfuerzo bajo, temperatura 0 | 11 % | 74 % |
| Razón con cirílico: 16 preguntas, esfuerzo alto, temperatura 1 | no medido | 67 % (62 % excluyendo fragmentos en ruso) |
| Tokens aceptados por pasada (20 preguntas, estados registrados) | 1,42 | 1,68 |
| Tokens por segundo (10 preguntas en ucraniano) | 41,7 | 44,6 |

Notas de la prueba: con la apertura, 3 de 12 razonamientos en la primera prueba derivaron al ruso y uno entró en bucle sin respuesta; en la segunda prueba, 6 de 16 derivaron al inglés (entre ellas las de Rust y Python) y 2 pasaron a ruso durante fragmentos enteros. La retención se debilita con la longitud: 74 % en el primer cuarto del pensamiento frente a al 60 % en el último. No se midió si las respuestas son igual de buenas tras pensar en ucraniano que en inglés, ni tool calling, ni cuánto ayuda el adaptador dentro de razonamientos en ucraniano. Otro archivo no público del mismo rango, entrenado con 1.310 textos, aceleró la generación un 6,1 % sobre 161 preguntas (intervalo del 95 %: 4,9 a 7,3).

## Requisitos de hardware
- Las pruebas se realizaron en un MacBook con Apple M3 Pro y 36 GB de memoria usando la cuantización de 2 bits UD-IQ2_XXS de unsloth, indicando que el modelo cabe en memoria unificada de 36 GB.
- VRAM estimada para otras cuantizaciones, GPU recomendadas (A100, H100, RTX 4090) y si cabe en GPU de consumo: no disponibles en la información proporcionada.
- Opciones de despliegue: fork de Splash, rama `ec/mistral5-reasoning-seed`, con opciones `--draft-model`, `--draft-adapter` y `--reasoning-opening`. Otros motores no han sido probados por el autor; el prefilling debería funcionar en cualquier motor que permita texto tras la etiqueta de apertura.
- Rendimiento: 41,7 tokens/s sin adaptador y 44,6 tokens/s con adaptador en 10 preguntas en ucraniano sobre M3 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| podarok/mistral5-nano-dflash2-cortex-uk | 95B totales / 7B activos (base), adaptador 5,5 MB | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes, sobre el base y DFlash2 | Mejora de razonamiento en ucraniano y velocidad especulativa |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | Modelo base en Hugging Face | Sin adaptador ni apertura en ucraniano |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible | no disponible | no disponible | Modelo borrador en Hugging Face | Sin corrección para ucraniano |

## Limitaciones y advertencias
- El idioma del razonamiento no se mantiene siempre: 6 de 16 pensamientos derivaron al inglés y 2 a ruso en la prueba de esfuerzo alto; la proporción de cirílico baja del 74 % al 60 % entre el primer y el último cuarto del razonamiento.
- Riesgo de alucinación y errores lingüísticos documentados: algunas respuestas contenían formas verbales incorrectas y una palabra inexistente; un razonamiento quedó en bucle sin respuesta.
- No se ha medido si la precisión de las respuestas empeora al razonar en ucraniano en lugar de en inglés; el paper de referencia (arXiv 2505.22888) indica que el precio del prefilling es pérdida de precisión, no medido aquí.
- El adaptador fue entrenado principalmente con respuestas, no con razonamientos, por lo que su efecto dentro de pensamientos en ucraniano no está medido.
- El tamaño de muestra de velocidad es pequeño (10 preguntas); solo el archivo no público de rango equivalente se probó sobre 161 preguntas.
- El adaptador solo funciona en el fork de Splash indicado y con la rama concretada; no hay pruebas en vLLM, llama.cpp, Ollama o TGI.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other" con condiciones propias; revisar el archivo LICENSE antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y tamaño 0,0 GB, lo que sugiere que el archivo puede no estar subido o ser reciente; comprobar la disponibilidad del adaptador antes de integrarlo.
- Sesgos concretos conocidos: no disponibles en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/podarok/mistral5-nano-dflash2-cortex-uk
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo borrador DFlash2: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Cuantización GGUF UD-IQ2_XXS: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Dataset de prompts: https://huggingface.co/datasets/podarok/ukrainian-kobza-prompts
- Paper de referencia (prefilling de idioma): https://arxiv.org/abs/2505.22888
- Fork de Splash: https://github.com/podarok/splash/tree/ec/mistral5-reasoning-seed
- README en ucraniano: README.uk.md (en el repositorio del modelo)
