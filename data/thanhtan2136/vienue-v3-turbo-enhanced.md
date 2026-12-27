# thanhtan2136/vienue-v3-turbo-enhanced

## Resumen

VieNeu TTS v3 Turbo (enhanced) es un modelo de síntesis de voz (text-to-speech) en vietnamita con capacidad de clonación de voz, publicado por el usuario thanhtan2136 como espejo público del repositorio original `blaze-voice-ai/vienue-v3-turbo-enhanced` (commit `bb7d6f8`). Se distribuye con los archivos idénticos al repositorio fuente, que está restringido (gated), y se deriva del modelo base `pnnbao-ump/VieNeu-TTS-v3-Turbo`.

El modelo se orienta a despliegues en producción con servidores de inferencia tipo GPUStack y un servidor FastAPI/uvicorn propio (`app.server`), con dos rutas de ejecución: grafos ONNX en fp32 (con opción int8 en el repo base) y un checkpoint en safetensors para la ruta de PyTorch. Incluye además artefactos específicos para clonación de voz (`speaker_encoder.onnx` y `denoiser.onnx`) y el códec de audio MOSS en formato nano (`moss_audio_tokenizer_nano/`).

Es relevante porque resuelve un problema operativo concreto: el repositorio original exige autenticación en Hugging Face en cada trabajador que descarga el modelo antes de arrancar el contenedor, mientras que este espejo es público y permite descargas sin token, heredando la licencia Apache 2.0. El repositorio ocupa 1,1 GB y el modelo es monomodal (solo audio) y monolingüe (vietnamita).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (se publican grafos ONNX con fases prefill, decode step y acústica cacheada; no se detalla la topología en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX fp32 (incluido en este repo); int8 disponible solo en el repo base `pnnbao-ump/VieNeu-TTS-v3-Turbo` (carpeta `onnx_int8/`) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32), safetensors (ruta PyTorch), NPZ (cabezales `vieneu_v3_heads.npz`), pesos del códec MOSS |

## Arquitectura y entrenamiento

No se publica en la información disponible el detalle de la arquitectura (transformer, MoE u otra), el número de parámetros, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO. Lo que sí se documenta es la estructura de artefactos de inferencia: `onnx_update/` contiene grafos fp32 `vieneu_prefill.onnx`, `vieneu_decode_step.onnx` y `vieneu_acoustic_cached.onnx`, junto con un fichero de datos compartido `vieneu_backbone_shared.data`, cabezales en `vieneu_v3_heads.npz`, un `config.json` y un `tokenizer.json`; la carpeta `update/` contiene el checkpoint en safetensors para la ruta PyTorch.

Elementos técnicos destacables que sí aparecen en la model card: el uso de un códec de audio MOSS en versión nano (`moss_audio_tokenizer_nano/`), un codificador de hablante (`speaker_encoder.onnx`) y un denoiser (`denoiser.onnx`) para las funciones de clonación de voz, y una arquitectura de decodificación con caché acústica (`vieneu_acoustic_cached.onnx`) junto a un paso de decodificación separado (`vieneu_decode_step.onnx`). El repositorio incluye `SHA256SUMS` con los checksums copiados del repositorio fuente.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita.
- Clonación de voz mediante los artefactos `speaker_encoder.onnx` y `denoiser.onnx`.
- Inferencia en dos rutas: ONNX Runtime (fp32 en este repo; int8 desde el repo base) y PyTorch con checkpoint safetensors.
- Ejecución en GPU o CPU (variable de entorno `DEVICE=cpu` para trabajadores sin GPU).
- Selección de precisión mediante `VIENEU_PRECISION` (por ejemplo `int8`), condicionada a la disponibilidad de la carpeta `onnx_int8/` en el repo base.
- Integración con servidores de inferencia autoalojados: la model card documenta el arranque con `uvicorn app.server:app --port 8880` y la variable `VIENEU_REPO`.
- Integración con orquestadores tipo GPUStack mediante montaje local del repositorio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni otros idiomas distintos del vietnamita.

## Casos de uso

