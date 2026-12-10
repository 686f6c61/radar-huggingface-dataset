# Suarify/kucing-tts-gary-expression-0.2

## Resumen

Kucing TTS: Gary Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado específicamente al idioma malayo. Se trata de una variante del modelo base Kucing TTS que incorpora etiquetas de expresión ("style tags") que modifican el tono, el volumen y la velocidad del habla antes del vocoder mediante multiplicadores fijos, además de etiquetas de evento que insertan fragmentos cortos de audio con la voz del personaje Gary.

El modelo es de tamaño muy reducido: el archivo ONNX cuantizado ocupa 8,46 MB (8.462.021 bytes), lo que lo sitúa en la categoría de modelos ligeros aptos para ejecución en navegador o dispositivos con recursos limitados. La versión 0.2 mantiene los pesos de la 0.1 e introduce un grafo compatible con WebGPU, lo que facilita su despliegue en entornos web.

Su relevancia radica en la combinación de un tamaño mínimo, licencia Apache-2.0 permisiva y soporte de expresiones estilísticas parametrizadas para malayo, un idioma con relativamente pocos recursos en TTS open source. No obstante, el autor indica explícitamente que no se han publicado métricas de CER ni puntuaciones de escucha subjetiva para las variantes de expresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (según tag `style_text_to_speech_2`), exportada a ONNX |
| Parametros totales | no disponible (pesos cuantizados de 8,46 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura StyleTTS 2, según la etiqueta `style_text_to_speech_2` de Hugging Face, y se distribuye como grafo ONNX cuantizado. StyleTTS 2 es una arquitectura de TTS que combina un modelo de difusión para la generación de estilos y un decoder basado en vocoder, permitiendo control de prosodia mediante vectores de estilo. En esta variante, las etiquetas de estilo (`[sedih]`, `[gembira]`, etc.) no modelan emociones actuadas de forma aprendida, sino que aplican multiplicadores fijos sobre el tono, el volumen y la velocidad del habla antes de pasar por el vocoder. Las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos pregrabados con la voz del personaje Gary.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la versión 0.2 mantiene los pesos sin cambios respecto a la 0.1 y solo actualiza el grafo para ser compatible con WebGPU. No se documentan innovaciones técnicas adicionales más allá del control estilístico por multiplicadores y la inserción de eventos.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida de audio.
- Control de expresión mediante etiquetas de estilo: `[sedih]` (triste), `[gembira]` (feliz), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorprendido), `[tenang]` (tranquilo), `[keliru]`/`[bingung]` (confundido), `[kecewa]` (decepcionado), `[penat]` (cansado).
- Inserción de eventos sonoros con la voz del personaje: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Ejecución en navegador mediante ONNX Runtime Web con soporte WebGPU (grafo compatible desde la versión 0.2).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Síntesis de voz para asistentes conversacionales en malayo: el modelo permite generar respuestas habladas con matices expresivos (tristeza, alegría, enfado) mediante etiquetas inline, adecuado para chatbots de voz con recursos limitados.
- Lectura de contenido con prosodia variable: artículos, noticias o mensajes que requieran cambios de tono y velocidad según el fragmento, usando las etiquetas de estilo para modular la entrega.
- Aplicaciones web de accesibilidad: al ejecutarse como ONNX compatible con WebGPU, puede integrarse en el navegador para leer texto en voz alta a usuarios con discapacidad visual sin depender de servicios en la nube.
- Generación de audio para videojuegos o contenidos interactivos: las etiquetas de evento (risa, suspiro, llanto) permiten insertar reacciones cortas del personaje Gary en diálogos sin necesidad de grabaciones adicionales.
- Prototipado rápido de voces para doblaje o previsualización: el tamaño de 8,46 MB permite iterar localmente en portátiles o dispositivos de gama baja antes de recurrir a modelos mayores.
- Demos educativas de TTS: útil para enseñar control prosódico parametrizado y despliegue de modelos ONNX en entornos con pocos recursos, dado su tamaño y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ha publicado ninguna métrica de CER (character error rate) ni puntuación de escucha subjetiva para las variantes de expresión.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB; el archivo ONNX cuantizado ocupa 8,46 MB y el modelo puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para aceleración, cualquier GPU con soporte WebGPU (por ejemplo, integradas modernas o tarjetas de gama media) es suficiente.
- Cabe en cualquier GPU de consumo, incluidas las más modestas, y también en dispositivos móviles y navegadores.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web con WebGPU), mediante la librería `kucing` del autor (`from kucing import Kucing`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kucing TTS: Gary Expression 0.2 | no disponible (8,46 MB ONNX) | no disponible | Malayo | Apache-2.0 | ONNX |
| Kucing TTS base (Suarify) | no disponible | no disponible | Malayo | no disponible | no disponible |
| StyleTTS 2 (original) | no disponible | no disponible | Inglés principalmente | MIT (repositorio original) | PyTorch |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a aspectos de licencia, formato y cobertura de idioma.

## Limitaciones y advertencias

- Solo soporta malayo (ms); no se ha validado para otros idiomas.
- Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad, no emociones actuadas de forma aprendida; el resultado puede sonar artificial en comparación con modelos expresivos entrenados.
- No se han publicado métricas objetivas (CER) ni evaluaciones de escucha subjetiva, por lo que la calidad real de la síntesis no está cuantificada.
- Riesgo de alucinación o pronunciación incorrecta en textos con palabras poco frecuentes, nombres propios o préstamos lingüísticos no vistos en entrenamiento (no documentado).
- El modelo es sintético: el autor pide indicar explícitamente que la voz es generada cuando se utilice.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las condiciones de los clips de evento y de la voz del personaje Gary, que podrían tener restricciones adicionales no detalladas.
- El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere que los archivos pueden no estar completamente subidos o que el peso es mínimo; verificar la disponibilidad de `onnx/model_quantized.onnx` antes de integrarlo en producción.
- No apto para tareas distintas de TTS: no realiza razonamiento, generación de texto, código ni visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-expression-0.2
- Repositorio de StyleTTS 2 (arquitectura base): no disponible en la información proporcionada
- Documentación de ONNX Runtime Web: no disponible en la información proporcionada
- Librería `kucing` del autor: no disponible en la información proporcionada
