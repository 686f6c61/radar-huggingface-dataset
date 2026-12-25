# Nukthean/VoxPocket-v6.3-Vulkan-GGUF

## Resumen

VoxPocket v6.3 Vulkan GGUF es una conversión comunitaria a formato GGUF de VoxPocket v6.3, un sistema de texto a voz (TTS) para jemer (km) e inglés con capacidad de clonación de voz sin transcripción (*no-transcript voice cloning*), desarrollado originalmente por Ing Muyleang a partir de una adaptación fina de OpenBMB VoxCPM 1.5. Esta versión concreta la publica Nukthean y está empaquetada específicamente para el motor `VoxCPM.cpp` con soporte de Vulkan en GPU AMD bajo Windows.

El modelo genera audio a 44,1 kHz y está pensado para escenarios de code-mixing jemer-inglés, control de emoción y clonación de voz a partir de un clip de referencia. Con 888.179.137 parámetros en los metadatos del Hub y un repositorio de 2,8 GB, se ofrece en dos cuantizaciones: Q8_0 con AudioVAE en F16 (984 MB) y F16 completo (1,70 GB).

Su relevancia ahora es doble: por un lado, cubre un hueco poco poblado en TTS open source para jemer con mezcla de inglés; por otro, demuestra la viabilidad de ejecutar este tipo de modelos en GPUs AMD de consumo (RX 6700 XT) mediante Vulkan, con una aceleración de entre 4,2× y 10,8× frente a CPU según la métrica del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de OpenBMB VoxCPM 1.5 (LM/DiT + AudioVAE), ejecutada en C++/GGML mediante `VoxCPM.cpp` |
| Parametros totales | 888.179.137 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (LM/DiT) + F16 (AudioVAE); F16 completo |
| Idiomas soportados | Jemer (km) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo procede de VoxCPM 1.5 de OpenBMB y se ha adaptado mediante fine-tuning por Ing Muyleang para jemer e inglés con audio a 44,1 kHz. La arquitectura combina un módulo de modelado de lenguaje/difusión (LM/DiT) con un códec de audio neuronal (AudioVAE), que es el componente que codifica y decodifica el audio. En esta conversión GGUF, el LM/DiT se cuantiza a Q8_0 o F16 y el AudioVAE se mantiene en F16 en la variante recomendada, de modo que la cuantización no degrada la calidad del códec.

El autor de la conversión no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación de decodificación especulativa ni de atención lineal. La innovación práctica de este repositorio está en el entorno de ejecución: un motor C++ con `ggml` y backend Vulkan que permite inferencia en GPU AMD bajo Windows, con un CLI en Python que incluye modo batch, división automática de frases jemer/inglés de más de 400 caracteres y gestión de la voz de referencia cacheada en VRAM.

## Capacidades

- Síntesis de voz (TTS) a 44,1 kHz para texto en jemer e inglés.
- Code-mixing jemer-inglés dentro de una misma frase o narración.
- Clonación de voz sin transcripción: basta un archivo WAV de referencia, sin necesidad de texto alineado.
- Control de emoción (etiqueta declarada por el autor; no se detalla el mecanismo).
- Modo batch con carga única del modelo en VRAM para generar múltiples clips.
- División automática de textos largos en frases de menos de 400 caracteres.
- Interfaz CLI en Python y servidor local incluidos en el repositorio del motor.
- Compatibilidad declarada con *endpoints compatible* en el Hub.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso, que quedan fuera del alcance de un modelo TTS.

## Casos de uso

- Narración de contenido editorial en jemer: el modelo sintetiza textos largos a 44,1 kHz con una voz clonada propia. El modo batch y la división automática de frases permiten procesar guiones completos sin intervención manual.
- Doblaje de material formativo bilingüe jemer-inglés: el soporte de code-mixing evita tener que separar manualmente los términos en inglés que aparecen en frases jemer, algo habitual en contenidos técnicos y educativos.
- Asistentes de voz para productos locales: al clonar una voz con permiso del hablante, se puede mantener una identidad sonora consistente en avisos, menús telefónicos o aplicaciones con interfaz hablada.
- Prototipado de locuciones en Windows con GPU AMD: el motor Vulkan permite iterar en una RX 6700 XT con RTF de 0,46 a 0,58 en servidor en caliente, sin depender de CUDA ni de servicios en la nube.
- Accesibilidad para personas con discapacidad visual o de lectura en jemer: generación de audiolibros y lectura de documentos con una voz familiar y a velocidad superior a tiempo real en GPU.
- Generación por lotes de piezas cortas (anuncios, avisos, vídeos sociales): el modo batch carga el modelo una vez en VRAM y produce varios clips con una única referencia de voz, reduciendo el coste por minuto de audio.
- Investigación en TTS de bajos recursos: sirve como línea base reproducible para jemer con licencia Apache-2.0, tanto en calidad de audio como en comparación CPU frente a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica una comparativa de rendimiento de inferencia sobre la misma frase jemer-inglés con clonación de voz sin transcripción (`voxpocket-v6.3-q8_0-audiovae-f16.gguf`, `cfg=2.0`, `steps=10`).

