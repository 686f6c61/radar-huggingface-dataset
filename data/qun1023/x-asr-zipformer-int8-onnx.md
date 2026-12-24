# Qun1023/x-asr-zipformer-int8-onnx

## Resumen

X-ASR Zipformer int8 ONNX es un checkpoint empaquetado de reconocimiento automático del habla (ASR) basado en Zipformer, distribuido en formato ONNX cuantizado a int8 y fusionado para su ejecución en CPU. Lo publica el usuario Qun1023 derivándolo del modelo `sherpa-onnx-x-asr-zipformer-transducer-zh-en-punct-int8-2026-06-03` del proyecto `k2-fsa/sherpa-onnx`, con licencia Apache 2.0.

El modelo resuelve la transcripción de voz a texto en chino (zh) e inglés (en) con soporte de puntuación, orientado específicamente al runtime de solo CPU `cpu_asr_server` de SGLang Omni / Voxt. Su relevancia reside en que permite desplegar ASR en entornos sin GPU, con un peso de repositorio de apenas 0,2 GB.

La arquitectura es Zipformer con topología transducer (RNN-T), cuantización int8 y un encoder fusionado denominado `encoder_v2_fast.int8.onnx` generado con la herramienta `fuse_xasr_encoder.py --no-attn-apply`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder fusionado `encoder_v2_fast.int8.onnx`) |
| Tamano del repositorio | 0,2 GB |
| Tarea | automatic-speech-recognition |
| Cadena de extracción | derivado de `k2-fsa/sherpa-onnx` release `asr-models/sherpa-onnx-x-asr-zipformer-transducer-zh-en-punct-int8-2026-06-03` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer, una variante eficiente de transformer diseñada para reconocimiento del habla, combinada con topología transducer (RNN-T), que incluye encoder, predictor y joint network. El checkpoint está cuantizado a int8 y el encoder ha sido fusionado para optimizar su ejecución en CPU sin aceleración gráfica.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o procedimientos de alineación) no están disponibles en la información proporcionada. La model card indica únicamente el origen del que deriva el checkpoint y la herramienta usada para fusionar el encoder: `Voxt/cpu-asr/tools/fuse_xasr_encoder.py --no-attn-apply`. El modelo deriva del release de `sherpa-onnx` de nombre `sherpa-onnx-x-asr-zipformer-transducer-zh-en-punct-int8-2026-06-03`, que incluye puntuación en chino e inglés.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino mandarín e inglés.
- Puntuación integrada en la transcripción para ambos idiomas, según el nombre del release de origen.
- Ejecución en CPU pura mediante el runtime `cpu_asr_server` de SGLang Omni / Voxt.
- Inferencia con cuantización int8 y encoder fusionado para reducir el coste computacional en CPU.
- No se documentan capacidades de traducción, diarización, detección de idioma explícita ni tool calling.
- No se documenta modo de razonamiento (etiquetas think) ni funcionalidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de audio en el servidor `cpu_asr_server` de Voxt: el modelo está empaquetado específicamente para este runtime de solo CPU, por lo que su uso previsto es servir transcripciones ASR desde un servidor sin GPU.
- Subtitulado y notas de reuniones bilingües chino-inglés: el modelo cubre ambos idiomas y aporta puntuación, lo que facilita generar transcripciones legibles en entornos de equipos mixtos.
- Procesamiento por lotes de grabaciones en máquinas sin GPU: con un repositorio de 0,2 GB y cuantización int8, es viable ejecutarlo en servidores de CPU modestos para transcribir archivos ya almacenados.
- Integración en pipelines de datos para investigación: permite transcribir corpus de audio en chino e inglés sin depender de infraestructura GPU, por ejemplo para construir datasets de texto.
- Despliegue en dispositivos perimetrales o embebidos: la combinación ONNX + int8 + encoder fusionado está orientada a entornos con recursos limitados como Raspberry Pi o mini-PC en los que encajar un servidor ASR local.
- Servicios de transcripción interna con requisitos de soberanía de datos: al ejecutarse localmente en CPU con licencia Apache 2.0, puede integrarse en infraestructura propia para procesos de voz que no deben salir de la red interna.
- Preprocesado de voz para asistentes de búsqueda o indexación: la salida puntuada en zh/en puede alimentar índices full-text o motores de búsqueda sobre grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,2 GB, lo que sugiere un modelo muy ligero, aunque la model card no detalla número de parámetros ni cifras de memoria.
- Orientado a CPU: la model card indica que es válido para el runtime `cpu_asr_server` de solo CPU.
- No requiere GPU para su uso previsto; no se documentan GPUs recomendadas.
- No se informan requisitos de VRAM ni cifras de latencia o throughput.
- Ejecución mediante ONNX Runtime y el runtime propietario `cpu_asr_server` de SGLang Omni / Voxt; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Los archivos son ONNX (con `encoder_v2_fast.int8.onnx` fusionado), compatibles con ONNX Runtime en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-ASR Zipformer int8 ONNX (este) | no disponible | no disponible | zh, en | Apache 2.0 | Hugging Face |
| sherpa-onnx-x-asr-zipformer-transducer-zh-en-punct-int8-2026-06-03 | no disponible | no disponible | zh, en | Apache 2.0 | `k2-fsa/sherpa-onnx` |
| Whisper (large-v3) | 1.550 M aprox. (fuera del alcance de la documentación) | no disponible en esta ficha | multilingüe | MIT | Hugging Face |
| Alternatives zipformer de sherpa-onnx | no disponible | no disponible | variable | Apache 2.0 | `k2-fsa/sherpa-onnx` |

Nota: los datos de Whisper u otras alternativas no están en la información proporcionada; se muestran únicamente como referencias conocidas de la categoría y sus cifras deben verificarse en sus propias fichas.

## Limitaciones y advertencias

- Solo cubre chino e inglés; no se documenta soporte para castellano ni otras lenguas.
- No se han publicado benchmarks de precisión (WER/CER) en la información disponible, por lo que no se puede evaluar su calidad frente a alternativas sin pruebas propias.
- El modelo está empaquetado específicamente para el runtime `cpu_asr_server` de SGLang Omni / Voxt; su uso fuera de ese entorno requiere adaptar el pipeline ONNX manualmente.
- Repositorio con 0 descargas y 0 likes en el momento del registro; no hay evidencia de uso comunitario ni mantenimiento continuado.
- Checkpoint derivado de otro proyecto (`k2-fsa/sherpa-onnx`); conviene verificar la versión y el linaje en caso de actualizaciones.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados, solapamiento de hablantes o cambios de idioma dentro de una misma intervención (code-switching), como en cualquier ASR.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se documentan restricciones adicionales.
- No se documentan mecanismos de diarización ni timestamps; si se necesitan, deben añadirse en la capa de aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qun1023/x-asr-zipformer-int8-onnx
- Repositorio SGLang Omni / Voxt: https://github.com/sgl-project/sglang-omni
- Proyecto sherpa-onnx (origen del checkpoint): https://github.com/k2-fsa/sherpa-onnx
