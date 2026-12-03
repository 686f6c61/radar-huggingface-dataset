# Suarify/kucing-tts-omar-0.2

## Resumen

Omar 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify bajo el paraguas del proyecto Kucing TTS. Se trata de un modelo compacto de 3,65 millones de parámetros (aproximadamente 4M) que convierte texto malayo en audio a 24 kHz, empleando una arquitectura de decodificador source-filter Paradee con una cabecera de conversión de voz basada en Chatterbox. El front-end de texto es un sistema G2P (grafema a fonema) propio del proyecto.

La relevancia del modelo reside en su extrema ligereza: el archivo ONNX cuantizado en int8 ocupa 8,06 MB, lo que permite inferencia en CPU a aproximadamente 24 veces tiempo real con una sola hebra, y en navegador vía WASM a unas 4,4 veces tiempo real. Esto lo posiciona como una opción viable para despliegues en dispositivos con recursos limitados y aplicaciones web sin backend dedicado.

La voz objetivo es la voz Eleanor de Kitten TTS 2, clonada al malayo mediante conversión de voz con Chatterbox. Cabe destacar que el paquete no redistribuye pesos, código ni vectores de voz de Kitten TTS: únicamente se empleó audio de referencia sintetizado a partir de su vector de voz Apache-2.0 para entrenar el decodificador sobre audio docente clonado al malayo. El modelo se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee con cabecera de conversión de voz Chatterbox; front-end G2P para malayo |
| Parametros totales | 3,65M (aproximadamente 4M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | int8 (pesos) con constantes fp16 y bases DFT generadas; archivo ONNX cuantizado de 8,06 MB |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_quantized.onnx); repositorio total de aproximadamente 8,7 MB incluyendo G2P, configuración y código de inferencia |

## Arquitectura y entrenamiento

El modelo emplea un decodificador source-filter Paradee, una arquitectura de síntesis de voz que separa la fuente glotal del filtro vocal, combinada con una cabecera de conversión de voz basada en Chatterbox. El front-end de texto es un sistema G2P específico para malayo desarrollado por el proyecto. La voz objetivo se obtuvo clonando la voz Eleanor de Kitten TTS 2 (vector `voices_en.npz["eleanor"][64]`) al malayo mediante conversión de voz con Chatterbox; el decodificador se entrenó sobre ese audio docente clonado al malayo, no sobre pesos de Kitten TTS.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La versión 0.2 introduce un grafo compatible con WebGPU (sin operaciones en float64 y con límites de slice int64 acotados), manteniendo los pesos sin cambios respecto a la versión 0.1. El modelo sintetiza audio float32 a 24 kHz.

## Capacidades

- Síntesis de voz a partir de texto malayo, con salida de audio float32 a 24 kHz.
- Conversión de grafemas a fonemas específica para malayo mediante el front-end G2P del proyecto.
- Clonación de voz: la voz sintetizada imita el timbre de la voz Eleanor de Kitten TTS 2, transferido al malayo.
- Inferencia en CPU: aproximadamente 24 veces tiempo real con una sola hebra usando ONNX Runtime.
- Inferencia en navegador: aproximadamente 4,4 veces tiempo real mediante WASM.
- Compatibilidad con WebGPU gracias al grafo seguro introducido en la versión 0.2.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada); es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en malayo para aplicaciones de accesibilidad: el modelo puede convertir artículos, noticias o documentos a audio en tiempo real en CPU, adecuado para lectores de pantalla en dispositivos de gama baja.
- Asistentes de voz embebidos en navegador: gracias a su compatibilidad con WASM y WebGPU y su tamaño de 8 MB, puede integrarse en aplicaciones web para respuestas habladas en malayo sin necesidad de backend de inferencia.
- Sistemas de anuncios y avisos automatizados: con un throughput de 24 veces tiempo real en una sola hebra de CPU, puede generar avisos pregrabados o dinámicos para transporte público, comercios o servicios de atención telefónica en malayo.
- Prototipado rápido de interfaces conversacionales: su API Python sencilla (`Omar("onnx/model_quantized.onnx")`) permite integrar síntesis de voz en prototipos de chatbots o sistemas de IVR sin infraestructura GPU.
- Generación de audiolibros o pódcasts en malayo: el modelo puede narrar textos largos por lotes en CPU, con la ventaja de no requerir hardware especializado y un coste computacional mínimo.
- Educación y aprendizaje de idiomas: puede generar pronunciaciones de frases en malayo para aplicaciones de aprendizaje, aprovechando el front-end G2P para una conversión fonética controlada.
- Despliegue en dispositivos edge: con 8,06 MB de pesos int8, cabe en dispositivos con memoria muy limitada (Raspberry Pi, móviles, microcontroladores con ONNX Runtime) para síntesis de voz local sin conexión.

