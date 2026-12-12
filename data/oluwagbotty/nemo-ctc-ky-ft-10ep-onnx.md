# oluwagbotty/nemo-ctc-ky-ft-10ep-onnx

## Resumen

`oluwagbotty/nemo-ctc-ky-ft-10ep-onnx` es la exportación a ONNX de un modelo de reconocimiento automático del habla (ASR) basado en arquitectura CTC de NVIDIA NeMo, afinado para kinyarwanda (`rw`). Lo publica el usuario `oluwagbotty` y su interés principal es práctico: condensa en un único grafo ONNX todo el pipeline de NeMo (front-end de audio, encoder y decoder), de modo que el dispositivo de destino solo necesita `onnxruntime` para ejecutar la inferencia desde audio PCM mono de 16 kHz hasta log-probabilidades por token.

El modelo resuelve el problema de desplegar un ASR de NeMo en entornos sin la pila completa de NVIDIA NeMo (aplicaciones móviles, dispositivos con CPU, servicios ligeros). El repositorio incluye además una variante cuantizada a int8 con cuantización dinámica, que reduce el tamaño de 509 MB a 196 MB manteniendo un WER prácticamente idéntico (37,2 frente a 37,0 en el conjunto de prueba estratificado de 200 grabaciones).

La relevancia es doble: por un lado, aporta ASR para una lengua de bajos recursos como el kinyarwanda; por otro, el trabajo se apoya en el CDLI Non-Standard Speech Dataset (UCL, 2025), centrado en habla no estándar (repeticiones, bloqueos, prolongaciones), un dominio poco cubierto por los ASR comerciales. El contexto es de 16 kHz mono y la salida es CTC codiciosa, sin LM externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC de NVIDIA NeMo (front-end de audio + encoder + decoder) exportada como un unico grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de longitud variable, `[1, samples]`) |
| Tipos de cuantizacion | fp32 (`model.onnx`, 509 MB) e int8 con cuantizacion dinamica (`model.int8.onnx`, 196 MB) |
| Idiomas soportados | kinyarwanda (`rw`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`; `model.int8.onnx` en un unico fichero) |

## Arquitectura y entrenamiento

El modelo base es `oluwagbotty/nemo-ctc-ky-ft-10ep`, un CTC de NeMo afinado durante 10 épocas sobre el dataset CDLI de habla no estándar en kinyarwanda. La exportación ONNX integra el front-end de audio (extracción de features), el encoder y el decoder en un solo grafo, con entradas `audio` (float32, `[1, samples]`) y `length` (int64, `[1]`) y salidas `log_probs` (`[1, frames, tokens + blank]`) y `frames`. La decodificación es codiciosa: mejor token por frame, fusión de repeticiones y eliminación de blancos. El token `▁` marca inicio de palabra y el blank va al final, según `labels.json`.

El entrenamiento se realizó sobre grabaciones recogidas en Ruanda en 2026, en interiores con bajo ruido, mediante una app de tableta, a partir de indicaciones con imágenes (descripciones libres) y de texto (frases leídas). El dataset de origen, `cdli/rwandan_kinyarwanda_nonstandard_speech_v1.0`, está bajo acceso restringido y no se distribuye con el modelo. No se detalla en la información disponible el número de tokens de audio, la composición exacta del corpus ni si se aplicó RLHF/DPO (poco habitual en ASR CTC). La innovación técnica destacable es la exportación completa a ONNX con verificación de equivalencia: el grafo ONNX produce el mismo texto codicioso que NeMo en 50 de 50 grabaciones de prueba, con una diferencia máxima de log-probabilidad de 0,0045.

## Capacidades

- Reconocimiento automático del habla (ASR) en kinyarwanda a partir de audio PCM mono de 16 kHz en float32.
- Salida de log-probabilidades por frame y por token, apta para decodificación codiciosa o para decodificación con LM externo si se implementa aparte.
- Ejecución con solo `onnxruntime`, sin dependencia de NeMo ni de PyTorch en el dispositivo.
- Variante int8 con cuantización dinámica de las multiplicaciones matriciales (las convoluciones permanecen en 32 bits), ejecutable en cualquier build de CPU de onnxruntime.
- Manejo de habla no estándar (repeticiones de tartamudeo transcritas de forma literal en los targets), aunque con las limitaciones descritas más abajo.
- No soporta tool calling, function calling, agentes, visión, audio de salida ni modo de razonamiento: es un ASR CTC puro.

## Casos de uso

- Transcripción en dispositivos sin GPU: al necesitar solo `onnxruntime`, el modelo se puede integrar en apps móviles o de escritorio que transcriban audio de 16 kHz sin empaquetar NeMo ni PyTorch.
- Servicio ligero de subtitulado para kinyarwanda: un endpoint HTTP que reciba audio PCM mono y devuelva texto mediante decodificación codiciosa, útil para contenidos en esta lengua de bajos recursos.
- Procesamiento por lotes de grabaciones del CDLI: transcripción de corpus de habla no estándar para investigación lingüística, con la advertencia de revisión humana antes de cualquier uso.
- Prototipado de ASR en CPU con la variante int8: 196 MB en un único fichero facilitan el despliegue en contenedores pequeños y entornos con memoria limitada.
- Pipelines de evaluación de ASR: el grafo ONNX sirve como referencia reproducible (mismo texto que NeMo en 50 de 50 grabaciones) para comparar decodificadores o cuantizaciones.
- Integración en aplicaciones de accesibilidad en kinyarwanda: transcripción de descripciones de imágenes y frases leídas, con visualización del texto al hablante antes de actuar sobre él.
- Base para experimentos de decodificación con LM: las log-probabilidades por frame permiten acoplar un modelo de lenguaje externo en kinyarwanda para reducir el WER.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 grabaciones de prueba estratificadas (WER estilo CDLI y CER simple):

| Modelo | WER / CER |
|---|---|
| `model.onnx` (fp32) | 37,0 / 11,6 |
| `model.int8.onnx` | 37,2 / 11,6 |

La diferencia de WER entre int8 y fp32 es de +0,2 (intervalo del 95 %: -0,7 a +1,1, con remuestreo de hablantes), por lo que no se observa una pérdida clara. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo ASR. No se dispone de datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU con onnxruntime y no requiere GPU.
- GPU recomendadas: no aplica; cualquier GPU compatible con onnxruntime puede ejecutarlo, pero no se documentan requisitos.
- Cabe en GPU de consumo: sí, en principio cualquier GPU de consumo con onnxruntime, dado el tamaño (509 MB fp32, 196 MB int8), aunque no hay cifras verificadas.
- Opciones de despliegue: onnxruntime (CPU o GPU) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo ASR CTC.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: mantener `model.onnx.data` junto a `model.onnx`; la variante int8 solo necesita `labels.json` al lado.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos ASR en kinyarwanda en la información proporcionada. Como referencia cualitativa, se puede comparar con el modelo base del que deriva:

| Modelo | Formato | Tamano | Licencia | Dependencias de ejecucion |
|---|---|---|---|---|
| `nemo-ctc-ky-ft-10ep-onnx` (fp32) | ONNX | 509 MB | CC BY 4.0 | onnxruntime |
| `nemo-ctc-ky-ft-10ep-onnx` (int8) | ONNX | 196 MB | CC BY 4.0 | onnxruntime |
| `oluwagbotty/nemo-ctc-ky-ft-10ep` (base) | NeMo | no disponible | no disponible en la informacion | NeMo, PyTorch |

No se conocen modelos comparables de ASR CTC para kinyarwanda con datos públicos en esta información; se indica "no disponible" para el resto de la comparativa.

## Limitaciones y advertencias

- Pocos hablantes y condiciones estrechas: 9 hablantes de prueba, mayoritariamente hombres jóvenes, grabaciones en interiores silenciosos, habla leída y descrita por imágenes, no conversacional. El rendimiento en niños, otras discapacidades, entornos ruidosos, audio telefónico o habla con cambio de código es desconocido.
- Targets literales: las repeticiones de tartamudeo se escriben en las transcripciones y los modelos entrenados con ellas pueden escribirlas o no; los bloqueos y prolongaciones no son visibles en el texto.
- Las frases leídas son más fáciles: las oraciones de los prompts de texto también aparecen en las transcripciones de entrenamiento, por lo que los resultados con prompts de imagen son la mejor guía para habla abierta.
- No usar para decisiones sobre personas: no sirve para diagnosticar ni evaluar condiciones del habla, identificar hablantes ni para decisiones clínicas, legales o policiales. Los términos del CDLI prohíben reidentificar hablantes y construir voces que imiten a una persona.
- Riesgo de alucinación y errores de transcripción: un texto erróneo puede cambiar el significado de lo que dijo una persona; debe mostrarse al hablante antes de actuar sobre él.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero los términos del dataset CDLI añaden restricciones sobre reidentificación y clonación de voz que deben respetarse.
- El dataset de entrenamiento es de acceso restringido y no se distribuye con el modelo; la reproducibilidad completa del entrenamiento no es posible desde este repositorio.
- Sin datos publicados de latencia, throughput ni comportamiento con audios largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oluwagbotty/nemo-ctc-ky-ft-10ep-onnx
- Modelo base: https://huggingface.co/oluwagbotty/nemo-ctc-ky-ft-10ep
- Dataset CDLI (acceso restringido): https://huggingface.co/datasets/cdli/rwandan_kinyarwanda_nonstandard_speech_v1.0
- Script de exportación citado: `src/export_nemo_onnx.py` del repositorio del proyecto (no se proporciona URL)
- Script de cuantización citado: `src/quantize_onnx.py` del repositorio del proyecto (no se proporciona URL)
