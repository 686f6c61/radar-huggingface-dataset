# Suarify/kucing-tts-arif-expression-0.2

## Resumen

Kucing TTS — Arif Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado bajo licencia Apache-2.0. Se trata de un modelo compacto orientado a la generación de audio con control de expresividad mediante etiquetas de estilo y de evento insertadas en el texto de entrada. El modelo forma parte del ecosistema Kucing TTS y se distribuye en formato ONNX cuantizado con un tamaño de 8,46 MB, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados, incluidos navegadores mediante WebGPU.

La versión 0.2 no introduce cambios en los pesos respecto a la 0.1: la actualización se centra en hacer el grafo ONNX compatible con WebGPU, eliminando operaciones en float64 y acotando los límites de los slices de int64. El modelo está especializado exclusivamente en malayo (`ms`) y su función principal es la conversión de texto a voz con matices emocionales, un nicho poco cubierto por los modelos TTS multilingües de gran tamaño.

Su relevancia radica en la combinación de un tamaño mínimo, licencia permisiva y control expresivo explícito mediante etiquetas, lo que permite integrarlo en aplicaciones de asistencia por voz, narración o agentes conversacionales en malayo sin depender de infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS basado en StyleTTS 2, segun tag `style_text_to_speech_2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `style_text_to_speech_2`, lo que sugiere una arquitectura derivada de StyleTTS 2, un sistema TTS que separa la generación de estilo (prosodia, F0, energía) de la síntesis acústica y la vocoderización. Según la descripción del autor, las etiquetas de estilo modifican F0, velocidad y energía antes del vocoder, mientras que las etiquetas de evento insertan clips cortos pregenerados con la voz de Arif. El pipeline completo se ejecuta a través de la librería `kucing`, que carga el archivo ONNX cuantizado.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino con preferencias. La versión 0.2 mantiene los pesos idénticos a la 0.1 y solo modifica el grafo exportado a ONNX para garantizar compatibilidad con WebGPU: se eliminan operaciones en float64 y se acotan los índices de los slices de int64. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en malayo a partir de texto plano.
- Control expresivo mediante etiquetas de estilo: `[sedih]` (triste), `[gembira]` (feliz), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorpresa), `[tenang]` (calma), `[keliru]`/`[bingung]` (confusión), `[kecewa]` (decepción), `[penat]` (cansancio).
- Inserción de eventos sonoros vocales: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Modificación de F0, velocidad y energía según la etiqueta de estilo antes de la vocoderización.
- Ejecución en navegador mediante WebGPU gracias al grafo ONNX adaptado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente TTS.
- No dispone de capacidades multimodales de entrada (solo texto) ni de clonación de voz documentada.

## Casos de uso

- Asistentes de voz en malayo para aplicaciones móviles: el modelo puede generar respuestas habladas con matices emocionales (`[tenang]`, `[gembira]`) en tiempo real gracias a su tamaño de 8,46 MB y su ejecución ONNX.
- Narración de audiolibros y contenido editorial: la inserción de etiquetas de estilo permite dar entonación variable a párrafos largos y añadir eventos como `[ketawa]` o `[hela]` en diálogos.
- Sistemas de atención al cliente automatizada en malayo: integrado en un pipeline de IVR o chatbot, puede reproducir respuestas con tono empático (`[sedih]`, `[tenang]`) para mejorar la percepción del usuario.
- Contenido para redes sociales y vídeos cortos: generación rápida de locuciones con expresividad marcada sin necesidad de estudio de grabación.
- Videojuegos y experiencias interactivas: diálogos de personajes no jugadores (NPC) con estados emocionales dinámicos seleccionados por el motor del juego mediante etiquetas.
- Accesibilidad: lectura de texto en voz alta para usuarios con discapacidad visual en aplicaciones malayas, con control de tono para distintos contextos (noticias, alertas, instrucciones).
- Prototipado de interfaces de voz: al ser un modelo ligero y con licencia Apache-2.0, permite iterar rápidamente en el diseño de experiencias conversacionales sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX cuantizado ocupa 8,46 MB y el grafo es compatible con ejecución en CPU y WebGPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para ejecución en navegador se recomienda un dispositivo con soporte WebGPU (Chrome/Edge recientes).
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) e incluso en dispositivos móviles con WebGPU.
- Opciones de despliegue: ONNX Runtime (CPU o WebGPU), librería `kucing` (Python), integración en navegador mediante WebGPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño reducido sugiere latencias bajas en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|---|
| Kucing TTS Arif Expression 0.2 | no disponible | no disponible | ms | Apache-2.0 | ONNX | 8,46 MB |
| XTTS-v2 (Coqui) | ~467 M | no aplica | multilingüe (17) | CPML (no comercial) | PyTorch | ~1,8 GB |
| Piper TTS | variable (5-20 M) | no aplica | multilingüe | MIT | ONNX | 20-60 MB |
| StyleTTS 2 | ~50 M (estimado) | no aplica | inglés principalmente | MIT | PyTorch | ~200 MB |

La comparativa se basa en características públicas de modelos TTS de propósito general; no se dispone de datos de rendimiento comparativo (MOS, similitud de hablante) para Kucing TTS Arif Expression. Frente a XTTS-v2, Kucing TTS es mucho más ligero y con licencia permisiva, pero limitado al malayo y sin clonación de voz documentada. Frente a Piper, ofrece control expresivo por etiquetas, una funcionalidad que Piper no incluye de serie.

## Limitaciones y advertencias

- El modelo solo soporta malayo (`ms`); no se ha validado para otros idiomas y probablemente produzca resultados deficientes fuera de él.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos no especificados, puede reflejar sesgos prosódicos o de pronunciación del corpus utilizado.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero la síntesis puede producir artefactos acústicos o pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor no proporciona garantías sobre la calidad o idoneidad para producción.
- Las etiquetas de evento insertan clips pregrabados de la voz de Arif, lo que puede generar discontinuidades tímbricas si no se gestionan adecuadamente.
- No se dispone de información sobre el proceso de entrenamiento, lo que dificulta evaluar la robustez ante entradas ruidosas o dominios especializados.
- El modelo está marcado como "independent Suarify model", sin relación con otros modelos Kucing TTS, lo que limita la comparabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-arif-expression-0.2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