## Benchmarks y rendimiento

Evaluación con Whisper large-v3 sobre 40 frases malayas reservadas (nunca usadas en entrenamiento):

| Metrica | Omar 0.2 (estudiante) | Referencia docente |
|---|---|---|
| CER medio | 8,43% | 11,64% |
| CER mediana | 4,0% | 4,85% |

Nota: se mide CER (tasa de error de caracteres), no WER; la transcripción con Whisper es un proxy imperfecto de la escucha humana. En velocidad, el modelo alcanza aproximadamente 24 veces tiempo real en una hebra de CPU con ONNX Runtime y aproximadamente 4,4 veces tiempo real en navegador con WASM. No se han publicado resultados de benchmarks adicionales (MOS, similitud de voz, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU. El archivo ONNX cuantizado ocupa 8,06 MB, por lo que la memoria necesaria es mínima (del orden de decenas de MB incluyendo runtime y buffers).
- GPU recomendadas: no aplica; cualquier GPU compatible con ONNX Runtime o WebGPU puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; también en navegador vía WASM/WebGPU.
- Opciones de despliegue: ONNX Runtime (CPU), navegador mediante WASM y WebGPU, y el paquete Python `kucing` con `Omar.from_pretrained("Suarify/kucing-tts-omar-0.2")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 24 veces tiempo real en una hebra de CPU y 4,4 veces tiempo real en navegador con WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Omar 0.2 (Suarify) | 3,65M | malayo | Apache-2.0 | ONNX int8 | TTS compacto, 24x tiempo real en CPU, CER 8,43% |
| Kitten TTS 2 (Eleanor) | no disponible | ingles | Apache-2.0 | no disponible | Voz de referencia empleada para clonación; no se redistribuyen sus pesos |
| Chatterbox | no disponible | multilingue | no disponible | no disponible | Empleado como herramienta de conversión de voz para generar el audio docente |
| Whisper large-v3 | no disponible | multilingue | no disponible | no disponible | Usado como evaluador ASR en el benchmark, no como TTS comparable |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otros modelos TTS en malayo de tamaño similar; la información proporcionada no incluye alternativas directas con parámetros, contexto y rendimiento comparables.

## Limitaciones y advertencias

- El modelo solo soporta malayo (código `ms`); no se ha validado para otros idiomas y el front-end G2P es específico de malayo.
- Riesgo de errores de pronunciación y prosodia en textos con préstamos lingüísticos, siglas, números o nombres propios no cubiertos por el G2P.
- El CER de 8,43% medido con Whisper es un proxy imperfecto; la calidad percibida por oyentes humanos puede diferir y no se han publicado evaluaciones MOS.
- La voz sintetizada imita el timbre de la voz Eleanor de Kitten TTS 2; aunque la licencia Apache-2.0 permite construir sobre ella con atribución, no concede derechos sobre marcas ni implica respaldo. El autor declara no estar afiliado a Kitten TTS.
- Posibles sesgos acústicos derivados del audio docente clonado con Chatterbox, que pueden afectar a la naturalidad en determinados registros o estilos.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el usuario debe verificar que el uso de la voz clonada no infrinja derechos de terceros en su jurisdicción.
- El modelo no incluye capacidades de razonamiento, tool calling ni procesamiento multimodal; su uso está acotado a síntesis de voz.
- La versión 0.2 solo modifica el grafo para compatibilidad WebGPU; los pesos son idénticos a la 0.1, por lo que los resultados de calidad no cambian.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-0.2
- Demo Gradio Space: https://huggingface.co/spaces/Suarify/kucing-tts-omar-0.2
- Repositorio del proyecto Kucing TTS: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Repositorio de código de inferencia (`infer.py`, paquete `kucing`): incluido en el repositorio de Hugging Face
