# Yassharth/indicconformer-hi-ctc-edge

## Resumen

IndicConformer Hindi CTC-only edge es una versión recortada y cuantizada del modelo de reconocimiento de voz IndicConformer de AI4Bharat, publicada por el usuario Yassharth. El modelo original es un híbrido Conformer con cabezas RNNT y CTC entrenado para 22 idiomas indios; esta versión conserva únicamente el encoder y la cabeza CTC del bloque hindi, eliminando el decodificador autorregresivo RNNT. El resultado se exporta a ONNX y se cuantiza a int8 para su despliegue en dispositivos de borde.

La motivación es clara: el checkpoint híbrido original ocupa unos 500 MB y requiere un decodificador RNNT, lo que complica la inferencia en entornos con recursos limitados. Al quedarse solo con la cabeza CTC, la inferencia se reduce a un pase forward y un argmax por frame, sin decodificación autorregresiva, y el modelo cabe en 186 MB en int8. El precio es un aumento del WER de aproximadamente 1,3 puntos en el conjunto de test de RESPIN Hindi respecto al modelo original.

El modelo tiene 115.243.265 parámetros (14.007.702 menos que el híbrido completo), procesa audio a 16 kHz con features log-mel de 80 bandas y está pensado para cualquier runtime ONNX, con integración específica para sherpa-onnx. La licencia es MIT y el único idioma soportado es el hindi. Es relevante para quienes necesitan ASR en hindi en CPU, móviles o Raspberry Pi sin depender del stack NeMo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + cabeza CTC; exportado de un híbrido Conformer RNNT+CTC |
| Parámetros totales | 115.243.265 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio no especificada; features de 80 bandas mel, ventana Hann de 25 ms, hop de 10 ms) |
| Tipos de cuantización | int8 (pesos MatMul cuantizados dinámicamente), fp32 |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.onnx`), NeMo (`model_ctc.nemo`) |

## Arquitectura y entrenamiento

El modelo base es `ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large`, un Conformer híbrido con cabezas RNNT y CTC y una cabeza de salida de 5.633 dimensiones (22 idiomas × 256 tokens + blank). Esta versión recorta la cabeza CTC para conservar solo el bloque hindi (filas 1536..1791) más el token blank (5632), y utiliza el tokenizador SentencePiece propio del idioma. El export preserva la paridad con la rama CTC del híbrido: la diferencia máxima de log-probs es 0 en 16 clips de dev, y las transcripciones coinciden.

No hay fine-tuning: el modelo publicado es el checkpoint original de AI4Bharat tal cual, solo recortado y cuantizado. La selección del modelo a publicar se fijó mediante una regla previa a cualquier decodificación CTC: entre todos los modelos del estudio (incluido el original), se eligió el de menor WER CTC en el slice de dev. La cuantización int8 se aplica dinámicamente a los pesos MatMul, con un coste medido de +0,20 puntos de WER en test y −0,07 en dev. El export a ONNX y el cambio de onnxruntime a sherpa-onnx tienen costes despreciables (+0,09 y +0,02 puntos respectivamente). La mayor pérdida proviene del cambio de decodificador RNNT a cabeza CTC: +1,08 puntos en test y +0,98 en dev.

## Capacidades

- Reconocimiento de voz en hindi: transcripción de audio a texto con un único pase forward y argmax por frame.
- Inferencia sin decodificador autorregresivo: al ser CTC-only, no requiere búsqueda de beam ni decodificación RNNT.
- Compatibilidad con cualquier runtime ONNX (onnxruntime, sherpa-onnx).
- Ejecución en dispositivos de borde: el modelo int8 ocupa 186 MB y funciona en CPU.
- Features compatibles con NeMo sin dependencia de NeMo: el archivo `features.npz` contiene la ventana y el banco de filtros mel del preprocesador original.
- No soporta tool calling, function calling, agentes, visión, audio más allá de ASR, ni capacidades multilingües (solo hindi).

## Casos de uso

- Transcripción de audio en hindi en dispositivos móviles o embebidos: el modelo int8 de 186 MB cabe en memoria de un teléfono o una Raspberry Pi, y el factor de tiempo real de 0,02 en CPU de escritorio indica que un minuto de audio se procesa en aproximadamente 1,2 segundos.
- Subtitulado automático de contenido en hindi: al no requerir decodificador autorregresivo, la latencia por segmento es baja y predecible, adecuada para pipelines de generación de subtítulos en tiempo casi real.
- Integración en aplicaciones de escritorio con sherpa-onnx: la API `OfflineRecognizer.from_nemo_ctc` permite añadir ASR en hindi a una aplicación Python con pocas líneas de código.
- Procesamiento por lotes en servidores sin GPU: el modelo funciona en onnxruntime sobre CPU, lo que permite transcriptiones masivas en infraestructura sin aceleradores.
- Sistemas de dictado o notas de voz en hindi: la ventana de contexto de audio no está documentada, pero el modelo está diseñado para clips de audio y puede integrarse en aplicaciones de grabación y transcripción.
- Investigación y evaluación de ASR en hindi: el repositorio incluye comparaciones de WER con intervalos de confianza bootstrap, útil para reproducir estudios de ablación sobre el modelo original.
- Despliegue en entornos con restricciones de licencia: la licencia MIT permite uso comercial sin las restricciones del checkpoint original de AI4Bharat.

## Benchmarks y rendimiento

WER (%) en RESPIN Hindi, con intervalos de confianza del 95% obtenidos mediante bootstrap pareado por hablante (2.000 remuestreos, estratificado por dialecto). Test = slice congelado de 601 clips del split de test (201 hablantes); dev = los 1.539 clips de dev.

| Modelo | Test WER | Dev WER |
|---|---|---|
| Original: `indicconformer_stt_hi_hybrid_ctc_rnnt_large`, decodificador RNNT | 10,05 (9,1–11,0) | 10,67 (10,0–11,4) |
| Mejor fine-tuned: 64 h de RESPIN Hindi, 2.500 pasos, lr 1e-5 (`r64_lr1e-5`), decodificador RNNT | 10,73 (9,8–11,7) | 10,65 (10,0–11,3) |
| Este modelo (int8, sherpa-onnx) | 11,39 (10,4–12,4) | 11,71 (11,0–12,4) |

Desglose del coste de precisión por etapa (positivo = pérdida de precisión):

| Etapa | Test | Dev |
|---|---|---|
| Fine-tuning (brazo publicado) | +0,00 | +0,00 |
| Decodificador RNNT → cabeza CTC | +1,08 (+0,56…+1,60) | +0,98 (+0,70…+1,24) |
| Export NeMo → ONNX | −0,03 (−0,11…+0,06) | +0,02 (−0,05…+0,10) |
| Fp32 → cuantización int8 | +0,20 (−0,08…+0,46) | −0,07 (−0,26…+0,10) |
| Onnxruntime → sherpa-onnx | +0,09 (−0,21…+0,39) | +0,11 (−0,10…+0,31) |

Tamaño y velocidad:

| Versión | Tamaño | RTF (CPU de escritorio, 8 hilos, 1.539 clips de dev) |
|---|---|---|
| Checkpoint híbrido (`.nemo`, RNNT + CTC, cabeza de 22 idiomas) | ~500 MB | – |
| `model.onnx` (fp32), onnxruntime | 482 MB | 0,0266 |
| `model.int8.onnx`, onnxruntime | 186 MB | 0,0191 |
| `model.int8.onnx`, sherpa-onnx | 186 MB | 0,0206 |

Un RTF de 0,02 implica que un minuto de audio tarda aproximadamente 1,2 segundos. Estas cifras son ejecuciones únicas en un solo equipo de escritorio; una repetición de las ejecuciones en telugu fue entre un 8% y un 35% más lenta con transcripciones idénticas. No se han medido teléfonos ni Raspberry Pi.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el modelo int8 ocupa 186 MB en disco y una cantidad similar en memoria RAM. En GPU, el modelo fp32 de 482 MB requiere menos de 1 GB de VRAM.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU con soporte ONNX puede ejecutarlo, pero no se han publicado mediciones en GPU.
- ¿Cabe en GPU de consumo? Sí, cualquier GPU de consumo con más de 1 GB de VRAM puede alojar el modelo fp32; el int8 es aún más ligero.
- Opciones de despliegue: sherpa-onnx (`OfflineRecognizer.from_nemo_ctc`), onnxruntime, y el script `tools/ctc_onnx.py` del repositorio GitHub que usa solo onnxruntime y numpy.
- Latencia y throughput: RTF de 0,0191 en onnxruntime int8 y 0,0206 en sherpa-onnx int8, medidos en CPU de escritorio con 8 hilos sobre 1.539 clips. No hay datos de latencia por clip individual ni de throughput en otros hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER test RESPIN Hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IndicConformer Hindi CTC edge) | 115,2 M | no disponible | 11,39 | MIT | Hugging Face, ONNX int8/fp32 |
| `ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large` (original) | ~129,3 M (115,2 M + 14,0 M) | no disponible | 10,05 | no disponible en la información | Hugging Face, NeMo |
| Mejor fine-tuned del estudio (`r64_lr1e-5`) | no disponible | no disponible | 10,73 | no disponible en la información | No publicado como modelo independiente |

El modelo original ofrece mejor WER (10,05 frente a 11,39) pero requiere el stack NeMo y un decodificador RNNT, con un checkpoint de ~500 MB. Este modelo sacrifica 1,34 puntos de WER en test a cambio de un tamaño 2,7 veces menor, inferencia CTC sin decodificador y compatibilidad con cualquier runtime ONNX. No se dispone de datos de otros modelos ASR en hindi comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta hindi: la cabeza de salida se recortó del bloque multilingüe de 22 idiomas, por lo que no puede transcribir otros idiomas indios.
- Peor precisión que el modelo original: +1,34 puntos de WER en test y +1,04 en dev respecto al híbrido con decodificador RNNT.
- La mayor parte de la pérdida proviene del cambio de RNNT a CTC (+1,08 puntos en test), no de la cuantización (+0,20) ni del export (+0,09).
- Evaluación limitada: solo se ha evaluado en RESPIN Hindi (601 clips de test, 1.539 de dev); no hay datos en otros dominios, acentos o condiciones de ruido.
- No se han medido latencias en teléfonos ni Raspberry Pi; las cifras de RTF son de un único equipo de escritorio y pueden variar entre un 8% y un 35% en repeticiones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero un modelo CTC puede producir transcripciones incorrectas en audio con ruido o solapamiento de hablantes.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el modelo base de AI4Bharat puede tener condiciones adicionales no documentadas en esta ficha; conviene verificar la licencia del checkpoint original.
- El modelo no incluye el preprocesador NeMo; para features idénticas hay que usar `features.npz` o el script del repositorio, lo que añade complejidad de integración.
- No soporta tool calling, agentes, visión ni otras capacidades más allá de ASR.

## Enlaces

- Hugging Face: https://huggingface.co/Yassharth/indicconformer-hi-ctc-edge
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- Repositorio GitHub del estudio: https://github.com/Yassharth/Telugu-ASR
- Documentación de evaluación edge: `docs/EDGE.md` (en el repositorio GitHub)
- Resultados de ablación: `docs/ABLATION_RESULTS.md` (en el repositorio GitHub)
- Resultados de comparación: `eval/compare_test.json`, `eval/compare_dev.json` (en el repositorio GitHub)
