# thangldw/wav2vec2-large-chinese-pinyin-tone-phoneme-ctc

## Resumen

`wav2vec2-large-chinese-pinyin-tone-phoneme-ctc` es un modelo de reconocimiento fonetico del mandarin desarrollado por el usuario de Hugging Face `thangldw`. No transcribe caracteres chinos: su salida es una secuencia de iniciales de pinyin y finales con tono (por ejemplo, `n i2 h ao3`), es decir, un inventario de fonemas con tono (tonos 1 a 5, donde 5 es el neutro). Se construye afinando por CTC el modelo base `TencentGameMate/chinese-wav2vec2-large` (MIT) sobre unos 300 horas de habla de los corpus abiertos THCHS-30, AISHELL-3 y AISHELL-1.

El objetivo practico es la retroalimentacion de pronunciacion: indicar que inicial, final o tono se ha oido realmente en cada fragmento de audio, con marcos temporales de 20 ms. Es el motor fonetico de Kowairo, un entrenador de pronunciacion gratuito para hablantes de vietnamita. Su relevancia actual radica en que combina una evaluacion publicada sobre FLEURS Mandarin (no visto en entrenamiento), una distribucion cuantizada en 4 bits en formato ONNX para ejecucion en navegador, y una licencia permisiva Apache-2.0.

