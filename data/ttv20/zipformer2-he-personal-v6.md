# ttv20/zipformer2-he-personal-v6

## Resumen
Zipformer2-he-personal-v6 es un modelo de reconocimiento automático del habla (ASR) en hebreo e inglés, afinado por el usuario ttv20 a partir del modelo base ivrit-ai/zipformer2-66m-streaming-he. Emplea la arquitectura Zipformer2 (variante de transformer con bloques tipo U-Net y conexiones residuales escalables) propia de la familia de modelos de reconocimiento de voz de k2-fsa/sherpa-onnx, y se distribuye como paquetes ONNX cuantizados en INT8 para su uso con el motor Zipformer Rattle o con sherpa-onnx.

El modelo está pensado para dictado personal, transcripción de mensajes entrantes y reconocimiento en streaming de baja latencia, con capacidades de adaptación de pesos (el paquete Live 20/90 usa un 20 % de pesos adaptados del codificador y un 90 % del decodificador y joiner). Se publica en cinco variantes: Live 20/90 (streaming), General 20/90 (offline), Dictation (offline adaptativo) y Soup Live (streaming adaptativo), todas cuantizadas a INT8.

Su relevancia ahora radica en que combina un tamaño de 66 millones de parámetros con cuantización INT8, lo que permite ejecución local en CPU, Android y navegador sin ONNX Runtime ni sherpa-onnx en tiempo de inferencia, y mejora un 10,3 % el error de significado estimado medio frente al modelo original (5,46 % frente a 6,08 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transformer con estructura tipo U-Net, streaming) |
| Parametros totales | ~66 millones (base ivrit-ai/zipformer2-66m-streaming-he) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | hebreo (he), inglés (en) |
| Licencia | other (zipformer-v6-source-notices) |
| Formato de pesos | ONNX (paquetes ZIP con modelo, tokenizador, ejemplo Python y checksums) |

## Arquitectura y entrenamiento
El modelo parte de ivrit-ai/zipformer2-66m-streaming-he, un Zipformer2 de 66 millones de parámetros con codificador, decodificador y joiner entrenados para reconocimiento de voz en hebreo. Zipformer2 es una arquitectura derivada de Zipformer (k2-fsa/sherpa-onnx) que organiza los bloques del codificador en una estructura jerárquica tipo U-Net con conexiones residuales a distintas escalas temporales, lo que reduce el coste computacional frente a transformers convencionales manteniendo precisión en streaming.

El afinado v6 introduce dos variantes de mezcla de pesos: la versión 20/90 utiliza un 20 % de pesos adaptados del codificador y un 90 % de pesos adaptados del decodificador y joiner, sin Prior20 ni Dense12. Los paquetes Dictation y Soup Live incorporan una compuerta aprendida (learned gate) que dispara un paso de decodificación adicional en fotogramas seleccionados, mientras que los paquetes 20/90 emplean un único paso por fotograma. La evaluación se realizó comparando textos estimados sobre seis corpus públicos y dos conjuntos personales; el error de significado estimado medio bajó de 6,08 % a 5,46 %.

## Capacidades
- Reconocimiento automático del habla en hebreo e inglés, en modo streaming y offline.
- Transcripción en streaming de baja latencia (chunk 64, contexto izquierdo 512, beam hasta 16 en Live 20/90).
- Dictado personal y transcripción de mensajes entrantes con adaptación específica (paquete Dictation).
- Transcripción offline de grabaciones de fuentes desconocidas (paquete General 20/90).
- Modo adaptativo con compuerta aprendida que realiza un paso de decodificación extra en fotogramas seleccionados (Dictation y Soup Live).
- Ejecución local en Linux, Windows, Android y navegador mediante Zipformer Rattle, sin ONNX Runtime ni sherpa-onnx en tiempo de inferencia.
- Soporte de beam search configurable (beam 4 por defecto en Rattle, beam 6 en Adva).
- Gestión automática de silencio de fin de discurso: 1,6 s en Live y 0,5 s en Offline en las interfaces JavaScript y CLI de Rattle.
- No se documentan tool calling, capacidades de agente, visión, audio más allá del ASR, ni razonamiento multi-paso.

