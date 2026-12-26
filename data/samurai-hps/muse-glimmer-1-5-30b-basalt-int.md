# samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT

## Resumen

Muse Glimmer 1.5 30B · Basalt INT es una conversión cuantizada de la comunidad del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario `samurai-hps` el 23 de diciembre de 2026. El modelo base es un image-text-to-text de 30.000 millones de parámetros orientado a conversación, razonamiento y generación de código, con soporte de visión y decodificación especulativa DFlash 2.

La aportación principal de esta ficha es un estudio comparativo de cuantización: el autor partió de los pesos BF16 del texto, midió las 52 capas del modelo y desarrolló kernels CUDA nuevos para leer tipos agrupados INT6 e INT8 directamente. El resultado son cuatro paquetes en un único archivo Basalt, entre 28,47 y 37,17 GiB, que se comparan con MXFP8 y NVFP4 en acuerdo de token top-1 frente a BF16, velocidad de chat y throughput en ocho peticiones concurrentes de código.

Es relevante ahora porque cuantiza un modelo multimodal de 30B manteniendo entre el 97,98 % y el 99,02 % de acuerdo top-1 con BF16, algo que el autor presenta como una alternativa más fiel que MXFP8 (97,19 %) o NVFP4 (93,09 %) a costa de mayor tamaño en disco. La conversión es comunitaria y requiere una build específica de Basalt (PR #4213) sobre hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas; detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 512K configurados en las pruebas del autor (contexto máximo del modelo base no disponible) |
| Tipos de cuantizacion | INT8-ATBF16, INT8-AT8, INT6-ATBF16, INT6-AT8 (INT6 en MLP, INT8 en atención); comparativas con MXFP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivos `.basalt`); librería `basalt` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B parámetros con pipeline `image-text-to-text`, es decir, acepta imágenes y texto como entrada y genera texto. Incluye visión y DFlash 2 (decodificación especulativa) según la model card del autor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card proporcionada solo documenta el proceso de cuantización.

La innovación técnica de esta conversión es el esquema de cuantización agrupada por capas: el autor midió las 52 capas del modelo sobre los pesos BF16 y asignó formatos INT6 o INT8 según su sensibilidad, con atención en INT8 o BF16. Para leer esos tipos agrupados se escribieron kernels CUDA nuevos, integrados en la PR #4213 del repositorio `jesdga95/basalt`. El estudio de sensibilidad por capa se publica como HTML interactivo con cinco controles deslizantes y datos CSV (1.560 mediciones individuales).

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y generación de código: el autor reporta una puntuación de 88,5 en LiveBench Coding (repetición: 85,2) con el paquete INT8-ATBF16.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, visión incluida en los paquetes).
- Decodificación especulativa DFlash 2 para acelerar la generación.
- Contexto configurable de hasta 512K tokens en las pruebas realizadas.
- Soporte de tool calling, agentes o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el paquete INT8-ATBF16 alcanza 88,5 en LiveBench Coding y mantiene el 99,02 % de acuerdo top-1 con BF16, adecuado para pipelines donde la fidelidad al modelo original importa más que el tamaño en disco.
- Asistentes de programación concurrentes: el paquete INT6-AT8 procesa ocho peticiones simultáneas de código a 478,4 tok/s totales, útil para servidores de autocompletado con múltiples usuarios.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text con contexto de hasta 512K tokens, permite procesar capturas, diagramas o páginas escaneadas junto con texto extenso.
- Despliegue en servidores con dos GPU Blackwell: el autor reparte las capas entre dos GPU y usa KV en INT8, escenario realista para equipos con VRAM limitada frente al BF16 completo.
- Evaluación comparativa de cuantización: los datos CSV y el informe HTML de las 52 capas permiten reproducir el estudio y elegir el paquete según la mezcla de tareas propia.
- Chat interactivo de baja latencia: el paquete INT6-AT8 llega a 130,4 tok/s en chat, apto para aplicaciones de conversación donde la velocidad percibida es crítica.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (acuerdo top-1 frente a BF16 sobre 322.164 predicciones en 417 conversaciones, y velocidades en dos GPU Blackwell con KV INT8, 512K configurados y DFlash 2):

