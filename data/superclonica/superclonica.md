# Superclonica/superclonica

## Resumen

SuperClonica es un motor de inferencia optimizado para el modelo de síntesis de voz Supertonic 3, desarrollado por Superclonica. No se trata de un modelo nuevo entrenado desde cero, sino de una reimplementación del pipeline de inferencia que ejecuta los mismos pesos de Supertonic 3 (aproximadamente 99M de parámetros en formato ONNX) con las mismas voces y semillas, pero con mejoras sustanciales de velocidad y calidad de audio. El proyecto nace tras el archivado del repositorio original de Supertonic en septiembre de 2026, lo que dejó el modelo sin mantenimiento activo.

La propuesta de valor se centra en tres ejes: velocidad (entre 1,6 y 1,7 veces más rápido tanto en CPU como en GPU), limpieza del audio (eliminación de ruido de fondo en pausas, reducción drástica de cortes abruptos al final de frase y espaciado correcto de números en 27 idiomas) y latencia de arranque (el habla comienza a los 0,08 s en lugar de 0,5 s). El motor funciona completamente offline en CPU (Windows, macOS, Linux) o en GPU NVIDIA, con salida en WAV mono a 44,1 kHz.

El modelo subyacente soporta 31 idiomas, incluyendo español, y acepta cualquier archivo JSON de estilo de voz de Supertonic 3, lo que permite reutilizar el catálogo existente de voces (M1–M5, F1–F5 de Supertone y más de 230 voces del marketplace de Superclonica). La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo Supertonic 3 en formato ONNX; arquitectura interna no especificada en la información) |
| Parámetros totales | Aproximadamente 99M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa texto por fragmentos de hasta 160 caracteres) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | 31: en, ru, de, fr, es, pt, it, nl, pl, uk, cs, sk, sl, hr, bg, ro, hu, el, tr, ar, hi, id, vi, ja, ko, sv, da, fi, et, lv, lt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (modelo de aproximadamente 400 MB descargado en el primer uso) |

## Arquitectura y entrenamiento

SuperClonica no entrena un modelo nuevo: reutiliza los pesos de Supertonic 3, un modelo TTS de aproximadamente 99M de parámetros exportado a ONNX. La innovación reside en el motor de inferencia. En GPU, el modelo completo se ejecuta como grafos CUDA grabados (CUDA graphs), lo que elimina overhead de lanzamiento de kernels. En CPU, los modelos se reescriben para cómputo multihilo, lo que explica la mejora de rendimiento en procesadores convencionales.

El pipeline incorpora varias etapas de post-procesado y pre-procesado que no estaban en el motor original: división del texto en fragmentos de hasta 160 caracteres (frente a 300 del original) para reducir tropiezos en textos largos; expansión de números a palabras en 27 idiomas; un limitador look-ahead que solo atenúa los picos por encima de escala completa para evitar clipping; y una limpieza de artefactos (clics, respiraciones, sílabas extra) validada con un reconocedor de fonemas sobre más de 25.000 generaciones en más de 30 idiomas, con cero cortes confirmados de habla real. No se dispone de información sobre los datos de entrenamiento originales de Supertonic 3 ni sobre si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) offline a partir de texto plano, con salida en WAV mono a 44,1 kHz.
- Soporte de 31 idiomas, incluidos español, inglés, alemán, francés, portugués, italiano, ruso, japonés, coreano, árabe, hindi y la mayoría de lenguas europeas.
- Compatibilidad con cualquier archivo JSON de estilo de voz de Supertonic 3 (campos `style_ttl` y `style_dp`), incluidas las voces M1–M5 y F1–F5 de Supertone.
- Control de semilla (`seed`) para reproducibilidad de la generación.
- Expansión automática de números a palabras en 27 idiomas (desactivable con `numbers=False`).
- Limpieza automática de artefactos de audio: ruido de fondo en pausas, clics, respiraciones y cortes abruptos al final de frase.
- Ejecución en CPU (Windows, macOS, Linux) y en GPU NVIDIA (Windows, Linux x86-64).
- Interfaz de línea de comandos, API de Python y servidor HTTP en Docker.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Audiolibros y narración automatizada: el modelo sintetiza textos largos dividiéndolos en fragmentos de hasta 160 caracteres en pausas naturales, con expansión correcta de números y sin cortes abruptos al final de frase, lo que reduce la necesidad de revisión manual del audio generado.
- Asistentes de voz embebidos y offline: al ejecutarse en CPU sin conexión y con latencia de arranque de 0,08 s, es adecuado para dispositivos sin GPU o entornos con requisitos de privacidad donde el audio no puede salir del equipo.
- Generación de voces para vídeos y contenido multilingüe: con 31 idiomas y más de 230 voces disponibles en el marketplace, permite producir pistas de voz en varios idiomas con una misma identidad de voz consistente.
- Atención al cliente con respuestas habladas: la baja latencia (117 ms por frase en GPU RTX 5070 Ti) y el streaming desde aproximadamente 300 ms en la API alojada lo hacen viable para respuestas conversacionales en tiempo casi real.
- Accesibilidad y lectores de pantalla: la salida limpia en pausas (−92 dB de fondo frente a −48 dB del original) y la ausencia de clics mejoran la experiencia de escucha prolongada en aplicaciones de lectura asistida.
- Doblaje y localización de contenido: la expansión de números y la reducción de cortes al final de frase (del 17,7% al 2,0% en inglés) disminuyen las regrabaciones en pipelines de doblaje automatizado.
- Integración en pipelines de CI/CD o servicios backend: el servidor HTTP en Docker (`superclonica/superclonica:cpu` o `:cuda`) permite desplegar el motor como microservicio con volumen persistente para los modelos.

