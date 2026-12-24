# xaphdev/chanpaai-lao-asr-noi-v2

## Resumen
champaai-lao-asr-noi-v2 es un modelo de reconocimiento automático del habla (ASR) especializado en lao, desarrollado por xaphdev. Se trata de un modelo de arquitectura conformer con salida CTC, de 19,4 millones de parámetros. El modelo empaqueta un ONNX int8 de 21 MB y un modelo ortográfico opcional de 30 MB, diseñado para funcionar en CPU.

El modelo atiende la conversión de voz a texto en una lengua de bajos recursos como el lao, incluyendo habla cotidiana informal. Su relevancia radica en que combina un modelo compacto con licencia Apache 2.0, sin requerir GPU, lo que facilita el despliegue en entornos locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer CTC (auto-regresivo no, salida CTC) |
| Parámetros totales | 19,4M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantización | ONNX int8 (21 MB); modelo ortográfico opcional de 30 MB |
| Idiomas soportados | lao (`lo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura conformer con salida CTC para reconocimiento del habla. Fue entrenado desde cero y posteriormente ajustado con grabaciones propias del autor, incluyendo conversación coloquial. El despliegue usa un archivo ONNX int8 de 21 MB y un modelo ortográfico opcional de 30 MB que mejora la transcripción por defecto.

No se especifican en la información el número de tokens de audio, la composición del dataset de entrenamiento ni detalles de técnicas como RLHF o decodificación especulativa. El modelo puede procesar archivos de audio de duración arbitraria cortándolos en puntos de silencio, y admite cualquier frecuencia de muestreo.

## Capacidades
- Reconocimiento del habla en lao a texto, incluyendo habla informal cotidiana.
- Corrección ortográfica opcional mediante un modelo dedicado (mejora la CER por defecto).
- Procesamiento de audio sin GPU, únicamente con ONNX Runtime.
- Segmentación automática de audio largo en puntos de silencio.
- Aceptación de audio de cualquier frecuencia de muestreo.
- Interfaz local web para grabar o subir audio (`app.py`, puerto 7860).
- API de Python (`lao_asr.Transcriber`).
- No dispone de tool calling, agentes ni capacidades multimodales de visión.

## Casos de uso
- Transcripción de entrevistas o notas de voz en lao en equipos sin GPU: el modelo procesa archivos largos segmentándolos en silencios y corrige errores ortográficos con el modelo opcional.
- Subtitulado de vídeo o audio en lao: se integra en pipelines locales para generar transcripciones sin depender de servicios en la nube.
- Archivado documental de grabaciones en lao: permite índices de texto buscables a partir de material de archivo con precisión razonable en habla informal.
- Aplicaciones de accesibilidad en lao: dictado y transcripción en tiempo diferido en portátiles con CPU.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible con licencia Apache 2.0 para fine-tuning o comparación de CER.
- Asistentes de voz locales para comando y control en lao: el modelo compacto (21 MB) permite inferencia en dispositivos modestos.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre el conjunto de test FLEURS `lo_la` (405 enunciados), mostrando CER (menor es mejor):

| Métrica | Greedy (`--no-lm`) | Con modelo ortográfico (por defecto) |
|---|---|---|
| Ignorando espacios y puntuación | 23,2 % | 19,7 % |
| Contando espacios | 26,1 % | 22,7 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB; modelo empaquetado en ONNX int8 de 21 MB para CPU.
- GPU recomendadas: no requerida; el autor indica que funciona en un ordenador ordinario sin GPU.
- Compatibilidad con GPU de consumo: no aplica por diseño orientado a CPU.
- Opciones de despliegue: ONNX Runtime, `transcribe.py` (CLI), `app.py` (interfaz web local), API de Python `lao_asr`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se ha proporcionado información sobre modelos comparables del mismo tamaño o tarea para esta ficha.

## Limitaciones y advertencias
- Mayor tasa de errores con ruido, voces no familiares, habla rápida e informal, nombres propios, números y palabras escritas en alfabeto latino.
- El modelo solo cubre el idioma lao (`lo`); no está entrenado para multilingüismo.
- La CER publicada (19,7 %–26,1 %) es relativamente elevada; debe validarse en el dominio específico antes de uso en producción.
- Pesos y código distribuidos bajo Apache 2.0, uso comercial permitido; conservar avisos de licencia y los créditos de `ATTRIBUTION.md`.
- Se entrega "tal cual", sin garantía.
- Riesgo de alucinaciones o transcripciones incorrectas inherente a los modelos CTC de ASR; no se han documentado sesgos específicos.

## Enlaces
- Hugging Face: https://huggingface.co/xaphdev/chanpaai-lao-asr-noi-v2
- No se han encontrado otros enlaces en la información disponible.