| Paquete | Tamaño (GiB) | Top-1 vs BF16 | Chat tok/s | 8× code tok/s |
|---|---:|---:|---:|---:|
| INT8-ATBF16 | 37,17 | 99,02 % | 91,5 | 410,9 |
| INT8-AT8 | 33,30 | 98,93 % | 114,1 | 456,2 |
| INT6-ATBF16 | 32,34 | 98,05 % | 115,2 | 462,6 |
| INT6-AT8 | 28,47 | 97,98 % | 130,4 | 478,4 |
| MXFP8 | 30,14 | 97,19 % | 119,4 | 374,8 |
| NVFP4 | 17,98 | 93,09 % | 248,4 | 807,4 |

Otros datos reportados: INT8-ATBF16 reduce la divergencia KL media un 86,0 % frente a MXFP8; pasar la atención a INT8 cuesta -0,096 ± 0,016 puntos porcentuales de acuerdo (309 diferencias adicionales) a cambio de 3,87 GiB menos; INT6-AT8 es 1,67 GiB más pequeño que MXFP8 y un 9,2 % más rápido en chat.

## Requisitos de hardware

- VRAM estimada: el archivo instalado ocupa entre 28,47 y 37,17 GiB según paquete; hay que añadir espacio para KV cache, activaciones, visión y búferes de draft (el autor no publica el total exacto).
- GPU recomendadas: hardware Blackwell; las pruebas se hicieron repartiendo capas entre dos GPU Blackwell, por lo que no está validado en otras arquitecturas.
- Consumer GPU: no disponible; con 28,47 GiB mínimos de pesos, no cabe en GPU consumer de 24 GB.
- Despliegue: exclusivamente mediante la build de Basalt de la PR #4213 del repositorio `jesdga95/basalt`; la versión estable Basalt 0.11.0 no puede leer estos tipos. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91,5 a 130,4 tok/s en chat según paquete; 410,9 a 478,4 tok/s para ocho peticiones concurrentes de código; NVFP4 llega a 248,4 y 807,4 tok/s respectivamente como referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Modelo base en BF16 de Meta |
| Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | no disponible | Cuantización NVFP4 oficial: 93,09 % top-1 vs BF16, 248,4 tok/s en chat |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | 30B | no disponible | no disponible | Modelo asistente DFlash 2 del base |
| Muse-Glimmer-1.5-30B-Basalt-INT | 30B | 512K configurados | Apache 2.0 | Esta conversión: 97,98-99,02 % top-1 vs BF16 |

No hay datos de benchmarks absolutos ni de contexto de las variantes NVFP4 en la información disponible para comparar rendimiento de tarea.

## Limitaciones y advertencias

- Requiere una build no estándar de Basalt (PR #4213); la 0.11.0 estable no puede cargar los tipos INT6/INT8 agrupados.
- Solo validado sobre hardware Blackwell; no hay pruebas publicadas en GPU Ampere, Ada u otras.
- Es una conversión comunitaria, no oficial de Meta; el mantenimiento depende del autor.
- Los datos de rendimiento provienen de un único entorno (dos GPU Blackwell, KV INT8, 512K configurados, DFlash 2) y no son directamente extrapolables.
- Riesgo de alucinación y sesgos propios del modelo base: no documentados en la información proporcionada.
- Idiomas soportados no declarados en la model card.
- El espacio en disco del archivo no incluye KV cache, activaciones, visión ni búferes de draft, por lo que el consumo real de VRAM es mayor.
- La licencia Apache 2.0 se declara sobre la conversión; no hay datos en la información disponible sobre la licencia del modelo base ni del asistente NVFP4 asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- PR de Basalt #4213: https://github.com/jesdga95/basalt/pull/4213
- Informe interactivo de 52 capas: https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT/resolve/main/reports/report.html?download=true
- Puntuaciones por capa (CSV): https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT/resolve/main/reports/layers.csv?download=true
- Mediciones de calibración (CSV): https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT/resolve/main/reports/calibration.csv?download=true
- Archivos de benchmark: https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT/tree/main/evidence
- Vídeo comparativo de 20 s: https://huggingface.co/samurai-hps/Muse-Glimmer-1.5-30B-Basalt-INT/resolve/main/video/six-bits.mp4
