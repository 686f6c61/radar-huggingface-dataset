# slipwave/parakeet-ultra-onnx

## Resumen

Parakeet Ultra ONNX es la conversión al formato ONNX del modelo de reconocimiento automático del habla moondream/parakeet-ultra, publicada por Slipwave Group LLC para su aplicación de dictado local Speakey. El modelo original es una especialización post-entrenada de NVIDIA parakeet-tdt-0.6b-v3, del que hereda arquitectura, tokenizador y cobertura de 25 idiomas. Esta conversión no altera el grafo de inferencia respecto a la conversión de referencia de istupakov: solo sustituye los pesos por los de Ultra.

La relevancia de esta ficha está en que ofrece un modelo ASR de aproximadamente 0,6 mil millones de parámetros con arquitectura TDT (Token-and-Duration Transducer), pensado para ejecución local en CPU o GPU sin dependencia de servicios en la nube. El repositorio ocupa 2,5 GB y distribuye los pesos en tres ficheros ONNX más el vocabulario, con licencia CC-BY-4.0.

Al tratarse de una conversión comunitaria, no es un lanzamiento oficial de Moondream ni de NVIDIA. La model card documenta con precisión el proceso de conversión, las comprobaciones de fidelidad frente a Transformers y la reproducibilidad de los artefactos, lo que facilita su auditoría antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer); encoder con 48 convoluciones depthwise y decoder con LSTM |
| Parametros totales | aproximadamente 0,6 mil millones (heredados de parakeet-tdt-0.6b-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX en float; no se documentan variantes cuantizadas) |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.onnx + encoder-model.onnx.data, decoder_joint-model.onnx, vocab.txt) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA parakeet-tdt-0.6b-v3: un encoder convolucional con 48 capas depthwise y un decoder conjoint que combina una LSTM con una cabeza de predicción de duración de tokens. Esta variante TDT predice simultáneamente el token y su duración, lo que reduce el número de pasos de decodificación frente a un transducer clásico y mejora el throughput en inferencia. El tokenizador es el tokenizer.json de la v3 de NVIDIA, sin modificaciones.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se recogen en la información proporcionada; la model card remite a la ficha de Moondream para benchmarks y datos del modelo original. Lo que sí documenta esta conversión es el proceso técnico: un script de mapeo de pesos por coincidencia exacta de contenido y un script de construcción que escribe los pesos de Ultra en los grafos de la v3. El export pliega batch norm en las 48 convoluciones depthwise y recalcula los sesgos de la LSTM del decoder; las 6 tensores vad_head de Ultra se descartan, por lo que esta conversión no ofrece salida de detección de actividad de voz.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 idiomas europeos.
- Decodificación TDT con predicción conjunta de token y duración, orientada a eficiencia en inferencia.
- Compatible con el layout ONNX de istupakov/parakeet-tdt-0.6b-v3-onnx: un programa que carga esa conversión puede cargar esta del mismo modo.
- Idiomas cubiertos: inglés, alemán, francés, español, italiano, portugués, ruso, ucraniano, croata, esloveno, letón, lituano, estonio, finés, sueco, danés, neerlandés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, griego y maltés.
- No dispone de salida de detección de actividad de voz (vad_head eliminado en la conversión).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo).

## Casos de uso

- Dictado local en escritorio: integración en aplicaciones tipo Speakey para transcribir voz a texto en el propio equipo, sin enviar audio a servidores externos; el formato ONNX permite ejecución con ONNX Runtime en CPU.
- Subtitulado de reuniones y videollamadas: transcripción en tiempo real o diferida de audio en varios idiomas europeos, aprovechando la cobertura de 25 lenguas para equipos multinacionales.
- Accesibilidad: conversión de voz a texto para personas con movilidad reducida o dificultades de escritura, con despliegue en hardware de consumo.
- Procesamiento por lotes de archivos de audio: transcripción de archivos de audio en pipelines ETL o de archivística, usando el modelo como etapa ASR dentro de un flujo ONNX Runtime.
- Transcripción de contenido multimedia: generación de transcripciones para podcasts, vídeos o clases grabadas en cualquiera de los 25 idiomas soportados.
- Investigación en ASR: base para experimentos de ajuste fino o evaluación de modelos TDT en entornos con recursos limitados, dado que los pesos están en un formato portable y la conversión es reproducible.
- Integración en aplicaciones de notas de voz: transcripción embebida en apps móviles o de escritorio que requieran privacidad y funcionamiento sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha de moondream/parakeet-ultra para los benchmarks del modelo original, pero no incluye cifras propias. La única métrica de validación documentada es la fidelidad de la conversión: sobre 45 clips públicos (15 de LibriSpeech, 15 de VoxPopuli y 15 de FLEURS), los pesos originales de Ultra en Transformers 5.24.0 y esta conversión producen identificadores de token idénticos en los 45 clips (1.893 tokens). Como control, la misma comprobación contra la conversión v3 solo coincide en 26 de 45 clips.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,5 GB y el encoder en float ocupa aproximadamente 2,4 GB, por lo que se requiere al menos ese orden de memoria para cargar los pesos sin cuantizar.
- GPU recomendadas: no especificadas en la información proporcionada. Por tamaño, un modelo de ~0,6 B de parámetros cabe en GPUs de consumo como RTX 3060/4060 o superiores, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se documenta latencia ni throughput.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); compatible con programas que ya cargan istupakov/parakeet-tdt-0.6b-v3-onnx. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| slipwave/parakeet-ultra-onnx | ~0,6 B | no disponible | 25 | CC-BY-4.0 | ONNX | Conversión comunitaria; sin vad_head |
| moondream/parakeet-ultra | ~0,6 B | no disponible | 25 | CC-BY-4.0 | safetensors | Modelo original; benchmarks en su ficha |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | 25 | CC-BY-4.0 | safetensors | Modelo base de NVIDIA |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6 B | no disponible | 25 | CC-BY-4.0 | ONNX | Conversión de referencia del layout |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única diferencia documentada es la fidelidad de conversión y la ausencia de la cabeza VAD en esta versión.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Moondream ni de NVIDIA; es una conversión comunitaria de Slipwave Group LLC.
- La cabeza de detección de actividad de voz (vad_head) se ha eliminado, por lo que no hay salida VAD.
- La fidelidad se ha validado contra Transformers como referencia, no contra el runtime Photon documentado por Moondream; puede haber diferencias en otros entornos de ejecución.
- No se documentan sesgos conocidos del modelo; al heredar los pesos de parakeet-tdt-0.6b-v3, arrastra los sesgos de su dataset de entrenamiento, no detallado en esta información.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidosos o silenciosos; no se documenta mitigación específica.
- Cobertura limitada a 25 idiomas europeos; no se documentan otros idiomas.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Moondream, NVIDIA y los autores de la conversión; es necesario conservar la atribución indicada en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta planificar el despliegue sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/slipwave/parakeet-ultra-onnx
- Modelo original: https://huggingface.co/moondream/parakeet-ultra
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Aplicación Speakey: https://speakey.io
