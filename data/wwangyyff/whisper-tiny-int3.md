# wwangyyff/whisper-tiny-int3

## Resumen

`wwangyyff/whisper-tiny-int3` es una cuantización de post-entrenamiento (PTQ) a INT3 del modelo OpenAI Whisper Tiny, publicada por el usuario wwangyyff bajo el marco "Extreme Quantize Anything". El modelo resuelve el problema del tamaño en disco de los sistemas de reconocimiento automático del habla (ASR): reduce el checkpoint original de 75,572 MB a 18,548 MB (variante G16) o 16,200 MB (variante G64), es decir, una compresión de aproximadamente 4x.

Se ofrecen dos variantes según el compromiso entre precisión y tamaño: G16 (16 pesos por grupo, menor WER) y G64 (64 pesos por grupo, menor descarga). Los pesos se empaquetan en archivos NPZ y requieren un cargador propio basado en el paquete `openai-whisper`; no son compatibles directamente con `transformers.from_pretrained`. La relevancia actual reside en la posibilidad de desplegar ASR en dispositivos con almacenamiento muy limitado, aunque el autor advierte de que no se ha verificado aceleración en inferencia de bajo bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny, openai/whisper-tiny) |
| Parametros totales | No disponible (modelo base Whisper Tiny; el repo no indica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | INT3 con grupos de 16 (G16) o 64 (G64) pesos; INT8 para convoluciones y pesos posicionales; sesgos y normalizaciones en punto flotante |
| Idiomas soportados | Multilingue segun el modelo base; el autor solo ha validado ingles |
| Licencia | MIT (hereda la licencia MIT de OpenAI Whisper) |
| Formato de pesos | NPZ (archivos `whisper-tiny-int3-g16.npz` y `whisper-tiny-int3-g64.npz`) |

## Arquitectura y entrenamiento

El modelo parte de OpenAI Whisper Tiny, un transformer encoder-decoder para transcripcion de audio. La cuantizacion se aplica como post-entrenamiento: se empaquetan a INT3 las matrices lineales del encoder y del decoder, la atencion cruzada y el vocabulario atado, con 16 o 64 pesos por grupo segun la variante. Las convoluciones y los pesos posicionales se mantienen en INT8, mientras que sesgos y capas de normalizacion permanecen en punto flotante.

El proceso de calibracion utilizo 512 enunciados sin etiquetar de LibriSpeech dev-clean con prefijos generados por el modelo profesor. Se corrigieron errores residuales, se conservo la media del vocabulario y se ajusto la ultima LayerNorm del decoder frente a diferencias de logits candidatas. El cargador de referencia expande los pesos a punto flotante en memoria, por lo que las ratios de tamano solo describen el almacenamiento y no implican aceleracion de inferencia.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, con transcripcion codiciosa sin marcas de tiempo.
- Modelo base multilingue (Whisper Tiny), aunque el rendimiento en idiomas distintos del ingles no ha sido establecido.
- Entrada de audio a 16 kHz en formato WAV o FLAC.
- Inferencia en CPU por defecto, con CUDA opcional.
- No soporta tool calling, agentes ni capacidades multimodales adicionales.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion en dispositivos embebidos: con 16-18 MB de checkpoint, el modelo cabe en microcontroladores o dispositivos IoT con almacenamiento reducido, permitiendo ASR local sin conexion.
- Aplicaciones moviles offline: integracion en apps de notas de voz o dictado que requieren funcionar sin red y con un presupuesto de almacenamiento minimo.
- Prototipado rapido en CPU: el cargador incluido permite ejecutar transcripciones en portatiles sin GPU usando Python 3.12 y el paquete `openai-whisper`.
- Pipelines de investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de INT3 con distintos tamanos de grupo (G16 frente a G64) en tareas ASR.
- Clasificacion o indexacion de audio a gran escala: la reduccion de tamano facilita almacenar y desplegar muchos nodos de transcripcion en entornos con recursos limitados.
- Evaluacion comparativa de WER: permite medir el coste en precision de la cuantizacion agresiva frente al modelo original en LibriSpeech test-clean y test-other.

## Benchmarks y rendimiento

Resultados de WER en LibriSpeech (transcripcion codiciosa en ingles, sin marcas de tiempo, transcripciones normalizadas):

| Modelo | Tamano (MB) | test-clean WER (%) | test-other WER (%) |
|---|---:|---:|---:|
| Original (referencia) | 75,572 | 7,496 | 16,491 |
| `whisper-tiny-int3-g16.npz` | 18,548 | 8,315 | 18,547 |
| `whisper-tiny-int3-g64.npz` | 16,200 | 8,954 | 21,047 |

Los conjuntos de evaluacion son los conjuntos completos de LibriSpeech test-clean (2.620 enunciados) y test-other (2.939 enunciados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 16,2-18,5 MB en disco y el cargador expande los pesos a punto flotante en memoria, por lo que el consumo en RAM/VRAM es mayor que el tamano del archivo.
- GPU recomendadas: no especificadas; CUDA es opcional y el ejemplo de inferencia usa CPU.
- Cabe en cualquier GPU consumer e incluso en CPU, dado el tamano del modelo base Whisper Tiny.
- Opciones de despliegue: cargador propio incluido (`transcribe_one.py`, `packasr.load_pack`) sobre el paquete `openai-whisper`; no es compatible con `transformers.from_pretrained`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que no se ha verificado aceleracion en inferencia de bajo bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-int3 (G16) | No disponible (base Whisper Tiny) | No disponible | 8,315 % | MIT | Hugging Face (NPZ) |
| whisper-tiny-int3 (G64) | No disponible (base Whisper Tiny) | No disponible | 8,954 % | MIT | Hugging Face (NPZ) |
| openai/whisper-tiny (original) | No disponible en la informacion | No disponible | 7,496 % | MIT | Hugging Face / OpenAI |

No se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento solo se ha validado en ingles; el comportamiento en otros idiomas del modelo base multilingue no esta establecido.
- No se ha evaluado el rendimiento con audio ruidoso en directo ni con grabaciones largas.
- La cuantizacion INT3 incrementa el WER frente al original: +0,819 puntos en test-clean y +2,056 en test-other para G16; +1,458 y +4,556 para G64.
- El cargador expande los pesos a punto flotante, por lo que no hay garantia de ahorro de memoria en ejecucion ni de aceleracion.
- No es compatible con `transformers.from_pretrained`; requiere el cargador y el formato NPZ propios.
- Riesgo de alucinacion y sesgos heredados del modelo base Whisper Tiny, no cuantificados en esta ficha.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones de OpenAI Whisper y del cargador (MIT propio).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wwangyyff/whisper-tiny-int3
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Paper Whisper: https://arxiv.org/abs/2212.04356
- Paper Qronos: https://arxiv.org/abs/2505.11695
- LibriSpeech: https://www.openslr.org/12/
