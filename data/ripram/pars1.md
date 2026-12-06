# ripram/pars1

## Resumen

pars1 es un modelo de reconocimiento automatico del habla (ASR) obtenido por ajuste fino de openai/whisper-tiny, publicado por el usuario ripram en Hugging Face. El modelo parte de la arquitectura Whisper de OpenAI, un transformer encoder-decoder disenado originalmente para transcripcion multilingue, y ha sido reentrenado especificamente para transcribir audio en farsi (persa). El ajuste se ha realizado en modo decoder_only, es decir, congelando o prescindiendo del encoder y entrenando unicamente el decodificador sobre el dominio general.

El modelo cuenta con 37.760.640 parametros totales, lo que lo situa en la gama ultraligera de modelos ASR, y el repositorio ocupa aproximadamente 0,2 GB. Su licencia es MIT, lo que permite uso comercial sin restricciones significativas. La relevancia de este modelo es limitada: se trata de un ajuste fino de un modelo tiny con un rendimiento declarado muy deficiente (WER del 94 % y CER del 64,85 % en evaluacion final), por lo que no es adecuado para produccion.

A pesar de su bajo rendimiento reportado, el modelo puede resultar de interes como ejemplo de pipeline de ajuste fino de Whisper para un idioma de bajos recursos como el farsi, o como punto de partida para experimentos de investigacion sobre ASR en dicho idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), ajuste fino decoder_only |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper tiny trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | farsi (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en openai/whisper-tiny, un transformer encoder-decoder con aproximadamente 39 millones de parametros en su version original. En este ajuste fino se ha aplicado un regimen decoder_only, lo que implica que el entrenamiento se ha centrado en el decodificador, manteniendo el encoder en su estado original o sin actualizacion efectiva. El entrenamiento se realizo durante 3 epocas con un learning rate de 1e-05, batch size de 4, acumulacion de gradientes de 1 y el optimizador adamw_torch_fused. Se activo aumento de datos de audio (audio augmentation) y no se empleo QLoRA de 4 bits.

No se especifica en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (habitualmente ausentes en tareas ASR). Tampoco se detalla ninguna innovacion tecnica adicional mas alla del propio ajuste fino supervisado con perdida de entropia cruzada sobre transcripciones.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en farsi, usando el pipeline de transformers o las clases WhisperProcessor y WhisperForConditionalGeneration.
- Procesamiento de audio de dominio general segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al farsi (fa); no se declaran otros idiomas.
- No se documentan capacidades de vision, audio generativo ni modos especiales de razonamiento (thinking).

## Casos de uso

- Experimentacion academica en ASR para farsi: el modelo sirve como base para estudiar el comportamiento de Whisper tiny en un idioma de bajos recursos y comparar estrategias de ajuste fino (decoder_only frente a ajuste completo).
- Prototipado de pipelines de transcripcion: permite montar rapidamente un flujo de prueba con transformers para validar integraciones de audio a texto antes de invertir en modelos mayores.
- Generacion de datos sinteticos de entrenamiento: dado su caracter ligero, puede emplearse para producir transcripciones aproximadas que luego se filtren o corrijan manualmente.
- Docencia y demostraciones: su tamano reducido (0,2 GB) permite ejecutarlo en entornos con recursos muy limitados para ilustrar el funcionamiento interno de Whisper.
- Pruebas de infraestructura de inferencia: util para validar despliegues de modelos ASR en CPUs o GPUs modestas sin coste elevado.
- Investigacion sobre metricas de error: con un WER del 94 %, es un caso de estudio util para analizar modos de fallo en ASR de bajos recursos.
- No se recomienda su uso en atencion al cliente, subtitulado, transcripcion de reuniones ni ningun escenario de produccion que requiera precision, dado su elevado error.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER (Word Error Rate) en evaluacion final | 94,0 % |
| CER (Character Error Rate) en evaluacion final | 64,85 % |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (37,7 M de parametros); en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: transformers (pipeline de ASR), potencialmente llama.cpp u Ollama no aplican directamente por ser un modelo Whisper; se puede servir con frameworks de inferencia compatibles con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | Licencia | Rendimiento ASR |
|---|---|---|---|---|---|
| ripram/pars1 | 37,7 M | ventanas de 30 s (Whisper tiny) | farsi | MIT | WER 94 %, CER 64,85 % |
| openai/whisper-tiny | ~39 M | ventanas de 30 s | multilingue | MIT | no disponible en esta ficha |
| openai/whisper-base | ~74 M | ventanas de 30 s | multilingue | MIT | no disponible en esta ficha |
| openai/whisper-small | ~244 M | ventanas de 30 s | multilingue | MIT | no disponible en esta ficha |

La comparativa se limita a la familia Whisper por ser el modelo base; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy deficiente: un WER del 94 % implica que la mayoria de palabras transcritas son incorrectas; no es apto para produccion.
- Riesgo elevado de alucinacion y de transcripciones erroneas, especialmente en audio con ruido, acentos o vocabulario tecnico.
- Idiomas: solo se declara farsi; no se garantiza ningun comportamiento en otros idiomas.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre un dataset no especificado pueden existir sesgos de dominio o de hablantes.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el bajo rendimiento hace inviable su explotacion comercial sin un reentrenamiento sustancial.
- Al ser un ajuste decoder_only, el encoder puede no estar adaptado al farsi, lo que limita la calidad de las representaciones acusticas.
- No se publican datos sobre el dataset de entrenamiento ni sobre la composicion del corpus, lo que dificulta evaluar su cobertura y generalizacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ripram/pars1
- Modelo base: https://huggingface.co/openai/whisper-tiny