| Metrica | CPU (Intel Core i5-13400F, 8 hilos) | GPU AMD (RX 6700 XT, Vulkan) | Aceleracion |
|---|---:|---:|---:|
| Velocidad de decodificacion | 5,40 it/s | 22,43 it/s | 4,2× |
| AudioVAE encode (clip de referencia) | 6,441 s | 1,006 s | 6,4× |
| Inferencia del modelo (prefill + decode) | 13,921 s | 1,961 s | 7,1× |
| AudioVAE decode (44,1 kHz) | 2,790 s | 0,550 s | 5,1× |
| Tiempo total CLI en frio | 23,152 s (audio de 3,36 s) | 3,517 s (audio de 3,68 s) | 6,6× |
| RTF modelo + decode (voz cacheada) | 4,974 | 0,682 (frio) / 0,46–0,58 (servidor en caliente) | 7,3–10,8× |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para la variante Q8_0 con AudioVAE en F16 (984 MB de pesos) y alrededor de 1,7 GB para la variante F16, más el espacio de la voz de referencia cacheada.
- GPU recomendadas: el autor aporta datos medidos en una AMD RX 6700 XT con Vulkan. No se publican cifras para NVIDIA (A100, H100, RTX 4090) ni para otras AMD.
- Compatibilidad con GPU de consumo: sí, la RX 6700 XT lo ejecuta con un RTF en caliente de 0,46–0,58, por encima de tiempo real. No hay datos de otras GPU de consumo.
- Opciones de despliegue: `VoxCPM.cpp` con backend Vulkan en Windows (binario `voxpocket-v6-vulkan-win64.zip`) y CLI/servidor en Python. El autor indica explícitamente que esta conversión no es compatible con `audio.cpp` ni con `VoxGen`.
- Latencia y throughput: 3.517 s de tiempo total en frío para 3,68 s de audio en la RX 6700 XT; 23.152 s en frío en el i5-13400F para 3,36 s de audio. La decodificación alcanza 22,43 it/s en GPU y 5,40 it/s en CPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación se limita a datos estructurales disponibles.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| VoxPocket v6.3 Vulkan GGUF (este) | 888.179.137 | no disponible | km, en | Apache-2.0 | GGUF; `VoxCPM.cpp` + Vulkan |
| VoxPocket v6 (muyleanging/VoxPocket-v6) | no disponible | no disponible | km, en | Apache-2.0 | Modelo original del que deriva |
| OpenBMB VoxCPM 1.5 | no disponible | no disponible | no disponible en la info | Apache-2.0 | Arquitectura base |
| Otros TTS open source (p. ej. modelos tipo VITS o XTTS) | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento comparado: no disponible, ya que el autor solo publica métricas propias CPU frente a GPU y ningún benchmark cruzado con modelos alternativos.

## Limitaciones y advertencias

- Alcance de idiomas restringido: solo jemer e inglés. No hay evidencia de soporte para otras lenguas o acentos.
- Licencia Apache-2.0 permite uso comercial, pero el autor original impone un compromiso ético en el acceso restringido (*extra_gated*): acreditar a Ing Muyleang y no crear audio engañoso ni suplantar identidades. Conviene hacer constar esa atribución en producción.
- Riesgo de clonación fraudulenta: la clonación de voz sin transcripción facilita usos indebidos; hay que restringir el acceso a las voces de referencia y registrar el consentimiento del hablante.
- No se documentan sesgos ni métricas objetivas de calidad (MOS, WER) del modelo, por lo que la evaluación de calidad en producción es responsabilidad del usuario.
- Compatibilidad de despliegue muy específica: solo `VoxCPM.cpp` con Vulkan. No funciona con `audio.cpp` ni con `VoxGen`, lo que reduce la portabilidad.
- La conversión es comunitaria y no la mantiene el autor del modelo original; puede quedar desactualizada respecto a VoxPocket v6.3 oficial.
- No hay datos de comportamiento del modelo en textos muy largos fuera del mecanismo de división en frases de 400 caracteres, ni de manejo de errores con referencias de voz ruidosas o de duración inadecuada.
- En el momento de la consulta el repositorio presenta 0 descargas y 0 likes, por lo que la validación comunitaria es todavía nula.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/Nukthean/VoxPocket-v6.3-Vulkan-GGUF
- Modelo original VoxPocket v6: https://huggingface.co/muyleanging/VoxPocket-v6
- Arquitectura base OpenBMB VoxCPM 1.5: https://huggingface.co/openbmb/VoxCPM1.5
- Motor C++ / GGML VoxCPM.cpp: https://github.com/bluryar/VoxCPM.cpp
- Motor Vulkan para Windows AMD y CLI Python: https://github.com/NukThean/voxpocket-v6-vulkan
- Releases del motor Vulkan: https://github.com/NukThean/voxpocket-v6-vulkan/releases
- Librería ggml: https://github.com/ggml-org/ggml
