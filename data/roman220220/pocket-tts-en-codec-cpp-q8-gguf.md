# roman220220/pocket-tts-en-codec-cpp-Q8-GGUF

## Resumen
`roman220220/pocket-tts-en-codec-cpp-Q8-GGUF` es una conversión a GGUF del modelo Pocket TTS en inglés de Kyutai (`kyutai/pocket-tts-without-voice-cloning`), preparada para su ejecución en [codec.cpp](https://github.com/mybigday/codec.cpp) y llama.cpp. El paquete incluye tres componentes: el transformer FlowLM (`t3.gguf`, cuantizado Q8_0, 85 MB), la cabeza de flujo junto con el decoder Mimi (`codec.gguf`, F32/F16, 94 MB) y 19 ficheros de voz (`voices/*.gguf`, 16 KB cada uno).

El modelo original tiene aproximadamente 100 millones de parámetros y está pensado para síntesis de voz ligera en dispositivos con pocos recursos: el autor reporta 6,7 segundos de audio generados en 3,1 segundos sobre un Mac mini de 2014 (Intel Core i5-4260U, dos núcleos), con un build que vectoriza `elu` y `gelu_erf` en ggml. El paquete pesa 0,2 GB en el Hub.

Es relevante porque demuestra que TTS de calidad puede ejecutarse completamente en local en hardware antiguo o embebido, sin necesidad de GPU, mediante cuantización GGUF y un formato de pesos compatible con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para TTS (FlowLM, identificado en llama.cpp como starcoder2) con cabeza de flujo y decoder de codec neural (Mimi) |
| Parametros totales | ~100 M en el modelo original; 28.504.226 parámetros según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (transformer); F32/F16 (cabeza de flujo y decoder Mimi) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 (hereda las condiciones de uso de Kyutai) |
| Formato de pesos | GGUF (con interfaz de fichero de voz propio de codec.cpp) |

## Arquitectura y entrenamiento
La conversión separa el pipeline en dos ficheros: `t3.gguf` contiene el transformer FlowLM bajo la arquitectura starcoder2 en llama.cpp y cuantizado a Q8_0, mientras que `codec.gguf` incluye la cabeza de flujo y el decoder Mimi en F32/F16, sin el encoder. Los ficheros de voz (16 KB) actúan como latentes de hablante precalculados: no hay clonación de voz, solo selección de un hablante fijo.

El detalle de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la información proporcionada. Como innovación técnica destacable aparece el propio proceso de cuantización a Q8 del transformer, que permite ejecutar inferencia en CPU sobre un i5 dual-core con 6,7 s de audio en 3,1 s, gracias también a kernels vectorizados de `elu` y `gelu_erf` en ggml.

## Capacidades
- Síntesis de voz en inglés a partir de texto (pipeline `text-to-speech`).
- Selección entre 19 voces predefinidas: `quick-alba` (también `default`, Alba McKenna, CC BY 4.0), `quick-anna`, `azelma`, `charles`, `eponine`, `eve`, `fantine`, `george`, `jane`, `mary`, `michael`, `paul`, `vera` (VCTK, CC BY 4.0), `quick-bill_boerst`, `caro_davy`, `peter_yearsley`, `stuart_bell` (Voice Zero/LibriVox, CC0) y `quick-javert`, `marius` (Unmute Voice Donation Project de Kyutai, CC0).
- Generación de audio por lotes y desde línea de comandos mediante `tts-cli` de codec.cpp.
- Inferencia en CPU sin GPU mediante GGUF y llama.cpp/codec.cpp.
- No soporta clonación de voz.
- Soporte de tool calling y agentes: no aplica (modelo TTS).

## Casos de uso
- **Síntesis en dispositivos embebidos sin GPU**: la cuantización Q8 y los ~180 MB totales permiten integrar TTS en Raspberry Pi, SBC o portátiles antiguos con superficies como un i5 de dos núcleos, sirviendo para avisos de voz en electrónica o sistemas de accesibilidad.
- **Lecturas automáticas de contenido largo**: con 19 voces preentrenadas se puede narrar artículos, boletines o libros en inglés, eligiendo voces CC0 o CC BY según el contexto de publicación.
- **Asistente de voz offline**: usarse como backend de TTS en asistentes locales como trinix o en instalaciones sin conexión, donde la privacidad del texto a vocalizar es crítica.
- **Aplicaciones de accesibilidad**: lectura de pantalla o mensajes en inglés para usuarios con discapacidad visual en equipos de bajos recursos, con latencia de ~0,46 s por segundo de audio en CPU modesta.
- **Generación de prototipos proxy en desarrollo**: para probar pipelines de TTS (formato de entrada, colas de audio, reproducción) sin depender de APIs en la nube, con un comando `tts-cli synthesize --backbone t3.gguf --model codec.gguf --speaker-file voices/default.gguf --text "Hello there." --output out.wav`.
- **Doblaje de pruebas o guiones**: generar voces consistentes durante preproducción audiovisual con licencias CC BY/CC0 documentadas, siempre que no se use la voz para suplantación.
- **Aplicaciones interactivas de voz en tiempo cuasi real**: con 6,7 s de audio producidos en 3,1 s en CPU de 2014, es viable enrerrear respuestas habladas de un chatbot local en inglés con latencia aceptable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado es el tiempo de inferencia: 3,1 s para generar 6,7 s de audio en un Intel i5-4260U (dos núcleos) con el build de trinix (vectorización de `elu` y `gelu_erf` en ggml).

## Requisitos de hardware
- **VRAM/RAM**: inferencia completa en CPU; el fichero `t3.gguf` ocupa 85 MB y `codec.gguf` 94 MB, total ~180 MB, más overhead del runtime.
- **GPU recomendadas**: no requiere GPU; funciona en CPU. Cualquier GPU con CUDA/ROCm/Metal compatible con llama.cpp/codec.cpp puede acelerar si la integración está soportada, pero no hay requisitos documentados.
- **GPU consumer**: cabe en cualquier equipo; no se aportan datos específicos sobre Acceleration con RTX 4090 u otras GPU, por lo que "presencia/comportamiento en GPU consumer no disponible".
- **Opciones de despliegue**: codec.cpp (`tts-cli synthesize`), llama.cpp (por la arquitectura starcoder2 del transformer), y el build de trinix con kernels vectorizados.
- **Latencia y throughput**: ~3,1 s por cada 6,7 s de audio en i5-4260U (≈2,16× más rápido que tiempo real); sin datos de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| pocket-tts-en-codec-cpp-Q8-GGUF | ~28,5 M (metadatos) / ~100 M original | no disponible | en | CC BY 4.0 | GGUF | 6,7 s audio en 3,1 s CPU i5-4260U |
| kyutai/pocket-tts-without-voice-cloning (original) | ~100 M | no disponible | en | CC BY 4.0 | pesos originales | no disponible |
| Otros TTS locales (p. ej. Piper, Coqui) | no disponible en esta información | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos de otros modelos comparables en la información proporcionada; la comparativa se limita al paquete GGUF frente a su modelo base.

## Limitaciones y advertencias
- Solo inglés: no se documenta soporte multilingüe.
- Sin clonación de voz: los ficheros de voz son hablantes fijos; no es posible adaptar timbre a partir de una muestra.
- Riesgo inherente de TTS: pueden generarse audios que suenen como hablantes reales (VCTK, LibriVox, Unmute). La licencia impone no imitar voces sin consentimiento ni presentar el audio como grabación real.
- Condiciones de uso de Kyutai: prohibido el uso ilegal, dañino o engañoso.
- Las voces `cosette` y `jean` se han omitido por no ser de uso comercial; asegurarse de no reimportarlas en derivados comerciales.
- Distribución bajo CC BY 4.0: obliga a atribuir al autor original y a este pack; no hay restricción de uso comercial si se cumplen las condiciones.
- Las voces VCTK (CC BY 4.0) requieren atribución individual según su licencia.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha: es una conversión reciente y poco validada por la comunidad, sin evidencia de uso en producción.
- La calidad perceptual del audio cuantizado Q8 frente al original no se documenta con métricas (MOS, UTMOS, etc.).
- Falta información sobre longitudes máximas de texto/contexto; textos muy largos deberían trocearse.

## Enlaces
- Hugging Face: https://huggingface.co/roman220220/pocket-tts-en-codec-cpp-Q8-GGUF
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- codec.cpp: https://github.com/mybigday/codec.cpp
- trinix: https://trinixos.com
- VCTK corpus (DOI): https://doi.org/10.7488/ds/2645
