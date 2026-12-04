# usermmg/xsr-ctc-aligner-onnx

## Resumen

El modelo `usermmg/xsr-ctc-aligner-onnx` es una exportación a formato ONNX, con cuantización dinámica a int8, de un modelo wav2vec2 para cingalés (sinhala) publicado originalmente por SpideyDLK. Su función no es la transcripción autónoma de audio, sino el alineamiento forzado (forced alignment): dado un audio y una transcripción ya conocida, el modelo deriva las marcas temporales a nivel de palabra y de carácter. Esta separación de responsabilidades es relevante porque permite construir pipelines de subtitulado o anotación fonética donde la transcripción la produce otro sistema y el alineador solo resuelve los tiempos.

El artefacto deriva de `facebook/wav2vec2-xls-r-300m`, un transformer convolucional de unos 300 millones de parámetros con cabecera CTC, afinado para cingalés. La conversión a ONNX con cuantización int8 reduce el peso del repositorio a 0,3 GB y hace viable la inferencia en CPU y en navegador mediante onnxruntime, sin necesidad de GPU. El fichero principal `ctc-aligner-int8.onnx` ocupa 317.361.890 bytes y declara un checksum SHA-256 verificable.

La relevancia actual reside en su perfil de despliegue: un alineador ligero, con licencia Apache-2.0 y contrato de entrada/salida bien definido, que puede ejecutarse localmente en aplicaciones web de subtitulado o en herramientas de anotación lingüística sin depender de servicios en la nube. No se han publicado métricas de rendimiento ni datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder, cabecera CTC) |
| Parametros totales | aproximadamente 300 M (heredados de `facebook/wav2vec2-xls-r-300m`; no se detalla el recuento exacto tras la exportación) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la memoria; el modelo procesa `[batch, samples]` a 16 kHz) |
| Tipos de cuantizacion | int8 dinámica (exportación ONNX); los tensores no cuantizados se verificaron en float32 bit a bit contra el checkpoint original |
| Idiomas soportados | cingalés (sinhala); el campo de idiomas de la ficha de Hugging Face figura como no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), fichero `ctc-aligner-int8.onnx` |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2, un modelo de reconocimiento de voz que combina un extractor de características convolucional con un encoder transformer y una cabecera de clasificación CTC. El checkpoint original se construyó a partir de `facebook/wav2vec2-xls-r-300m` y fue afinado por SpideyDLK para cingalés; la información disponible no detalla el volumen de datos de entrenamiento, la composición del corpus ni si hubo etapas de ajuste con RLHF o DPO, algo esperable en un modelo CTC de ASR. El vocabulario es de 80 tokens, con la clase blank/pad en el índice 77 y el delimitador de palabra `|` en el índice 1, coherentes con la configuración `Wav2Vec2ForCTC` del checkpoint de origen.

La innovación de este artefacto no está en el entrenamiento, sino en la conversión: se exportó a ONNX con cuantización dinámica int8 y se verificó que los tensores no cuantizados (sesgos de layer norm, convolución posicional, proyecciones y capas feed-forward de las 24 capas del encoder) coinciden bit a bit con el checkpoint de SpideyDLK. El modelo produce un frame de salida cada 320 muestras, es decir, 20 ms a 16 kHz, con normalización de entrada activada (`do_normalize=true`). No se ha reentrenado ni ajustado ningún peso.

## Capacidades

- Alineamiento forzado de audio y transcripción: genera logits CTC por frame que permiten derivar tiempos de palabra y de carácter.
- Reconocimiento de voz en cingalés a nivel de logits CTC (aunque el uso previsto es el alineamiento, no la transcripción autónoma).
- Ejecución en CPU y en navegador mediante onnxruntime, sin dependencia de GPU.
- Entrada de audio mono a 16 kHz en formato float32 con forma `[batch, samples]`.
- Salida de logits float32 con forma `[batch, frames, 80]`.
- No soporta tool calling, function calling, agentes, visión ni audio más allá del procesamiento de voz.
- No se documentan capacidades multilingües más allá del cingalés.

