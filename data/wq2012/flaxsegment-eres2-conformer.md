# wq2012/flaxsegment-eres2-conformer

## Resumen
FlaxSegment ERes2Conformer es un modelo de segmentación de hablante (speaker segmentation) publicado por wq2012 dentro del proyecto FlaxSegment y compatible con la librería `diarizers` v2.0. Resuelve las tareas de detección de actividad de voz (VAD), detección de solapamiento de voz (OSD) y detección de cambio de hablante a nivel de trama (SCD), que son los componentes previos a la asignación de hablantes en un pipeline de diarización.

Se basa en la arquitectura `eres2_conformer_seg` con 6,14 millones de parámetros y trabaja a 50 Hz (500 tramas por cada 10 segundos) con una formulación de powerset, es decir, predice posteriormente el conjunto de hablantes activos por trama en lugar de un único hablante. Se publica en tres formatos: JAX/Flax (`flaxsegment`), PyTorch (`flaxsegment[torch]`) y ONNX, con una versión cuantizada INT8 de 8,08 MB que mantiene el 99,6 % de acuerdo en el argmax por trama respecto a FP32.

Su relevancia actual radica en que el checkpoint es 100 % Apache-2.0, no requiere token de Hugging Face y ha sido entrenado exclusivamente con datos públicos permisivos (167,8 h, licencias CC-BY-4.0, CC0 y Apache-2.0), sin destilación de modelos con acceso restringido ni datos privados. Esto lo hace utilizable en producción comercial sin dependencias de modelos cerrados como los de pyannote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`eres2_conformer_seg`), con doble cabeza de segmentación a 50 Hz (powerset) y detección de cambio de hablante (SCD) |
| Parametros totales | 6.135.464 (6,14 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 10 s con paso de 1 s según el ejemplo de uso) |
| Tipos de cuantizacion | FP32 (ONNX, 24,43 MB) e INT8 (ONNX, 8,08 MB) |
| Idiomas soportados | no disponible en metadatos; el benchmark Synth-MLS-8lang sugiere cobertura multilingüe de 8 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8), pesos Flax/JAX y PyTorch |

## Arquitectura y entrenamiento
El modelo implementa la variante `eres2_conformer_seg` de la familia ERes2Conformer, orientada a segmentación de hablante. Emite representaciones a 50 Hz (500 tramas por cada ventana de 10 segundos) y utiliza una formulación de powerset combinada con una cabeza dual de detección de cambio de hablante (SCD). El entrenamiento se realizó en el marco de FlaxSegment y se evaluó dentro de `diarizers` v2.0 con el método `powerset_ward` y un modelo de embeddings ECAPA-TDNN compartido para la asignación de hablantes.

Los datos de entrenamiento proceden de un conjunto denominado Tier-1 Permissive con 167,8 horas de habla, compuesto por datasets públicos con licencias CC-BY-4.0, CC0 y Apache-2.0. El autor indica explícitamente que no se usaron datos privados ni destilación desde modelos con acceso restringido. La función de pérdida combina un término focal orientado al solapamiento (Overlap-Focused Focal) y una pérdida dilatada para la detección de cambio de hablante (Dilated SCD), lo que prioriza la detección de tramas con voz solapada y las transiciones de hablante.

## Capacidades
- Detección de actividad de voz (VAD) a nivel de trama con resolución de 50 Hz.
- Detección de solapamiento de voz (OSD): identifica tramas en las que hay más de un hablante activo simultáneamente.
- Detección de cambio de hablante (SCD) a nivel de trama, con métrica reportada a 250 ms.
- Segmentación de hablante mediante formulación de powerset (predice el conjunto de hablantes activos por trama).
- Integración con el pipeline de diarización de `diarizers` v2.0 para producir transcripciones en formato RTTM.
- Inferencia en tres backends: JAX/Flax, PyTorch y ONNX Runtime (incluida la variante cuantizada INT8).
- Funcionamiento con conteo automático de hablantes en el pipeline de evaluación (sin oráculo de K).
- Capacidad multilingüe sugerida por el benchmark Synth-MLS-8lang, aunque los idiomas no se listan explícitamente en los metadatos.
- No dispone de tool calling, agentes, visión ni audio generativo: es un modelo exclusivamente discriminativo de audio.

## Casos de uso
- Diarización de reuniones corporativas: el modelo segmenta cada reunión en tramas con VAD, OSD y SCD a 50 Hz, y las salidas se convierten a RTTM mediante `diarizers` para identificar quién habla en cada intervalo con conteo automático de hablantes.
- Análisis de grabaciones de atención al cliente: permite separar turnos de agente y cliente en llamadas de larga duración, incluyendo tramas con solapamiento que los VAD clásicos suelen pasar por alto, gracias a la cabeza OSD específica.
- Transcripción con etiquetado de hablante en pipelines ASR: se usa como etapa previa a un ASR para asignar cada segmento transcrito a un hablante, con inferencia ONNX INT8 en CPU para reducir coste en servidores sin GPU.
- Investigación en diarización: al ser 100 % Apache-2.0 y no requerir token de Hugging Face, sirve como checkpoint base reproducible para comparar métodos de clustering (como `powerset_ward`) o para entrenar cabezas propias sobre las representaciones a 50 Hz.
- Monitorización de audio en dispositivos edge: la versión INT8 ONNX de 8,08 MB con 20,8× de tiempo real en 2 hilos de CPU permite ejecutar VAD y segmentación en equipos de bajo consumo o Raspberry Pi.
- Detección de solapamiento en estudios de calidad de audio: la cabeza OSD permite cuantificar qué porcentaje de una grabación contiene habla simultánea, útil en análisis de reuniones o de medios.
- Segmentación previa para sistemas de búsqueda de hablante: el modelo genera segmentos limpios por hablante que después se pasan a un extractor de embeddings como ECAPA-TDNN para agrupamiento o verificación.

