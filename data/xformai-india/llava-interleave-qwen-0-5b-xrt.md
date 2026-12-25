# XformAI-india/llava-interleave-qwen-0.5b-xrt

## Resumen

LLaVA-interleave 0.5B (Qwen) para XRT es una conversión del modelo multimodal `llava-hf/llava-interleave-qwen-0.5b-hf` a un formato propietario de archivo único (`.xrt`) pensado para inferencia en dispositivo (on-device). Lo publica XformAI-india el 18 de diciembre de 2026 y su propósito es ejecutar un modelo visión-lenguaje de 0,5B de parámetros en teléfonos móviles mediante el runtime XRT de XformAI, sin necesidad de servidor ni conexión.

El modelo combina un lenguaje de 0,5B basado en Qwen con un codificador de imagen que procesa fotografías a 384 píxeles y genera 729 tokens de imagen, permitiendo entradas intercaladas de texto e imágenes y salidas de texto. Los pesos no se han reentrenado: son los publicados, reconvertidos directamente del checkpoint con distintos niveles de cuantización (de 16 a 3 bits por peso) empaquetados en un único fichero que incluye el modelo de lenguaje, el codificador visual y el tokenizador.

Es relevante porque demuestra la viabilidad de modelos VLM compactos en hardware móvil de gama media (MediaTek Dimensity 1200, Mali-G77), con velocidades de generación de 18 a 52 tokens por segundo según el nivel de cuantización y ficheros de entre 659 MB y 1,73 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal VLM (LLM basado en Qwen 0.5B + codificador visual), LLaVA-interleave |
| Parametros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (ficheros `.xrt` independientes) |
| Idiomas soportados | no disponible (base Qwen 0.5B, sin lista publicada) |
| Licencia | Tongyi Qianwen research licence (no comercial) |
| Formato de pesos | `.xrt` (archivo único propietario del runtime XRT) |

## Arquitectura y entrenamiento

El modelo es la conversión de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM que acepta texto e imágenes intercalados y produce texto. Arquitectura basada en transformer con un codificador de imagen (procesa a 384 píxeles y genera 729 tokens de imagen por imagen) y un LLM base de 0,5B derivado de Qwen. Los pesos son los del checkpoint publicado, sin reentrenamiento ni ajuste posterior por parte de XformAI-india; la única modificación es la cuantización y el empaquetado en el formato `.xrt`.

En las pruebas de conversión, el pack de 16 bits presenta vectores de imagen dentro de 0,044 respecto a la librería `transformers` con los pesos originales y coincide en el token elegido en 12 de 12 posiciones. El pack de 3 bits se describe como "redondeado con calibración". El resto de detalles de entrenamiento (tokens, composición del dataset, RLHF o DPO) no están publicados en la información disponible.

## Capacidades

- Generación de texto condicionada a imágenes (descripción, respuestas a preguntas sobre fotografías).
- Entrada intercalada de una o varias imágenes con texto: el modelo fue entrenado para ello, aunque los packs `.xrt` no han probado múltiples imágenes en un mismo prompt.
- Procesamiento de imagen a 384 píxeles, 729 tokens visuales por imagen.
- Razonamiento básico de conocimiento general (el autor cita que responde "Paris" a la capital de Francia en todos los niveles de cuantización).
- Decodificación con historial de chat (`xrt ... chat`).
- Ejecución en CPU y GPU (Mali-G77 con `--gpu`) del dispositivo.
- No consta soporte de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Asistencia fotográfica en aplicaciones móviles: descripción automática de imágenes ("A wooden table with a red apple on it") directamente en el teléfono con 43–52 tokens/s en cuantización 4–8 bits, sin servidor.
- Accesibilidad: generación de descripciones breves de imágenes capturadas por usuarios con discapacidad visual, ejecutando el modelo localmente en un Dimensity 1200.
- Preguntas y respuestas sobre documentos escaneados o fotos de productos en comercio móvil: el modelo acepta imagen y texto y responde en el dispositivo sin enviar datos sensibles a la nube.
- Clasificación o etiquetado visual offline: lectura de una imagen en ~4,4 s (4–8 bits) para generar etiquetas o resúmenes en lotes controlados.
- Prototipado de VLM en dispositivos embebidos: prueba de un VLM de 0,5B en un runtime móvil para validar flujos de cámara + texto antes de escalar a modelos mayores.
- Aplicaciones de campo sin conectividad: verificación visual de elementos en entornos rurales o industriales donde no hay red, con el pack de 3 bits (659 MB) para minimizar almacenamiento.
- Demostraciones educativas: uso del runtime XRT con un VLM real para enseñar cuantización y despliegue on-device (comparando los seis niveles de bits).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de despliegue:

