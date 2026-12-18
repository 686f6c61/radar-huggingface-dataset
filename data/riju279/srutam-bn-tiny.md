# riju279/srutam-bn-tiny

## Resumen

Srutam-bn-tiny es un modelo de reconocimiento automático del habla (ASR) para bengalí, desarrollado por el usuario riju279 como un ajuste fino de openai/whisper-tiny. Mantiene la arquitectura encoder-decoder de Whisper (unos 17,9 millones de parámetros) pero sustituye el vocabulario original de 51.865 piezas por uno monolingüe de 1.000 piezas en bengalí, entrenado sobre 162 horas del corpus Vaani (AI4Bharat). El resultado es un modelo muy compacto (22 MB en int8, 69 MB en fp32) pensado para inferencia en dispositivo y navegador.

Su relevancia radica en dos aportaciones: una mejora sustancial de la tasa de error de palabras (WER) frente al Whisper-tiny original en bengalí (28,29 frente a 35,46 en hablantes no vistos durante el entrenamiento) y un procedimiento de adaptación por hablante de solo 25 pasos que reduce el error en 2,8 a 4,6 puntos sin degradar al resto de hablantes. El modelo se distribuye con pesos fp32, un estado int8 dinámico y grafos ONNX para transformers.js, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer) |
| Parametros totales | 17.940.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 segundos (750 posiciones de encoder) |
| Tipos de cuantizacion | fp32, int8 dinamico (state dict de 22 MB) |
| Idiomas soportados | bengali (bn) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32), int8 (.pt), ONNX (encoder, decoder, decoder-with-past) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Whisper-tiny: un encoder que procesa espectrogramas mel de 80 canales y un decoder autorregresivo, con 17,9 millones de parámetros en total. La modificación principal es el tokenizador: en lugar del vocabulario multilingüe de 51.865 piezas de Whisper, se emplea un vocabulario unigram de 1.000 piezas específico para bengalí. El ajuste fino se realizó sobre 162 horas de audio bengalí del dataset Vaani (CC-BY-4.0), con ventanas de 15 segundos y sin redistribuir los datos originales.

El autor documenta además un procedimiento de adaptación continua por hablante: se ajusta el modelo completo a una tasa de aprendizaje de 1e-5 durante 25 pasos con batch 8 sobre el 70 % de las filas del hablante (el 30 % restante se reserva para evaluación). Según la model card, el 5 % de pesos con mayor cambio (3,7 MB) concentra toda la ganancia emparejada. También se documentan enfoques que no funcionan: entrenar a la tasa de aprendizaje estándar colapsa el modelo, una pérdida ponderada sobre tokens en inglés reactiva el etiquetado en inglés de Whisper (el WER pasa de 28 a 52), y LoRA sobre la atención del decoder resulta inerte entre 1e-5 y 1e-3.

## Capacidades

- Transcripción de voz a texto en bengalí para audio de hasta 15 segundos por ventana (el audio más largo debe cortarse o rellenarse).
- Decodificación greedy (num_beams=1, do_sample=False) con hasta 200 tokens nuevos.
- Inferencia en dispositivo mediante cuantización int8 dinámica (22 MB) y en navegador con transformers.js a través de los grafos ONNX incluidos.
- Adaptación por hablante con 25 pasos de ajuste fino, con ganancia media de 4,58 y 2,80 puntos frente a un control simulado en dos semillas, y de 5,85 puntos en hablantes con 21 puntos de WER o peor.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- Capacidad multilingüe limitada: es monolingüe en bengalí. Las palabras en inglés dentro de bengalí se pierden el 96 % de las veces porque el vocabulario de 1.000 piezas no tiene unidades para ellas.

## Casos de uso

