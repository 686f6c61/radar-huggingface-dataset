# ridloabelian/nusaspeak-speecht5-id

## Resumen

NusaSpeak v1.0 es un modelo de síntesis de voz (text-to-speech) en indonesio desarrollado por ridloabelian, afinado a partir de `microsoft/speecht5_tts` y del vocoder `microsoft/speecht5_hifigan`. Resuelve la conversión de texto en indonesio a audio con calidad utilizable en producción y con una licencia comercial segura: todo el pipeline (pesos, grafos ONNX, código y preajustes de locutor) se distribuye bajo MIT y el entrenamiento utiliza únicamente grabaciones humanas reales de `google/fleurs` (`id_id`, CC-BY-4.0), sin audio sintético de licencia no comercial.

La relevancia práctica del modelo está en dos elementos adicionales: un normalizador de texto indonesio determinista y sin dependencias, que expande moneda (`Rp`), porcentajes, fechas, horas (`WIB/WITA/WIT`), números de teléfono, numerales romanos y siglas (`KTP`, `NIK`, `NPWP`, `BPJS`, `UMKM`, `PPN`, `SNBT`, `CPNS`, `QRIS`); y un juego de grafos ONNX con caché KV que permite inferencia rápida en CPU y en navegador mediante WebAssembly. El repositorio ocupa 1,2 GB e incluye pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con speech prenet, postnet y vocoder HiFiGAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | FP32 en los grafos ONNX publicados; no se detallan otras cuantizaciones |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (encoder, decoder con cache KV y postnet+vocoder) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/speecht5_tts` para el predictor de espectrogramas mel y de `microsoft/speecht5_hifigan` como vocoder. Sobre esa base se ha realizado un ajuste completo con 1348 clips de voz humana real del split de entrenamiento de `google/fleurs` (`id_id`) más 190 clips de validación, durante 16 épocas (2704 pasos, `lr=4e-05`, 2192,1 s de entrenamiento en una Tesla T4 de 14,56 GB de VRAM), alcanzando un `val_loss` mejor de 0,3813. No se empleó audio TTS sintético con licencia no comercial ni durante el entrenamiento ni en la extracción de preajustes de locutor.

Se publican tres artefactos ONNX en FP32 con caché KV: el encoder (353,96 MB, `max_diff=6.68e-06`), el decoder con caché KV (200,19 MB, `max_mel_diff=1.67e-06`) y el conjunto postnet+vocoder (52,86 MB, `e2e_wav_diff=3.81e-03`). El modelo incorpora además cuatro preajustes de locutor extraídos mediante agrupación con x-vectors de `speechbrain/spkrec-xvect-voxceleb` sobre clips humanos del split de entrenamiento de FLEURS: `wanita_standar` (F0 medio 196,23 Hz), `pria_standar` (136,32 Hz), `cs_ramah` (279,56 Hz) y `narator_edukasi` (113,69 Hz). La latencia en CPU medida es de RTF 0,9829 (40,259 s de CPU para 40,96 s de audio).

## Capacidades

- Síntesis de voz neuronal en indonesio a partir de texto, con salida WAV.
- Normalización de texto específica para indonesio: moneda, porcentajes, fechas, horas con zona horaria (`WIB/WITA/WIT`), teléfonos, numerales romanos y acrónimos institucionales y financieros.
- Cuatro voces predefinidas con características de tono y estilo diferenciadas (femenina estándar, masculina estándar, atención al cliente y narración educativa).
- Inferencia en CPU mediante grafos ONNX con caché KV, y despliegue en navegador mediante WebAssembly.
- Ejecución con la librería `transformers` (pipeline `text-to-speech`) y con el paquete propio `nusaspeak`.
- Paridad verificada entre la implementación PyTorch y la de ONNX en una sonda de 24 clips (WER 30,99 % en PyTorch frente a 29,21 % en ONNX).
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo de texto a voz.

## Casos de uso

- Atención al cliente automatizada en indonesio: el preajuste `cs_ramah` y el normalizador permiten leer en voz alta importes, fechas y códigos de referencia sin errores de pronunciación, algo crítico en sectores financieros y de telecomunicaciones.
- Lectura de documentos regulatorios y administrativos: el preajuste `narator_edukasi` con F0 estable (113,69 Hz) y la expansión de siglas como `KTP`, `NIK`, `NPWP` o `BPJS` lo hacen adecuado para locuciones de cumplimiento normativo y formación interna.
- Accesibilidad web y aplicaciones móviles: los grafos ONNX en FP32 con RTF 0,98 en CPU y la ruta WebAssembly permiten integrar lectura de contenidos en el navegador sin depender de servicios en la nube.
- Notificaciones y avisos por voz en comercio electrónico: el modelo puede sintetizar estados de pedido, plazos de entrega y promociones con marcas monetarias (`Rp`) y fechas, manteniendo coherencia de voz entre envíos.
- Sistemas de megafonía y avisos en espacios públicos: la generación determinista de voz con un único hablante por preajuste facilita la producción por lotes de anuncios repetitivos.
- Generación de audiolibros y contenidos educativos: el modelo permite conversión por lotes de material textual en indonesio con control del timbre y del tono mediante los preajustes disponibles.
- Integración en pipelines de IVR y telefonía: la inferencia en CPU abre la puerta a despliegues en servidores sin GPU dedicada, con latencia en tiempo real cercana (RTF inferior a 1).

## Benchmarks y rendimiento

Evaluación de tipo round-trip con `openai/whisper-small` (`language="indonesian"`) sobre NusaSpeak-Bench (`n=300`), junto con auditoría de salud de audio y de pronunciación de entidades indonesias:

| Split / Metrica | Muestras | `microsoft/speecht5_tts` sin ajustar | NusaSpeak v1.0 |
|---|---:|---:|---:|
| WER global round-trip | 300 | 64,61 % | 33,73 % |
| CER global round-trip | 300 | 22,86 % | 17,33 % |
| WER en `test_fleurs_unseen` | 150 | 63,38 % | 21,09 % |
| CER en `test_fleurs_unseen` | 150 | 19,88 % | 8,29 % |
| WER en `test_domain_umkm_finance_gov` | 150 | 65,07 % | 38,41 % |
| CER en `test_domain_umkm_finance_gov` | 150 | 24,16 % | 21,30 % |
| Recuperacion de pronunciacion de entidades | 150 | 4,94 % | 33,37 % |
| Tasa de aprobacion de calidad de audio | 300 | 100,00 % | 100,00 % |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los grafos ONNX suman unos 607 MB en FP32 (encoder 353,96 MB, decoder 200,19 MB, postnet y vocoder 52,86 MB), lo que sugiere una huella de memoria muy inferior a 2 GB, pero no se publica la cifra exacta.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 de 14,56 GB; no se publican recomendaciones de hardware para inferencia.
- Cabe en GPU de consumo: sí, por tamaño de los artefactos (menos de 1 GB de pesos ONNX en FP32), aunque el autor no lista modelos concretos de GPU de consumo.
- Opciones de despliegue: `transformers` (pipeline `text-to-speech`), ONNX Runtime con los grafos KV cacheados, y el paquete `nusaspeak` (`pip install -e ".[dev,onnx]"`) con su interfaz `NusaSpeakTTS`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: RTF de 0,9829 en CPU (40,259 s de CPU para 40,96 s de audio). No se publican cifras de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Aspecto | NusaSpeak v1.0 | `microsoft/speecht5_tts` | No disponible |
|---|---|---|---|
| Base | Afinado sobre SpeechT5 | Modelo base multilingüe | No disponible |
| Idioma | indonesio (`id`) | multilingüe sin ajuste específico | No disponible |
| WER round-trip (indonesio) | 33,73 % | 64,61 % | No disponible |
| Pronunciacion de entidades indonesias | 33,37 % | 4,94 % | No disponible |
| Licencia | MIT | MIT | No disponible |
| ONNX con cache KV | Sí | No | No disponible |
| Preajustes de locutor | 4 voces humanas | No | No disponible |

No se dispone en la información proporcionada de benchmarks frente a otros modelos TTS en indonesio como alternativas comparables; la única comparación publicada es contra el modelo base sin ajustar.

## Limitaciones y advertencias

- El texto está íntegramente en indonesio; no se garantiza calidad en otros idiomas pese a que acepta caracteres Unicode en el vocabulario.
- El WER round-trip del 33,73 % sigue siendo alto en términos absolutos; en el dominio de UMKM, finanzas y administración pública sube al 38,41 %, por lo que conviene validar la inteligibilidad en esos casos con escucha humana antes de producción.
- La recuperación de pronunciación de entidades es del 33,37 %: las siglas y códigos pueden pronunciarse de forma imperfecta y no conviene confiar en el modelo para lectura literal de identificadores.
- Riesgo de alucinación no aplicable en el sentido de generación de hechos, pero sí existe riesgo de errores de pronunciación y de normalización en secuencias no cubiertas por el normalizador.
- El número de voces es fijo (cuatro preajustes); no se documenta zero-shot voice cloning ni adaptación a nuevos hablantes.
- El modelo base SpeechT5 y su vocoder HiFiGAN se distribuyen bajo MIT, por lo que no hay restricciones de uso comercial conocidas, pero el crédito a `google/fleurs` (CC-BY-4.0) debe mantenerse en la atribución.
- Los grafos ONNX son FP32 y no se documentan variantes cuantizadas ni su calidad asociada.
- La latencia en CPU está apenas por debajo del tiempo real (RTF 0,98); para requisitos de baja latencia en producción se recomienda GPU o optimización adicional.
- El modelo tiene 75 descargas y 0 me gusta en el momento de elaborar esta ficha; la madurez de la comunidad es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaspeak-speecht5-id
- Dataset NusaSpeak-Bench: https://huggingface.co/datasets/ridloabelian/nusaspeak-bench
- Espacio de pruebas (playground): https://huggingface.co/spaces/ridloabelian/nusaspeak-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaspeak
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Vocoder base: https://huggingface.co/microsoft/speecht5_hifigan
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- Referencia arXiv: arxiv:2612.31735 (citada en las etiquetas del modelo)
