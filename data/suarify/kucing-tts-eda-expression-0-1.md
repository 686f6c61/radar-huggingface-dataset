# Suarify/kucing-tts-eda-expression-0.1

## Resumen

Kucing TTS — Eda Expression 0.1 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado bajo licencia Apache-2.0. Se trata de un modelo compacto orientado a la expresividad: incorpora etiquetas de estilo y de evento que modifican la prosodia (F0, velocidad y energía) antes del vocoder, y en el caso de los eventos insertan fragmentos de audio cortos interpretados con la voz del personaje "Eda". El modelo se distribuye en formato ONNX cuantizado con un tamaño de 8,46 MB, lo que lo hace apto para despliegue en entornos con recursos muy limitados.

El modelo forma parte del ecosistema "kucing-tts" y se apoya en la arquitectura StyleTTS 2 (según la etiqueta `style_text_to_speech_2`), una familia de modelos TTS que separa la generación de estilos prosódicos de la síntesis final mediante un vocoder. La innovación principal de esta variante es la exposición de un conjunto cerrado de etiquetas en malayo que el usuario puede intercalar en el texto de entrada para controlar la emoción y añadir eventos sonoros como risas o suspiros.

Es relevante por su tamaño reducido (8,46 MB en ONNX cuantizado), su licencia permisiva y su enfoque en un idioma con poca cobertura en TTS de calidad (malayo, código `ms`). No obstante, la información pública disponible es muy escasa: no se documentan parámetros totales, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (text-to-speech con control de estilo), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado) |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS 2, una arquitectura de síntesis de voz que descompone el proceso en dos etapas: un generador de estilo que produce representaciones prosódicas (F0, duración, energía) y un decodificador acústico seguido de un vocoder que convierte las representaciones en forma de onda. La variante "Eda Expression" añade una capa de control simbólico: las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, etc.) modifican F0, velocidad y energía antes de pasar por el vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos grabados o sintetizados con la voz de Eda.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta el proceso de alineación prosódica ni el vocoder concreto empleado más allá de la referencia a StyleTTS 2. El modelo se distribuye exclusivamente como ONNX cuantizado, sin pesos en safetensors ni GGUF.

## Capacidades

- Síntesis de voz en malayo a partir de texto con control explícito de emoción mediante etiquetas de estilo: `[sedih]` (triste), `[gembira]` (feliz), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorpresa), `[tenang]` (calma), `[keliru]`/`[bingung]` (confusión), `[kecewa]` (decepción) y `[penat]` (cansancio).
- Inserción de eventos sonoros no verbales: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto) y `[tercungap]` (jadeo).
- Control prosódico indirecto: las etiquetas de estilo alteran F0, velocidad y energía de la locución.
- Inferencia mediante la librería `kucing` con una única llamada (`Kucing('onnx/model_quantized.onnx')`).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada al malayo; no se indica soporte de otros idiomas.

## Casos de uso

- Síntesis de voz para asistentes conversacionales en malayo: el modelo permite generar respuestas habladas con entonación emocional ajustable, útil en sistemas de atención al cliente donde el tono afecta a la percepción del usuario.
- Audiolibros y narración expresiva: la posibilidad de alternar etiquetas como `[tenang]`, `[sedih]` o `[gembira]` entre fragmentos permite narrar diálogos y escenas con variación emocional sin cambiar de modelo.
- Videojuegos y experiencias interactivas: las etiquetas de evento (`[ketawa]`, `[nangis]`, `[tercungap]`) permiten generar reacciones vocales breves para personajes no jugadores sin grabar clips adicionales.
- Contenido para redes sociales y podcasts: generación rápida de voces en off en malayo con matices emocionales, adecuada para prototipado de contenido antes de una locución profesional.
- Accesibilidad y lectura de textos: conversión de texto a voz para personas con discapacidad visual en malayo, con la posibilidad de modular el tono según el contenido (por ejemplo, `[tenang]` en textos informativos).
- Prototipado de interfaces de voz: su tamaño de 8,46 MB y su formato ONNX permiten integrarlo en aplicaciones de escritorio o web mediante ONNX Runtime, con latencia baja y sin dependencia de GPU.
- Investigación en TTS expresivo: sirve como punto de partida para estudiar el efecto de etiquetas simbólicas sobre la prosodia en un idioma con pocos recursos, dado que la arquitectura StyleTTS 2 está bien documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ONNX cuantizado ocupa 8,46 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con ONNX Runtime. Cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde (Raspberry Pi, móviles) si el runtime ONNX está disponible.
- Opciones de despliegue: ONNX Runtime, librería `kucing` (referenciada en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Tamano | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| Kucing TTS — Eda Expression 0.1 | TTS StyleTTS 2 (ONNX) | Malayo | 8,46 MB (cuantizado) | Apache-2.0 | no aplica | Etiquetas de estilo y evento |
| Coqui TTS (XTTS v2) | TTS | Multilingüe | ~1,8 GB | Coqui Public Model License (no comercial) | no aplica | Clonación de voz zero-shot, sin etiquetas emocionales simbólicas |
| Piper TTS | TTS (VITS) | Multilingüe | 20–100 MB por voz | MIT | no aplica | Enfoque en velocidad y despliegue en CPU, sin control emocional simbólico |
| StyleTTS 2 (original) | TTS StyleTTS 2 | Inglés principalmente | ~100 MB | MIT | no aplica | Referencia arquitectónica; sin etiquetas en malayo |

La comparación es aproximada: no se dispone de métricas objetivas (MOS, WER) para el modelo de Suarify, por lo que la comparativa se limita a parámetros estructurales y de licencia.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan parámetros, datos de entrenamiento, vocoder ni métricas de calidad, lo que dificulta evaluar su robustez en producción.
- Riesgo de alucinación acústica: como todo modelo TTS, puede producir pronunciaciones incorrectas o artefactos en palabras fuera del vocabulario de entrenamiento.
- Cobertura limitada al malayo: no se garantiza un comportamiento correcto con textos en otros idiomas o con mezcla de lenguas.
- Las etiquetas de estilo y evento son un conjunto cerrado; su efecto prosódico puede ser inconsistente según el contexto y la longitud del texto.
- No se documentan sesgos de género, edad o acento en la voz generada, pero al tratarse de una voz concreta ("Eda") es probable que herede las características del hablante de referencia.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo derivado de StyleTTS 2 conviene verificar que las dependencias (vocoder, librería `kucing`) mantengan licencias compatibles.
- El repositorio tiene 0,0 GB de tamaño reportado y solo 46 descargas, lo que sugiere un modelo muy reciente y poco validado por la comunidad.
- No se especifica la versión de ONNX Runtime ni la compatibilidad con distintas plataformas; la integración depende de la librería `kucing`, cuya documentación no se enlaza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-eda-expression-0.1
- StyleTTS 2 (paper de referencia): https://arxiv.org/abs/2306.07691
- StyleTTS 2 (repositorio): https://github.com/yl4579/StyleTTS2
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado enlaces adicionales (blog, demo, repositorio de la librería `kucing`) en la información disponible.
