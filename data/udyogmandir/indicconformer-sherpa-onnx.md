# udyogmandir/indicconformer-sherpa-onnx

## Resumen

IndicConformer para sherpa-onnx es un paquete de modelos de reconocimiento automático del habla (ASR) para hindi, marati y guyarati, derivado de los modelos IndicConformer "large" de AI4Bharat (IIT Madras). El autor del repositorio, udyogmandir, no entrena ningún modelo: toma la exportación ONNX con pesos int8 publicada por OpenVoiceOS y modifica únicamente los metadatos que el cargador NeMo CTC de sherpa-onnx necesita para funcionar. El resultado son tres carpetas independientes (`hi/`, `mr/`, `gu/`), cada una con un `model.int8.onnx` de unos 132 MB y su `tokens.txt`.

La relevancia práctica está en el formato: sherpa-onnx es un runtime de inferencia ligero y multiplataforma (C++, Python, Dart, etc.) pensado para despliegue en dispositivos y entornos sin GPU. Esto permite ejecutar ASR de alta calidad para lenguas indias en aplicaciones de escritorio, móviles o embedded sin depender de frameworks pesados como NeMo o PyTorch en producción.

El modelo subyacente es un Conformer híbrido CTC/RNNT en su variante "large", aunque este paquete solo incluye la cabeza CTC en precisión int8. La licencia es MIT tanto para los pesos originales como para la exportación y el reempaquetado, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (híbrido CTC/RNNT; este paquete expone solo la cabeza CTC) |
| Parametros totales | no disponible (el modelo base se denomina "large"; no se publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en la exportación ONNX) |
| Idiomas soportados | hindi (hi), marati (mr), guyarati (gu) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`) + `tokens.txt` por idioma |

## Arquitectura y entrenamiento

El modelo base es IndicConformer, una arquitectura Conformer (convolución + atención) con entrenamiento híbrido CTC/RNNT desarrollada por AI4Bharat. Este repositorio no incluye información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO; esos detalles corresponden a las model cards originales de AI4Bharat, no incluidas en la información disponible.

La innovación técnica de este paquete concreto no está en el entrenamiento, sino en el empaquetado: se parte de la exportación ONNX int8 de OpenVoiceOS y se reescriben únicamente los metadatos que lee el cargador NeMo CTC de sherpa-onnx (`vocab_size`, `normalize_type`, `subsampling_factor`, `model_type`). Los pesos no se alteran, y el autor incluye sumas de verificación SHA-256 para cada fichero, lo que permite verificar la integridad y la equivalencia con el material de origen. El repositorio pesa 0,4 GB y contiene tres modelos independientes, uno por idioma.

## Capacidades

- Reconocimiento de voz (transcripción de audio a texto) en hindi, marati y guyarati mediante decodificación CTC.
- Inferencia offline por lotes o por flujo con `sherpa_onnx.OfflineRecognizer.from_nemo_ctc`.
- Ejecución en CPU: el ejemplo de la model card usa `num_threads=2` sin GPU.
- Integración multiplataforma vía sherpa-onnx: API en Python y en Dart (clase `OfflineModelConfig` con `nemoCtc`).
- Salida de texto plano por flujo (`stream.result.text`), apta para pipelines de transcripción.
- No incluye cabeza RNNT en este paquete, por lo que no se dispone de decodificación con el modelo de lenguaje interno del RNNT original.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de detección de idioma automática: cada carpeta corresponde a un idioma fijo.

## Casos de uso

- Transcripción de audio en aplicaciones de escritorio o móviles para hindi, marati y guyarati: el formato ONNX int8 de 132 MB por idioma permite embeber el modelo en apps sin GPU y con un consumo de memoria reducido.
- Subtitulado automático de vídeo y audio en lenguas indias: la API de flujo de sherpa-onnx procesa audio por segmentos, adecuada para generar subtítulos en pipelines de postproducción.
- Asistentes de voz locales y privados: al ejecutarse en CPU y sin conexión, se puede integrar en dispositivos domésticos o kioscos donde la privacidad del audio es un requisito.
- Digitalización de archivos sonoros y entrevistas: transcripción por lotes de grabaciones en hindi, marati o guyarati con un runtime ligero que no requiere infraestructura de GPU.
- Accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva en entornos de habla india, usando el modelo del idioma correspondiente.
- Investigación lingüística y creación de corpus: generación de transcripciones preliminares que luego se corrigen manualmente, aprovechando el bajo coste de despliegue del runtime.
- Integración en aplicaciones Dart/Flutter: la configuración `OfflineModelConfig(nemoCtc: ...)` permite añadir ASR a apps multiplataforma sin salir del ecosistema sherpa-onnx.

## Benchmarks y rendimiento

La model card incluye una comparación propia, descrita por el autor como "una indicación, no un benchmark": seis grabaciones de estudio de frases leídas por idioma (IndicTTS), ejecutadas con sherpa-onnx en un PC con dos hilos.

| Idioma | Palabras erroneas | Letras erroneas |
|---|---|---|
| Hindi | 9,4 % | 2,3 % |
| Marati | 4,8 % | 0,8 % |
| Guyarati | 22,8 % | 5,1 % |

No se han publicado resultados de benchmarks estandarizados (como WER sobre corpus públicos) en la información disponible. La muestra es pequeña y de habla limpia, por lo que no debe extrapolarse a condiciones reales.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está cuantizado a int8 y funciona en CPU.
- Memoria estimada: cada modelo int8 ocupa unos 132 MB en disco; la RAM en ejecución es del mismo orden, más el búfer de audio.
- GPU recomendadas: no aplica; sherpa-onnx está orientado a CPU. No se documenta soporte GPU para este paquete.
- Cabe en cualquier equipo de consumo: portátiles, Raspberry Pi y dispositivos móviles, dado el tamaño reducido del modelo.
- Despliegue: sherpa-onnx (Python, Dart y otras APIs), cargador NeMo CTC. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR.
- Latencia y throughput: no disponibles de forma sistemática; el autor reporta ejecución con dos hilos en un PC, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (udyogmandir/indicconformer-sherpa-onnx) | Conformer CTC int8 | hi, mr, gu | ONNX para sherpa-onnx | MIT | Hugging Face |
| ai4bharat/indicconformer_stt_*_large (base) | Conformer híbrido CTC/RNNT | hi, mr, gu | NeMo (PyTorch) | MIT | Hugging Face |
| OpenVoiceOS/ai4bharat-indicconformer-*-onnx | Conformer CTC int8 | hi, mr, gu | ONNX genérico | MIT | Hugging Face |

La diferencia frente al modelo base de AI4Bharat es el formato y la precisión: el original requiere NeMo y pesos completos, mientras que este paquete ofrece int8 y un runtime ligero, a costa de prescindir de la cabeza RNNT. Frente a la exportación de OpenVoiceOS, la única diferencia son los metadatos adaptados a sherpa-onnx. No se dispone de datos para comparar con otros modelos ASR de lenguas indias (por ejemplo, Whisper o modelos de SpeechBrain) en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en guyarati es notablemente peor en la muestra del autor (22,8 % de palabras erróneas frente a 4,8 % en marati); conviene validar con datos propios antes de producción.
- La muestra de evaluación es muy pequeña y de habla limpia de estudio; el rendimiento en audio con ruido, acentos o habla espontánea no está caracterizado.
- Solo se incluye la cabeza CTC; no hay decodificación RNNT ni modelo de lenguaje externo, lo que puede penalizar la precisión frente al modelo original completo.
- No hay detección automática de idioma: es necesario seleccionar el modelo correcto (`hi`, `mr` o `gu`) según el audio.
- Riesgo de alucinación y errores en nombres propios, números y terminología técnica, habitual en modelos ASR.
- Sesgos: no se documentan sesgos específicos de género, dialecto o registro; el entrenamiento original de AI4Bharat no se detalla en esta información.
- Licencia MIT, que permite uso comercial, pero conviene conservar el `NOTICE.txt` y las atribuciones a AI4Bharat y OpenVoiceOS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un reempaquetado reciente y sin validación comunitaria amplia.
- Verificar las sumas SHA-256 antes de desplegar para asegurar que los pesos coinciden con el material de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/udyogmandir/indicconformer-sherpa-onnx
- Modelo base hindi: https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- Modelo base marati: https://huggingface.co/ai4bharat/indicconformer_stt_mr_hybrid_ctc_rnnt_large
- Modelo base guyarati: https://huggingface.co/ai4bharat/indicconformer_stt_gu_hybrid_ctc_rnnt_large
- Exportación ONNX de OpenVoiceOS (hindi): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-hi-onnx
- Exportación ONNX de OpenVoiceOS (marati): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-mr-onnx
- Exportación ONNX de OpenVoiceOS (guyarati): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-gu-onnx
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- AI4Bharat: https://ai4bharat.iitm.ac.in
