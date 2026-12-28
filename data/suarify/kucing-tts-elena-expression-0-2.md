# Suarify/kucing-tts-elena-expression-0.2

## Resumen

Kucing TTS Elena Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, orientado a la generación de voz expresiva mediante etiquetas de estilo y eventos insertadas en el texto. El modelo forma parte de la familia Kucing TTS y se distribuye en formato ONNX cuantizado con un tamaño de 8.462.021 bytes (8,46 MB), lo que lo sitúa entre los modelos de TTS ligeros aptos para inferencia en navegador o en hardware modesto.

El modelo se corresponde con la variante de voz "Elena" e incorpora etiquetas de expresión en malayo que modifican tono, volumen y velocidad de habla antes del vocoder mediante multiplicadores fijos, además de etiquetas de evento que insertan clips cortos con la voz de Elena. La versión 0.2 introduce un grafo compatible con WebGPU manteniendo los pesos sin cambios respecto a la 0.1.

Es relevante para desarrolladores que necesitan TTS en malayo con control de expresividad sin dependencias pesadas: el modelo se carga con la librería `kucing` y produce audio a partir de texto anotado con etiquetas, con licencia Apache-2.0 y un tamaño reducido que permite despliegues en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kucing TTS con vocoder; grafo ONNX compatible con WebGPU (arquitectura interna no detallada en la información disponible) |
| Parametros totales | no disponible (tamaño de fichero ONNX cuantizado: 8.462.021 bytes / 8,46 MB) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que pertenece a la familia Kucing TTS, utiliza un vocoder y se distribuye como grafo ONNX cuantizado. La versión 0.2 introduce un grafo seguro para WebGPU mientras que los pesos permanecen idénticos a los de la versión 0.1.

El mecanismo de expresión se implementa mediante etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`) que aplican multiplicadores fijos de tono, volumen y velocidad de habla antes del vocoder; según el autor, no se trata de emociones actuadas. Las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos con la voz de Elena. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz en malayo (`ms`) a partir de texto.
- Control de expresión mediante etiquetas de estilo en malayo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Inserción de eventos de voz mediante etiquetas: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Modificación de tono, volumen y velocidad de habla mediante multiplicadores fijos antes del vocoder.
- Inferencia mediante librería `kucing` cargando un único fichero ONNX cuantizado.
- Grafo ONNX compatible con WebGPU (versión 0.2).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo de texto).
- Capacidades multilingües: limitadas al malayo según la información disponible.

## Casos de uso

- Atención al cliente automatizada en malayo: el modelo permite generar respuestas de voz con tono adecuado al contexto (por ejemplo `[tenang]` para calmar a un usuario o `[kecewa]` para disculpas) gracias a las etiquetas de estilo, integrándose en un flujo de IVR o chatbot telefónico.
- Generación de audiolibros y narración: la combinación de etiquetas de estilo y eventos (`[ketawa]`, `[hela]`) permite añadir expresividad a diálagos y pasajes narrativos sin necesidad de un actor de voz.
- Prototipado de asistentes de voz para dispositivos con recursos limitados: al ser un ONNX cuantizado de 8,46 MB, puede desplegarse en navegadores o dispositivos embebidos mediante el grafo compatible con WebGPU.
- Accesibilidad y lectura de texto en malayo: conversión de contenido escrito a voz para usuarios con discapacidad visual, con control de velocidad y tono mediante etiquetas de estilo.
- Doblaje y producción de contenido para redes sociales: generación rápida de locuciones en malayo con matices expresivos para vídeos cortos, usando las etiquetas de emoción documentadas por el autor.
- Sistemas de alertas y notificaciones habladas: las etiquetas de eventos y estilo permiten generar mensajes de voz diferenciados según la urgencia (`[takut]`, `[terkejut]`) en aplicaciones de seguridad o monitorización.
- Pruebas de integración de TTS en pipelines web: la versión 0.2 con grafo WebGPU-safe facilita la validación de inferencia en el navegador antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha publicado una puntuación CER ni una puntuación de escucha separada para las variantes de expresión.

## Requisitos de hardware

- El fichero ONNX cuantizado ocupa 8,46 MB, por lo que la huella de memoria del modelo es muy reducida; no se dispone de cifras oficiales de VRAM para inferencia.
- Compatible con inferencia en CPU y en navegador mediante WebGPU (grafo WebGPU-safe en la versión 0.2).
- Cabe en GPU de consumo y en dispositivos embebidos por el tamaño del fichero; no se especifican modelos concretos de GPU en la información disponible.
- Despliegue: mediante la librería `kucing` cargando `onnx/model_quantized.onnx`; no se mencionan otros runtimes (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (TTS en malayo) ni datos de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El autor advierte de que las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad antes del vocoder y no representan emociones actuadas; el resultado expresivo puede ser más limitado que el de sistemas entrenados específicamente para emoción.
- No se ha publicado CER ni puntuación de escucha para las variantes de expresión, por lo que la calidad percibida no está validada de forma pública.
- El modelo está orientado exclusivamente al malayo (`ms`); no se documenta soporte para otros idiomas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada para un modelo TTS; no obstante, al ser una voz sintética, puede reflejar sesgos del dataset de entrenamiento, que no se detalla.
- La licencia Apache-2.0 permite uso comercial, pero el autor incluye una cláusula de exención: el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo, y Suarify no ofrece cobertura de responsabilidad por ningún uso.
- El autor solicita indicar explícitamente cuando se utilice voz sintética en las salidas.
- No se especifica la longitud máxima de texto por inferencia ni el formato de salida de audio.
- El repositorio figura con tamaño 0,0 GB en los metadatos, aunque el fichero ONNX citado ocupa 8,46 MB; conviene verificar la disponibilidad real de los ficheros al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-expression-0.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
