# samadpls/baari-urdu-turn-detector

## Resumen

baari es un detector de fin de turno (end-of-turn detection) para agentes de voz en urdu. Lo desarrolla samadpls y se distribuye como modelo ONNX de audio-classification. Su funcion es decidir, en cada pausa del hablante, si este ha terminado de hablar (responder ya) o si solo esta haciendo una pausa a mitad de frase (seguir escuchando). "baari" (باری) significa "turno" en urdu.

El modelo parte de Indic Smart Turn tiny, un encoder Whisper-tiny con attention pooling y un clasificador pequeno de unos 8 millones de parametros, y se afina sobre conversaciones telefonicas reales en urdu. Resulta relevante porque los sistemas de turn-taking disenados para ingles rinden mal en urdu: Smart Turn v3.2 obtiene un 63,4 % de balanced accuracy en CPU, mientras que baari alcanza el 77,0 % en int8. Ademas, mantiene la misma interfaz de entrada y salida que Smart Turn, por lo que sustituye a este en Pipecat con una sola linea.

El modelo se publica en dos variantes ONNX (int8 de 8,8 MB y fp32 de 32 MB) mas los pesos PyTorch, con licencia BSD-2-Clause y un tamano de repositorio de 0,1 GB. No es un modelo generativo: es un clasificador binario que consume espectrogramas log-mel de Whisper y devuelve una probabilidad de que el turno haya finalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-tiny con attention pooling y clasificador pequeno (heredada de Indic Smart Turn tiny) |
| Parametros totales | ~8 millones (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 segundos de audio de entrada (espectrograma log-mel de 80 x 800) |
| Tipos de cuantizacion | int8 (por defecto) y fp32 |
| Idiomas soportados | urdu (ur) |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (baari-int8.onnx, baari-fp32.onnx) y PyTorch (baari.pt) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Whisper-tiny (8M parametros) con attention pooling y una cabeza clasificadora pequena. La entrada es `input_features`, un tensor float32 de forma `[batch, 80, 800]` que corresponde al espectrograma log-mel de Whisper de los ultimos 8 segundos de audio a 16 kHz, con relleno de ceros al principio y normalizacion de media cero y varianza unitaria. La salida es `logits`, float32 de forma `[batch, 1]`, que pese al nombre representa la probabilidad de que el hablante haya terminado; por encima de 0,5 se interpreta como "responder ya", igual que en Smart Turn v3.

El punto de partida fue Indic Smart Turn tiny fp32, que solo se distribuia en ONNX; sus pesos se releyeron a PyTorch y un modelo nuevo con esos pesos coincide con el archivo ONNX con un error de 6e-6. El ajuste fino uso 57.182 clips de conversaciones telefonicas del split `train` de IndicVoices en urdu, mezclados con 39.925 clips del split de entrenamiento de Indic Smart Turn (11 lenguas indias adicionales) para preservar el conocimiento previo. En total, 97.107 clips de entrenamiento, de los cuales 17.417 son "inacabados". Las etiquetas las genero un agente LLM que leyo cada transcripcion en orden y marco si el hablante habia terminado al final de cada segmento. Los clips son los ultimos 8 segundos de audio que terminan en el segmento, con los segmentos anteriores del hablante como contexto. El entrenamiento fue de 3 epocas con AdamW, learning rate 2e-5 con warm-up y decaimiento lineal, batch 64 y fp16.

## Capacidades

- Deteccion de fin de turno en conversaciones telefonicas en urdu: clasifica cada pausa como "terminado" o "a mitad de frase".
- Salida probabilistica continua (0 a 1) ademas de la decision binaria con umbral 0,5.
- Entrada de audio mono a 16 kHz, en float o int16; requiere remuestreo previo si el audio original es de 8 kHz (telefonia).
- Compatibilidad directa con Pipecat mediante `LocalSmartTurnAnalyzerV3` y `model_path()`.
- Paquete Python propio (`pip install baari`) con la clase `TurnDetector`, parametros `threads` y `precision`.
- Inferencia en CPU sin GPU, con latencias de 12 a 36 ms por llamada en int8.
- Capacidad multilingue limitada: solo urdu como idioma objetivo, aunque conserva parte del conocimiento de las 11 lenguas indias del modelo base.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Agentes de voz telefonicos en urdu: el modelo decide en cada pausa si el cliente ha terminado de hablar, evitando que el bot interrumpa a mitad de frase; es el escenario principal para el que se entreno, con audio de llamadas reales.
- Integracion en Pipecat: sustituye Smart Turn con una sola linea (`LocalSmartTurnAnalyzerV3(smart_turn_model_path=model_path())`), lo que permite migrar un pipeline de voz existente sin reescribir la logica de turn-taking.
- Atencion al cliente automatizada en urdu: con 12 ms por decision en int8 y 4 hilos, puede evaluar pausas en tiempo real en flujos de IVR o call centers.
- Bots de reservas y soporte por voz: la deteccion precisa de fin de turno reduce las respuestas prematuras y mejora la naturalidad de la conversacion multi-turno.
- Despliegue en servidores de CPU sin GPU: el modelo int8 de 8,8 MB cabe en cualquier servidor y permite usar 1 hilo por llamada cuando se gestionan muchas llamadas concurrentes.
- Prototipado e investigacion en turn-taking para lenguas de bajos recursos: sirve como referencia reproducible (metricas, prompt de etiquetado y datos publicados) para adaptar detectores de turno a otros idiomas.
- Filtrado y analisis de grabaciones: clasificar segmentos de llamadas archivadas para estudiar patrones de interrupcion o calidad de la conversacion.

## Benchmarks y rendimiento

Resultados sobre un conjunto de test de 1.588 clips de conversaciones telefonicas reales en urdu del split `valid` de IndicVoices (1.470 terminados, 118 a mitad de frase). Ningun hablante de test ni ninguno de los dos lados de una llamada de test esta en entrenamiento. La metrica es balanced accuracy, con intervalo de confianza al 95 %. Un modelo que siempre dice "terminado" obtiene un 50 %.

| Modelo | Balanced accuracy (IC 95 %) | Espera si inacabado | Responde si terminado |
|---|---|---|---|
| baari int8 (por defecto) | 77,0 % (72,9–81,0) | 62,7 % | 91,4 % |
| baari fp32 | 76,8 % (72,4–80,7) | 63,6 % | 89,9 % |
| Indic Smart Turn tiny (int8) | 73,4 % (69,0–77,8) | 61,0 % | 85,9 % |
| Indic Smart Turn base (fp32) | 70,9 % (66,5–75,4) | 47,5 % | 94,4 % |
| Indic Smart Turn tiny (fp32) | 70,0 % (65,8–74,4) | 51,7 % | 88,4 % |
| Smart Turn v3.2 (CPU, int8) | 63,4 % (58,8–68,1) | 57,6 % | 69,2 % |
| Smart Turn v3.2 (GPU, fp32) | 58,8 % (54,8–63,0) | 76,3 % | 41,3 % |
| PuristanLabs1/urdu-turn-v2 | 51,8 % (48,4–55,4) | 16,9 % | 86,7 % |

Notas de medicion: evaluado en la CPU de un MacBook Pro (M3 Pro) con la misma preparacion de audio que usa Pipecat. El int8 depende de la CPU: baari int8 obtiene 77,0 % en Arm (Apple) y 74,9 % en x86 (Intel y AMD, habituales en servidores); fp32 obtiene 76,8 % en ambas. Sobre los mismos clips, baari fp32 supera a Indic Smart Turn tiny int8 en 3,3 puntos (bootstrap emparejado, IC 95 % +0,3 a +6,4) y a su punto de partida, Indic Smart Turn tiny fp32, en 6,7 puntos (+3,8 a +10,0).

Latencia por llamada, incluida la preparacion de audio, en la CPU de un MacBook Pro (M3 Pro):

| Archivo | 1 hilo | 4 hilos |
|---|---|---|
| int8 (por defecto) | 36 ms | 12 ms |
| fp32 | 77 ms | 23 ms |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU. El archivo int8 ocupa 8,8 MB y el fp32, 32 MB.
- GPU: no requiere GPU. Puede ejecutarse en GPU si el runtime ONNX lo permite, pero no es el modo previsto ni se publican latencias de GPU.
- Cabe en cualquier equipo consumer: el modelo int8 de 8,8 MB funciona en portatiles y servidores modestos; las pruebas se hicieron en un MacBook Pro M3 Pro.
- Despliegue: ONNX Runtime a traves del paquete `baari` (`TurnDetector`), o integrado en Pipecat con `LocalSmartTurnAnalyzerV3`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio de este tamano.
- Latencia: 36 ms con 1 hilo y 12 ms con 4 hilos en int8; 77 ms con 1 hilo y 23 ms con 4 hilos en fp32 (M3 Pro). Para servidores con muchas llamadas concurrentes se recomienda 1 hilo por llamada.
- Requisito de audio: 16 kHz mono; el audio telefonico de 8 kHz debe remuestrearse antes (por ejemplo, con `soxr.resample(audio, 8000, 16000)`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Balanced accuracy (urdu) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baari (este modelo) | ~8M | 8 s | 77,0 % (int8) / 76,8 % (fp32) | BSD-2-Clause | ONNX + PyTorch, paquete `baari`, integracion Pipecat |
| Indic Smart Turn tiny | ~8M | 8 s | 73,4 % (int8) / 70,0 % (fp32) | no disponible en la informacion proporcionada | ONNX (modelo base) |
| Indic Smart Turn base | no disponible | 8 s | 70,9 % (fp32) | no disponible en la informacion proporcionada | ONNX |
| Smart Turn v3.2 | no disponible | 8 s | 63,4 % (CPU, int8) / 58,8 % (GPU, fp32) | no disponible en la informacion proporcionada | Repositorio pipecat-ai/smart-turn |
| PuristanLabs1/urdu-turn-v2 | no disponible | no disponible | 51,8 % | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado para urdu; su uso en otras lenguas no esta validado y el rendimiento puede degradarse.
- La balanced accuracy global es del 77,0 % en int8: aun quedan errores, especialmente en clips inacabados, donde solo espera correctamente el 62,7 % de las veces.
- El rendimiento de la variante int8 depende de la CPU (77,0 % en Arm frente a 74,9 % en x86); para resultados homogeneos entre plataformas conviene usar fp32.
- Las etiquetas de entrenamiento las genero un agente LLM a partir de transcripciones, por lo que pueden contener errores de etiquetado que se propagan al modelo.
- El conjunto de test es pequeno en la clase minoritaria (118 clips inacabados frente a 1.470 terminados), lo que amplia los intervalos de confianza.
- Requiere audio a 16 kHz; si se alimenta con audio de 8 kHz sin remuestrear, la deteccion sera incorrecta.
- No es un modelo generativo ni un ASR: no transcribe, no responde y no soporta tool calling ni agentes.
- Licencia BSD-2-Clause: permite uso comercial y modificacion con atribucion y manteniendo el aviso de copyright; no se documentan restricciones adicionales.
- No se han publicado resultados de sesgos demograficos, de acento o de dominio distintos de las conversaciones telefonicas de IndicVoices.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samadpls/baari-urdu-turn-detector
- Codigo en GitHub: https://github.com/samadpls/baari-urdu-turn-detector
- Paquete PyPI: https://pypi.org/project/baari/
- Sitio del autor: https://samadpls.com
- Prompt de etiquetado: https://github.com/samadpls/baari-urdu-turn-detector/blob/main/prompts/label.md
- Smart Turn (Pipecat): https://github.com/pipecat-ai/smart-turn
- Pipecat: https://github.com/pipecat-ai/pipecat
- Modelo base: https://huggingface.co/adimyth/indic-smart-turn
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset indic-smart-turn-data: https://huggingface.co/datasets/adimyth/indic-smart-turn-data
- Modelo comparable urdu-turn-v2: https://huggingface.co/PuristanLabs1/urdu-turn-v2
