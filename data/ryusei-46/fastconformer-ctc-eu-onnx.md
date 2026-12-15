# ryusei-46/fastconformer-ctc-eu-ONNX

## Resumen

Repositorio de exportaciones ONNX cuantizadas a int8 de la rama CTC de los modelos FastConformer híbridos por idioma de NVIDIA (`stt_{es,fr,it,de,pl,nl,ru}_fastconformer_hybrid_large_pc`), publicadas por el usuario ryusei-46. El objetivo es ejecutar reconocimiento automático de voz (ASR) sin GPU, tanto en Python mediante `onnx-asr` como en navegador con ONNX Runtime Web (WASM). Cada modelo ronda los 115 millones de parámetros y produce transcripciones con puntuación y mayúsculas.

El paquete cubre siete idiomas (español, francés, italiano, alemán, polaco, neerlandés y ruso) en directorios independientes; no incluye portugués porque el modelo original de NVIDIA para ese idioma tiene licencia CC BY-NC 4.0. La cuantización dinámica afecta solo a los pesos de las operaciones MatMul (int8), mientras que las convoluciones y el resto de operaciones permanecen en fp32. El repositorio ocupa 1,2 GB en total y cada modelo int8 pesa unos 174 MB.

Es relevante porque demuestra que modelos ASR de calidad comercial (WER entre 9,0 % y 26,2 % en FLEURS según idioma) pueden desplegarse en entornos sin GPU, incluidos navegadores, con velocidades de 17 a 53 veces tiempo real en CPU de un solo hilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (Transducer + CTC); se exporta solo la rama CTC |
| Parametros totales | Aproximadamente 115 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana dependiente de la longitud de entrada, con recomendación de segmentar en 15 s para polaco) |
| Tipos de cuantizacion | int8 dinámica en pesos MatMul (`QInt8`, `MatMulConstBOnly`); Conv y resto en fp32 |
| Idiomas soportados | es, fr, it, de, pl, nl, ru (un modelo independiente por idioma, sin detección automática) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17), un archivo `model.int8dyn.onnx` por idioma |
| Entrada | `audio_signal` [B, 80, T] float32 (log-mel) y `length` [B] int64 |
| Salida | `logprobs` [B, ceil(T/8), V] con log-softmax |
| Vocabulario | 1.025 piezas para es/fr/de/pl/nl/ru; 513 para it; último id es blank |
| Repositorio | 1,2 GB totales; 174 MB por modelo (173 MB en italiano) |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

Cada modelo deriva de los checkpoints `.nemo` oficiales de NVIDIA (`stt_<lang>_fastconformer_hybrid_large_pc`), que combinan un encoder FastConformer con dos cabezas de decodificación: Transducer y CTC. La exportación se realizó con NeMo 3.0.0 configurando `decoder_type: ctc` y llamando a `export()`, de modo que la rama Transducer no se incluye en el ONNX resultante. Posteriormente se aplicó `quantize_dynamic` de onnxruntime 1.23.2 restringida a pesos MatMul en int8; las convoluciones se mantuvieron en fp32 porque `ConvInteger` no funciona en ONNX Runtime sobre CPU.

No se dispone de detalles sobre el dataset de entrenamiento original más allá de los datos reportados para los modelos base: el modelo polaco se entrenó con 165 horas de audio y el neerlandés con 621 horas, lo que explica sus tasas de error más altas. Los modelos originales producen puntuación y mayúsculas directamente. La conversión preserva el vocabulario SentencePiece original y la configuración de preprocesado (`AudioToMelSpectrogramPreprocessor` de NeMo, con 80 características mel y factor de submuestreo 8).

## Capacidades

- Reconocimiento automático de voz en siete idiomas europeos, con un modelo independiente por idioma.
- Salida con puntuación y mayúsculas (sin postprocesado adicional).
- Decodificación CTC greedy: se descartan repeticiones consecutivas y el token blank.
- Ejecución en CPU sin GPU mediante `onnx-asr` (Python) y en navegador con ONNX Runtime Web (WASM).
- Entrada de audio a 16 kHz mono en formato log-mel de 80 bandas.
- No incluye detección automática de idioma: el usuario debe seleccionar el modelo correspondiente.
- No soporta tool calling, agentes ni otras capacidades propias de modelos de lenguaje.

