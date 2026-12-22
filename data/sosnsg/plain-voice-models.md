# sosnsg/plain-voice-models

## Resumen

`plain-voice-models` es un repositorio de dos modelos de reconocimiento automático del habla (ASR) cuantizados a int8 para ejecución en dispositivo ("on-device"), publicados por el usuario `sosnsg` para la aplicación Plain de entrada de voz en teléfono. El paquete contiene dos archivos safetensors derivados de modelos base de aproximadamente 450 millones de parámetros: `CohereLabs/cohere-transcribe-2.0-nano` (multilingüe, 14 idiomas) y `minpeter/koasr-nano-450m` (refinado principalmente para coreano, 6 idiomas). Ambos archivos pesan alrededor de 447 MB cada uno, lo que permite incluirlos en una app móvil sin depender de la nube.

La relevancia de este repositorio es práctica: demuestra un flujo reproducible de conversión de checkpoints ASR a int8 con metadatos embebidos (tokenizador, configuración, README original) y nombres de tensor adaptados al motor de la app. No es un modelo entrenado desde cero, sino una redistribución cuantizada con licencia Apache 2.0 que facilita el despliegue local de transcripción en coreano y otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR tipo encoder-decoder basado en Cohere Transcribe 2.0 Nano (arquitectura exacta no disponible) |
| Parametros totales | ~450 millones (según model card: "4.5억 매개변수") |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa audio; se probó con audio de 50,8 s) |
| Tipos de cuantizacion | int8 simétrico por fila (scale = max abs / 127) en capas lineales 2D y embeddings (335 pesos); F32 para normalización, bias, conv y matrices pequeñas |
| Idiomas soportados | 14 en metadatos: ko, en, ja, de, fr, zh, es, it, pt, nl, pl, el, ar, vi. La app declara 6: ko, en, ja, de, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (int8 con scales F32, metadatos embebidos en `__metadata__`) |

## Arquitectura y entrenamiento

Los modelos originales son Cohere Transcribe 2.0 Nano (Cohere / Cohere Labs) y KoASR-Nano-450M (Woonggi Min, KoASR Open Speech Project), ambos de ~450M parámetros. KoASR-Nano-450M se describe como un modelo obtenido mediante destilación multi-profesor, GRPO anti-bucle y fusión de modelos consciente de escritura, orientado a reconocimiento de voz en coreano con capacidad comercial. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

La conversión realizada por `sosnsg` aplica cuantización int8 simétrica por fila a 335 pesos (lineales 2D y embeddings), mantiene en F32 las normalizaciones, biases, convoluciones y matrices pequeñas, fusiona las BatchNorm del módulo convolucional del encoder en las convoluciones depthwise (eps 1e-5) y elimina la cabeza de alineación temporal de palabras (`aux_ctc`) y las constantes de preprocesado (`preprocessor`). Los nombres de tensor se renombran del formato NeMo al formato `cohere_asr_v2` de transformers, quitando el prefijo `model.`. En la cabecera del archivo se embeben configuración JSON, tokenizador y el README original. No hubo reentrenamiento: los pesos solo cambian por la cuantización.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en modo offline.
- Soporte multilingüe: 14 idiomas en metadatos (coreano, inglés, japonés, alemán, francés, chino, español, italiano, portugués, neerlandés, polaco, griego, árabe y vietnamita); la app restringe a 6 (ko, en, ja, de, fr, zh).
- Decodificación greedy con idioma especificado.
- Procesamiento de audio largo: se verificó coherencia en un audio de 50,8 s frente al modelo original en float32.
- Flujo de streaming por fragmentos de 100 ms con detección de punto final y recorte de silencio inicial.
- Metadatos embebidos que permiten a la app cargar tokenizador y configuración sin archivos externos.
- No soporta tool calling, agentes, visión ni audio generativo: es exclusivamente ASR.

## Casos de uso

- Dictado en aplicaciones móviles: el modelo se integra en la app Plain para transcribir voz a texto localmente, sin enviar audio a servidores, gracias a su tamaño de ~447 MB en int8 y su ejecución en el dispositivo.
- Transcripción offline en coreano: KoASR-Nano-450M está refinado para coreano y obtiene 4,28 % CER en FLEURS ko, lo que lo hace adecuado para apps de notas por voz en ese idioma.
- Subtitulado o actas de reuniones cortas: con soporte para audio de al menos 50,8 s y streaming por fragmentos de 100 ms, puede transcribir conversaciones en tiempo casi real en el dispositivo.
- Asistentes de voz multilingües: los 14 idiomas declarados permiten cubrir usuarios en español, francés, alemán, japonés, chino, árabe, etc., con un único archivo de modelo.
- Sistemas empotrados con recursos limitados: al ser int8 y ~450M parámetros, cabe en dispositivos con poca memoria y sin GPU dedicada, útil en kioscos, wearables o terminales industriales.
- Pipelines de accesibilidad: transcripción local para personas con dificultades auditivas en entornos sin conectividad, reduciendo la latencia y protegiendo la privacidad del audio.
- Evaluación y reproducción de conversiones: el repositorio documenta SHA-256 y pasos de conversión deterministas, útil como referencia para ingenieros que quieran cuantizar sus propios modelos ASR.