Con 315 722 645 parametros en los pesos completos, el modelo ocupa 1,5 GB en el repositorio (forma PyTorch y forma ONNX q4), lo que permite tanto el reentrenamiento con `transformers` como la inferencia ligera con `onnxruntime` y `onnxruntime-web`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder transformer) con cabecera CTC; fine-tuning de `TencentGameMate/chinese-wav2vec2-large` |
| Parametros totales | 315 722 645 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en ventanas con marcos de 20 ms y 0,2 s de silencio a ambos lados |
| Tipos de cuantizacion | 4 bits en los pesos MatMul del archivo ONNX (`model_q4.onnx`) y pesos completos en `model.safetensors` |
| Idiomas soportados | chino (mandarin, `zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (PyTorch, con `config.json`, `preprocessor_config.json` y ficheros de tokenizador) y `onnx` (`model_q4.onnx` + `vocab.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2: una pila de capas convolucionales extrae representaciones del audio a 16 kHz mono, y un encoder transformer con atencion completa las procesa; encima se aplica una cabecera CTC. El resultado es un token por cada inicial de pinyin o final con tono (`zh`, `ang1`, etc.), con una resolucion de 20 ms por marco. La entrada debe normalizarse a media cero y varianza unitaria y llevar 0,2 s de silencio a ambos lados.

El ajuste se realizo sobre aproximadamente 300 horas de habla de THCHS-30 (OpenSLR 18), AISHELL-3 (OpenSLR 93) y AISHELL-1 (OpenSLR 33), todas ellas bajo licencia Apache-2.0. Las etiquetas se obtuvieron tomando el pinyin de los corpus con los tonos tal como se pronuncian, aplicando sandhi tonal con `pypinyin`, de modo que el modelo modela el tono efectivo del habla continua y no el tono de diccionario. El script de entrenamiento se encuentra en `tools/zh-train/` del repositorio Kowairo. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento fonetico de mandarin: iniciales y finales con tono, con salida de tokens de pinyin.
- Reconocimiento de tonos 1 a 5, con el tono 5 reservado para el neutro, modelando el sandhi tonal tal como se pronuncia.
- Deteccion de errores de tono y de segmentos consonantico-vocalicos por debajo de umbral calibrado (iniciales y finales finales).
- Salida alineada temporalmente: un token por marco de 20 ms, util para resaltar el fonema que se esta pronunciando.
- Ejecucion en dos entornos: PyTorch (`Wav2Vec2ForCTC` y `Wav2Vec2Processor`) y ONNX Runtime, incluido `onnxruntime-web` para navegador.
- Almacenamiento del vocabulario en `vocab.json` para decodificacion manual en aplicaciones cliente.
- Solo analiza audio de 16 kHz monocanal normalizado; no incluye generacion de texto, vision, tool calling ni razonamiento.

## Casos de uso

- Entrenador de pronunciacion en aplicacion movil o web: el modelo devuelve que inicial, final y tono se ha percibido en cada ventana de 20 ms; con la version `model_q4.onnx` y `onnxruntime-web` puede ejecutarse en el propio navegador sin servidor.
- Correccion de tonos en clases de chino: el indicador «Wrong tone flagged» (98,8 % en dev y 98,4 % en test en FLEURS) permite detectar cuando el alumno pronuncia un tono distinto del objetivo.
- Retroalimentacion visual sincronizada: la salida por marcos de 20 ms permite pintar un karaoke fonetico sobre la onda, resaltando el segmento que se esta pronunciando.
- Control de falsos positivos en avisos de error: la metrica «Natives wrongly flagged» del 2,1 % en dev y 2,6 % en test en FLEURS permite fijar umbrales que no penalizan a hablantes nativos en grabaciones reales.
- Investigacion sobre adquisicion fonetica y fonologia tonal: uso como etiquetador de corpus de aprendices para estudios de interferencia de L1, aprovechando que el modelo es reentrenable (pesos completos en `safetensors`, codigo en `tools/zh-train/`).
- Pipeline de diagnostico de calidad de grabacion en herramientas de datos de voz: la deteccion de iniciales y finales por debajo de umbral (1,5 % en nativos) sirve como filtro previo para detectar audios degradados o con ruido antes de otras tareas de ASR.
- Desarrollo de un modulo de evaluacion de pronunciacion en aplicaciones de idiomas de terceros: licencia Apache-2.0 y salida en pinyin claramente documentada, sin necesidad de anadir un ASR completo de caracteres.

## Benchmarks y rendimiento

Los datos proceden del `model-index` declarado por el autor, evaluando sobre FLEURS Mandarin (`cmn_hans_cn`, no visto en entrenamiento) con umbrales calibrados en una mitad del split y medidos en la otra. Ninguno de los valores esta marcado como verificado.

| Medida | Dev (este modelo) | Dev (modelo anterior) | Test (este modelo) | Test (modelo anterior) |
|---|---|---|---|---|
| Tono reconocido en habla nativa | 97,4 % | 85,8 % | 96,6 % | 85,3 % |
| Nativos marcados por error | 2,1 % | 10,2 % | 2,6 % | 10,0 % |
| Tono incorrecto detectado (tono objetivo intercambiado) | 98,8 % | 91,4 % | 98,4 % | 90,7 % |
| Iniciales y finales nativas por debajo del umbral | 1,5 % | 4,2 % | 1,5 % | 3,7 % |

No se han publicado MMLU, HumanEval, GSM8K ni otros benchmarks de este tipo, ya que el modelo no es generativo. La evaluacion corresponde solo a habla leida nativa; la precision sobre habla de aprendices no se ha medido.

## Requisitos de hardware

- Peso del archivo q4: el repositorio completo ocupa 1,5 GB, incluyendo pesos completos y el ONNX cuantizado; la inferencia con `model_q4.onnx` requiere bastante menos.
- Inferencia en CPU: viable con `onnxruntime` en un servidor modesto o en el dispositivo cliente, al estar los pesos MatMul en 4 bits.
- Inferencia en navegador: soportada mediante `onnxruntime-web` con `model_q4.onnx`, sin necesidad de GPU dedicada.
- Pesos completos en `safetensors`: para el camino PyTorch se recomienda una GPU con al menos 16 GB de VRAM para un lote moderado; no se han publicado cifras de throughput ni latencia.
- GPU recomendadas: no disponibles; el modelo puede ejecutarse en CPU y en calidad reducida en GPUs de consumo, pero no hay datos experimentales publicados.
- Opciones de despliegue: `transformers` (`Wav2Vec2ForCTC` + `Wav2Vec2Processor`), `onnxruntime` y `onnxruntime-web`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que ademas estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos publicados de modelos comparables en la informacion proporcionada. Se puede citar como referencia el modelo base `TencentGameMate/chinese-wav2vec2-large` (MIT), pero este modelo no reporta metricas de reconocimiento fonetico ni de tono sobre FLEURS, por lo que la comparacion cuantitativa no es posible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `thangldw/wav2vec2-large-chinese-pinyin-tone-phoneme-ctc` | 315 722 645 | no disponible (marcos de 20 ms) | Apache-2.0 | Hugging Face, safetensors + ONNX q4 |
| `TencentGameMate/chinese-wav2vec2-large` (base) | no disponible en la informacion | no disponible | MIT | Hugging Face |
| Otras alternativas de reconocimiento fonetico en mandarin | no disponibles | no disponibles | no disponibles | no disponibles |

## Limitaciones y advertencias

- Solo se ha evaluado con habla leida nativa (FLEURS); el comportamiento con habla de aprendices, habla espontanea o con acento fuerte no esta medido.
- El modelo trabajaba etiquetas de sandhi tonal generadas con `pypinyin`, por lo que reproduce esa convencion y no un analisis fonologico independiente del tono de diccionario.
- Soporte exclusivo de mandarin (`zh`); no hay otros idiomas.
- Riesgo de alucinacion en el sentido de falsos fonemas en audio ruidoso o con silencios, ya que la salida CTC siempre emite tokens; en la aplicacion se aplican umbrales calibrados para mitigarlo.
- La calibracion de umbrales depende de la particion usada en la evaluacion (mitad de dev y mitad de test), por lo que los valores no son universales.
- Caveat de licencia: el modelo se distribuye bajo Apache-2.0, pero el base fue preentrenado por Tencent sobre WenetSpeech, cuyos terminos son, segun el propio autor, para uso no comercial, mientras los pesos liberados del base llevan MIT.
- El repo ocupa 1,5 GB por incluir pesos completos y la version ONNX; hay que seleccionar el archivo adecuado segun el entorno.
- La cuantizacion 4 bits de los pesos MatMul del ONNX implica perdida de precision no cuantificada en la model card.
- No hay soporte de tool calling, agentes, vision ni otras capacidades generativas.

## Enlaces

- Hugging Face: https://huggingface.co/thangldw/wav2vec2-large-chinese-pinyin-tone-phoneme-ctc
- Repositorio Kowairo: https://github.com/thangldw/kowairo
- Modelo base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-large
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- THCHS-30 (OpenSLR 18): https://www.openslr.org/18/
- AISHELL-3 (OpenSLR 93): https://www.openslr.org/93/
- AISHELL-1 (OpenSLR 33): https://www.openslr.org/33/