## Casos de uso

- Transcripción en navegador sin servidor: integrar el modelo con ONNX Runtime Web (WASM) para transcribir audio en el cliente, sin enviar datos a un backend, útil en aplicaciones de privacidad o entornos con conectividad limitada. La velocidad medida es de 17 a 19 veces tiempo real en un AMD Ryzen 7 8745H con un solo hilo.
- Subtitulado y transcripción offline en servidores modestos: con `onnx-asr` sobre CPU se obtienen 43 a 53 veces tiempo real en un solo hilo, suficiente para procesar lotes de grabaciones sin GPU.
- Atención al cliente con grabaciones en varios idiomas europeos: desplegar un modelo por idioma según la ruta de la llamada; el modelo genera puntuación y mayúsculas, lo que reduce el postprocesado de las transcripciones.
- Análisis de reuniones y notas de voz en dispositivos de borde: modelos de 174 MB que caben en memoria de un portátil o en un contenedor ligero, con calidad de transcripción notable en es/fr/it/de/ru (WER entre 9 % y 14 % en FLEURS).
- Pipelines de datos para entrenamiento de modelos de lenguaje: transcribir grandes volúmenes de audio en CPU para generar corpus etiquetados, aprovechando el throughput alto por hilo.
- Aplicaciones de accesibilidad en tiempo real: transcripción de voz a texto en aplicaciones web o de escritorio sin dependencia de servicios en la nube, para usuarios con discapacidad auditiva.
- Procesado de contenido audiovisual multilingüe: transcripción de archivos en polaco, neerlandés o ruso con segmentación previa en tramos de 15 segundos (recomendado para polaco) para evitar pérdidas de palabras.

## Benchmarks y rendimiento

WER (%) sobre FLEURS test, 100 enunciados por idioma (español con `es_419`), medido con `onnx-asr` sobre CPU a un hilo y normalización BasicTextNormalizer de Whisper (diacríticos conservados):

| Modelo | es | fr | it | de | pl | nl | ru |
|---|---|---|---|---|---|---|---|
| Este repositorio (int8) | 9,0 | 12,0 | 10,5 | 9,9 | 23,6 | 26,2 | 13,9 |
| Misma exportación fp32 (referencia) | 8,8 | – | – | – | – | – | – |
| Whisper tiny (referencia) | 20,3 | 50,5 | 32,4 | 36,2 | – | – | 35,0 |
| Whisper base (referencia) | 12,8 | 30,3 | 24,2 | 22,0 | 37,8 | 43,8 | 22,7 |
| Whisper small (referencia) | 7,0 | 15,9 | 14,8 | 11,5 | 19,7 | 20,3 | 10,9 |

Rendimiento adicional:

- Velocidad en CPU (AMD Ryzen 7 8745H, 1 hilo, `onnx-asr`): 43 a 53 veces tiempo real.
- Velocidad en navegador (ONNX Runtime Web 1.26, WASM, 1 hilo): 17 a 19 veces tiempo real; Whisper tiny q8 en la misma máquina ronda 6 veces tiempo real.
- Memoria en navegador: aproximadamente 370 MB más que Whisper tiny q8 tras la carga.

Efecto de la longitud de entrada (WER / palabras eliminadas):

