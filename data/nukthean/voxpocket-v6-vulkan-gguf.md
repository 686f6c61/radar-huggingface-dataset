# Nukthean/VoxPocket-v6-Vulkan-GGUF

## Resumen

VoxPocket-v6-Vulkan-GGUF es una conversión comunitaria a GGUF del modelo de síntesis de voz VoxPocket v6.3, desarrollado originalmente por Ing Muyleang (muyleanging/VoxPocket-v6) y afinado a partir de OpenBMB VoxCPM 1.5. Se trata de un modelo de text-to-speech para jemer (khmer) e inglés con salida a 44,1 kHz, que soporta clonación de voz sin transcripción y mezcla de idiomas (code-mixing) dentro de una misma frase. La conversión la firma Nukthean y está empaquetada específicamente para el motor VoxCPM.cpp con backend Vulkan orientado a GPU AMD en Windows.

El modelo tiene 888.179.137 parámetros (aproximadamente 0,89B), un tamaño de repositorio de 2,8 GB y se distribuye en dos cuantizaciones: una variante Q8_0 con AudioVAE en F16 de 984 MB, pensada para uso diario, y una variante F16 completa de 1,70 GB como referencia de máxima precisión. Su relevancia actual radica en que permite ejecutar TTS de calidad con clonación de voz en GPUs de consumo AMD mediante Vulkan, con una huella en VRAM inferior al gigabyte en la versión Q8_0 y una velocidad en tiempo real (RTF cálido de 0,46 a 0,58 en modo servidor) que supera a alternativas como VoxCPM2 en el mismo hardware.

