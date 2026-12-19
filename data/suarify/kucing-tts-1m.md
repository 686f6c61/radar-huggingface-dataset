# Suarify/kucing-tts-1m

## Resumen

Kucing TTS 1M es un sistema de síntesis de voz (text-to-speech) en malayo de Malasia desarrollado por Suarify, distribuido como ocho grafos ONNX independientes, uno por voz. Cada grafo ocupa menos de 1.000.000 de bytes (aproximadamente 1 MB), lo que lo convierte en un modelo extremadamente compacto pensado para inferencia local y en entornos con recursos muy limitados. Genera audio mono a 24 kHz a partir de texto normalizado en malayo.

El modelo deriva de la serie Suarify Kucing 0.2 y emplea una arquitectura compacta con empaquetado de pesos en precisión mixta, un predictor compartido de timing y pitch, y un decodificador específico por voz ajustado sobre activaciones intermedias del modelo grande correspondiente. La entrada al grafo ONNX incluye tokens de texto, controles escalares o por token de velocidad, escala de F0 y energía, y la salida es una forma de onda en coma flotante.

Su relevancia radica en la combinación de tamaño mínimo (sub-1 MB por voz), licencia Apache 2.0 y soporte de controles de expresión mediante etiquetas de estilo y eventos de audio pregrabados, lo que permite desplegar TTS en malayo en dispositivos con memoria muy restringida sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX compacto derivado de la serie Suarify Kucing 0.2; predictor compartido de timing y pitch más decodificador específico por voz) |
| Parámetros totales | No disponible (cada grafo ONNX ocupa menos de 1.000.000 de bytes; el número de parámetros no se indica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TTS); el frontend limita cada fragmento a 402 tokens incluyendo tokens de frontera |
| Tipos de cuantización | Pesos empaquetados en precisión mixta; el archivo distribuido es `model_quantized.onnx` |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`), un grafo por voz |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es una versión compacta derivada de la serie Suarify Kucing 0.2. Cada voz se implementa como un grafo ONNX independiente que combina un predictor compartido de timing y pitch con un decodificador específico de voz ajustado a partir de activaciones intermedias del modelo grande correspondiente. Los pesos se empaquetan en precisión mixta para reducir el tamaño en disco por debajo de 1 MB por voz. El frontend de normalización de texto en malayo y generación de fonemas, así como las utilidades WAV, están adaptados de Suarify Kucing TTS JS.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. Los controles de estilo (`[gembira]`, `[sedih]`, `[tenang]`, etc.) ajustan pitch, énfasis y timing mediante reglas diseñadas, no mediante entrenamiento con emociones actuadas. Los eventos `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]` insertan grabaciones de audio opcionales por voz. La interfaz del modelo acepta `input_ids` (int64, forma [1,T] con tokens de frontera a cero), y controles `speed`, `f0_scale` y `energy` (float32, escalares o por token), devolviendo una forma de onda mono en coma flotante.

## Capacidades

- Síntesis de voz en malayo (ms) a 24 kHz, mono, con ocho voces distintas: Seri, Elena, Omar, Eda, Arif, Danial, Gary y Gita.
- Control de expresión mediante etiquetas de estilo: `[neutral]`, `[reset]`, `[gembira]`, `[sedih]`, `[tenang]`, `[keliru]`, `[terkejut]`, `[kecewa]`, `[marah]`, `[takut]` y `[penat]`. El estilo permanece activo hasta la siguiente etiqueta de estilo o de reinicio.
- Inserción de eventos de audio pregrabados por voz: `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]`.
- Control escalar o por token de velocidad, escala de F0 y energía.
- Generación por fragmentos mediante la interfaz `stream` (límite de 402 tokens por fragmento, incluyendo fronteras).
- Normalización de texto en malayo y generación de fonemas mediante el frontend incluido (`src/frontend.js`).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Avisos y anuncios en malayo en dispositivos embebidos: cada voz ocupa menos de 1 MB en disco, por lo que puede integrarse en firmware o aplicaciones móviles con almacenamiento muy limitado para leer mensajes cortos en voz alta sin conexión.
- Atención al cliente en malayo con respuestas pregrabadas dinámicamente: el modelo permite generar frases de confirmación o saludo con control de estilo (`[tenang]`, `[gembira]`) para prompts de voz en centralitas o IVR locales.
- Lectura de notificaciones y accesibilidad: integración en aplicaciones que leen en voz alta mensajes de texto en malayo para usuarios con discapacidad visual, aprovechando el tamaño reducido y la inferencia local con ONNX Runtime.
- Generación de audio para contenidos educativos o de aprendizaje de idiomas: producción de clips de pronunciación en malayo con distintas voces y estilos, útil para materiales de práctica auditiva.
- Prototipado de asistentes de voz en malayo: el modelo sirve como componente TTS ligero en pipelines de voz (ASR + LLM + TTS) ejecutados en local o en el navegador mediante la demo de Spaces.
- Señalización y megafonía en comercios o transporte: generación de avisos breves con eventos de audio (`[ketawa]`, `[hela]`) para mensajes informales o de atención al público en malayo.
- Pruebas de integración en CI: el repositorio incluye `npm test` para verificar el frontend, todas las voces, estilos y archivos de eventos, lo que permite validar el pipeline TTS en integración continua antes de desplegar cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que los ocho grafos superaron la validación de ONNX y pruebas locales de síntesis de voz, y que pruebas de escucha cortas y comprobaciones automáticas de transcripción detectaron ocasionalmente palabras omitidas o cambiadas, especialmente en preguntas cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card advierte que la inferencia requiere más memoria que el tamaño en disco (menos de 1 MB por voz), ya que el tamaño excluye ONNX Runtime, el frontend compartido de texto en malayo y las grabaciones de eventos opcionales por voz.
- GPU recomendadas: no disponible; por el tamaño del modelo, la inferencia en CPU es viable con ONNX Runtime, aunque no se publican cifras de latencia ni throughput.
- ¿Cabe en GPU consumer? Sí, con margen amplio, dado que cada grafo pesa menos de 1 MB; no se especifican modelos concretos de GPU.
- Opciones de despliegue: ONNX Runtime (ejemplo en Node.js 22 o superior incluido en el repositorio con `speak.mjs`), demo en navegador mediante Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a características objetivas del propio modelo:

| Modelo | Tamaño por voz | Idioma | Licencia | Formato | Contexto / límite |
|---|---|---|---|---|---|
| Kucing TTS 1M | < 1 MB (ONNX) | Malayo (ms) | Apache 2.0 | ONNX | 402 tokens por fragmento |
| Alternativas de TTS en malayo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pruebas de escucha y transcripción automática detectaron ocasionalmente palabras omitidas o cambiadas, especialmente en preguntas cortas; se recomienda revisar de oído nombres propios, números y prompts dirigidos a clientes.
- La expresión puede sonar exagerada; los estilos se aplican mediante reglas de pitch, énfasis y timing, sin entrenamiento con emociones actuadas.
- Solo se ha validado el malayo; otros idiomas y la síntesis entre idiomas no están validados.
- El tamaño en disco excluye ONNX Runtime, el frontend compartido y las grabaciones de eventos, por lo que el consumo real de memoria es mayor que el tamaño del archivo.
- El frontend limita cada fragmento a 402 tokens incluyendo fronteras, lo que condiciona la longitud máxima por petición.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se indican restricciones adicionales.
- Se recomienda divulgar que la voz es sintética cuando los oyentes puedan confundirla con una grabación humana.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se indica como 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que la métrica no refleja el contenido real; conviene verificar la disponibilidad de los archivos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-1m
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-1m
- Lista de voces y checksums: https://huggingface.co/Suarify/kucing-tts-1m/blob/main/voices.json
- Modelos fuente: https://huggingface.co/Suarify/kucing-tts-1m/blob/main/SOURCES.txt
- Ejemplo de voz Seri: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/seri/onnx/model_quantized.onnx
- Ejemplo de voz Elena: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/elena/onnx/model_quantized.onnx
- Ejemplo de voz Omar: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/omar/onnx/model_quantized.onnx
- Ejemplo de voz Eda: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/eda/onnx/model_quantized.onnx
- Ejemplo de voz Arif: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/arif/onnx/model_quantized.onnx
- Ejemplo de voz Danial: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/danial/onnx/model_quantized.onnx
- Ejemplo de voz Gary: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/gary/onnx/model_quantized.onnx
- Ejemplo de voz Gita: https://huggingface.co/Suarify/kucing-tts-1m/resolve/main/voices/gita/onnx/model_quantized.onnx
