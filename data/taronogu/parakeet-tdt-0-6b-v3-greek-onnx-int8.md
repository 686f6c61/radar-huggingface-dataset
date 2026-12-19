# taronogu/parakeet-tdt-0.6b-v3-greek-onnx-int8

## Resumen

`taronogu/parakeet-tdt-0.6b-v3-greek-onnx-int8` es una exportación ONNX cuantizada en int8 de un ajuste fino en griego del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3. El modelo base griego fue desarrollado por Petrouil y este derivado lo publica el usuario taronogu con el objetivo de hacer viable la inferencia en CPU, en concreto en el proveedor CPU de ONNX Runtime 1.19.2 usado en iOS.

El cambio principal respecto al repositorio original es técnico: la versión int8 original del encoder empleaba el operador `ConvInteger`, que ONNX Runtime no podía ejecutar en esa build. Este derivado parte del encoder fp32 original y aplica cuantización dinámica únicamente a las capas `MatMul`, manteniendo las convoluciones en coma flotante. El decoder-joint y el vocabulario son los ficheros fp32 originales sin modificar.

Es relevante porque demuestra una solución práctica de compatibilidad de operadores para desplegar ASR de 0,6B parámetros en dispositivos con recursos limitados, con una tasa de error de palabra del 11,1 % en el conjunto de evaluación indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), encoder convolucional + decoder-joint |
| Parametros totales | 0,6B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámico en capas MatMul del encoder; convoluciones en fp32; decoder-joint en fp32 |
| Idiomas soportados | griego (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx`, `vocab.txt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT de NVIDIA, un transducer de tipo token-and-duration que predice tanto tokens como su duración, lo que permite decodificación no autorregresiva por bloques y reduce la latencia frente a transducers clásicos. El encoder procesa la señal de audio con capas convolucionales y el decoder-joint combina las representaciones del encoder con el estado del predictor.

No se realizó ningún entrenamiento ni ajuste fino adicional en este derivado: los pesos son los del ajuste fino griego de Petrouil sobre `nvidia/parakeet-tdt-0.6b-v3`. La única transformación es la cuantización dinámica de las operaciones `MatMul` del encoder, que reduce el tamaño del encoder a 880 MB mientras mantiene las convoluciones en fp32 para evitar el operador `ConvInteger` incompatible. El decoder-joint ocupa 73 MB y el vocabulario 94 kB. El script `quantize.py` incluido en el repositorio reproduce el proceso.

## Capacidades

- Reconocimiento automático del habla (ASR) en griego moderno.
- Decodificación TDT greedy con predicción conjunta de token y duración.
- Inferencia en CPU mediante ONNX Runtime, incluida la build 1.19.2 usada en iOS.
- Ejecución con pesos int8 en las capas MatMul del encoder, reduciendo el uso de memoria.
- No soporta tool calling, agentes, visión ni otras modalidades: es un modelo exclusivamente de transcripción de audio a texto.
- Capacidad multilingüe limitada al griego; no se documentan otros idiomas.

## Casos de uso

- Transcripción de audio en dispositivos iOS: el modelo está pensado para ejecutarse en el proveedor CPU de ONNX Runtime 1.19.2 en iOS, por lo que encaja en aplicaciones móviles de dictado o notas de voz en griego sin depender de la nube.
- Subtitulado y transcripción de contenido en griego: permite generar transcripciones de podcasts, vídeos o reuniones en griego con un modelo de 0,6B parámetros desplegable en servidores CPU.
- Atención al cliente con voz en griego: integrado en un pipeline de ASR previo a un LLM, permite transcribir llamadas o mensajes de voz de usuarios griegos para su posterior procesamiento.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones históricas en griego para indexarlas y hacerlas buscables por texto.
- Accesibilidad: generación de subtítulos en tiempo casi real para personas con discapacidad auditiva en contenido en griego, aprovechando la decodificación TDT de baja latencia.
- Evaluación de calidad de ASR en griego: el modelo sirve como referencia cuantizada para comparar WER/CER frente a otras alternativas en el idioma, con métricas reproducibles sobre FLEURS `el_gr`.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre FLEURS `el_gr` dev, primeras 60 utterances, ONNX Runtime 1.19.2 en CPU, decodificación TDT greedy:

| Metrica | Valor |
|---|---|
| Word error rate (WER) | 11,1 % |
| Character error rate (CER) | 3,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 1,0 GB; el encoder int8 pesa 880 MB y el decoder-joint 73 MB, por lo que la huella en memoria ronda 1 GB en CPU.
- GPU recomendadas: no disponible; el modelo está orientado a CPU con ONNX Runtime, aunque puede ejecutarse en proveedores GPU de ONNX Runtime si están disponibles.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de memoria libre, aunque el caso de uso principal es CPU.
- Opciones de despliegue: ONNX Runtime (CPU, incluida la build 1.19.2 para iOS), integración en aplicaciones móviles; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible; solo se documenta la evaluación de WER/CER sobre 60 utterances sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `taronogu/parakeet-tdt-0.6b-v3-greek-onnx-int8` | 0,6B | no disponible | WER 11,1 % / CER 3,0 % en FLEURS el_gr dev (60 utterances) | CC BY 4.0 | Hugging Face, ONNX |
| `Petrouil/parakeet-tdt-0.6b-v3-greek` | 0,6B | no disponible | no disponible en la información proporcionada | CC BY 4.0 | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6B | no disponible | no disponible en la información proporcionada | CC BY 4.0 | Hugging Face |

La diferencia clave del derivado de taronogu frente al ajuste fino de Petrouil es la compatibilidad con ONNX Runtime 1.19.2 en CPU al evitar `ConvInteger`, a costa de mantener las convoluciones en fp32.

## Limitaciones y advertencias

- El modelo solo cubre griego; no es multilingüe y no debe usarse para otros idiomas.
- El WER de 11,1 % se midió sobre solo 60 utterances de FLEURS dev; puede no representar el rendimiento en dominios distintos (audio con ruido, acentos, jerga técnica).
- Riesgo de alucinación en ASR: en segmentos de silencio o audio degradado puede generar transcripciones incorrectas; conviene aplicar detección de actividad de voz.
- La cuantización int8 en MatMul puede introducir una degradación menor frente al modelo fp32 original, no cuantificada en la model card.
- Licencia CC BY 4.0: permite uso comercial con atribución obligatoria a NVIDIA y a Petrouil.
- El modelo no incluye funcionalidades de puntuación, diarización ni traducción; es únicamente transcripción.
- Dependencia de la versión de ONNX Runtime: el diseño responde a una incompatibilidad concreta de la build 1.19.2; otras versiones pueden requerir validación.

## Enlaces

- Hugging Face: https://huggingface.co/taronogu/parakeet-tdt-0.6b-v3-greek-onnx-int8
- Modelo base griego: https://huggingface.co/Petrouil/parakeet-tdt-0.6b-v3-greek
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Script de cuantización: `quantize.py` incluido en el repositorio de Hugging Face
