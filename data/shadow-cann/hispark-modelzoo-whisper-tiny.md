# shadow-cann/hispark-modelzoo-whisper-tiny

## Resumen

Whisper-tiny es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por OpenAI, en este caso distribuido como espejo del modelzoo de HiSpark para plataformas HiSilicon. Convierte audio en texto mediante una arquitectura Transformer encoder-decoder con decodificacion autoregresiva. La ficha corresponde al repositorio `shadow-cann/hispark-modelzoo-whisper-tiny`, un espejo del portal de desarrolladores de HiSilicon orientado a despliegue en NPU de HiSpark bajo OpenHarmony.

El modelo tiene 39 millones de parametros y una entrada fijada en 1x80x3000 (espectrograma log-Mel de 80 canales y 3000 frames). Se distribuye en formato `.om` (modelo compilado para NPU, cuantizado A8W8), no en safetensors ni GGUF, lo que lo hace relevante para quienes despliegan ASR ligero en dispositivos con NPU Hi3516CV610 y no para inferencia estandar en GPU.

El repositorio esta etiquetado unicamente con idioma `zh` y la model card indica explicitamente que el modelo es solo para aprendizaje ("该模型仅供学习"), lo que restringe su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 39M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija de audio: 1x80x3000) |
| Tipos de cuantizacion | A8W8 (activaciones 8 bits, pesos 8 bits) en modelo compilado `.om` |
| Idiomas soportados | `zh` (segun tags del repo) |
| Licencia | No disponible en el repo; referencia a licencia MIT de OpenAI Whisper |
| Formato de pesos | `.om` (modelos compilados para NPU); encoder y decoder separados |

## Arquitectura y entrenamiento

El modelo es la variante tiny de Whisper de OpenAI: un Transformer encoder-decoder con atencion estandar y decodificacion autoregresiva de tokens de texto a partir de espectrogramas log-Mel. La model card detalla los costes computacionales por componente: 44.659215 GFLOPs en el encoder y 0.077883826 GFLOPs en el decoder, con una entrada de 1x80x3000.

No se proporcionan datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. El proceso de distribucion en este repositorio es de compilacion para NPU: encoder y decoder por separado, cuantizados A8W8 y compilados para el chip Hi3516CV610 mediante el flujo SVPNNN de HiSpark.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) en chino (`zh`).
- Conversion de audio en espectrograma log-Mel a texto mediante decodificacion autoregresiva.
- Inferencia en NPU HiSilicon (Hi3516CV610) mediante modelos compilados `.om`.
- Ejecucion en Linux bajo el ecosistema HiSpark/OpenHarmony.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento, vision, audio generativo ni otras capacidades multimodales mas alla de ASR.

## Casos de uso

- Reconocimiento de voz en dispositivos embebidos OpenHarmony: el modelo compilado para NPU Hi3516CV610 permite transcribir audio directamente en el dispositivo sin depender de la nube.
- Asistentes de voz de bajo consumo: con 39M de parametros y cuantizacion A8W8, es viable en hardware de recursos limitados para comandos y dictado en chino.
- Subtitulado local de audio en tiempo cercano: la entrada fija de 3000 frames permite procesar segmentos de audio estandarizados de forma determinista en el dispositivo.
- Prototipado y aprendizaje del flujo de compilacion de modelos para NPU: el repositorio sirve como ejemplo de pipeline encoder/decoder separado y cuantizado A8W8 en el modelzoo de HiSpark.
- Integracion en pipelines de transcripcion por lotes en Linux: al ejecutarse en Linux con PyTorch como framework base, puede integrarse en servicios de transcripcion en entornos HiSilicon.
- Evaluacion comparativa de ASR ligero en dispositivos: util como baseline de referencia tiny dentro del ecosistema OpenHarmony frente a despliegues en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo esta orientado a NPU, no a GPU, y se distribuye ya compilado y cuantizado A8W8).
- GPU recomendadas: no aplica; el destino es la NPU integrada en Hi3516CV610.
- Cabe en consumer GPU: el modelo original Whisper-tiny en precision completa es muy pequeno (39M parametros), pero los pesos proporcionados son `.om` especificos de NPU y no se indica compatibilidad con GPU.
- Opciones de despliegue: inferencia via runtime de HiSpark/NPU con los ficheros `.om` (encoder y decoder); el framework base es PyTorch, pero no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Whisper-tiny (este repo, HiSpark) | 39M | Entrada fija 1x80x3000 | No disponible (referencia MIT de OpenAI) | Espejo en HF, formato `.om` para NPU HiSilicon |
| Whisper-tiny (OpenAI) | 39M | Audio 30 s (ventana estandar Whisper) | MIT | Disponible en HF y repos oficiales, pesos en PyTorch/safetensors |
| Whisper-base (OpenAI) | 74M | Audio 30 s | MIT | Disponible en HF y repos oficiales |
| Whisper-small (OpenAI) | 244M | Audio 30 s | MIT | Disponible en HF y repos oficiales |

La diferencia clave frente a las variantes oficiales de Whisper es el formato y la plataforma objetivo: este repositorio entrega modelos compilados A8W8 para NPU Hi3516CV610, mientras que los pesos originales de OpenAI se distribuyen para ejecucion en PyTorch/GPU/CPU.

## Limitaciones y advertencias

- La model card indica explicitamente que el modelo es solo para aprendizaje ("该模型仅供学习"), lo que limita su uso en produccion.
- La licencia del repositorio no esta declarada; solo se enlaza la licencia MIT de OpenAI Whisper como referencia, por lo que las condiciones reales de redistribucion no quedan claras.
- El repositorio esta etiquetado solo con `zh`; el rendimiento en otros idiomas no esta documentado.
- Los pesos son `.om` compilados y cuantizados A8W8 para Hi3516CV610; la cuantizacion puede degradar la precision frente a los pesos originales en 16 o 32 bits.
- No hay benchmarks publicados que respalden el rendimiento en esta plataforma.
- El modelo tiene 0 descargas y 0 likes, con fecha de creacion reciente, por lo que la comunidad de validacion es inexistente.
- El decoder recibe la salida del encoder con un coste computacional minimo (0.078 GFLOPs), pero la entrada fija de 3000 frames limita la flexibilidad ante audios de duracion variable sin segmentacion previa.
- Riesgo de alucinacion propio de los modelos ASR, especialmente con ruido o audio fuera de dominio; no hay datos de evaluacion propios que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-whisper-tiny
- Portal card (mirror): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojuf3b4v000
- Repositorio upstream HiSpark modelzoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/audio/Whisper-tiny
- Licencia de referencia de Whisper (OpenAI): https://github.com/openai/whisper/blob/main/LICENSE