## Casos de uso
- Dictado personal en hebreo: el modelo está afinado específicamente sobre conjuntos de dictado personal, y el paquete Dictation obtiene el menor error de significado estimado en los dos conjuntos personales medidos; se ejecutaría en local con Rattle en modo offline.
- Transcripción de mensajes de voz entrantes: el paquete Dictation está orientado a mensajes entrantes, con 0,5 s de silencio añadido en modo offline y beam configurable; adecuado para integrarlo en clientes de mensajería que transcriban notas de voz.
- Reconocimiento en tiempo real en navegador: el paquete Live 20/90 puede ejecutarse en el navegador a través de `zfr.js` (streaming con `engine.stream(6, true)`), lo que permite aplicaciones web de subtitulado o dictado sin servicio en la nube.
- Subtitulado de reuniones o clases en directo: el modo streaming con chunk 64 y contexto izquierdo 512 permite transcripción incremental con latencia baja; el modo Live añade automáticamente 1,6 s de silencio al final del audio.
- Transcripción offline de grabaciones de fuentes desconocidas: el paquete General 20/90 está diseñado para habla grabada de fuentes no familiares y fue seleccionado en la comparativa de pesos por su menor error estimado medio (5,46 % frente a 6,08 % del modelo original).
- Despliegue en Android o dispositivos sin aceleración GPU: al ser INT8 ONNX y ejecutarse con Rattle en Linux, Windows, Android y navegador, cabe en entornos con CPU únicamente y sin dependencias de ONNX Runtime en inferencia.
- Investigación comparativa de ASR en hebreo: la publicación incluye un informe de comparación en hebreo (`v6-benchmarks.zip`) sobre seis corpus públicos, útil para reproducir la evaluación y comparar arquitecturas Zipformer.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER) en la información disponible. El autor sí reporta una métrica de error de significado estimado medio sobre seis corpus públicos: 5,46 % para la versión 20/90 frente a 6,08 % del modelo original, un 10,3 % de mejora relativa. Se indica que son estimaciones por comparación de textos y que la versión se seleccionó sobre esos mismos conjuntos. No se detallan métricas por corpus.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene ~66 millones de parámetros en INT8, lo que supone del orden de decenas de megabytes de pesos, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución local en CPU (Linux, Windows, Android, navegador) mediante Zipformer Rattle, sin requerir ONNX Runtime ni sherpa-onnx en inferencia.
- Cabe en GPU de consumo: no hay datos explícitos, pero el tamaño del repositorio (0,3 GB) y la cuantización INT8 sugieren que cabe en cualquier GPU de consumo; no se especifican modelos concretos.
- Opciones de despliegue: Zipformer Rattle (CLI, JavaScript, C API y Python), sherpa-onnx (scripts originales de los paquetes), conversión de paquetes ONNX a `.zfr` con `tools/convert.py`.
- Latencia y throughput: no disponibles; sí se conocen ajustes de decodificación: chunk 64, contexto izquierdo 512, beam 4 por defecto en Rattle (beam 6 en Adva), beam 16 en Live 20/90.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttv20/zipformer2-he-personal-v6 | ~66 M | no disponible | 5,46 % error de significado estimado medio (6 corpus públicos) | other (zipformer-v6-source-notices) | Hugging Face, paquetes ONNX |
| ivrit-ai/zipformer2-66m-streaming-he | ~66 M | no disponible | 6,08 % error de significado estimado medio (referencia) | no disponible | Hugging Face |
| ttv20/zipformer2-he-personal-v7 | no disponible | no disponible | no disponible | no disponible | Hugging Face, ficheros Rattle listos |

Comparativa limitada a los modelos referenciados en la información disponible; no se dispone de datos de otros modelos ASR en hebreo comparables.

## Limitaciones y advertencias
- Licencia restrictiva tipo "other" (zipformer-v6-source-notices): es necesario revisar `LICENSE.md` y los avisos de código fuente incluidos en cada ZIP antes de cualquier uso comercial.
- Modelo orientado a hebreo e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación: no se documenta; los benchmarks son estimaciones por comparación de textos, no medidas humanas de errores reales.
- La comparativa de variantes se realizó sobre los mismos conjuntos usados para seleccionar la versión, por lo que puede existir sesgo de selección.
- El paquete Soup Live presenta una excepción: sus scripts originales de sherpa-onnx usan 0,5 s de silencio, mientras que Rattle aplica 1,6 s por defecto al modelo convertido; es necesario ajustar el silencio de cola correctamente.
- En uso directo con la C API o Python de Rattle es obligatorio añadir manualmente el silencio de fin de discurso (25 600 ceros en Live, 8 000 en Offline a 16 kHz).
- El paquete Live 20/90 usa beam 16 en la descripción del paquete, mientras que Rattle usa beam 4 por defecto y Adva beam 6; diferencias de configuración pueden alterar los resultados.
- El tamaño de contexto y la longitud máxima de audio no están documentados.
- Descargas: 0 y 1 like en el momento de la consulta; comunidad muy reducida, por lo que el soporte externo es limitado.

## Enlaces
- Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v6
- Repositorio Zipformer Rattle: https://github.com/ttv20/zipformer-rattle
- Conversor de paquetes ONNX a `.zfr`: https://github.com/ttv20/zipformer-rattle/blob/main/tools/convert.py
- JavaScript del motor: https://github.com/ttv20/zipformer-rattle/blob/main/web/zfr.js
- C API: https://github.com/ttv20/zipformer-rattle/blob/main/src/zfr.h
- Python de Rattle: https://github.com/ttv20/zipformer-rattle/blob/main/python/zfr.py
- Demo en navegador Adva: https://adva.ttv20.com/
- Versión v7 con ficheros Rattle listos: https://huggingface.co/ttv20/zipformer2-he-personal-v7
- Paquete Live 20/90: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-live-e20d90-int8.zip
- Paquete General 20/90: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-general-e20d90-offline-int8.zip
- Paquete Dictation: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-dictation-adaptive-int8.zip
- Paquete Soup Live: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-live-adaptive-int8.zip
- Informe de comparación en hebreo: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-benchmarks.zip
- Modelo base: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
