# Sh1man/gigaam-multilingual-v2-onnx

## Resumen

GigaAM Multilingual v2 ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual v2, desarrollado originalmente por Salute Developers (Sber). Esta versión concreta la publica el usuario Sh1man en Hugging Face, partiendo del export previo de istupakov, y está optimizada para TensorRT dentro del ecosistema de onnx-asr. El modelo resuelve el problema de transcripción de voz multilingüe con una única arquitectura compartida para 21 idiomas, con especial foco en ruso y lenguas de la esfera postsoviética.

Arquitectónicamente se trata de un modelo RNN-T (Recurrent Neural Network Transducer) con dos cabezas —una cruda y otra end-to-end (E2E)— que comparten un mismo encoder. El repositorio pesa 3,1 GB y está distribuido bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales. Se integra con la librería onnx-asr para inferencia en producción.

La relevancia de esta exportación radica en una optimización técnica concreta: elimina 25 nodos redundantes `Where(IsNaN(x), 0, x)` tras la operación Softmax que genera el export de PyTorch SDPA Dynamo. Esto restaura la fusión de atención en TensorRT y reduce el uso de VRAM de las activaciones del encoder aproximadamente 8 veces, manteniendo equivalencia numérica en FP32 (diferencia absoluta máxima de 0.0 en lotes con padding).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder compartido y dos cabezas (raw y E2E) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export en FP32; el formato ONNX admite cuantizacion posterior) |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (optimizado para TensorRT) |

## Arquitectura y entrenamiento

El modelo base es GigaAM Multilingual v2, un sistema ASR de tipo RNN-T en el que un encoder convolucional y recurrente procesa el audio y alimenta dos cabezas de decodificación independientes: una "raw" (probablemente sobre fonemas o unidades crudas) y otra end-to-end que produce directamente texto. Ambas cabezas comparten el mismo encoder, lo que reduce el coste computacional frente a mantener dos modelos separados. La exportación a ONNX preserva esta estructura de doble cabeza.

El export de Sh1man modifica el grafo ONNX generado por el Dynamo de PyTorch para SDPA: elimina 25 nodos `Where(IsNaN(x), 0, x)` que se insertaban tras Softmax y que impedían la fusión de la atención en TensorRT. La justificación técnica es que la máscara de atención del encoder ya desenmascara las filas totalmente enmascaradas mediante `mask.all(-1, keepdim=True)`, de modo que los nodos eliminados eran redundantes. El resultado es numéricamente idéntico en FP32 y reduce drásticamente la VRAM de activaciones del encoder en TensorRT. No se dispone de información sobre el número de horas de audio, la composición del dataset ni si hubo entrenamiento con RLHF o DPO (no aplicable habitualmente en ASR, pero no confirmado).

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas, con especial cobertura del ruso y lenguas túrquicas y caucásicas (kazajo, kirguís, uzbeko, tártaro, azerí, turcomano, bashkir, etc.).
- Transcripción con dos cabezas: salida cruda y salida end-to-end, lo que permite diferentes modos de decodificación.
- Integración con onnx-asr para pipelines de inferencia en producción.
- Optimización para TensorRT con fusión de atención restaurada.
- Soporte de lotes con padding (equivalencia numérica verificada en lotes con padding).
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento; el modelo es exclusivamente de reconocimiento de voz.

## Casos de uso

- Transcripción de reuniones y actas en entornos multilingües: el modelo cubre ruso, inglés, español, francés, alemán y numerosas lenguas de Asia Central en un único checkpoint, lo que evita desplegar varios modelos por idioma.
- Subtitulado automático de vídeo y audio para plataformas de contenido: la licencia MIT permite uso comercial y la exportación ONNX facilita el despliegue en servidores sin dependencia de PyTorch.
- Atención al cliente con voz: transcripción de llamadas en ruso e inglés con una sola instancia, integrable mediante onnx-asr en pipelines de telefonía.
- Investigación lingüística en lenguas de bajos recursos: cobertura de bashkir, tártaro, turcomano, tayiko o georgiano para corpus de habla.
- Despliegue en edge o servidores con GPU limitada: la reducción de ~8x en VRAM de activaciones del encoder en TensorRT permite ejecutar el modelo en GPUs con menos memoria.
- Pipelines de accesibilidad (transcripción en tiempo real) aprovechando la optimización TensorRT para baja latencia.
- Archivado y búsqueda de audio histórico en organizaciones con contenido en múltiples idiomas de la región.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el repo pesa 3,1 GB en FP32, por lo que el modelo completo requiere al menos ese orden de memoria más activaciones. La optimización TensorRT reduce las activaciones del encoder ~8x.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB en adelante) y en A100/H100 para mayor throughput.
- Cabe en GPU consumer: probablemente sí, dado el peso de 3,1 GB, aunque no confirmado por el autor.
- Opciones de despliegue: onnx-asr, ONNX Runtime, TensorRT (optimización objetivo de esta exportación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual v2 ONNX (este) | no disponible | no disponible | 21 | MIT | ONNX |
| ai-sage/GigaAM-Multilingual-v2 (base) | no disponible | no disponible | 21 | no disponible | PyTorch (original) |
| istupakov/gigaam-multilingual-v2-onnx | no disponible | no disponible | 21 | no disponible | ONNX |

No se dispone de datos de benchmarks ni de parámetros para comparar rendimiento con alternativas como Whisper de OpenAI. La comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Es un modelo exclusivamente ASR: no genera texto libre, no razona ni soporta tool calling.
- No se documentan sesgos concretos, pero al estar entrenado con foco en ruso y lenguas postsoviéticas, el rendimiento en idiomas como español, francés o alemán puede ser inferior al de modelos especializados.
- Riesgo de errores de transcripción en audio con ruido, acentos no cubiertos o vocabulario técnico; no se publican métricas WER.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base (ai-sage/GigaAM-Multilingual-v2) por si impone condiciones adicionales.
- El modelo es una exportación de terceros (Sh1man), no oficial de Sber; la equivalencia numérica solo se verifica en FP32.
- No hay información sobre longitud máxima de audio procesable ni sobre el contexto del encoder.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Sh1man/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Export previo: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
- Repositorio GigaAM: https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/sh1man/onnx-asr