| Idioma | Segmentos continuos ≤15 s | Segmentos continuos ≤28 s | VAD ≤15 s | VAD ≤28 s |
|---|---|---|---|---|
| pl | 24,2 % / 3,4 % | 30,7 % / 9,1 % | 27,0 % | 32,4 % |
| nl | 27,9 % | 31,3 % | 32,1 % | 31,9 % |
| ru | 14,1 % | 15,0 % | 14,8 % | 15,6 % |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo int8 ocupa unos 174 MB en disco y una cantidad similar en memoria. En navegador, la memoria residente del renderer es aproximadamente 370 MB superior a la de Whisper tiny q8.
- GPU recomendadas: no son necesarias; el modelo está diseñado para CPU y WASM. No se han publicado datos de ejecución en GPU.
- Compatibilidad con GPU de consumo: irrelevante, ya que el objetivo es ejecución en CPU; no se reportan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: `onnx-asr` (Python) con `quantization="int8dyn"` y ONNX Runtime Web (WASM) en navegador; también es posible usar ONNX Runtime directamente con el archivo `model.int8dyn.onnx` y el preprocesado descrito en la model card.
- Latencia y throughput: 43 a 53 veces tiempo real en CPU de un solo hilo (Ryzen 7 8745H); 17 a 19 veces tiempo real en navegador con WASM a un hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER FLEURS (es/de/ru) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (int8, FastConformer CTC) | ~115 M | es, fr, it, de, pl, nl, ru | 9,0 / 9,9 / 13,9 | CC BY 4.0 | Hugging Face, ONNX |
| Whisper small | 244 M | multilingüe | 7,0 / 11,5 / 10,9 | MIT | Hugging Face, PyTorch/ONNX |
| Whisper base | 74 M | multilingüe | 12,8 / 22,0 / 22,7 | MIT | Hugging Face, PyTorch/ONNX |
| Whisper tiny | 39 M | multilingüe | 20,3 / 36,2 / 35,0 | MIT | Hugging Face, PyTorch/ONNX |

Frente a Whisper small, este modelo ofrece menor tamaño (115 M frente a 244 M) y ejecución más rápida en CPU y navegador, con WER ligeramente superior en español y alemán y algo peor en ruso. Frente a Whisper base, el modelo FastConformer int8 obtiene WER claramente inferior en todos los idiomas medidos con un tamaño aproximado de 1,5 veces el de Whisper base.

## Limitaciones y advertencias

- No realiza detección de idioma: el usuario debe elegir el modelo correcto por idioma.
- El polaco y el neerlandés tienen WER notablemente más alto (23,6 % y 26,2 %) debido a que sus modelos base se entrenaron con pocos datos (165 h y 621 h).
- En polaco, entradas largas provocan eliminación de palabras: con segmentos de hasta 28 s el WER sube al 30,7 % y se pierde un 9,1 % de palabras; se recomienda segmentar en tramos de 15 s o menos.
- En neerlandés, la segmentación a 15 s solo ayuda cuando los cortes coinciden con límites de enunciado.
- La cuantización int8 degrada ligeramente la precisión respecto a fp32 (9,0 % frente a 8,8 % en español).
- No se ha publicado información sobre sesgos del modelo más allá de lo indicado en las model cards originales de NVIDIA.
- Licencia CC BY 4.0: permite uso comercial con atribución; el modelo base de NVIDIA para portugués (CC BY-NC 4.0) se excluyó por su restricción no comercial.
- El repositorio no incluye la rama Transducer, por lo que no se puede usar decodificación con modelo de lenguaje externo en esta exportación.
- El modelo no está pensado para streaming de audio en tiempo real sin segmentación previa; requiere audio a 16 kHz mono y preprocesado log-mel específico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryusei-46/fastconformer-ctc-eu-ONNX
- Modelos base de NVIDIA:
  - https://huggingface.co/nvidia/stt_es_fastconformer_hybrid_large_pc
  - https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
  - https://huggingface.co/nvidia/stt_it_fastconformer_hybrid_large_pc
  - https://huggingface.co/nvidia/stt_de_fastconformer_hybrid_large_pc
  - https://huggingface.co/nvidia/stt_pl_fastconformer_hybrid_large_pc
  - https://huggingface.co/nvidia/stt_nl_fastconformer_hybrid_large_pc
  - https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- `onnx-asr` (Python): https://github.com/istupakov/onnx-asr
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
