# strangelab/Voice-Isolator-audio.cpp-GGUF-F16

## Resumen

Voice-Isolator-audio.cpp-GGUF-F16 es una cuantización en FP16 del modelo Voice Isolator de Inworld, empaquetada en formato GGUF para su uso con la librería audio.cpp. El modelo original está diseñado para aislar voz humana y eliminar ruido de fondo en grabaciones de audio, y esta versión permite ejecutarlo completamente en local sobre CPU sin necesidad de GPU ni conexión a internet.

El paquete ocupa 129 MB (frente a los 256 MB del F32 original, un ahorro del 49,67%) y contiene tanto la configuración como los pesos. Con 64 millones de parámetros, es un modelo compacto orientado a la limpieza de diálogo grabado, con salida en WAV mono a 48 kHz. Su relevancia radica en que ofrece una alternativa offline, ligera y con licencia Apache 2.0 para tareas de reducción de ruido en producción, con una degradación mínima respecto al modelo en precisión completa (diferencia máxima de 0,00141 dB en SI-SDR).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 64.047.112 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (F16); el modelo base dispone de F32 y Q4_K en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Se trata de un modelo de audio-to-audio con 64 millones de parámetros, derivado de inworld/voice-isolator y cuantizado a FP16 para su ejecución en audio.cpp. El paquete GGUF incluye configuración y pesos, y produce como salida un archivo WAV mono a 48 kHz.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que existe un checkpoint separado para uso en tiempo real con micrófono en directo, distinto de este modelo offline.

## Capacidades

- Eliminación de ruido de fondo en grabaciones de voz (speech denoising).
- Aislamiento de voz humana (voice isolation) en audio con mezclas ruidosas.
- Mejora de inteligibilidad del habla (speech enhancement).
- Procesamiento offline completo en CPU, sin dependencia de GPU ni servicios en la nube.
- Salida en WAV mono a 48 kHz.
- Ejecución mediante la librería audio.cpp con backend CPU y soporte de hilos configurable.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: el modelo elimina ruido de fondo en diálogo grabado y genera un WAV limpio a 48 kHz, adecuado para publicar o para pasar a un pipeline de transcripción posterior con menor tasa de error.
- Preprocesado para sistemas de reconocimiento de voz (ASR): al mejorar la relación señal-ruido (SI-SDR de 8,37 dB a 20,35 dB en el conjunto de evaluación), reduce los errores de transcripción en entornos ruidosos antes de alimentar un motor ASR.
- Atención al cliente y grabaciones de call center: permite limpiar llamadas grabadas con ruido ambiental antes de archivarlas, analizarlas o transcribirlas, ejecutándose en CPU sin coste de GPU.
- Edición de vídeo y postproducción de audio: como paso previo a la mezcla final, aislar la voz del resto de ruido ambiente en tomas de campo o localizaciones ruidosas.
- Aplicaciones de accesibilidad y audífonos: mejora de la inteligibilidad (STOI de 0,9349 a 0,9677) en grabaciones para personas con dificultades auditivas.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo de 129 MB que corre en CPU, permite limpiar grandes volúmenes de audio en infraestructura convencional con bajo consumo de memoria (278 MB de buffer de pesos en CPU según la model card).
- Integración en pipelines de datos: limpieza automática de datasets de audio antes de entrenar otros modelos de voz o ASR.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre VoiceBank-DEMAND (48 mezclas de prueba de dos hablantes, remuestreadas de 16 a 48 kHz, ejecutado en CPU Apple M4 con audio.cpp):

| Métrica | Entrada ruidosa | F32 estándar | F16 (este modelo) |
|---|---|---|---|
| Tamaño de descarga | — | 256 MB | 129 MB |
| SI-SDR mediano vs. voz limpia | 8,37 dB | 20,35 dB | 20,35 dB |
| STOI mediano | 0,9349 | 0,9678 | 0,9677 |
| Tiempo mediano por clip | — | 3,62 s | 3,62 s |

