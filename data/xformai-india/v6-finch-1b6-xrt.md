# XformAI-india/v6-Finch-1B6-xrt

## Resumen

XformAI-india/v6-Finch-1B6-xrt es una conversión del modelo RWKV/v6-Finch-1B6-HF (RWKV-6 "Finch World" de 1.600 millones de parámetros) al formato `.xrt`, el formato de paquetes de un solo archivo que utiliza XRT, el runtime de inferencia on-device de XformAI. No se ha reentrenado nada: los pesos son los publicados por RWKV y solo cambia el número de bits por peso entre los distintos ficheros, que van de 16 a 3 bits.

El interés de esta publicación es la cuantización agresiva para ejecución en dispositivos móviles: el pack de 4 bits ocupa 1.077 MB y alcanza 22,1 tokens/s en la CPU de un MediaTek Dimensity 1200 con cuatro hilos, mientras que el de 3 bits baja a 914 MB y 22,4 tokens/s. Al ser un modelo recurrente (RWKV), no hay mecanismo de atención y las capas se ejecutan íntegramente en el procesador, sin kernels específicos de GPU.

Es relevante para desarrolladores que necesiten un modelo de texto pequeño, con licencia Apache 2.0 y empaquetado autocontenido (pesos, tokenizador y plantilla de chat en un único fichero) para despliegues en móvil o entornos con memoria muy limitada. La ficha se publica con muy poca información adicional: la model card no documenta benchmarks, idiomas ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-6 (recurrente, sin atención; modelo base RWKV/v6-Finch-1B6-HF) |
| Parametros totales | 1,6 mil millones (1B6) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (el pack de 3 bits usa calibración) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (paquete único con pesos, tokenizador y plantilla de chat) |

Tamaños de los ficheros publicados:

| Fichero | Bits por peso | Tamaño | Velocidad en móvil |
|---|---|---|---|
| `rwkv6-finch-1b6-q16.xrt` | 16 | 3.246 MB | no medida |
| `rwkv6-finch-1b6-q8.xrt` | 8 | 1.671 MB | 16,2 tokens/s |
| `rwkv6-finch-1b6-q6.xrt` | 6 | 1.471 MB | 16,7 tokens/s |
| `rwkv6-finch-1b6-q5.xrt` | 5 | 1.274 MB | 17,1 tokens/s |
| `rwkv6-finch-1b6-q4.xrt` | 4 | 1.077 MB | 22,1 tokens/s |
| `rwkv6-finch-1b6-q3.xrt` | 3 | 914 MB | 22,4 tokens/s |

Las velocidades se midieron desde línea de comandos en un MediaTek Dimensity 1200, con cuatro hilos y ejecución en CPU. El pack de 16 bits no se cronometró por falta de espacio en el dispositivo.

## Arquitectura y entrenamiento

El modelo subyacente es RWKV-6 "Finch World" en su variante de 1,6 mil millones de parámetros (RWKV/v6-Finch-1B6-HF). RWKV es una arquitectura recurrente que sustituye la atención por una actualización de estado secuencial, de modo que la inferencia tiene coste por token constante y no requiere caché KV creciente. En esta conversión concreta no se ha aplicado ningún entrenamiento adicional: los pesos se convierten directamente desde el checkpoint publicado y la única variable entre ficheros es la precisión de los pesos.

