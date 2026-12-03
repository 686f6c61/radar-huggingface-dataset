# Suarify/kucing-tts-gary-expression-0.1

## Resumen

Kucing TTS — Gary Expression 0.1 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo independiente de la familia Kucing TTS, orientado a la generación de audio hablado con control expresivo mediante etiquetas de estilo insertadas en el texto de entrada. El modelo emplea la arquitectura StyleTTS 2 (etiquetada como `style_text_to_speech_2`) y se distribuye en formato ONNX cuantizado de 8,46 MB, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados.

La característica principal del modelo es el control de expresión mediante etiquetas en línea: las etiquetas de estilo modifican la frecuencia fundamental (F0), la velocidad y la energía antes del vocoder, mientras que las etiquetas de evento insertan clips cortos con la voz del personaje Gary. Esto permite generar habla con matices emocionales (tristeza, alegría, enfado, miedo, sorpresa, calma, confusión, decepción, cansancio) y eventos sonoros (risa, suspiro, llanto, jadeo) sin necesidad de un modelo separado para cada emoción.

El modelo está orientado exclusivamente al idioma malayo (`ms`) y su tamaño reducido (8,46 MB en ONNX cuantizado) sugiere un uso en aplicaciones de voz en tiempo real, asistentes embebidos o prototipos de personajes conversacionales. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (`style_text_to_speech_2`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Tamaño del artefacto | 8,46 MB (ONNX cuantizado) |
| Tarea | text-to-speech con control expresivo |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS 2, una arquitectura de síntesis de voz que separa el contenido lingüístico del estilo prosódico mediante un codificador de estilo y un decodificador acústico, seguido de un vocoder. En esta variante, las etiquetas de estilo insertadas en el texto (`[sedih]`, `[gembira]`, `[marah]`, etc.) se utilizan para modificar parámetros prosódicos como F0, velocidad y energía antes de la etapa del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos pregrabados o sintetizados con la voz del personaje Gary.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo se distribuye como un artefacto ONNX cuantizado de 8,46 MB, lo que indica una optimización agresiva para inferencia en CPU o dispositivos de bajos recursos. No se han publicado detalles técnicos adicionales sobre el proceso de entrenamiento en la información disponible.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida de audio.
- Control expresivo mediante etiquetas de estilo en línea: `[sedih]` (triste), `[gembira]` (alegre), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorpresa), `[tenang]` (calma), `[keliru]`/`[bingung]` (confusión), `[kecewa]` (decepción), `[penat]` (cansancio).
- Inserción de eventos sonoros con la voz del personaje: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Modificación de prosodia (F0, velocidad, energía) según la etiqueta de estilo.
- Inferencia mediante la librería `kucing` en Python, cargando el archivo ONNX.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Personajes conversacionales en malayo: el modelo permite dotar a un chatbot o asistente de voz de una personalidad expresiva con emociones y eventos sonoros, usando las etiquetas de estilo para modular la respuesta según el contexto de la conversación.
- Audiolibros y narración expresiva: un narrador puede insertar etiquetas como `[sedih]` o `[tenang]` en pasajes concretos para adaptar la entonación al tono del relato, sin necesidad de grabar múltiples versiones.
- Prototipos de voz para videojuegos: el tamaño reducido (8,46 MB) y el formato ONNX permiten integrar el modelo en motores de juego o entornos embebidos para generar diálogos de personajes con estados emocionales.
- Asistentes de voz embebidos: al ser un modelo ONNX cuantizado de pequeño tamaño, puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, móviles, sistemas empotrados) para respuestas habladas en malayo.
- Accesibilidad y lectura de texto: conversión de texto a voz con matices emocionales para aplicaciones de lectura asistida dirigidas a usuarios malayoparlantes.
- Contenido para redes sociales y demos: generación rápida de clips de voz con expresiones y eventos (risa, suspiro) para vídeos cortos, pódcast o maquetas de personajes.
- Pruebas de concepto de TTS expresivo: investigadores que necesiten un modelo ligero y de licencia permisiva para experimentar con control prosódico mediante etiquetas en línea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que la huella de memoria es muy reducida y probablemente apta para CPU.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, e incluso la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del artefacto.
- Opciones de despliegue: ONNX Runtime a través de la librería `kucing` (según el ejemplo de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje, no a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS expresivo en malayo) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo solo soporta malayo (`ms`); no se ha documentado soporte para otros idiomas.
- No se dispone de información sobre sesgos en los datos de entrenamiento ni sobre el rango de voces o acentos cubiertos.
- Riesgo de alucinación no aplica en el sentido habitual de los modelos de lenguaje, pero la calidad de la prosodia y la naturalidad del audio pueden degradarse con textos largos o etiquetas mal colocadas.
- No se documentan límites de longitud de texto de entrada ni de contexto; se desconoce el comportamiento con entradas extensas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye como artefacto ONNX sin detalles sobre el dataset de entrenamiento, lo que puede plantear dudas sobre la procedencia de los datos de voz.
- El modelo se presenta como "independent Suarify model"; no se garantiza compatibilidad con otras variantes de la familia Kucing TTS.
- El repositorio tiene un tamaño de 0,0 GB y 48 descargas en el momento de la consulta, lo que sugiere un modelo muy reciente y con poca validación comunitaria.
- No se han publicado benchmarks ni evaluaciones objetivas de calidad (MOS, similitud de hablante, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-expression-0.1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
