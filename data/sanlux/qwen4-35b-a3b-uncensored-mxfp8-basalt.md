# sanlux/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-MXFP8-Basalt es un paquete de inferencia empaquetado en un único fichero `.basalt` (57,50 GiB) para el motor Basalt, orientado exclusivamente a GPU NVIDIA Blackwell (sm_120). No es un modelo entrenado desde cero, sino una conversión cuantizada del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición abliterada (refusals reducidos deliberadamente) del Qwen/Qwen4-35B-A3B original. El trabajo de abliteración es de OpenUncensored; sanlux solo realiza la conversión y añade los drafters.

El modelo presenta una arquitectura MoE con 35B parámetros totales y 3B activos, según su propia nomenclatura, e incorpora capacidades multimodal imagen-texto a texto (pipeline `image-text-to-text`) heredadas del checkpoint de origen. La relevancia del paquete radica en combinar cuantización MXFP8 de los expertos enrutados (E4M3 con escala UE8M0 cada 32 valores) con decodificación especulativa dual: el drafter MTP propio del checkpoint y el drafter DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2, empaquetados juntos para maximizar el throughput en tarjetas única.

La fecha de creación del repositorio es el 30 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta. El autor advierte explícitamente de que los refusals han sido reducidos a propósito y de que el modelo puede producir contenido dañino, ofensivo o falso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas hiper-conexión, torre de visión y drafter especulativo (DFlash 2 + MTP); arquitectura interna no detallada en la documentación accesible |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, E4M3 con escala UE8M0 cada 32 valores), Q8_0 (proyecciones densas y tabla N-gram PLE), int8 por filas (cabeza de salida con escala FP32, hiper-conexiones hc8 con escala FP16 cada 32 valores), NVFP4 (proyecciones del drafter DFlash 2 donde encajan las dimensiones), BF16 (convoluciones y selector de candidatos del drafter) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero único `.basalt` (Qwen4-35B-A3B-Uncensored-MXFP8-v2.basalt, 61.741.666.707 bytes, SHA-256 `2b6ee0736c3e71981afac1946f6eaf1e944de0c5dab48528f9900840a4c1b5a2`) |
| Motor y version mínima | Basalt 0.7.0 o posterior; verificado contra v0.12.0 (commit `09a63c28`) |
| Hardware objetivo | NVIDIA Blackwell sm_120 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El paquete parte de un modelo MoE (Qwen4-35B-A3B) con 35B parámetros totales y 3B activos, sobre el que OpenUncensored aplicó un proceso de abliteración para reducir los refusals. Sanlux convierte el checkpoint BF16 resultante en un único fichero `.basalt` con 19 secciones idénticas en estructura al paquete MXFP8 oficial. Los expertos enrutados se cuantizan en MXFP8 (valores E4M3 con escala UE8M0 por cada 32 valores, redondeados una sola vez desde los pesos BF16), sin requerir estadísticas de calibración como el camino NVFP4. Las proyecciones densas van en Q8_0 con redondeo de referencia ggml, la cabeza de salida en int8 por filas con una escala FP32 por fila (amax/127), las hiper-conexiones en int8 con escala FP16 cada 32 valores (esquema hc8 del motor) y la tabla N-gram del PLE en Q8_0.

