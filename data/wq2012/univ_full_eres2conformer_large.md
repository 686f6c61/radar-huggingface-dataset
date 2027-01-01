# wq2012/univ_full_eres2conformer_large

## Resumen
`univ_full_eres2conformer_large` es un modelo de reconocimiento y verificación de hablante publicado por el usuario `wq2012` dentro de la colección FlaxSpeaker. Se trata de una reimplementación desde cero en JAX/Flax de una arquitectura ERes2Conformer de tamaño "large" (backbone Conformer con pooling temporal `catp`), entrenada con el objetivo Sub-Center ArcFace y configurada para producir embeddings de hablante de 256 dimensiones que se comparan mediante similitud coseno.

El modelo es un checkpoint "full-data" del conjunto de ablaciones (FlaxSpeaker Ablation Zoo) del proyecto, entrenado sobre VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h, con 12.193 hablantes y 972.254 audios limpios ampliados con MUSAN, RIR y perturbación de velocidad. Cuenta con 31.834.352 parámetros de inferencia (31.906.992 en metadatos del Hub) y un repositorio de 0,4 GB.

Su relevancia radica en que ofrece una alternativa reproducible y de código abierto (licencia Apache 2.0, peso en safetensors y exportación TFLite) a los sistemas propietarios de verificación de hablante, integrable en pipelines de diarización y autenticación biométrica.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ERes2Conformer (`large`), backbone Conformer con pooling temporal `catp` |
| Parametros totales | 31.906.992 (metadatos del Hub); 31.834.352 parametros de inferencia (encoder + cabeza de scoring, excluye clasificador de entrenamiento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de audio); ventana fija de 180 frames (1,8 s) en las exportaciones TFLite con entrada `[1, 180, 80]` |
| Tipos de cuantizacion | `fp32` y `int8` mediante exportaciones TFLite (`model_fp32.tflite`, `model_int8.tflite`); pesos en `safetensors`/`msgpack` en precision nativa |
| Idiomas soportados | no disponible (el modelo opera sobre audio; el entrenamiento incluye corpus en ingles y chino: LibriSpeech, VoxCeleb, CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `flax_model.msgpack`, `model_fp32.tflite`, `model_int8.tflite` |

## Arquitectura y entrenamiento
La arquitectura combina un backbone ERes2Conformer (`large`) con pooling temporal `catp` y una cabeza de salida GE2E/Dr-Vector/PFAS, parametrizada con Sub-Center ArcFace (Deng et al. 2020; `K=3`, `scale=32`, `margin=0.3`). La representación de salida es un embedding de hablante de 256 dimensiones y la verificación se realiza mediante similitud coseno. El frontend de audio es un extractor de 80 dimensiones en escala log-mel natural a 16 kHz con VAD por energía y CMVN, parte de `flaxspeaker.AudioFrontend` y no un `AutoFeatureExtractor` de Hugging Face.

El entrenamiento se llevó a cabo durante 93.000 pasos de gradiente con `batch_size=512` y `warmup=2000` pasos, semilla 42, sobre 12.193 hablantes y 972.254 audios limpios (VoxCeleb2-dev, VoxCeleb1-dev, CN-Celeb 1+2 y LibriSpeech 960h) ampliados con perturbación de velocidad a 3 vías, MUSAN y RIR, sin solapamiento de hablantes respecto a los conjuntos de evaluación. Se usaron recortes variables `U(140, 200)` frames con máscara de validez exacta; el checkpoint se declara compatible con la configuración `variable_length_training: true`. El autor documenta una desviación estándar de EER (1-utt agrupada) entre semillas 0-2 de 0,08-0,41 puntos porcentuales absolutos, con un intervalo bootstrap al 95 % de 8.000 ensayos de aproximadamente ±0,8 puntos.

## Capacidades
- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio a 16 kHz (pipeline `feature-extraction`).
- Verificacion de hablante (speaker verification) mediante similaridad coseno entre embeddings.
- Reconocimiento de hablante (speaker recognition / identificacion) en escenarios cerrados.
- Soporte de diarizacion aguas abajo (el ecosistema FlaxSpeaker ofrece checkpoints especificos con adaptacion a diarizacion, como `univ_full_eres2conformer_xl_diar_adapt`).
- Evaluacion multilingue y multidominio (el entrenamiento incluye ingles y chino, con VAD integrado en el frontend).
- Exportacion a TFLite (`fp32` e `int8`) con ventana fija de 180 frames (1,8 s) para despliegue en dispositivos ligeros.
- No es un modelo de generacion de texto: no ofrece tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- **Autenticacion biometrica en aplicaciones de voz**: el embedding de 256 dimensiones permite comparar la voz del usuario contra una plantilla de referencia con un umbral de similitud coseno, adecuado para autenticacion de acceso en apps moviles o telefonos IP.
- **Diarizacion de reuniones y transcripciones**: al integrarse en un pipeline junto a un modelo de segmentacion de cambio de turno, los embeddings habilitan el agrupamiento de segmentos por hablante en grabaciones de reuniones o clases grabadas.
- **Verificacion de identidad en call centers**: analisis de llamadas para confirmar que el hablante coincide con el cliente registrado antes de acceder a informacion sensible, aprovechando el entrenamiento multi-corpus (ingles y chino).
- **Deteccion de suplantacion o fraude en audio**: comparacion de embeddings entre la voz declarada y la declarada fraudulentamente, con EER documentado en varias condiciones (1-utt y 3-utt).
- **Etiquetado y analisis de archivos de podcast o archivo audiovisual**: agrupacion de fragmentos por hablante para auditar catalogos, construir indices por locutor o revisar calidad de doblaje.
- **Evaluacion de modelos de reconocimiento de hablante**: al tratarse de un checkpoint de la Ablation Zoo, puede usarse como linea base reproduciendo metricas publicadas (EER, minDCF, ROC-AUC) para comparar arquitecturas o tecnicas de pooling.
- **Despliegue en dispositivos edge**: las exportaciones TFLite en `int8` permiten ejecutar el encoder en moviles o sistemas embebidos con ventanas de 1,8 s, por ejemplo en portales de acceso por voz.

## Benchmarks y rendimiento
No se ha proporcionado la tabla completa de resultados con cifras numericas en la informacion disponible (la model card menciona el archivo `eval_results.json` con EER 1-utt y 3-utt, minDCF, ROC-AUC e intervalos bootstrap, pero los valores concretos no aparecen en la informacion suministrada). Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible para esta ficha. El autor documenta que las evaluaciones cubren VoxCeleb1-O (incluido un subconjunto de 10 hablantes), condiciones 1-utt y 3-utt, y metricas EER, minDCF y ROC-AUC, refiriendose a `eval_results.json` para los valores exactos. La desviacion entre semillas reportada es de 0,08-0,41 puntos absolutos de EER y el intervalo bootstrap al 95 % es de ±0,8 puntos.

## Requisitos de hardware
- **VRAM estimada para inferencia**: con 31,8 M de parametros en `fp32` (≈127 MB) el modelo cabe con holgura en cualquier GPU; en `int8` el encoder TFLite se reduce a un cuarto del tamano.
- **GPU recomendadas**: el checkpoint se ejecuta en JAX, por lo que funciona en TPU y en GPU NVIDIA (A100, H100, RTX 4090, etc.); por tamano no requiere aceleradores de gama alta.
- **Compatibilidad con GPU de consumo**: si, cabe en cualquier GPU de consumo actual (por ejemplo RTX 3060, RTX 4070 o superiores), e incluso en CPU con el export TFLite.
- **Opciones de despliegue**: JAX/Flax con la libreria `flaxspeaker`; TFLite Runtime para `model_fp32.tflite` e `model_int8.tflite`; no se documenta compatibilidad con `vLLM`, `llama.cpp` u `Ollama` (son modelos de generacion de texto, no aplicables).
- **Latencia y throughput**: no disponible en la informacion.
- **Restricciones tecnicas de ventana**: las exportaciones TFLite usan una ventana fija de 180 frames (1,8 s) `[1, 180, 80] -> [1, 256]`; la inferencia completa con mascara se realiza en JAX.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wq2012/univ_full_eres2conformer_large` | 31,8 M (inferencia) | no aplica; 1,8 s en TFLite | EER, minDCF y ROC-AUC en `eval_results.json` (cifras no disponibles aqui) | Apache 2.0 | Hugging Face, GitHub (`wq2012/FlaxSpeaker`), PyPI (`flaxspeaker`) |
| `wq2012/univ_full_eres2conformer_xl_diar_adapt` | superior al "large" (tamano XL, cifras no disponibles) | no aplica | no disponible | Apache 2.0 | Hugging Face (recomendado por el autor para produccion) |
| `wq2012/univ_full_eres2conformer_base_diar` | inferior al "large" (tamano base, cifras no disponibles) | no aplica | no disponible | Apache 2.0 | Hugging Face (recomendado por el autor para produccion) |
| ERes2Conformer original (referencia bibliografica) | no disponible | no aplica | no disponible en la informacion | no disponible | no disponible (implementacion propietaria de terceros) |

Nota: la model card del propio autor recomienda, para despliegues nuevos en produccion, usar los seis flagships de la coleccion principal FlaxSpeaker en lugar de este checkpoint, clasificado como "legacy / baseline".

## Limitaciones y advertencias
- **Checkpoint legado**: el autor lo etiqueta explicitamente como "Legacy / Baseline Checkpoint" del Ablation Zoo, pensado para comparaciones con el paper y compatibilidad hacia atras, no para produccion.
- **No es un producto soportado**: la model card indica "This is not an officially supported Google product"; se trata de una reimplementacion desde cero usando unicamente los papers publicados (GE2E, Dr-Vectors, ATP, PFAS).
- **Riesgo de alucinacion**: no aplica del mismo modo que en modelos de lenguaje, pero la verificacion siempre conlleva falsos positivos y falsos negativos; debe calibrarse el umbral de similitud coseno segun el dominio.
- **Sesgos y cobertura de dominio**: el entrenamiento cubre VoxCeleb (mayoritariamente celebridades en ingles), CN-Celeb (chino) y LibriSpeech (lectura en ingles); el rendimiento en acentos, ruido o canales no representados puede degradar considerablemente.
- **Restriccion de ventana en TFLite**: las exportaciones TFLite usan una ventana fija de 180 frames con mascara desactivada; los EER publicados se reportan con inferencia JAX sobre secuencias completas con mascara, por lo que los resultados pueden diferir.
- **Frontend no estandar de Hugging Face**: el audio se procesa con `flaxspeaker.AudioFrontend` (VAD por energia y CMVN), no con un `AutoFeatureExtractor`; los pipelines de Hugging Face no se aplican directamente.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los datasets originales (VoxCeleb, CN-Celeb, LibriSpeech) si se redistribuye el modelo o se despliega en produccion con fines regulatorios.
- **Idiomas no declarados**: la model card no especifica una lista de idiomas soportados, y la verificacion se basa en caracteristicas acusticas, no en el contenido linguistico.
- **Cifras de rendimiento no disponibles**: no se puede confirmar el rendimiento absoluto frente a sistemas del estado del arte sin consultar `eval_results.json` en el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/univ_full_eres2conformer_large
- Coleccion FlaxSpeaker Ablation Zoo: https://huggingface.co/collections/wq2012/flaxspeaker-ablation-zoo
- Coleccion principal FlaxSpeaker: https://huggingface.co/collections/wq2012/flaxspeaker
- Checkpoint recomendado (ejemplo): https://huggingface.co/wq2012/univ_full_eres2conformer_xl_diar_adapt
- Repositorio GitHub: https://github.com/wq2012/FlaxSpeaker
- Paquete PyPI: https://pypi.org/project/flaxspeaker/
- GE2E (arXiv:1710.10467): https://arxiv.org/abs/1710.10467
- Dr-Vectors (arXiv:2104.01989): https://arxiv.org/abs/2104.01989
- ATP (arXiv:2202.12163): https://arxiv.org/abs/2202.12163
- PFAS (arXiv:2203.05642): https://arxiv.org/abs/2203.05642
- Paper del modelo (arXiv:2612.45261): https://arxiv.org/abs/2612.45261