## Benchmarks y rendimiento

Los datos disponibles son comparativas de velocidad y calidad de audio entre Supertonic 3 original y SuperClonica, con el mismo modelo, voz, texto y semilla.

| Métrica | Supertonic 3 | SuperClonica |
|---|---:|---:|
| GPU (RTX 5070 Ti), mediana por frase | 202 ms | 117 ms |
| GPU, 10 frases seguidas | 2,03 s | 1,19 s |
| CPU (Ryzen 7 5800X, 4 hilos), mediana por frase | 855 ms | 530 ms |
| CPU, 24 frases en 8 idiomas | 22,03 s | 14,39 s |
| Silencio antes de la primera palabra (mediana) | 0,50 s | 0,08 s |
| Silencio tras la última palabra (mediana) | 0,63 s | 0,20 s |
| Fondo en pausas (mediana, relativo al pico) | −48 dB | −92 dB |

| Corte abrupto al final de frase | Supertonic 3 | SuperClonica |
|---|---:|---:|
| Ruso, 312 clips | 11,9% | 1,0% |
| Inglés, 300 clips | 17,7% | 2,0% |
| Alemán, 132 clips | 10,6% | 0,0% |

No se han publicado resultados de benchmarks estándar (MOS, WER, MMLU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo pesa aproximadamente 400 MB en ONNX, por lo que la huella en memoria es reducida tanto en CPU como en GPU.
- GPU recomendadas: NVIDIA con soporte CUDA; la comparativa oficial usa una RTX 5070 Ti. No se especifican requisitos mínimos de GPU.
- CPU: funciona en cualquier CPU con Python 3.10 o superior; la comparativa usa un Ryzen 7 5800X con 4 hilos.
- Cabe en GPU de consumo: sí, dado el tamaño del modelo (aproximadamente 99M de parámetros y 400 MB de pesos); no se detallan modelos concretos mínimos.
- Opciones de despliegue: paquete `superclonica-cpu` (cualquier CPU, Python 3.10+), paquete `superclonica-gpu-cuda` (NVIDIA, Python 3.11+, incluye CUDA y cuDNN), CLI `superclonica`, API de Python (`Superclonica().synthesize(...)`) y servidor HTTP en Docker (`superclonica/superclonica:cpu` y `:cuda`).
- Latencia y throughput: 117 ms por frase en GPU RTX 5070 Ti y 530 ms por frase en CPU Ryzen 7 5800X con 4 hilos; la API alojada ofrece streaming desde aproximadamente 300 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| SuperClonica (este) | ~99M | 31 | Apache 2.0 | CPU, GPU NVIDIA, Docker, API alojada | Motor optimizado sobre Supertonic 3; 1,6–1,7× más rápido |
| Supertonic 3 (base) | ~99M | 31 | No disponible en la información | CPU, GPU | Repositorio archivado en septiembre de 2026, sin mantenimiento |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de otros modelos TTS comparables en la información |

No se dispone de información sobre otros modelos TTS de la misma categoría (por ejemplo, XTTS, Piper, Kokoro u otros) en la documentación proporcionada, por lo que no se puede establecer una comparativa cuantitativa con ellos.

## Limitaciones y advertencias

- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- La arquitectura interna de Supertonic 3 no se detalla en la información; solo se sabe que es ONNX y de aproximadamente 99M de parámetros.
- No se especifican los datos de entrenamiento originales, los sesgos presentes en las voces ni la composición del dataset.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí puede haber errores de pronunciación en palabras poco frecuentes o nombres propios; la expansión de números cubre 27 idiomas, no los 31.
- La calidad y el timbre dependen del archivo JSON de voz utilizado; no todas las voces del ecosistema Supertonic 3 están verificadas con este motor.
- El rendimiento medido se basa en hardware concreto (RTX 5070 Ti y Ryzen 7 5800X); en equipos inferiores la latencia puede ser mayor.
- La licencia Apache 2.0 permite uso comercial, pero las voces de terceros del marketplace pueden tener sus propias condiciones de uso que deben verificarse por separado.
- El modelo base Supertonic 3 ya no recibe actualizaciones; la continuidad depende del mantenimiento de SuperClonica.
- La API alojada tiene límites en el plan gratuito (3 minutos de audio al día) y los planes de pago parten de 5 dólares al mes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superclonica/superclonica
- Modelo base Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- Demo online: https://huggingface.co/spaces/Superclonica/superclonica-tts
- Voces gratuitas en GitHub: https://github.com/superclonica-tts/supertonic-voices
- Marketplace de voces: https://superclonica.com/en/explore
- API de voz: https://superclonica.com/en/speech-api
- Comparativa de precios de APIs TTS: https://superclonica.com/en/guides/text-to-speech-api-pricing
- Comparativa de audio Supertonic vs SuperClonica: https://superclonica.com/en/compare/supertonic
- Imagen Docker: https://hub.docker.com/r/superclonica/superclonica
- Repositorio original archivado: https://github.com/supertone-oss-archive/supertonic