- Transcripción en navegador sin servidor: los grafos ONNX permiten ejecutar el modelo con un solo hilo en el navegador vía transformers.js, adecuado para aplicaciones web de dictado o subtitulado en bengalí donde no se quiere enviar audio a la nube.
- Subtitulado de audio corto en dispositivos móviles o embebidos: con 22 MB en int8 y ventanas de 15 segundos, cabe en memoria de dispositivos con recursos muy limitados para transcribir notas de voz o mensajes.
- Atención al cliente en bengalí con adaptación por hablante: el procedimiento de 25 pasos permite personalizar el modelo con unas pocas filas de un operador o usuario concreto, reduciendo el WER en hablantes mal servidos por el modelo base.
- Investigación en ASR de bajos recursos: el modelo sirve como punto de partida para experimentos de vocabulario reducido y adaptación continua en lenguas con poca representación, con evidencia reproducible incluida en el repositorio.
- Pipeline de transcripción por lotes en CPU: al ser un modelo de 17,9 millones de parámetros, puede procesar lotes de audio en servidores sin GPU, con la salvedad de segmentar el audio en ventanas de 15 segundos.
- Integración en aplicaciones de accesibilidad para bengalí: conversión de voz a texto en tiempo casi real en dispositivos de gama baja, útil para lectura de mensajes o dictado.

## Benchmarks y rendimiento

| Modelo | WER en hablantes no vistos |
|---|---|
| Srutam-bn-tiny (vocabulario de 1.000 piezas) | 28,29 |
| Whisper-tiny con vocabulario original de 51.865 piezas | 35,46 |

Resultados de adaptación por hablante (60 hablantes reservados, dos semillas):

| Comparación | Ganancia en puntos de WER |
|---|---|
| Frente al modelo base sin tocar | 2,09 (semilla 1) y 0,11 (semilla 2) |
| Frente a control simulado (filas de otro hablante) | 4,58 [2,33, 7,40] y 2,80 [0,62, 5,28] |
| Efecto sobre el resto de hablantes | -0,16 [-0,51, 0,25] |
| Hablantes con WER base de 21 o peor | 5,85 [3,10, 8,83] |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (69 MB de pesos más activaciones de un encoder-decoder pequeño); unos 22 MB de pesos en int8.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque su tamaño no justifica GPUs de datacenter.
- Cabe en GPU consumer y también en CPU y en navegador (ONNX con un hilo).
- Opciones de despliegue: transformers (PyTorch), transformers.js con los grafos ONNX incluidos, y carga manual del state dict int8 según int8/LOAD.md. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER bengali | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Srutam-bn-tiny | 17,9 M | 15 s de audio | 28,29 (hablantes no vistos) | MIT | Hugging Face (safetensors, int8, ONNX) |
| openai/whisper-tiny | 39 M | 30 s de audio | 35,46 (con su vocabulario original) | MIT | Hugging Face |
| Whisper-tiny ajustado a bengalí con vocabulario original | no disponible | 30 s de audio | no disponible | MIT | no disponible |

## Limitaciones y advertencias

- Solo cubre habla leída y un único idioma (bengalí); no se ha evaluado en habla espontánea ni en otros idiomas.
- Las palabras en inglés dentro de bengalí se pierden el 96 % de las veces por el vocabulario monolingüe de 1.000 piezas.
- El 73 % del corpus no tiene identificador de hablante; las métricas por hablante se basan en el cuarto restante, con una mediana de 4 filas de test por usuario, por lo que la medición fiable es la lectura emparejada sobre 60 usuarios y no el número de un usuario individual.
- La evidencia de adaptación procede de una única dosis y dos semillas; no hay validación en más condiciones.
- Riesgo de alucinación típico de Whisper: la model card documenta que una pérdida ponderada sobre tokens en inglés reactiva el etiquetado en inglés (el WER sube de 28 a 52), lo que indica sensibilidad a desviaciones del entrenamiento.
- Restricción de ventana: el audio debe cortarse o rellenarse a 15 segundos; no hay gestión nativa de audio más largo.
- Licencia MIT para los pesos; los datos Vaani son CC-BY-4.0 y no se redistribuyen en el repositorio.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un artefacto de investigación sin adopción comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riju279/srutam-bn-tiny
- Repositorio del proyecto: https://github.com/hr1juldey/srutam
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset Vaani: https://huggingface.co/datasets/ARTIPARK-IISc/Vaani