## Benchmarks y rendimiento

| Conjunto / metrica | Resultado |
|---|---|
| Synth-MLS-8lang (40 recs, ciego), PyTorch | 14,20 % Strict DER / 9,76 % (metrica secundaria) |
| Synth-MLS-8lang, ONNX FP32 | 14,20 % / 9,76 % (paridad exacta con PyTorch) |
| Synth-MLS-8lang, ONNX INT8 | 13,83 % / 9,55 % (-4,67 pp frente a pyannote) |
| AMI Test IHM (16 reuniones, ciego) | 20,45 % Strict DER / 7,63 % NIST DER |
| AMI Test SDM (16 reuniones, campo lejano) | 25,34 % Strict DER / 11,13 % NIST DER |
| Con FlaxSpeaker-XL-Diar-Adapt | 13,02 % Strict DER / 8,83 % NIST DER, SpkCntMAE 0,325 |
| Dev: PIT Acc | 80,21 % |
| Dev: OSD F1 | 73,30 % (el más alto reportado por el autor) |
| Dev: SCD@250ms | 60,57 % |
| Acuerdo en argmax por trama INT8 vs FP32 | 99,6 % |
| Velocidad INT8 en 2 hilos de CPU | 20,8× tiempo real |

## Requisitos de hardware
- VRAM: no aplica para la versión INT8 ONNX de 8,08 MB; la versión FP32 ONNX ocupa 24,43 MB en disco. En cualquier caso, el modelo cabe holgadamente en memoria RAM de cualquier equipo.
- GPU recomendadas: no se requieren; el modelo está pensado para CPU. Funciona igual en cualquier GPU (A100, H100, RTX 4090) si se ejecuta el backend JAX o PyTorch, pero no aporta ventaja significativa.
- Cabe en GPU consumer y en CPU de gama baja: 6,14 M de parámetros permiten ejecutarlo en Raspberry Pi y dispositivos edge con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (`flaxsegment.ONNXSegmenter`), PyTorch (`flaxsegment.torch_models.TorchSegmenter`), JAX/Flax, y el pipeline `diarizers.DiarizersPipeline`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: con INT8 ONNX en 2 hilos de CPU se alcanzan 20,8× tiempo real; el throughput FP32 o en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlaxSegment ERes2Conformer | 6,14 M | 50 Hz, ventanas de 10 s | AMI IHM 20,45 % Strict / 7,63 % NIST | Apache-2.0 | HF sin token |
| Pyannote segmentation (referencia del autor) | no disponible | no disponible | Synth-MLS-8lang: -4,67 pp mejor el modelo light INT8 | modelo cerrado con acceso condicionado | requiere token y aceptar condiciones |
| ECAPA-TDNN (embedding, no segmentación) | no disponible (modelo distinto de tarea) | — | — | varía | usado como componente aguas abajo en el pipeline |
| FlaxSpeaker-XL-Diar-Adapt (integration con este modelo) | no disponible | — | AMI Test con este segmentador: 13,02 % Strict / 8,83 % NIST | Apache-2.0 | HF |

Dentro de la familia FlaxSegment, el autor publica la colección completa en huggingface.co/collections/wq2012/flaxsegment. No se dispone de datos comparativos adicionales frente a otros segmentadores con licencia Apache-2.0.

## Limitaciones y advertencias
- Los idiomas soportados no están listados en los metadatos; aunque el benchmark Synth-MLS-8lang sugiere cobertura multilingüe, no hay una declaración oficial de idiomas.
- El modelo es un segmentador, no un sistema completo de diarización: requiere un modelo de embeddings (por ejemplo ECAPA-TDNN) y un método de clustering o asignación para producir etiquetas de hablante finales.
- El rendimiento en campo lejano (AMI Test SDM: 25,34 % Strict DER) es notablemente peor que en condiciones de micrófono de sala (IHM: 20,45 % Strict), por lo que hay que validar con datos propios antes de usarlo en entornos ruidosos.
- La métrica SCD@250ms se queda en 60,57 %, de modo que la detección de cambios de hablante a corta distancia temporal es limitada y puede producir segmentos mal cortados.
- Riesgo de sesgo de dominio: el entrenamiento se limita a 167,8 horas de datasets públicos permisivos; dominios como telefonía, audio comprimido o idiomas no representados en esos datasets pueden degradar el rendimiento.
- El uso comercial está permitido por la licencia Apache-2.0, pero el modelo no incluye garantías de precisión; hay que incluirlo en el sistema de control de calidad del producto.
- El modelo declara ser 100 % Apache-2.0 y no requerir token de Hugging Face; el autor subraya explícitamente la ausencia de destilación desde modelos con acceso restringido, lo que conviene mantener en la documentación de licencias de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/flaxsegment-eres2-conformer
- Colección FlaxSegment: https://huggingface.co/collections/wq2012/flaxsegment
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio diarizers: https://github.com/diarizers-community/diarizers
