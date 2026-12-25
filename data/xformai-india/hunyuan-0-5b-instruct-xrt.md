# XformAI-india/Hunyuan-0.5B-Instruct-xrt

## Resumen

Hunyuan-0.5B-Instruct-xrt es una conversión cuantizada del modelo Tencent Hunyuan-0.5B-Instruct al formato `.xrt` del runtime de inferencia on-device XRT, desarrollado por XformAI (XformAI-india). Se trata de un modelo de lenguaje texto-a-texto de 0,5 mil millones de parámetros, con soporte opcional de razonamiento, empaquetado en ficheros únicos que incluyen pesos, tokenizador y plantilla de chat.

El modelo resuelve el problema de ejecutar inferencia LLM completamente en dispositivos móviles: los paquetes van desde 288 MB (3 bits por peso) hasta 1,08 GB (16 bits), con velocidades medidas de 14 a 31 tokens por segundo en un MediaTek Dimensity 1200. Los pesos son los oficiales de Tencent convertidos directamente, sin reentrenamiento; solo cambia la profundidad de bits.

Es relevante porque demuestra un flujo de cuantización XRT con verificación de fidelidad explícita (coincidencia de token en 96/96 posiciones para el paquete de 16 bits respecto a `transformers`) y porque ofrece opciones de despliegue en un formato propietario orientado a móvil, distinto de GGUF o safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: tencent/Hunyuan-0.5B-Instruct) |
| Parámetros totales | 0,5 mil millones (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 16, 8, 6, 5, 4 y 3 bits por peso (paquetes `.xrt` separados) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hunyuan-community (restricciones geográficas: no aplica en UE, Reino Unido ni Corea del Sur) |
| Formato de pesos | `.xrt` (fichero único con pesos, tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint oficial Tencent Hunyuan-0.5B-Instruct a paquetes `.xrt` para el runtime XRT de XformAI. No se ha reentrenado nada: los pesos son los publicados y solo difiere el número de bits mantenidos por peso. El modelo base es un transformer de 0,5B con modo de razonamiento opcional; produce la respuesta dentro de etiquetas answer y, cuando se solicita razonamiento, escribe primero un bloque de etiquetas think.

La innovación técnica está en el pipeline de conversión y empaquetado: cada `.xrt` es autosuficiente (modelo completo más tokenizador y plantilla de chat). El autor reporta verificación de fidelidad: el paquete de 16 bits elige el mismo token que `transformers` sobre los pesos publicados en 96 de 96 posiciones, y el tokenizador produce los mismos tokens en 40 de 40 textos de prueba. La ejecución por defecto es en CPU del dispositivo (cuatro hilos); en la GPU del teléfono (Mali-G77) las respuestas son idénticas pero la lectura de prompts es unas cuatro veces más lenta.

## Capacidades

- Generación de texto en lenguaje natural (entrada texto, salida texto).
- Modo de razonamiento opcional: emite el razonamiento en un bloque de etiquetas think antes de la respuesta; XRT elimina las etiquetas answer y expone el razonamiento entre etiquetas think.
- Conversación con plantilla de chat integrada en el paquete.
- Respuestas a preguntas factuales sencillas (el ejemplo de la model card: "¿Cuál es la capital de Francia?" responde "París" con formato en negrita).
- Inferencia on-device en móvil sin conexión ni servidor, en CPU o GPU del dispositivo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de texto sin conexión en aplicaciones móviles: empaquetar un `.xrt` de 4 bits (340 MB) en una app Android permite responder consultas cortas en el dispositivo a 31 tokens/s, sin enviar datos a la nube ni requerir conectividad.
- Autocompletado y redacción breve en teclados o apps de notas: el tamaño reducido (entre 288 MB y 544 MB en cuantizaciones bajas) permite mantener el modelo residente en memoria junto a la aplicación, con latencias compatibles con interacción en tiempo real.
- Clasificación y etiquetado de texto local en dispositivos con restricciones de privacidad: el modelo puede procesar mensajes o documentos cortos en CPU del teléfono (Dimensity 1200 medido) sin exfiltrar contenido.
- Prototipado de pipelines de razonamiento en entornos embebidos: el soporte de bloque de razonamiento (etiquetas think) permite evaluar cadenas de razonamiento en dispositivos edge para estudios de factibilidad, aceptando la tasa de acierto limitada de un modelo de 0,5B.
- Demostración y evaluación de runtimes on-device: el paquete de 16 bits, verificado a nivel de token frente a `transformers` (96/96 posiciones), sirve como referencia de fidelidad para comparar conversiones de cuantización en XRT y validar el empaquetado de tokenizador y plantilla de chat.
- Educación y experimentación en cuantización de LLM: la tabla comparativa de la model card (16/8/6/5/4/3 bits con tamaños y velocidades) permite reproducir estudios de trade-off entre tamaño, velocidad y calidad de salida, en particular observando la degradación del paquete de 3 bits.
- Uso en regiones y sistemas sin infraestructura GPU: la inferencia en CPU del dispositivo con cuatro hilos abre despliegues en hardware de bajo coste donde no se puede ejecutar un servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card ofrece mediciones propias de tamaño y velocidad, y una prueba de fidelidad frente a `transformers`:

| Paquete | Bits/peso | Tamaño | Velocidad en móvil (Dimensity 1200, CPU, 4 hilos) | Respuesta a "What is the capital of France?" |
|---|---|---|---|---|
| `Hunyuan-0.5B-Instruct-q16.xrt` | 16 | 1,08 GB | 14 tokens/s | "The capital of France is **Paris**." |
| `Hunyuan-0.5B-Instruct-q8.xrt` | 8 | 544 MB | 23 tokens/s | la misma |
| `Hunyuan-0.5B-Instruct-q6.xrt` | 6 | 475 MB | 23 tokens/s | la misma |
| `Hunyuan-0.5B-Instruct-q5.xrt` | 5 | 407 MB | 23 tokens/s | la misma |
| `Hunyuan-0.5B-Instruct-q4.xrt` | 4 | 340 MB | 31 tokens/s | la misma |
| `Hunyuan-0.5B-Instruct-q3.xrt` | 3 | 288 MB | 31 tokens/s | nombra París y añade frases falsas; redondeado con calibración |

Verificación de fidelidad reportada: coincidencia de token con `transformers` en 96/96 posiciones (paquete de 16 bits) y 40/40 textos de prueba en el tokenizador.

## Requisitos de hardware

- VRAM/RAM estimada según tamaño del paquete: 288 MB (3 bits) hasta 1,08 GB (16 bits) de pesos, más, aproximadamente, el búfer de contexto y el runtime XRT.
- Hardware probado: MediaTek Dimensity 1200 con GPU Mali-G77; la ejecución por defecto es en CPU (cuatro hilos), y en GPU las respuestas son idénticas pero la lectura de prompts es unas cuatro veces más lenta.
- Cabe en cualquier móvil moderno con 1-2 GB de memoria libre, aproximadamente, según la cuantización elegida.
- Despliegue: runtime XRT de XformAI (el formato `.xrt` no corresponde a vLLM, llama.cpp, Ollama ni TGI; no se dispone de información sobre otros runners).
- Latencia y throughput: 14 tokens/s (q16) y 23-31 tokens/s (q8-q3) en Dimensity 1200 a cuatro hilos; no disponibles para otras plataformas.
- En GPU de servidor o consumer: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hunyuan-0.5B-Instruct-xrt (este) | 0,5B | no disponible | `.xrt` (3-16 bits) | tencent-hunyuan-community | On-device, runtime XRT; paquetes de 288 MB a 1,08 GB |
| tencent/Hunyuan-0.5B-Instruct (base) | 0,5B | no disponible | safetensors (no disponible en detalle) | tencent-hunyuan-community | Modelo original en idioma de entrenamiento; sin empaquetado on-device |
| Alternativas de 0,5B con cuantización on-device (p. ej. familias en GGUF) | ~0,5B | no disponible | GGUF | no disponible | No hay datos de comparación proporcionados en la información disponible |

En ausencia de resultados de benchmarks y de datos de modelos directamente comparables en la información proporcionada, la comparativa se limita a la disponibilidad y formato. No se dispone de datos para comparar rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinación factual elevado por el tamaño (0,5B): la model card documenta que el paquete de 8 bits y el de 3 bits escribieron "la parte sur de la India" sobre el río Ganga; el autor advierte de tratar con cuidado los datos factuales a cualquier profundidad de bits.
- Degradación específica en cuantización muy baja: el paquete de 3 bits (288 MB), "redondeado con calibración", responde a la pregunta de prueba con frases falsas además de nombrar la capital correcta.
- Restricción geográfica de licencia: Tencent Hunyuan Community License no aplica en la Unión Europea, el Reino Unido ni Corea del Sur; debe leerse antes de cualquier uso comercial o despliegue en esas jurisdicciones.
- Licencia "other" con nombre `tencent-hunyuan-community`: no es una licencia open source estándar; los términos de uso comercial deben verificarse en el enlace de licencia del modelo base.
- Contexto máximo, idiomas soportados y capacidades multilingües no documentados en la información disponible; no se debe asumir su disponibilidad.
- Formato `.xrt` propietario: el despliegue queda limitado al runtime XRT; no hay información sobre conversión a GGUF, safetensors ni sobre integración con stacks estándar (vLLM, llama.cpp, Ollama).
- Ejecución en GPU del dispositivo (Mali-G77) penaliza la lectura de prompts (unas cuatro veces más lenta que CPU en el caso medido).
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin adopción ni validación comunitaria conocida.
- El tamaño del repo es de 3,1 GB, coherente con la suma de los seis paquetes; no indica el tamaño de un paquete individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XformAI-india/Hunyuan-0.5B-Instruct-xrt
- Modelo base: https://huggingface.co/tencent/Hunyuan-0.5B-Instruct
- Licencia (Hunyuan Community License): https://huggingface.co/tencent/Hunyuan-0.5B-Instruct/blob/main/LICENSE.txt
- Página del autor: https://huggingface.co/XformAI-india
