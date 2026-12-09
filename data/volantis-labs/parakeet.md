# volantis-labs/parakeet

## Resumen

Parakeet TDT 0.6B v3 ternary es una redistribución del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, publicada por volantis-labs con los pesos del encoder cuantizados a ternario (2 bits) y empaquetados en dos formatos listos para producción: Core ML (para Apple Silicon) y ONNX (multiplataforma). El objetivo es ejecutar un ASR de calidad cercana al estado del arte en hardware de consumo, sin GPU dedicada ni servidores de inferencia.

El modelo original emplea una arquitectura Token-and-Duration Transducer (TDT), que combina un encoder de audio con un predictor de tokens y un decodificador conjunto que predice simultáneamente el token y su duración, lo que reduce el número de pasos de decodificación frente a un RNN-T clásico. La variante ternaria comprime el encoder a matrices de 2 bits (MatMulNBits en ONNX), reduciendo el peso del encoder a unos 209 MB en Core ML y 190 MB en ONNX.

La relevancia de esta ficha es práctica: permite transcribir audio en tiempo real o por lotes en un Mac o en un servidor CPU con un rendimiento medido de aproximadamente 126 veces tiempo real en un Apple M3 Max, con una tasa de error de palabra del 22,49 % sobre un subconjunto de 62,9 minutos del corpus de reuniones AMI. Es una opción interesante para transcripción local, privacidad de datos y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT); encoder, decoder, joiner y preprocesador; encoder con pesos ternarios (2 bits) |
| Parametros totales | 0,6 mil millones (modelo base Parakeet TDT 0.6B v3); pesos del encoder cuantizados a 2 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; procesa audio por ventanas, sin contexto de texto definido en la informacion) |
| Tipos de cuantizacion | Ternaria (2 bits) en el encoder; decoder y joiner en precision superior (el joint devuelve logits float32 en Core ML) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base NVIDIA Parakeet TDT 0.6B v3 es multilingue, pero la model card no lo detalla) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (.mlmodelc compilado) y ONNX (.onnx); incluye tokens.txt, config.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA: un preprocesador que convierte la forma de onda en características mel, un encoder que extrae representaciones acústicas, un predictor (decoder) que modela la secuencia de tokens y un joiner que combina ambas representaciones para emitir token y duración en cada paso. La innovación de TDT es precisamente predecir la duración junto con el token, lo que reduce la latencia de decodificación frente a RNN-T y CTC.

La contribución de volantis-labs no es el entrenamiento desde cero, sino la cuantización ternaria de los pesos del encoder y el empaquetado en Core ML y ONNX, con verificación de integridad mediante SHA256SUMS. La model card atribuye los pesos originales a NVIDIA y a "Moondream, Parakeet Redux ternary weights", y no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Esa información no está disponible en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en audio, con salida de transcripción token a token.
- Detección de actividad de voz (VAD) incluida como modelo ONNX independiente (`vad.onnx`).
- Decodificación con predicción de duración (TDT), orientada a baja latencia.
- Ejecución en Apple Silicon mediante Core ML (macOS 15 o posterior) y en CPU/GPU multiplataforma mediante ONNX Runtime.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking; es un modelo exclusivamente de voz a texto.
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio de reuniones (el benchmark usa el corpus AMI) y permite generar actas sin enviar audio a la nube, lo que encaja con requisitos de privacidad.
- Subtitulado y transcripción en tiempo real en macOS: con Core ML y un rendimiento de ~126x tiempo real en M3 Max, se puede transcribir audio en vivo con margen sobrado para el seguimiento.
- Procesamiento por lotes de archivos de audio en servidores CPU: el encoder ONNX de 190 MB y el uso de MatMulNBits permiten desplegar transcripción masiva sin GPU.
- Aplicaciones de notas de voz en el borde: integrable en apps de escritorio o móviles con ONNX Runtime, manteniendo el audio en el dispositivo.
- Preprocesado de pipelines de datos: transcripción de grandes volúmenes de audio para alimentar sistemas de búsqueda, análisis o anotación, usando el VAD incluido para segmentar.
- Accesibilidad: generación de subtítulos para vídeos y material educativo en equipos de consumo, sin depender de servicios externos.
- Investigación en ASR eficiente: base para experimentar con cuantización ternaria y comparar calidad frente al modelo original en distintos corpus.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Word Error Rate (WER) | 22,49 % | Subconjunto de 62,9 minutos del corpus AMI, Core ML en GPU |
| Velocidad | ~126x tiempo real | Apple M3 Max, Core ML en GPU |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al no ser un modelo de lenguaje. Tampoco se aportan cifras comparativas frente al modelo original en float32 u otras cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada: el encoder Core ML pesa ~209 MB y el ONNX ~190 MB; el conjunto completo Core ML ronda los 250 MB y el ONNX unos 280 MB, por lo que cabe holgadamente en memoria unificada o RAM de consumo.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con Core ML y macOS 15 o posterior; en el resto de plataformas, CPU con ONNX Runtime o GPU compatible con ONNX Runtime (CUDA, DirectML).
- Cabe en GPU de consumo: sí, el modelo completo ocupa menos de 0,5 GB, por lo que cualquier GPU con 2 GB o más de VRAM es suficiente.
- Opciones de despliegue: Core ML (macOS), ONNX Runtime (multiplataforma), con modelos separados de preprocesador, encoder, decoder, joiner y VAD.
- Latencia y throughput: ~126x tiempo real en Apple M3 Max con Core ML en GPU; no se han publicado cifras para ONNX en CPU ni en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (AMI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ternary (este) | 0,6 B (encoder 2 bits) | No disponible | 22,49 % | CC BY 4.0 | Core ML y ONNX |
| Parakeet TDT 0.6B v3 (NVIDIA, original) | 0,6 B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Pesos originales en NVIDIA |
| Whisper large-v3 (referencia de la categoría) | ~1,55 B | 30 s de audio por ventana | No disponible en esta ficha | MIT (habitual) | Múltiples formatos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos del modelo original y de Whisper deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- El WER del 22,49 % sobre AMI es relativamente alto para ASR de producción; conviene validar en el dominio concreto antes de desplegar.
- La cuantización ternaria del encoder puede degradar la precisión frente al modelo original en float32; no se aportan métricas comparativas.
- No se documentan los idiomas soportados ni el comportamiento fuera del inglés; el uso multilingüe no está garantizado por esta ficha.
- La licencia CC BY 4.0 permite uso comercial con atribución a NVIDIA y a los autores de la redistribución; es obligatorio conservar la atribución.
- Core ML requiere macOS 15 o posterior; el soporte en versiones anteriores no está garantizado.
- No se detallan sesgos, riesgos de alucinación ni limitaciones de contexto; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- El repositorio tiene pocas descargas (68) y ningún "like", por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/volantis-labs/parakeet
- Modelo base NVIDIA: parakeet-tdt-0.6b-v3 (referenciado en la model card; enlace directo no disponible en la información proporcionada)
- Corpus AMI: no disponible en la información proporcionada
