# Xylolabs/distil-small.en-QC

## Resumen

`Xylolabs/distil-small.en-QC` es una distribucion cuantizada en formato ONNX Runtime QNN del modelo de reconocimiento automatico del habla `distil-whisper/distil-small.en`, preparada para ejecutarse sobre la NPU Hexagon de Qualcomm (HTP v68). El modelo original es una version destilada de Whisper small, orientada exclusivamente al ingles, con un encoder de 12 capas y un decoder de 4 capas que procesa ventanas de mel de 30 segundos.

La relevancia de esta ficha radica en que traslada un ASR de calidad razonable a hardware de borde (edge) de Qualcomm, como la plataforma DragonWing QCS6490, mediante binarios de contexto QNN en precision W8A16. El paquete pesa 253,8 MB y alcanza 1006,8 ms de codificacion y 45,12 tokens por segundo en decodificacion, con un factor de tiempo real de 0,1883, lo que permite transcripcion por debajo del tiempo real en un dispositivo empotrado.

Es un proyecto comunitario independiente, no afiliado a Qualcomm, publicado bajo licencia MIT y con cero descargas y cero likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder-decoder transformer), encoder de 12 capas y decoder de 4 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de mel de 30 s (no es contexto de texto) |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) sobre QNN |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binarios de contexto QNN para ONNX Runtime QNN (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo base es `distil-whisper/distil-small.en`, una destilacion de Whisper small que reduce el encoder a 12 capas y el decoder a 4 capas manteniendo el esquema clasico encoder-decoder con atencion. La model card no aporta detalles sobre el dataset de destilacion, el numero de tokens de entrenamiento ni si hubo etapas de ajuste con RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui.

La aportacion de esta version es la conversion a binarios de contexto QNN con cuantizacion W8A16 para el Hexagon Tensor Processor v68 en modo `burst`. La model card reporta paridad numerica frente a la referencia, pero no detalla el metodo exacto de cuantizacion ni el procedimiento de calibracion. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio de hasta 30 segundos por ventana.
- Transcripcion de voz a texto con marcas temporales segun el pipeline estandar de Whisper (no confirmado en la model card).
- Ejecucion en NPU Hexagon mediante `onnxruntime-qnn`, con fallback potencial a CPU segun el runtime.
- Procesamiento por lotes de ventanas de 30 s concatenadas para audio mas largo (comportamiento estandar de Whisper, no verificado en la ficha).
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes, vision ni audio mas alla de ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion en dispositivos de borde con NPU Qualcomm: el modelo cabe en 253,8 MB y corre con factor de tiempo real 0,1883 en QCS6490, adecuado para grabadoras, wearables o terminales industriales sin conexion a la nube.
- Subtitulado offline en ingles para contenido grabado: la ventana de 30 s y la decodificacion a 45,12 tokens/s permiten generar subtitulos en tiempo casi real en hardware empotrado.
- Dictado por voz en aplicaciones moviles o de escritorio: al ser un modelo pequeno y cuantizado, puede integrarse en apps que requieran privacidad, sin enviar audio a servidores externos.
- Transcripcion de reuniones o notas de voz en ingles: el procesamiento por ventanas de 30 s permite encadenar segmentos para audio largo con latencia baja.
- Pipelines de accesibilidad en kioscos o paneles interactivos: reconocimiento de comandos de voz en ingles con baja huella de memoria.
- Evaluacion de despliegues QNN en prototipos de IA en el borde: util como referencia para medir latencia y paridad de cuantizacion W8A16 en Hexagon HTP v68 antes de portar modelos mayores.

## Benchmarks y rendimiento

Datos reportados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder + Decoder (30 s) | QCS6490 DragonWing | W8A16 | 253,8 MB | 1006,8 ms enc / 45,12 tokens por segundo dec | factor de tiempo real 0,1883 |

No se han publicado resultados de benchmarks estandar (WER en LibriSpeech, Common Voice, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 254 MB para los binarios QNN, mas overhead del runtime ONNX Runtime QNN y buffers de audio.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 (Qualcomm QCS6490 DragonWing) segun la model card; no se documenta soporte en GPU NVIDIA, AMD ni Apple.
- Compatibilidad con GPU de consumo: no se documenta; el artefacto esta orientado a NPU Qualcomm, no a RTX 4090 ni similares.
- Opciones de despliegue: ONNX Runtime con el proveedor `onnxruntime-qnn` (instalacion via `pip install onnxruntime onnxruntime-qnn numpy soundfile tokenizers huggingface-hub`), con script `run_whisper_qc.py` incluido en el repositorio.
- Latencia y throughput: 1006,8 ms de encoder y 45,12 tokens/s de decoder en QCS6490 en modo `burst`, factor de tiempo real 0,1883.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/distil-small.en-QC | no disponible (binario 253,8 MB) | 30 s mel | RTF 0,1883 en QCS6490, 45,12 tok/s dec | MIT | Hugging Face, 0 descargas |
| distil-whisper/distil-small.en | no disponible | 30 s mel | no disponible en esta ficha | MIT | Hugging Face (modelo base) |
| Whisper small (openai/whisper-small) | ~244 M | 30 s mel | no disponible en esta ficha | MIT | Hugging Face |
| Whisper tiny (openai/whisper-tiny) | ~39 M | 30 s mel | no disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a datos estructurales; no hay cifras de WER ni latencias comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay deteccion de idioma ni traduccion documentadas.
- Ventana fija de 30 s de mel: audio mas largo requiere segmentacion y concatenacion manual.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios prolongados o dominios no vistos; no se documenta mitigacion.
- La cuantizacion W8A16 puede degradar la precision respecto al modelo en punto flotante; la model card menciona paridad pero no publica WER comparativo.
- Licencia MIT heredada del modelo base; se recomienda revisar el archivo NOTICE incluido en el repositorio.
- Proyecto comunitario sin afiliacion a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Cero descargas y cero likes: no hay evidencia publica de uso en produccion ni validacion independiente.
- Requiere hardware Qualcomm con Hexagon HTP v68 para el maximo rendimiento; en otras plataformas el soporte no esta documentado.
- No se han publicado detalles sobre sesgos demograficos o acusticos del modelo destilado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/distil-small.en-QC
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
- Revision del modelo base citada: https://huggingface.co/distil-whisper/distil-small.en/tree/9e4a67ca4569c30be43a3fe7fba1621e504f0093
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face