## Casos de uso

- Subtitulado automático con tiempos precisos: se transcribe el audio con un ASR general y se pasa el texto junto al audio por este alineador para obtener marcas temporales por palabra, aptas para generar ficheros SRT o VTT.
- Anotación lingüística de corpus de cingalés: investigadores que necesitan segmentar grabaciones a nivel de palabra o fonema pueden usar el modelo para alinear transcripciones ya revisadas manualmente.
- Karaoke o resaltado sincronizado en aplicaciones web: al ejecutarse en navegador con onnxruntime, permite resaltar la palabra en curso durante la reproducción de audio sin enviar datos a un servidor.
- Herramientas de aprendizaje de idiomas: ejercicios de pronunciación donde se compara el audio del estudiante con una transcripción de referencia y se marcan desviaciones temporales.
- Pipelines de accesibilidad: generación de subtítulos sincronizados para vídeo en cingalés en entornos con recursos limitados, usando CPU en lugar de GPU.
- Procesamiento por lotes en servidores sin GPU: la cuantización int8 y el tamaño de 0,3 GB permiten desplegar el alineador en contenedores ligeros o en dispositivos de borde.
- Verificación de calidad de transcripciones: comparar la alineación obtenida con la esperada para detectar segmentos donde la transcripción y el audio no concuerdan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en su uso previsto; el modelo está pensado para CPU. En GPU, el fichero int8 de 317 MB requeriría aproximadamente 0,3-0,5 GB de memoria, aunque no se documentan pruebas en GPU.
- GPU recomendadas: no disponibles; el artefacto está orientado a CPU y navegador.
- Cabe en cualquier equipo de consumo: el tamaño del fichero (0,3 GB) y la cuantización int8 permiten ejecutarlo en portátiles y dispositivos de gama baja.
- Opciones de despliegue: onnxruntime (CPU y web), con posibilidad de integración en aplicaciones JavaScript mediante el runtime web de ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `usermmg/xsr-ctc-aligner-onnx` | ~300 M | no disponible | Apache-2.0 | ONNX int8 | Alineador forzado en cingalés, CPU/navegador |
| `SpideyDLK/wav2vec2-large-xls-r-300m-sinhala-original-split-part4-epoch30-final` | ~300 M | no disponible | Apache-2.0 | PyTorch (safetensors/bin) | Checkpoint original del que deriva este artefacto |
| `facebook/wav2vec2-xls-r-300m` | ~300 M | no disponible | Apache-2.0 | PyTorch | Modelo multilingüe base, sin ajuste específico para cingalés |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un servicio de transcripción autónomo: su uso previsto es alinear una transcripción ya conocida; usarlo como ASR directo puede dar resultados pobres.
- Solo cubre cingalés; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y de alineaciones incorrectas en audio con ruido, solapamiento de hablantes o transcripciones erróneas.
- La cuantización int8 puede introducir pequeñas diferencias numéricas frente al checkpoint original en los tensores cuantizados, aunque los no cuantizados se verificaron bit a bit.
- No se documentan sesgos específicos del corpus de entrenamiento; al ser un modelo de ASR, puede heredar sesgos de acento, género o registro del dataset original.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda mantener la atribución a SpideyDLK y a `facebook/wav2vec2-xls-r-300m`.
- No hay métricas publicadas de latencia, throughput ni precisión de alineación, lo que dificulta estimar su comportamiento en producción sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usermmg/xsr-ctc-aligner-onnx
- Checkpoint original de SpideyDLK: https://huggingface.co/SpideyDLK/wav2vec2-large-xls-r-300m-sinhala-original-split-part4-epoch30-final
- Modelo base de Facebook: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Repositorio de onnxruntime: https://github.com/microsoft/onnxruntime
