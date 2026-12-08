# nhuyhoan2004/campplus-vi-spk

## Resumen

CAM++ Vietnamese Speaker Embedding es un modelo de embeddings de locutor especializado en vietnamita, desarrollado por el usuario nhuyhoan2004 y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint CAM++ de 3D-Speaker (`iic/speech_campplus_sv_zh-cn_16k-common`), originalmente entrenado para mandarín, adaptado ahora al dominio del vietnamita. El modelo transforma una locución mono a 16 kHz en un vector de 192 dimensiones cuya similitud coseno entre dos embeddings indica la probabilidad de que ambas locuciones provengan del mismo hablante.

El modelo resuelve tareas de verificación de locutor (speaker verification), identificación de locutor (speaker identification) y diarización de hablantes (speaker diarization) en vietnamita. Su principal atractivo es su reducido tamaño — 6,85 millones de parámetros y 28 MB — combinado con una mejora sustancial respecto al checkpoint original: el EER en VIVOS baja de 2,35 % a 1,61 % y en Vietnam-Celeb de 11,06 % a 9,66 %. Esto lo convierte en una opción ligera y práctica para integrar en pipelines de audio en producción, incluso en CPU.

La relevancia actual del modelo radica en que cubre un idioma con escasa representación en modelos de locutor de código abierto, ofreciendo además dos formatos de despliegue (PyTorch `state_dict` y ONNX opset 17) que facilitan su uso sin dependencia de PyTorch en inferencia. Su tamaño lo hace apto para entornos con recursos limitados, aunque su licencia no está declarada, lo que supone una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (DTDNN, red neuronal profunda con atención por canales) |
| Parametros totales | 6,85 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de embeddings de audio; ventana de frames dinámica) |
| Tipos de cuantizacion | no disponible (pesos en fp32; ONNX opset 17 fp32) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`campplus_vi.bin`) y ONNX (`campplus_vi.onnx`) |
| Dimension de entrada | features fbank de 80 bins, audio mono a 16 kHz |
| Dimension de embedding | 192 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura CAM++ (Context-Aware Masking++), una variante de red DTDNN (Deep Temporal Delayed Neural Network) implementada en la librería 3D-Speaker de ModelScope. La entrada consiste en features fbank de 80 bins extraídas de audio mono a 16 kHz, y la salida es un embedding de 192 dimensiones. La arquitectura CAM++ incorpora mecanismos de atención por canales que permiten capturar información de contexto temporal relevante para discriminar locutores.

El entrenamiento parte del checkpoint `iic/speech_campplus_sv_zh-cn_16k-common`, originalmente entrenado en mandarín, y se ajusta finamente sobre datos en vietnamita. La model card indica que el checkpoint publicado corresponde a la época 20 de entrenamiento. No se especifica en la información disponible el número de tokens de audio, la composición exacta del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO (no aplicables típicamente a modelos de embeddings). La exportación a ONNX presenta una diferencia máxima absoluta de 8,5e-6 respecto a PyTorch, con una similitud coseno entre embeddings mayor o igual a 0,9999999 para secuencias de 98 a 3.000 frames y batch de 1 a 4.

## Capacidades

- Generación de embeddings de locutor de 192 dimensiones a partir de audio mono a 16 kHz.
- Verificación de locutor (speaker verification): comparación de dos locuciones mediante similitud coseno.
- Identificación de locutor (speaker identification): asignación de una locución a un locutor registrado (enrollment).
- Diarización de hablantes (speaker diarization): identificación de quién habla y cuándo en un audio multi-locutor.
- Agrupamiento (clustering) de locutores desconocidos.
- Inferencia en CPU con un factor de tiempo real (RTF) aproximado de 0,012 en un solo hilo (10 s de audio procesados en unos 0,12 s).
- Soporte de batch y frames dinámicos en la exportación ONNX.
- No soporta tool calling, agentes, generación de texto, visión ni audio más allá de la extracción de embeddings.

## Casos de uso

