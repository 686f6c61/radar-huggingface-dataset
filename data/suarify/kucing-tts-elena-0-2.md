# Suarify/kucing-tts-elena-0.2

## Resumen

Elena 0.2 es un modelo compacto de síntesis de voz (text-to-speech) para malayo, desarrollado por Suarify dentro del proyecto Kucing TTS. Su objetivo es generar habla en malayo con la voz clonada de Eleanor, un vector de voz del modelo Kitten TTS 2 en inglés, transferida al malayo mediante conversión de voz con Chatterbox. El resultado es un modelo independiente que no redistribuye pesos, código ni vectores de voz de Kitten TTS.

La arquitectura combina un front-end de texto específico para malayo (G2P del propio proyecto) con un decodificador de tipo source-filter Paradee. Con solo 3,65 millones de parámetros, el modelo está pensado para inferencia ligera: el archivo ONNX cuantizado a int8 ocupa 8,06 MB y el repositorio completo ronda los 8,7 MB, incluyendo G2P, configuración y código de inferencia.

Su relevancia radica en la eficiencia y en el soporte de despliegue en navegador mediante WebGPU y WASM, además de una licencia Apache 2.0 que permite uso comercial. La versión 0.2 mantiene los pesos de la 0.1 pero introduce un grafo seguro para WebGPU (sin operaciones float64 y con límites de slice int64 acotados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee con front-end G2P para malayo |
| Parametros totales | 3,65 M (≈4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos) con constantes fp16 en `onnx/model_quantized.onnx` |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo separa el procesamiento en dos etapas. El front-end de texto es un sistema G2P (grafema a fonema) desarrollado por el propio proyecto para malayo, que convierte la entrada textual en la representación fonética que consume el decodificador. La etapa acústica es una cabeza source-filter Paradee entrenada sobre objetivos de voz de Kitten (voz Eleanor, índice 64 en `voices_en.npz`), obtenidos mediante clonación con Chatterbox y conversión de voz al malayo.

El entrenamiento se realizó sobre audio profesor en malayo clonado con Chatterbox, no sobre pesos de Kitten TTS. Según la model card, del modelo original solo se tomó audio de referencia sintetizado a partir del vector de voz pico-en Eleanor (Apache 2.0); no se incluyen pesos, código ni vectores de voz de Kitten. No se detalla el número de tokens ni la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un TTS de este tamaño). La salida es audio float32 a 24 kHz.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida float32 a 24 kHz.
- Clonación de estilo de voz: reproduce el timbre de la voz Eleanor de Kitten TTS 2 transferido al malayo.
- Front-end G2P propio para malayo, incluido en el paquete.
- Inferencia en CPU: aproximadamente 24x tiempo real en un solo hilo con ONNX Runtime.
- Inferencia en navegador: aproximadamente 4,4x tiempo real sobre WASM, con grafo compatible con WebGPU.
- API Python sencilla mediante la clase `Elena` y el método `from_pretrained`.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente TTS.
- Capacidad multilingüe limitada al malayo.

## Casos de uso

- Lectura de contenido en malayo: convertir artículos, noticias o documentación a audio para consumo pasivo, aprovechando el tamaño reducido y la velocidad de 24x tiempo real en CPU.
- Asistentes de voz en aplicaciones móviles o web: el modelo cabe en 8 MB y puede ejecutarse en el navegador con WASM o WebGPU, lo que permite síntesis local sin enviar texto a servidores externos.
- Accesibilidad: generar audio para personas con discapacidad visual o dificultades de lectura en malayo, integrado en lectores de pantalla o extensiones de navegador.
- Sistemas de anuncios y avisos automatizados: mensajes de transporte, comercio o servicios públicos en malayo generados bajo demanda con baja latencia en CPU.
- Prototipado de productos de voz: al ser Apache 2.0 y tener una API mínima, sirve para validar flujos de TTS en malayo antes de invertir en modelos mayores.
- Educación de idiomas: generar pronunciaciones de ejemplo en malayo para materiales didácticos, con la ventaja de ejecutarse offline en hardware modesto.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: el modelo es lo bastante pequeño para incluirse en tests automatizados que verifiquen la calidad de síntesis.

## Benchmarks y rendimiento

Resultados medidos con Whisper large-v3 sobre 40 frases en malayo reservadas (no usadas en entrenamiento), según la model card:

| Metrica | Elena 0.2 (estudiante) | Profesor (referencia) |
|---|---|---|
| CER medio | 8,43 % | 11,64 % |
| CER mediana | 4,0 % | 4,85 % |

Se trata de CER (character error rate), no WER, y la transcripción con Whisper es un proxy imperfecto de la percepción humana. En velocidad, el modelo alcanza aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime y aproximadamente 4,4x en navegador sobre WASM. No se han publicado otros benchmarks (MOS, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el archivo ONNX cuantizado pesa 8,06 MB y el modelo completo ronda 8,7 MB, por lo que la huella en memoria es mínima.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no es necesario para obtener buen rendimiento.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos y navegadores.
- Opciones de despliegue: ONNX Runtime (CPU), WASM en navegador, WebGPU, y la API Python del paquete `kucing`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU y 4,4x en navegador con WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Elena 0.2 (Suarify) | 3,65 M | Malayo | Apache 2.0 | ONNX | TTS compacto, voz clonada, inferencia en CPU y navegador |
| Kitten TTS 2 (Eleanor) | no disponible | Inglés | Apache 2.0 | no disponible | Fuente del vector de voz de referencia; no redistribuido |
| Chatterbox | no disponible | Multilingüe | no disponible | no disponible | Usado como herramienta de clonación de voz en el entrenamiento |

No se dispone de datos comparativos de rendimiento (CER, MOS) frente a otros TTS en malayo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta malayo; no hay capacidades multilingües.
- La calidad se evaluó con Whisper large-v3 como proxy, no con escucha humana; el CER medio del 8,43 % indica errores de pronunciación no despreciables.
- Riesgo de artefactos y alucinaciones acústicas inherente a los TTS pequeños; no se documentan pruebas de robustez ante texto fuera de dominio, números, siglas o puntuación atípica.
- La voz se deriva de un vector de voz de Kitten TTS 2; aunque la licencia Apache 2.0 permite el uso con atribución, no se conceden derechos sobre marcas ni se implica respaldo de los autores de Kitten.
- El modelo no es un producto oficial de Kitten TTS y no está afiliado a sus autores.
- No se documentan sesgos demográficos ni de género en la voz generada.
- Para producción, conviene validar la inteligibilidad con hablantes nativos y en dominios específicos, dado que la evaluación se limita a 40 frases.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-0.2
- Demo Gradio: https://huggingface.co/spaces/Suarify/kucing-tts-elena-0.2