| Metrica | Valor (MediaTek Dimensity 1200, 4 hilos, CPU) |
|---|---|
| Velocidad (16 bits) | 18 tokens/s |
| Velocidad (8, 6 y 5 bits) | 43 tokens/s |
| Velocidad (4 y 3 bits) | 52 tokens/s |
| Lectura de imagen | ~4,4 s (4–8 bits), 7,8 s (16 bits) |
| Lectura de prompt | ~215 tokens/s |
| Fidelidad del pack 16 bits vs `transformers` | vectores de imagen dentro de 0,044; 12/12 tokens coincidentes |

## Requisitos de hardware

- Tamaño de fichero por cuantización: 1,73 GB (16 bits), 873 MB (8), 814 MB (6), 756 MB (5), 698 MB (4), 659 MB (3).
- Cabe en hardware móvil de gama media: probado en MediaTek Dimensity 1200 con CPU (4 hilos) y GPU Mali-G77 (`--gpu`, mismas respuestas, prompt algo más rápido, misma velocidad de generación).
- VRAM/RAM estimada en GPU de sobremesa: no disponible; el runtime XRT está orientado a dispositivo, no se publican requisitos para A100, H100 o RTX.
- Opciones de despliegue: runtime XRT (`xrt <fichero>.xrt chat --image ... --image-size 512x512 --threads 4`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el formato `.xrt` es propietario.
- Latencia: lectura de imagen ~4,4 s (hasta 7,8 s a 16 bits) y generación de 18–52 tokens/s en el Dispositivo citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-interleave 0.5B XRT (este) | 0,5B | no disponible | 43–52 tokens/s en móvil (4–8 bits) | Tongyi Qianwen research (no comercial) | Hugging Face, formato `.xrt` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` | 0,5B | no disponible | no disponible | Tongyi Qianwen research (no comercial) | Hugging Face, `transformers` |
| Otros VLM de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este pack con alternativas de la misma categoría; la única comparación disponible es con el checkpoint original en `transformers` (mencionada en la sección de benchmarks).

## Limitaciones y advertencias

- Licencia Tongyi Qianwen research: uso no comercial. Cualquier despliegue comercial requiere autorización aparte.
- La cuantización a 3 bits se describe como "redondeada con calibración" y, en el ejemplo del autor, cambia la longitud de la respuesta ("A wooden table with a red apple on it." -> más corta en 4 bits, ampliada con calibración en 3 bits).
- No se han probado prompts con varias imágenes en los packs `.xrt`, pese a que el modelo base se entrenó para entradas intercaladas.
- La imagen se procesa a 384 píxeles y solo genera 729 tokens visuales, lo que limita el detalle en escenas complejas u OCR.
- Riesgo de alucinación inherente a un VLM de 0,5B; no constan evaluaciones de seguridad o sesgos en la información disponible.
- El formato `.xrt` es propietario de XformAI y requiere su runtime; no es portable a ecosistemas estándar sin reconversión.
- La información sobre idiomas, contexto y pipeline no está publicada; no asumir capacidades multilingües sin validación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/llava-interleave-qwen-0.5b-xrt
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Licencia del modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf/blob/main/LICENSE