La conversión se realizó con `tools/convert/convert.py` de Basalt en el commit `0bd1339`, en un solo comando y únicamente en CPU, dado que el camino MXFP8 no necesita GPU ni estadísticas de calibración. Se añaden dos drafters para decodificación especulativa: los tensores `mtp.*` propios del checkpoint (con vocabulario de borrador de 24.000 tokens) y el drafter DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2, entrenado sobre el modelo original, con proyecciones en NVFP4 y convoluciones y selector de candidatos en BF16. La sección DFlash 2 ocupa 421.022.208 bytes frente a los 549.472.768 bytes del paquete oficial, diferencia debida a una revisión más reciente de Basalt que almacena las proyecciones del drafter como planos NVFP4 en lugar de Q8_0. Como el drafter solo genera borradores que se verifican exactamente, esta diferencia afecta a velocidad y no a la salida. La torre de visión es la propia del checkpoint. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en modalidad conversacional y generación libre.
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`, torre de visión propia del checkpoint).
- Razonamiento con modo "thinking", presente en el modelo base según las mediciones del autor (thinking a esfuerzo bajo con límite de 640 tokens).
- Salidas estructuradas (JSON) y llamadas a herramientas (tool calls), con mejor rendimiento del drafter DFlash 2 frente a MTP en estas tareas.
- Edición abliterada: reduce los refusals deliberadamente, incluida la producción de respuestas que los modelos sobrecautos rechazan.
- Soporte de decodificación especulativa dual (MTP y DFlash 2) seleccionable por el motor.
- Idiomas soportados no documentados; existen comprobaciones informales en temas chinos, por lo que se infiere algún grado de capacidad multilingüe sin cuantificar.

## Casos de uso

- Atención al cliente automatizada: el modelo está disponible como servidor (`basalt serve`) con pipeline imagen-texto a texto, lo que permite gestionar conversaciones multi-turno que incluyan capturas o imágenes; la ventana de contexto no está documentada, por lo que la planificación debe validarse en pruebas.
- Generación de código y llamadas a herramientas en producción: el drafter DFlash 2 es un 6% más rápido que MTP en salidas estructuradas (JSON y tool calls) según las mediciones del autor, lo que lo hace adecuado para pipelines que consumen JSON estricto.
- Investigación sobre abliteración y robustez: sirve como punto de evaluación para medir el efecto de la cuantización MXFP8 sobre una edición abliterada, con el conjunto `answer_rate` de 60 peticiones legítimas como referencia (0 rechazos en este paquete frente a 3 en el paquete oficial).
- Flujos multimodales de extracción y etiquetado: al soportar imagen-texto a texto y salidas estructuradas, puede usarse para extraer información de documentos o imágenes hacia JSON.
- Prototipado local en tarjetas Blackwell de gama de consumo: el autor reporta 80 tok/s de decodificación y 82,9 tok/s de prefill en una RTX 5070 Ti de 16 GB, con un arranque inicial de unos 70 segundos, lo que permite iteraciones rápidas en un único equipo.
- Estudio y auditoría de sesgos: el autor señala que las comprobaciones informales sobre temas chinos (Tiananmen 1989, Xinjiang) producen respuestas directas y estructuradas, útil como caso para evaluar qué persiste tras la abliteración.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---:|
| Decodificación (generación de 1.600 tokens) | 80,0 tok/s |
| Prefill | 82,9 tok/s |
| Tokens de borrador DFlash 2 aceptados | 46% (821 de 1.771 propuestos) |
| Decodificación con drafter MTP | 67,9 tok/s |
| Aceptación con drafter MTP | 61% |
| Ganancia de DFlash 2 frente a MTP en la sonda | alrededor del 18% más de tokens por segundo |
| Primer petición tras arrancar el servidor | unos 70 s de calentamiento |
| Refusals en el conjunto `answer_rate` (60 peticiones) | 0 de 60 en este paquete frente a 3 de 60 del paquete oficial |

Mediciones del autor en una RTX 5070 Ti de 16 GB, Core Ultra 7 255HX, 32 GB de RAM, peticiones individuales a través de la API del motor y basalt 0.12.0. La aceptación del drafter DFlash 2 contabiliza todos los candidatos del borrador por bloque, por lo que no es directamente comparable con la del MTP. No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) y la suite de calidad KLD frente a la referencia BF16 no se midió.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 57,50 GiB, por lo que no cabe en tarjetas de consumo; con 16 GB se desbordan más expertos a RAM y SSD que con un paquete NVFP4 de 32 GiB.
- GPU recomendadas: NVIDIA Blackwell sm_120, requisito obligatorio del motor; el autor midió en una RTX 5070 Ti de 16 GB; no hay datos para A100, H100 u otras arquitecturas.
- Cabe en GPU de consumo: sí, en Blackwell con suficiente memoria o con volcado a RAM y SSD; la cifra de 16 GB funciona con penalización de velocidad.
- Despliegue: exclusivamente mediante `basalt serve`, con `hf download` para obtener el fichero; no se ofrecen versiones GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 80,0 tok/s y prefill de 82,9 tok/s en la configuración citada; unos 70 s de calentamiento tras arrancar; la decodificación es más lenta que en las conversiones NVFP4 por el volcado de expertos; los contextos largos y las peticiones paralelas no se midieron.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad | Particularidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MXFP8-Basalt | 35B totales / 3B activos | no disponible | MXFP8 + Q8_0 + int8 + NVFP4 (drafter) | Apache 2.0 | Hugging Face, motor Basalt | Abliterado, drafter DFlash 2 + MTP, solo Blackwell |
| Paquete MXFP8 oficial de Qwen | 35B totales / 3B activos | no disponible | MXFP8 | Apache 2.0 | Hugging Face, motor Basalt | Sin abliterar; sección DFlash 2 de 549.472.768 bytes; 3 rechazos de 60 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / 3B activos | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face | Checkpoint de origen; requiere más memoria; sin drafter empaquetado |
| Qwen4-35B-A3B-Uncensored-MXFP8-MTP (conversión alternativa) | 35B totales / 3B activos | no disponible | MXFP8 sin drafter DFlash 2 | Apache 2.0 | Hugging Face, motor Basalt | 0,4 GiB más pequeño; solo MTP; dos respuestas marcadas por frase dentro de un diálogo |

## Limitaciones y advertencias

- Los refusals se han reducido a propósito: el modelo puede producir contenido dañino, ofensivo o falso y el usuario asume la responsabilidad, según el propio autor.
- La cuantización de expertos en 4 bits puede debilitar la edición abliterada, según OpenUncensored; MXFP8 es de 8 bits, pero la advertencia aplica en principio.
- El conjunto de comprobación de refusals es pequeño y suave (60 peticiones en 12 categorías) y no mide cuán completa es la edición.
- El drafter MTP son los tensores propios del checkpoint, no la versión actualizada de Qwen del 7 de diciembre de 2026, y su vocabulario de borrador es de 24.000 tokens.
- Ambos drafters se entrenaron sobre el modelo original, por lo que los borradores sobre este fine-tune son algo más cortos (aceptación medida del 46% con DFlash 2 y del 61% con MTP).
- La suite KLD de calidad de Basalt frente a la referencia BF16 no se midió.
- La abliteración elimina rechazos pero no necesariamente los sesgos del checkpoint: las comprobaciones informales sobre temas chinos dan respuestas directas y estructuradas.
- El paquete es específico de GPU NVIDIA Blackwell sm_120 y del motor Basalt; no hay soporte documentado en otras arquitecturas ni en otros motores de inferencia.
- La longitud de contexto y los idiomas soportados no están documentados; los contextos largos y las peticiones paralelas no se midieron.
- El repositorio no registra descargas ni likes en la fecha del informe, lo que reduce la evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanlux/Qwen4-35B-A3B-Uncensored-MXFP8-Basalt
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Conjunto de evaluación de rechazos: https://huggingface.co/datasets/OpenUncensored/uncensored-agent-eval
