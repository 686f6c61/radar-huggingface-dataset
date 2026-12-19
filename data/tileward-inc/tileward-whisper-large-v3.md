# Tileward-Inc/Tileward-whisper-large-v3

## Resumen

Tileward-whisper-large-v3 es una version comprimida del modelo de reconocimiento automatico del habla Whisper large-v3 de OpenAI, distribuida por Tileward-Inc. Segun la model card del autor, el modelo reduce el tamano del archivo de 3,09 GB a 0,98 GB (un 68 % menos, factor 3,2x), quedando por debajo del Whisper large-v3-turbo (1,62 GB) manteniendo una tasa de error muy cercana a la del original.

La propuesta de valor es el despliegue en produccion de ASR con menor huella de almacenamiento y mayor densidad de llamadas concurrentes: en una GPU de 20 GB el modelo soporta 152 llamadas en vivo (un segundo de audio transcrito por segundo), frente a las 140 del large-v3 original y las 301 del turbo. La licencia declarada es Apache-2.0, heredada del modelo base.

Es relevante ahora porque permite servir transcripcion de alta calidad en infraestructura mas pequena o en entornos on-premise y air-gapped, aunque con una advertencia importante: los pesos no estan publicados en Hugging Face y el acceso se realiza a traves de la plataforma de Tileward.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 comprimido) |
| Parametros totales | no disponible (el autor solo publica el tamano de archivo: 0,98 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la ficha) |
| Tipos de cuantizacion | no disponible (compresion propietaria de Tileward; no se detalla el esquema) |
| Idiomas soportados | no disponible (la evaluacion cubre FLEURS en siete idiomas y danes, pero no se lista el conjunto completo) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (los pesos no se publican en Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder para reconocimiento automatico del habla, y aplica una compresion propietaria de Tileward que reduce el archivo a 0,98 GB. La model card no detalla la tecnica de compresion (no se especifica si es cuantizacion, poda, destilacion o una combinacion), ni el numero de parametros resultante, ni si hubo reentrenamiento o ajuste fino posterior a la compresion.

La evaluacion publicada por el autor compara la tasa de error frente al original en diez conjuntos de prueba: LibriSpeech test-clean y test-other, FLEURS en siete idiomas y 384 clips sinteticos de centro de llamadas. En nueve de los diez conjuntos la degradacion es de como maximo 0,3 puntos; en danes sube a 1,06 puntos. Frente a large-v3-turbo, clip a clip, el modelo obtiene error menor en cuatro conjuntos y nivelado en seis. No se indica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles y multilingue, heredado de Whisper large-v3.
- Transcripcion de audio con la ventana de 30 segundos caracteristica de Whisper (no confirmada explicitamente en la ficha).
- Evaluado en siete idiomas de FLEURS mas danes; el conjunto completo de idiomas soportados no esta publicado.
- No se documentan capacidades de traduccion, deteccion de idioma, marcas de tiempo ni diarizacion en la informacion disponible.
- No se menciona soporte de tool calling, agentes ni modos de razonamiento (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de centros de llamadas: el autor evalua explicitamente con 384 clips sinteticos de call-centre, lo que lo hace adecuado para transcribir conversaciones telefonicas en lote o en tiempo real con una tasa de error cercana al large-v3 original.
- Servicio de ASR en produccion con alta concurrencia: en una GPU de 20 GB soporta 152 llamadas en vivo, por encima de las 140 del large-v3, lo que permite servir mas sesiones simultaneas con el mismo hardware.
- Despliegue on-premise o air-gapped: al ocupar 0,98 GB y ejecutarse en la cuenta de nube del cliente o en infraestructura aislada, encaja en entornos con requisitos de soberania de datos o sin acceso a internet.
- Subtitulado y transcripcion de contenido audiovisual: la calidad cercana al large-v3 en LibriSpeech test-clean y test-other lo hace valido para generar subtitulos en ingles y otros idiomas evaluados.
- Integracion en pipelines de analitica de voz: transcripcion de grabaciones para busqueda, resumen o clasificacion posterior, aprovechando el menor tamano de archivo para almacenar y versionar el modelo en multiples nodos.
- Evaluacion comparativa de ASR: util como variante de bajo peso en pruebas A/B frente a large-v3 y large-v3-turbo, ya que el autor publica comparativas clip a clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con metricas absolutas (WER, MMLU, etc.). La model card solo reporta diferencias relativas frente al original:

| Metrica | Tileward Whisper large-v3 |
|---|---|
| Error anadido frente al original, 9 de 10 conjuntos | como maximo 0,3 puntos |
| Error anadido frente al original, danes | 1,06 puntos |
| Frente a large-v3-turbo, clip a clip | menor en 4 conjuntos, nivelado en 6 |
| Tamano de archivo | 0,98 GB (frente a 3,09 GB del large-v3 y 1,62 GB del turbo) |
| Llamadas en vivo en una GPU de 20 GB | 152 (frente a 140 del large-v3 y 301 del turbo) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor cita una GPU de 20 GB capaz de sostener 152 llamadas en vivo.
- GPU recomendadas: no especificadas por modelo; una tarjeta de 20 GB (por ejemplo, clase A100 20 GB o similar) es el escenario de referencia del autor.
- Cabe en GPU consumer: no confirmado; con 0,98 GB de archivo es plausible en GPUs de 8-12 GB, pero no hay dato publicado.
- Opciones de despliegue: el autor indica despliegue en la cuenta de nube del cliente, on-premise o air-gapped mediante Tileward; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 152 llamadas en vivo en una GPU de 20 GB (un segundo de audio transcrito por segundo y por llamada), segun el autor.

## Comparativa con modelos similares

| Modelo | Tamano de archivo | Llamadas en vivo (GPU 20 GB) | Error frente a large-v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3 (OpenAI) | 3,09 GB | 140 | referencia | Apache-2.0 | Pesos publicos en Hugging Face |
| Whisper large-v3-turbo (OpenAI) | 1,62 GB | 301 | mayor que Tileward en 4 conjuntos, nivelado en 6 | Apache-2.0 | Pesos publicos en Hugging Face |
| Tileward-whisper-large-v3 | 0,98 GB | 152 | hasta 0,3 puntos en 9 de 10 conjuntos; 1,06 en danes | Apache-2.0 | Pesos no publicados; despliegue via Tileward |

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: el uso requiere desplegar el modelo a traves de Tileward, lo que condiciona la portabilidad y la independencia del proveedor.
- La tecnica de compresion no se detalla, por lo que no se puede verificar el esquema de cuantizacion ni reproducir el proceso.
- Degradacion notable en danes (1,06 puntos de error anadido), superior a la del resto de conjuntos evaluados.
- No se publica la lista completa de idiomas soportados ni metricas absolutas de WER.
- La licencia Apache-2.0 se hereda del modelo base, pero las condiciones de uso del servicio de despliegue de Tileward no se detallan en la ficha.
- Riesgo de alucinacion propio de los modelos Whisper en audio con ruido o silencios, no cuantificado en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-whisper-large-v3
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Investigacion de Tileward: https://tileward.com/research/a-smaller-speech-recogniser/
- Investigacion general: https://tileward.com/research/
- Plataforma de despliegue: https://tileward.com
