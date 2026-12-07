# simonlkch/Qwen3-ASR-0.6B-Cantonese-HK-sherpa-onnx

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-sherpa-onnx es una conversion de formato del modelo de reconocimiento automatico del habla koelony/Qwen3-ASR-0.6B-Cantonese-HK, un ajuste fino del Qwen3-ASR-0.6B de Alibaba Qwen especializado en cantonés de Hong Kong (yue-HK). El repositorio lo publica el usuario simonlkch y no introduce ningun entrenamiento nuevo: unicamente reempaqueta los pesos en los cuatro ficheros que espera sherpa-onnx (frontend convolucional, encoder, decoder y tokenizer) para permitir su despliegue en aplicaciones nativas y moviles mediante esa libreria.

El modelo resuelve el problema de transcribir audio en cantonés con salida en chino tradicional y puntuacion automatica, algo que los sistemas CTC clasicos como SenseVoice-yue o WenetSpeech-Yue no ofrecen de serie (producen chino simplificado sin puntuacion). Con 0.6 mil millones de parametros y pesos cuantizados a int8, el paquete ocupa unos 1.9 GB y esta pensado para inferencia en CPU con sherpa-onnx version 1.12.34 o superior.

Es relevante porque demuestra el flujo completo de exportacion de un modelo ASR basado en transformer encoder-decoder (familia Qwen3-ASR) a ONNX y su integracion en un runtime ligero de produccion. El coste es el rendimiento: el propio autor reporta que es entre 8 y 10 veces mas lento que los modelos CTC comparables, lo que condiciona su uso a escenarios donde prima la calidad de transcripcion sobre la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Qwen3-ASR), exportado a ONNX con frontend convolucional |
| Parametros totales | 0.6 mil millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la exportacion usa max-total-len 512) |
| Tipos de cuantizacion | int8 para encoder y decoder; frontend convolucional en precision original |
| Idiomas soportados | yue (cantonés de Hong Kong), zh (chino), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.int8.onnx, decoder.int8.onnx) + tokenizer BPE (merges.txt, vocab.json, tokenizer_config.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-ASR-0.6B: un modelo encoder-decoder de tipo transformer orientado a reconocimiento del habla, con un frontend convolucional que procesa el audio antes del encoder. La exportacion a ONNX separa explicitamente ese frontend (conv_frontend.onnx, 44 MB) del encoder (182 MB en int8) y del decoder (756 MB en int8), que incluye el cabezal de lenguaje y el tokenizer BPE. El script de exportacion emplea max-total-len 512 y requiere transformers < 5, ya que en la version 5.x falla por un cambio de firma en check_model_inputs().

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens de audio utilizados ni si hubo etapas de RLHF o DPO. El ajuste fino a cantonés de Hong Kong lo realizo el autor original (koelony) sobre el modelo base de Qwen; este repositorio no aporta entrenamiento adicional. La verificacion de la exportacion reporta diferencias maximas frente a PyTorch de 0.000002 en el frontend, 0.000000 en el encoder y 0.000042 en el decoder, lo que confirma que la conversion int8 preserva fielmente el comportamiento del modelo original.

## Capacidades

- Reconocimiento automatico del habla en cantonés de Hong Kong con salida en chino tradicional y puntuacion automatica (ejemplo reportado: "兩隻小企鵝都有嘢食").
- Transcripcion en chino mandarin e ingles, segun los idiomas declarados en la model card.
- Inferencia offline en CPU mediante sherpa-onnx, sin dependencia de GPU ni de servicios en la nube.
- Integracion en aplicaciones nativas, moviles y de escritorio a traves del runtime sherpa-onnx.
- Soporte de configuracion de hilos (num_threads) para ajustar el uso de CPU.
- No se documenta soporte de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado de contenido audiovisual en cantonés: el modelo genera chino tradicional con puntuacion directamente, lo que reduce el postprocesado necesario para publicar subtitulos en plataformas de video de Hong Kong.
- Transcripcion de reuniones y llamadas en empresas de la region: al ejecutarse en CPU con sherpa-onnx, puede desplegarse on-premise sin enviar audio a terceros, cumpliendo requisitos de privacidad.
- Aplicaciones moviles de dictado en cantonés: el paquete int8 de 1.9 GB y el runtime ligero permiten empaquetar el modelo en apps de Android o iOS con inferencia local.
- Archivado y busqueda de audio historico: transcripcion masiva de grabaciones en cantonés para indexacion y busqueda textual, priorizando calidad sobre velocidad.
- Asistentes de voz para atencion al cliente: la salida con puntuacion y caracteres tradicionales facilita la integracion con sistemas de gestion de tickets en Hong Kong.
- Investigacion en ASR multilingue: sirve como referencia reproducible del pipeline de exportacion Qwen3-ASR a ONNX y como punto de comparacion frente a modelos CTC en yue-HK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una comparacion cualitativa sobre 10 clips de prueba en cantonés: el modelo produce chino tradicional con puntuacion, mientras que SenseVoice-yue y WenetSpeech-Yue producen chino simplificado sin puntuacion. Tambien indica que es aproximadamente 8-10 veces mas lento que esos modelos CTC.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue previsto; el modelo esta disenado para inferencia en CPU. En GPU, la huella de pesos int8 ronda 1 GB, aunque no se documenta soporte GPU en sherpa-onnx para este formato.
- GPU recomendadas: no disponible; el autor no documenta despliegue en GPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de memoria si se habilitara la ejecucion en GPU, aunque el runtime objetivo es CPU.
- Opciones de despliegue: sherpa-onnx >= 1.12.34 mediante OfflineRecognizer.from_qwen3_asr; el paquete tambien se distribuye como archivo tar.bz2 para descarga en aplicaciones.
- Latencia y throughput: no se publican cifras absolutas; solo la relacion de 8-10 veces mas lento que modelos CTC comparables en las mismas pruebas.
- Almacenamiento: aproximadamente 1.9 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Salida | Licencia | Velocidad relativa |
|---|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Cantonese-HK-sherpa-onnx | 0.6B | yue, zh, en | ONNX int8 (sherpa-onnx) | Chino tradicional con puntuacion | Apache-2.0 | 1x (referencia) |
| SenseVoice-yue | no disponible | yue | no disponible | Chino simplificado sin puntuacion | no disponible | 8-10x mas rapido |
| WenetSpeech-Yue | no disponible | yue | no disponible | Chino simplificado sin puntuacion | no disponible | 8-10x mas rapido |

La comparativa se limita a los datos cualitativos de la model card; no hay cifras de WER ni de latencia absoluta para ninguno de los tres sistemas en la informacion disponible.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo nuevo ni un ajuste fino; cualquier limitacion del modelo base koelony/Qwen3-ASR-0.6B-Cantonese-HK se hereda integramente.
- Rendimiento entre 8 y 10 veces inferior a los modelos CTC comparables, lo que puede ser inaceptable en aplicaciones de tiempo real o de alto volumen.
- Dependencia estricta de sherpa-onnx >= 1.12.34; versiones anteriores no cargaran el modelo.
- El script de exportacion requiere transformers < 5; en 5.x falla con un error de firma en check_model_inputs().
- No se documentan tasas de error (WER/CER) ni evaluaciones sobre corpus estandar, por lo que la calidad solo esta respaldada por pruebas cualitativas en 10 clips.
- Riesgo de alucinacion y de errores en audio con ruido, acentos no hongkoneses o mezcla de codigos, comun en modelos encoder-decoder de ASR; no cuantificado en la informacion disponible.
- Cobertura limitada a yue, zh y en; no se declaran otros idiomas.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y del modelo Qwen3-ASR original.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simonlkch/Qwen3-ASR-0.6B-Cantonese-HK-sherpa-onnx
- Modelo base: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportacion: https://github.com/Wasser1462/Qwen3-ASR-onnx
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