La model card indica que, frente al paquete original de los creadores sobre los mismos pesos, el pack de 16 bits elige el mismo token en 58 de 58 posiciones (diferencia máxima en la primera puntuación de 0,00003) y que el tokenizador "World" produce los mismos tokens en 37 de 37 textos de prueba. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto de entrada y salida (texto a texto), según la model card.
- Ejecución on-device en CPU mediante el runtime XRT, con paquetes autocontenidos que incluyen tokenizador y plantilla de chat.
- Cuantización configurable de 16 a 3 bits por peso, con una variante de 3 bits calibrada.
- Inferencia con huella de memoria constante por token, derivada de la naturaleza recurrente de RWKV-6.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistentes de texto integrados en aplicaciones móviles: el pack de 4 bits (1.077 MB) se ejecuta a 22,1 tokens/s en la CPU de un Dimensity 1200, lo que permite respuestas interactivas sin depender de la nube ni de kernels de GPU.
- Autocompletado y redacción en teclados o editores de Android: el modelo cabe en menos de 1 GB y se ejecuta en el procesador, por lo que puede mantenerse cargado en segundo plano con un consumo de memoria acotado.
- Resumen y reescritura de notas en dispositivos con memoria limitada: los packs de 3 y 4 bits (914 MB y 1.077 MB) son adecuados para tareas de transformación de texto donde la precisión factual no es crítica.
- Prototipado de aplicaciones de texto sin conexión: el paquete único `.xrt` simplifica el despliegue al incluir pesos, tokenizador y plantilla de chat en un solo fichero.
- Evaluación de cuantización en producción: la familia de seis ficheros permite medir el compromiso entre tamaño, velocidad y calidad (la model card advierte que el pack de 3 bits responde con fluidez pero comete más errores factuales).
- Generación de texto en entornos embebidos con CPU y sin acelerador: al no requerir kernels de dispositivo, el modelo puede ejecutarse en hardware donde no hay soporte de GPU para esta familia de arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son las velocidades de generación medidas en un MediaTek Dimensity 1200 (cuatro hilos, CPU), recogidas en la tabla de especificaciones: de 16,2 tokens/s con 8 bits a 22,4 tokens/s con 3 bits. La model card también reporta una verificación de equivalencia funcional del pack de 16 bits frente al paquete original: mismo token en 58 de 58 posiciones y mismos tokens en 37 de 37 textos de prueba con el tokenizador World.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 914 MB (pack de 3 bits) y 3.246 MB (pack de 16 bits) solo para los pesos; el pack de 8 bits ocupa 1.671 MB y el de 4 bits 1.077 MB.
- GPU recomendadas: no disponible. La model card indica que las capas se ejecutan en el procesador porque no existen kernels de dispositivo para este tipo de modelo.
- Cabe en GPU de consumo: no disponible como dato verificado; el runtime XRT documentado en la model card es de ejecución en CPU.
- Opciones de despliegue: runtime XRT de XformAI con ficheros `.xrt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 16,2 tokens/s (8 bits), 16,7 (6 bits), 17,1 (5 bits), 22,1 (4 bits) y 22,4 (3 bits) en MediaTek Dimensity 1200 con cuatro hilos en CPU. El pack de 16 bits no se cronometró por falta de espacio en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XformAI-india/v6-Finch-1B6-xrt | 1,6 B | no disponible | Apache 2.0 | `.xrt` (16 a 3 bits) | Conversión cuantizada para runtime XRT on-device |
| RWKV/v6-Finch-1B6-HF | 1,6 B | no disponible | Apache 2.0 | safetensors (checkpoint original) | Modelo base del que deriva esta conversión; referencia de equivalencia en la model card |
| Alternativas de ~1-2 B con licencia permisiva | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La única comparación documentada es frente al checkpoint original RWKV/v6-Finch-1B6-HF, del que esta publicación es una conversión directa sin reentrenamiento. No se aportan datos de otros modelos comparables.

## Limitaciones y advertencias

- El pack de 3 bits "responde con fluidez pero comete más errores factuales", según la model card; no es recomendable para tareas que exijan precisión factual.
- Al ser un modelo recurrente, no hay atención y las capas se ejecutan en CPU: no hay kernels de dispositivo para esta familia, lo que limita el aprovechamiento de GPU.
- El pack de 16 bits no pudo cronometrarse en el teléfono de referencia por falta de espacio (3.246 MB).
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la información disponible.
- No se documentan datos de entrenamiento, dataset ni fases de alineación (RLHF/DPO), por lo que el riesgo de alucinación no puede acotarse con cifras.
- Licencia Apache 2.0, igual que el modelo original: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- El formato `.xrt` está ligado al runtime XRT de XformAI; no se indica compatibilidad con otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/v6-Finch-1B6-xrt
- Modelo base: https://huggingface.co/RWKV/v6-Finch-1B6-HF