## Benchmarks y rendimiento

| Modelo (int8) | FLEURS ko CER (sin espacios ni puntuación) | CER (con espacios y puntuación) | CER flujo de audio de la app | Audio de 50,8 s |
|---|---|---|---|---|
| `cohere-transcribe-2.0-nano-int8-v1` | 4,47 % | 5,89 % | 4,49 % | Coincide con el original |
| `koasr-nano-450m-int8-v1` | 4,28 % | 5,76 % | 4,34 % | Coincide con el original |

Condiciones de medición: 100 primeras frases (por id) del test `ko_kr` de Google FLEURS, 16 kHz mono, 1.300 s totales; motor Plain (Rust, PC x86-64, 4 hilos), idioma `ko`, decodificación greedy. CER calculado como suma de distancias de edición / suma de caracteres de referencia; las diferencias de notación numérica (dígitos arábigos frente a numerales coreanos) cuentan como error.

## Requisitos de hardware

- VRAM estimada: ~450 MB por archivo en int8 (446,8 MB en disco), más overhead de activaciones y buffers de audio; apto para ejecución en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU x86-64 (medido con 4 hilos en PC). En GPU, cualquier tarjeta con ≥1 GB de VRAM es suficiente, pero no es el escenario objetivo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.), aunque el diseño es on-device en móvil.
- Opciones de despliegue: motor propio de la app Plain (Rust); al ser safetensors con nombres de tensor adaptados a `cohere_asr_v2`, no se carga directamente en transformers sin adaptación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; se reporta coherencia de transcripción en audio de 50,8 s y streaming por fragmentos de 100 ms en el motor de la app.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `plain-voice-models` (int8) | ~450M | No disponible; probado hasta 50,8 s | FLEURS ko CER 4,28–4,47 % | Apache 2.0 | Hugging Face, formato safetensors para motor propio |
| `CohereLabs/cohere-transcribe-2.0-nano` | ~450M | No disponible | Referencia float32 del anterior | Apache 2.0 | Hugging Face |
| `minpeter/koasr-nano-450m` | ~450M | No disponible | Base del refinamiento coreano | Apache 2.0 | Hugging Face |
| Whisper small (referencia de la categoría) | ~244M | 30 s por ventana | No disponible en esta ficha | MIT | OpenAI / Hugging Face |

La comparativa se limita a los modelos base citados en el repositorio; no se han proporcionado datos de benchmarks frente a Whisper u otros ASR de tamaño similar.

## Limitaciones y advertencias

- No se han publicado análisis de sesgos en la información disponible; al ser modelos ASR, pueden presentar sesgos por acento, dialecto o calidad de micrófono.
- Riesgo de alucinación en transcripciones con ruido o audio ambiguo, habitual en modelos ASR; no se documenta mitigación específica.
- La app restringe los idiomas a 6 (ko, en, ja, de, fr, zh) aunque los metadatos declaran 14; el soporte real de los 8 restantes no está verificado.
- Se eliminó la cabeza de alineación temporal (`aux_ctc`), por lo que no hay marcas de tiempo por palabra.
- Los archivos no se cargan directamente en transformers: los nombres y formas de tensor están adaptados al motor de la app Plain.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio es una obra derivada cuantizada; conviene conservar avisos de licencia y citar los modelos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- No se dispone de información sobre latencia, throughput ni consumo energético en dispositivos móviles reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sosnsg/plain-voice-models
- Modelo base Cohere Transcribe 2.0 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base KoASR-Nano-450M: https://huggingface.co/minpeter/koasr-nano-450m
- Paper Cohere Transcribe 2.0: https://cohere.com/research/papers/cohere-transcribe-2-0-robust-speech-recognition-with-timestamps-2026-12-07
- Atribución de datos (referenciada en la model card): DATA_ATTRIBUTION-koasr-nano-450m.md (copia del `DATA_ATTRIBUTION.md` del repositorio original)
- Licencia: LICENSE en el repositorio (Apache 2.0)