La licencia es Apache-2.0, heredada del modelo base, aunque la descarga está condicionada por un formulario (gated) que exige comprometerse a acreditar al autor original y a no clonar voces sin permiso ni crear audio engañoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (según la model card, derivada de OpenBMB VoxCPM 1.5; incluye módulos LM/DiT y AudioVAE en el paquete GGUF) |
| Parametros totales | 888.179.137 (~0,89B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (LM/DiT) + F16 (AudioVAE); F16 completo |
| Idiomas soportados | Jemer (km) e inglés (en), con soporte de code-mixing |
| Licencia | Apache-2.0 (con acceso gated y términos éticos de clonación de voz) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que VoxPocket v6.3 es un fine-tuning de OpenBMB VoxCPM 1.5 realizado por Ing Muyleang para jemer e inglés a 44,1 kHz, con capacidad de clonación de voz sin transcripción (no-transcript voice cloning). Los ficheros GGUF empaquetan dos componentes diferenciados: los módulos de lenguaje y DiT (cuantizados a Q8_0 en la variante ligera) y el AudioVAE (en F16 en la variante ligera, F16 completo en la otra). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación práctica de esta conversión es el soporte de ejecución en GPU AMD mediante Vulkan a través del motor VoxCPM.cpp, con una implementación propia en el repositorio github.com/NukThean/voxpocket-v6-vulkan. El autor advierte explícitamente que estos GGUF no son compatibles con audio.cpp ni con VoxGen. En las pruebas publicadas se emplea cfg=2.0 y steps=10, y se documenta el auto-fraccionamiento de frases jemer/inglés de más de 400 caracteres en modo narración larga.

## Capacidades

- Generación de voz (text-to-speech) en jemer e inglés a 44,1 kHz.
- Clonación de voz sin transcripción: se aporta un WAV de referencia y el modelo sintetiza con esa voz sin necesitar el texto del clip.
- Code-mixing: manejo de frases que mezclan jemer e inglés en una misma locución.
- Control de emoción (etiqueta "emotion" presente en los tags del repositorio; el detalle de uso no está documentado en la información disponible).
- Modo batch con carga única del modelo en VRAM para generar múltiples cues.
- Auto-fraccionamiento de narraciones largas (>400 caracteres) en modo CLI.
- Servidor Python y CLI incluidos en el repositorio del motor (voxpocket_vulkan.py) con subcomandos speak y batch.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del clip de referencia para clonación.

## Casos de uso

- Doblaje y locución de contenido en jemer: el modelo genera voz a 44,1 kHz con clonación a partir de un clip de referencia, adecuado para narrar vídeos o audiolibros en jemer con una voz consistente.
- Atención al cliente en jemer con mezcla de términos técnicos en inglés: el soporte de code-mixing permite leer respuestas que combinan jemer con nombres de producto o terminología inglesa sin cambiar de modelo.
- Generación por lotes de avisos y anuncios: el modo batch carga el modelo una sola vez en VRAM y produce varios cues con un RTF cálido de 0,46 a 0,58 en RX 6700 XT, lo que permite generar minutos de audio en segundos.
- Producción de audio para aplicaciones en GPUs AMD de consumo: la variante Q8_0 ocupa 984 MB en VRAM, por lo que puede convivir con otras cargas en tarjetas como la RX 6700 XT sin agotar memoria.
- Creación de contenido accesible: conversión de texto a voz para lectura de artículos o documentación en jemer e inglés con una voz personalizada autorizada.
- Prototipado de asistentes de voz locales: el servidor incluido en el repositorio permite exponer el TTS como servicio local en Windows con Vulkan, útil para integrar en prototipos sin depender de APIs en la nube.
- Narración larga automatizada: el auto-fraccionamiento de frases de más de 400 caracteres facilita procesar guiones extensos sin preprocesado manual.

## Benchmarks y rendimiento

La model card publica benchmarks de velocidad medidos en AMD Radeon RX 6700 XT (Vulkan) frente a CPU Intel Core i5-13400F, con el fichero Q8_0 + AudioVAE-F16, cfg=2.0 y steps=10, sobre una frase jemer + inglés:

| Metrica | CPU (i5-13400F, 8 hilos) | AMD RX 6700 XT (Vulkan) | Aceleracion |
|---|---:|---:|---:|
| Velocidad de decodificacion | 5,40 it/s | 22,43 it/s | 4,2x |
| AudioVAE encode (clip de referencia) | 6,441 s | 1,006 s | 6,4x |
| Inferencia del modelo (prefill + decode) | 13,921 s | 1,961 s | 7,1x |
| AudioVAE decode (44,1 kHz) | 2,790 s | 0,550 s | 5,1x |
| Tiempo total CLI en frio | 23,152 s (3,36 s de audio) | 3,517 s (3,68 s de audio) | 6,6x |
| RTF modelo + decode (voz en cache) | 4,974 | 0,682 (frio) / 0,46-0,58 (servidor caliente) | 7,3-10,8x |

Comparativa de VoxPocket v6.3 frente a VoxCPM2 en la misma RX 6700 XT (Vulkan), lote caliente de 3 cues, todos en Q8_0:

| Cue | VoxPocket v6.3 | VoxCPM2 (audio.cpp 0.9.1 Vulkan) | Mejora RTF |
|---|---:|---:|---:|
| Cue 1 (jemer + inglés) | 1,93 s (3,36 s audio, 0,57 RTF) | 2,75 s (3,20 s audio, 0,86 RTF) | 33% |
| Cue 2 (inglés) | 1,93 s (4,16 s audio, 0,46 RTF) | 2,70 s (4,00 s audio, 0,68 RTF) | 31% |
| Cue 3 (jemer largo) | 4,64 s (9,60 s audio, 0,48 RTF) | 5,88 s (9,28 s audio, 0,63 RTF) | 24% |
| Total generacion (sin carga) | 8,50 s para 17,12 s de audio (0,50 RTF) | 11,33 s para 16,48 s de audio (0,69 RTF) | 28% (1,38x) |
| Tiempo total con carga | 12,22 s (0,71 RTF) | 15,23 s (0,92 RTF) | 23% |

Ejecución CLI en frio de un solo clip:

| Modelo + motor Vulkan | Parametros / tamano | Audio generado | Tiempo total |
|---|---|---:|---:|
| VoxPocket v6.3 (voxpocket-v6-vulkan v1.0.1) | 0,89B / 984 MB | 3,52 s a 44,1 kHz | 6,04 s |
| VoxCPM2 (audio.cpp 0.9.1 Vulkan) | 2,38B / 2,95 GB | 3,20 s a 48 kHz | 13,13 s |
| VoxCPM2 (VoxGen Vulkan) | 2,38B / 3,60 GB | 3,36 s a 48 kHz | 22,52 s |

No se han publicado resultados de benchmarks de calidad (MOS, WER/CER, similitud de voz) en la información disponible; todos los datos son de velocidad y huella de memoria.

## Requisitos de hardware

- VRAM estimada: 984 MB para la variante Q8_0 + AudioVAE F16; 1,70 GB para la variante F16 completa.
- GPU recomendadas: se han publicado mediciones en AMD Radeon RX 6700 XT mediante Vulkan; no hay datos de otras GPUs en la información disponible.
- Cabe en GPU de consumo: sí, la variante Q8_0 con menos de 1 GB de pesos entra con holgura en tarjetas AMD de gama media como la RX 6700 XT; no se documentan pruebas en GPU NVIDIA ni en tarjetas de gama de entrada.
- Opciones de despliegue: motor VoxCPM.cpp con backend Vulkan (CLI y servidor Python en github.com/NukThean/voxpocket-v6-vulkan); no es compatible con audio.cpp ni con VoxGen; no se menciona soporte para llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: en RX 6700 XT, 22,43 it/s de decodificación, RTF frío de 0,682 y RTF cálido de 0,46 a 0,58 en servidor; tiempo total CLI en frío de 3,517 s para 3,68 s de audio. En CPU (i5-13400F, 8 hilos), RTF de 4,974 en el mismo escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano Q8_0 | Frecuencia de salida | RTF caliente (RX 6700 XT) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| VoxPocket v6.3 (esta conversion) | 0,89B | 984 MB | 44,1 kHz | 0,46-0,58 | Apache-2.0 | GGUF, acceso gated |
| VoxCPM2 (audio.cpp 0.9.1 Vulkan) | 2,38B | 2,95 GB | 48 kHz | 0,69 | No disponible | Ejecutable en motor audio.cpp |
| VoxCPM2 (VoxGen Vulkan) | 2,38B | 3,60 GB | 48 kHz | No disponible (22,52 s en CLI en frío] | No disponible | Ejecutable en motor VoxGen |

La comparativa se limita a lo publicado en la model card; no hay datos sobre calidad subjetiva ni sobre otros modelos TTS comparables en la información disponible.

## Limitaciones y advertencias

- Solo cubre jemer e inglés; no hay datos de soporte para otros idiomas.
- El acceso al repositorio es gated: requiere aceptar los términos éticos de clonación de voz y comprometerse a acreditar a Ing Muyleang.
- La licencia Apache-2.0 permite uso comercial, pero los términos adicionales de la model card prohíben impersonar a personas y crear audio engañoso; los usos de clonación requieren permiso sobre la voz.
- Los GGUF son específicos del motor VoxCPM.cpp/Vulkan y no funcionan con audio.cpp ni VoxGen, lo que limita la portabilidad.
- La model card no documenta soporte para GPU NVIDIA, macOS ni Linux, ni otros backends como llama.cpp u Ollama.
- No se publican métricas de calidad (MOS, WER, similitud de locutor), por lo que no se puede garantizar la calidad percibida de la voz clonada.
- El uso de clonación de voz sin transcripción implica riesgos de suplantación y de generación de deepfakes si no se aplican controles de consentimiento.
- No hay información sobre sesgos del modelo ni sobre su comportamiento con texto fuera de dominio o entradas muy largas más allá del fraccionamiento a 400 caracteres.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nukthean/VoxPocket-v6-Vulkan-GGUF
- Modelo base: https://huggingface.co/muyleanging/VoxPocket-v6
- Motor Windows AMD Vulkan y CLI Python: https://github.com/NukThean/voxpocket-v6-vulkan
- Releases del motor: https://github.com/NukThean/voxpocket-v6-vulkan/releases