- Atención al cliente en vietnamita: generar respuestas de voz sintetizada para IVR y agentes telefónicos, usando la ruta ONNX con decodificación por pasos y caché acústica para reducir el coste computacional por turno.
- Clonación de voz para locuciones de marca: registrar la voz de un locutor autorizado con `speaker_encoder.onnx` y generar nuevas locuciones con el mismo timbre, aplicando `denoiser.onnx` para limpiar el audio de referencia.
- Despliegue en clústeres con GPUStack: usar este espejo público para que los trabajadores descarguen el modelo sin token de Hugging Face antes del arranque del contenedor, evitando la autenticación previa que impone el repositorio gated original.
- Ejecución en CPU para entornos sin GPU: configurar `DEVICE=cpu` y `VIENEU_PRECISION=int8` (tomando la carpeta `onnx_int8/` del repo base) para servir síntesis de voz en volumen medio sin acelerador.
- Generación de audiolibros y contenido educativo en vietnamita: procesar textos largos por lotes a través del servidor FastAPI propio, aprovechando la ruta safetensors/PyTorch cuando se disponga de GPU.
- Integración en pipelines de accesibilidad: convertir notificaciones, mensajes o respuestas de aplicaciones en audio vietnamita mediante una llamada al endpoint del servidor en el puerto 8880.
- Reproducción verificable de resultados: validar los pesos descargados frente a `SHA256SUMS` antes de poner el modelo en producción, algo relevante al tratarse de un espejo de terceros.
- Pruebas de integración continua de sistemas TTS: levantar el servidor con `VIENEU_REPO` apuntando al repositorio local en tests de regresión de audio, sin depender de autenticación externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MOS, WER, CER, latencia ni throughput en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 1,1 GB, lo que da una referencia del orden de magnitud del almacenamiento de pesos en fp32, pero no de la VRAM pico en ejecución (los grafos ONNX y el códec MOSS añaden memoria adicional).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; no se documentan requisitos mínimos por modelo de tarjeta.
- Ejecución en CPU: soportada mediante `DEVICE=cpu`, con precisión `int8` recomendada por la model card para trabajadores CPU (requiere `onnx_int8/` del repo base).
- Opciones de despliegue: ONNX Runtime (grafos fp32 de este repo), PyTorch con safetensors (`update/`), servidor propio con `uvicorn app.server:app --port 8880`, y orquestación mediante GPUStack con montaje del repositorio y variable `VIENEU_REPO`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Estado del repo |
|---|---|---|---|---|---|---|
| thanhtan2136/vienue-v3-turbo-enhanced | Espejo ONNX fp32 + safetensors | no disponible | no disponible | vi | Apache 2.0 | Público, 0 descargas |
| blaze-voice-ai/vienue-v3-turbo-enhanced | Repositorio fuente (commit `bb7d6f8`) | no disponible | no disponible | vi | Apache 2.0 | Restringido (gated) |
| pnnbao-ump/VieNeu-TTS-v3-Turbo | Modelo base; incluye `onnx_int8/` | no disponible | no disponible | vi | Apache 2.0 | Público |

No se han encontrado en la información disponible otros modelos comparables de TTS en vietnamita con datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningún análisis de sesgos de hablante, género, acento o dialecto del vietnamita.
- Riesgo de alucinación audiológica: no cuantificado; en TTS se traduce en artefactos, prosodia incorrecta o pronunciación errónea, pero no hay métricas publicadas.
- Limitación de idioma: el modelo solo está declarado para vietnamita (`language: vi`); no hay evidencia de soporte multilingüe.
- Licencia: Apache 2.0 heredada del repositorio fuente, por lo que permite uso comercial con las obligaciones de atribución y aviso de licencia; el espejo declara que los archivos son idénticos al origen en el commit `bb7d6f8`.
- Trazabilidad: al ser un espejo de terceros publicado por un usuario individual (`thanhtan2136`), conviene verificar la integridad con `SHA256SUMS` y contrastar con `blaze-voice-ai/vienue-v3-turbo-enhanced` antes de producción.
- Cuantización: este repositorio solo incluye grafos fp32; un despliegue en int8 fallará si se espera la carpeta `onnx_int8/`, que reside en el repo base `pnnbao-ump/VieNeu-TTS-v3-Turbo`.
- Clonación de voz: no se documentan salvaguardas, filtros de consentimiento ni marcas de agua en los artefactos publicados; su uso en producción implica riesgo legal por suplantación de identidad.
- Adopción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de comunidad ni soporte.
- No se documenta hardware mínimo, latencia, ni calidad objetiva (MOS), lo que dificulta dimensionar un despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thanhtan2136/vienue-v3-turbo-enhanced
- Repositorio fuente (gated): https://huggingface.co/blaze-voice-ai/vienue-v3-turbo-enhanced
- Modelo base: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