- Verificación de locutor en autenticación biométrica: el modelo permite comparar la voz de un usuario con un embedding de referencia almacenado, usando un umbral de similitud coseno ajustable. Su EER de 1,61 % en VIVOS lo hace adecuado para sistemas de control de acceso por voz en vietnamita.
- Identificación de locutor en centros de atención telefónica: permite enrutar llamadas al agente asociado a un cliente registrado comparando el embedding de la llamada entrante con una base de embeddings de clientes.
- Diarización de reuniones y transcripciones: integrado en un pipeline de ASR, el modelo segmenta el audio y asigna cada segmento a un locutor, facilitando actas con atribución de intervenciones en vietnamita.
- Anonimización y control de privacidad en datasets de audio: permite detectar y agrupar segmentos del mismo locutor para aplicar seudonimización o eliminar voces no consentidas en corpus de investigación.
- Análisis forense de audio: comparación de muestras de voz para tareas de identificación en investigaciones, con la cautela de que el EER en Vietnam-Celeb (9,66 %) es elevado para escenarios de alta exigencia.
- Indexación y búsqueda por locutor en archivos multimedia: extracción de embeddings de grandes volúmenes de audio para construir índices que permitan recuperar fragmentos por hablante.
- Detección de locutores recurrentes en podcasts y medios: agrupamiento de segmentos para identificar colaboradores habituales sin necesidad de enrollment previo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Speaker verification | VIVOS (65 locutores) | EER (%) | 1,61 |
| Speaker verification | Vietnam-Celeb (test, all-pairs) | EER (%) | 9,66 |

La model card indica que el checkpoint original en mandarín obtenía un EER de 2,35 % en VIVOS y 11,06 % en Vietnam-Celeb, por lo que el ajuste fino supone una mejora de 0,74 y 1,40 puntos porcentuales respectivamente. No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos de locutor en vietnamita.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo (28 MB en fp32) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (CPU de portátil).
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), PyTorch con el código fuente de 3D-Speaker, o integración en pipelines propios mediante `infer_onnx.py`.
- Latencia y throughput: RTF aproximado de 0,012 en un solo hilo de CPU (10 s de audio en unos 0,12 s) según medición del autor con onnxruntime en un portátil.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | EER (VIVOS) | Formato | Licencia |
|---|---|---|---|---|---|
| campplus-vi-spk (este) | 6,85 M | vietnamita | 1,61 % | PyTorch, ONNX | no disponible |
| iic/speech_campplus_sv_zh-cn_16k-common | no disponible | mandarín | 2,35 % (según autor) | PyTorch | no disponible |
| Modelos de locutor de 3D-Speaker (otros idiomas) | variable | varios | no disponible | PyTorch | no disponible |

No se dispone en la información proporcionada de datos comparativos con otros modelos de embeddings de locutor específicos para vietnamita (por ejemplo, variantes de ECAPA-TDNN o x-vector ajustadas a este idioma), por lo que la comparativa se limita al checkpoint base del que deriva.

## Limitaciones y advertencias

- El EER en Vietnam-Celeb (9,66 %) es relativamente alto, lo que limita su uso en escenarios de verificación de alta seguridad sin un umbral conservador y validación adicional.
- El modelo está especializado exclusivamente en vietnamita; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; es imprescindible contactar con el autor antes de un despliegue en producción.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de degradación en audio con ruido, reverberación, canales telefónicos o locuciones muy cortas; no se documentan pruebas de robustez en estas condiciones.
- Posibles sesgos derivados de los datasets de entrenamiento (VIVOS y Vietnam-Celeb), que pueden no representar la diversidad dialectal y demográfica del vietnamita.
- El modelo requiere features fbank de 80 bins extraídas con `kaldi-native-fbank` o `torchaudio.compliance.kaldi`; un preprocesado incorrecto degrada gravemente los embeddings.
- No es un modelo generativo: no produce texto ni respuestas, solo vectores de embedding; debe integrarse en pipelines externos para tareas de diarización o identificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhuyhoan2004/campplus-vi-spk
- Repositorio 3D-Speaker (ModelScope): https://github.com/modelscope/3D-Speaker
- Checkpoint base: https://huggingface.co/iic/speech_campplus_sv_zh-cn_16k-common
- Paper de referencia (arXiv:2303.00332): https://arxiv.org/abs/2303.00332
- Demo en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/nhuyhoan2004/campplus-vi-spk/blob/main/demo_hf.ipynb
- Tutorial de uso en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/nhuyhoan2004/campplus-vi-spk/blob/main/usage_hf.ipynb
- Dataset Vietnam-Celeb: https://huggingface.co/datasets/hustep-lab/Vietnam-Celeb