| Métrica adicional | Valor |
|---|---|
| Ahorro de descarga frente a F32 | 49,67% |
| Mayor cambio absoluto F16 vs F32 en SI-SDR | 0,00141 dB |
| Acuerdo F16 vs F32 (SI-SDR mediano) | 77,78 dB |
| Acuerdo F16 vs F32 (SI-SDR mínimo) | 75,68 dB |
| Clips donde F16 mejora SI-SDR sobre la entrada | 48 de 48 |
| Clips donde F16 mejora STOI | 44 de 48 |

Conjunto de confirmación adicional (24 clips):

| Configuración | Descarga | SI-SDR mediano vs. voz limpia |
|---|---|---|
| audio.cpp F32 en CPU | 256 MB | 20,225 dB |
| audio.cpp F16 en CPU | 129 MB | 20,225 dB |
| CrispASR F16 en CPU | 129 MB | 20,226 dB |
| CrispASR Q4_K en CPU | 90 MB | 20,237 dB |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; la model card indica un buffer de pesos en CPU de 278 MB (más 46 MB adicionales para el archivo de la aplicación si se necesita).
- GPU recomendadas: no aplica; el modelo está pensado para ejecución en CPU.
- Cabe en cualquier CPU moderna; probado en Apple M4.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli` con `--task s2s --family voice_isolator --backend cpu`), y como alternativa CrispASR (con `--no-gpu` para evitar el problema de pistas silenciosas observado en la versión probada).
- Latencia y throughput: mediana de 3,62 segundos por clip en Apple M4 con audio.cpp (tanto F32 como F16), bajo carga variable.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / tamaño | SI-SDR mediano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voice-Isolator F16 (este) | 64 M | GGUF, 129 MB | 20,35 dB | Apache 2.0 | Hugging Face (audio.cpp) |
| Voice-Isolator F32 estándar | 64 M | GGUF, 256 MB | 20,35 dB | Apache 2.0 | Hugging Face (audio.cpp) |
| Voice-Isolator Q4_K (CrispASR) | 64 M | GGUF, 90 MB | 20,24 dB (confirmación) | Apache 2.0 | Hugging Face (CrispASR) |
| Voice-Isolator realtime F32 | no disponible | GGUF | no disponible | Apache 2.0 | Hugging Face (streaming) |

La diferencia entre las variantes F16, F32 y Q4_K es mínima en calidad (diferencias por debajo de 0,01 dB en SI-SDR en los datos disponibles); la elección depende del tamaño de descarga y del runtime compatible.

## Limitaciones y advertencias

- Los benchmarks declarados por el autor no están verificados (`verified: false` en el model-index).
- Las métricas SI-SDR y STOI no indican necesariamente qué grabación suena mejor subjetivamente; la model card recomienda escuchar antes de sustituir el modelo original.
- El modelo está orientado a audio offline; para uso con micrófono en tiempo real existe un checkpoint separado.
- En CrispASR v0.8.60 sobre M4, el comando por defecto produjo pistas de voz silenciosas en 47 de 48 ejecuciones; con `--no-gpu` funcionó en los 24 clips probados. Los archivos de CrispASR no cargaron en audio.cpp.
- No se dispone de información sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- No se dispone de información sobre la arquitectura interna ni el proceso de entrenamiento, lo que limita la evaluación de riesgos de generalización fuera del dominio de VoiceBank-DEMAND.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Voice-Isolator-audio.cpp-GGUF-F16
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Repositorio audio.cpp (release v0.9.8-mr3-acemusic): https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Repositorio Inworld voice-isolator: https://github.com/inworld-ai/voice-isolator
- Variante estándar F32 en audio.cpp: https://huggingface.co/Etherll/voice-isolator-GGUF
- Variante CrispASR: https://huggingface.co/cstr/inworld-voice-isolator-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
