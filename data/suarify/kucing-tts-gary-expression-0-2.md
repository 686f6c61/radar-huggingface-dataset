# Suarify/kucing-tts-gary-expression-0.2

## Resumen

Kucing TTS — Gary Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado exclusivamente al idioma malayo (`ms`). Se trata de una variante del sistema Kucing TTS que incorpora etiquetas de expresión en línea dentro del texto de entrada: las etiquetas de estilo modifican la frecuencia fundamental (F0), la velocidad y la energía de la señal antes del vocoder, mientras que las etiquetas de evento insertan clips cortos con la voz del personaje "Gary". El modelo se distribuye como un único archivo ONNX cuantizado de 8,46 MB, lo que lo sitúa en la categoría de TTS ultraligero.

La versión 0.2 no modifica los pesos respecto a la 0.1: el cambio es exclusivamente de compatibilidad, con un grafo "WebGPU-safe" que elimina operaciones en float64 y acota los límites de los slices int64, lo que permite ejecutarlo en entornos de navegador con aceleración WebGPU. La licencia es Apache-2.0 y el autor lo declara un modelo independiente de Suarify.

Por su tamaño y su enfoque en control expresivo mediante etiquetas léxicas, el modelo es relevante para prototipos de voz con matices emocionales en malayo, aplicaciones embebidas y demos en navegador, más que para producción multilingüe de alta fidelidad. No se dispone de información publicada sobre arquitectura interna, datos de entrenamiento ni métricas de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS estilo StyleTTS 2 según el tag `style_text_to_speech_2`; grafo ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | modelo cuantizado en ONNX (`onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de parámetros ni la composición del dataset de entrenamiento. El tag `style_text_to_speech_2` sugiere una base de tipo StyleTTS 2, un paradigma de TTS que separa el modelado de estilo (prosodia, emoción) del contenido lingüístico y aplica el estilo antes del vocoder. La model card confirma ese flujo: las etiquetas de estilo ajustan F0, velocidad y energía antes de la síntesis final, y las etiquetas de evento insertan clips pregrabados o generados con la voz del personaje.

El artefacto distribuido es un grafo ONNX cuantizado de 8,46 MB. La versión 0.2 mantiene los pesos de la 0.1 y solo reescribe el grafo para eliminar operaciones float64 y acotar los índices de slice int64, lo que lo hace compatible con ejecución en WebGPU. No hay información sobre número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Síntesis de voz en malayo a partir de texto plano.
- Control expresivo mediante etiquetas de estilo insertadas en el texto: `[sedih]` (triste), `[gembira]` (feliz), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorpresa), `[tenang]` (calma), `[keliru]`/`[bingung]` (confuso), `[kecewa]` (decepcionado), `[penat]` (cansado).
- Etiquetas de evento que insertan clips cortos con la voz de Gary: `[ketawa]` (risa), `[hela]` (resoplido), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Ejecución en navegador mediante WebGPU gracias al grafo compatible de la versión 0.2.
- Integración mediante la librería Python `kucing` (`from kucing import Kucing`).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Prototipos de asistentes de voz en malayo: el modelo permite generar respuestas habladas con matiz emocional insertando etiquetas de estilo en el texto, útil para validar la experiencia conversacional antes de invertir en un TTS de mayor calidad.
- Demos web en navegador: al ser un ONNX de 8,46 MB compatible con WebGPU, puede cargarse en una página y sintetizar voz en el cliente sin backend, reduciendo latencia y coste de infraestructura.
- Contenido educativo o infantil: la voz del personaje Gary y las etiquetas de evento (risa, llanto, jadeo) encajan en narraciones o aplicaciones interactivas para público infantil en malayo.
- Audiolibros y narración expresiva: las etiquetas de estilo permiten alternar tono triste, alegre o tenso en pasajes concretos sin reentrenar el modelo.
- Accesibilidad y lectura de texto: integración en lectores de pantalla o aplicaciones de lectura en malayo donde el tamaño reducido del modelo permite ejecución local en dispositivos modestos.
- Pruebas automatizadas de pipelines de audio: su formato ONNX y su tamaño permiten incluirlo en tests de integración de sistemas TTS sin depender de servicios externos.
- Videojuegos y avatares: la combinación de voz de personaje y clips de evento facilita diálogos con reacciones sonoras breves en prototipos de juegos en malayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que cabe holgadamente en cualquier GPU consumer y en muchos dispositivos integrados.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para WebGPU, se requiere un navegador con esa API habilitada.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 4090, RTX 3060, integradas recientes) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime, ejecución en navegador con WebGPU, y la librería Python `kucing` referenciada en la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas suficientes para establecer una comparativa rigurosa con otros modelos TTS. Se indica "no disponible".

## Limitaciones y advertencias

- Solo soporta malayo (`ms`); no hay evidencia de capacidades multilingües.
- No se han publicado métricas de calidad (MOS, inteligibilidad, similitud de voz), por lo que la calidad subjetiva no está validada de forma independiente.
- El control expresivo depende de etiquetas léxicas explícitas en el texto; el modelo no infiere emoción a partir del contenido semántico.
- El modelo tiene solo 36 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación por parte de la comunidad.
- La model card se titula "Gary Expression 0.1" mientras que el repositorio es la versión 0.2; conviene verificar la correspondencia entre documentación y artefacto.
- Riesgo de alucinación no aplica en el sentido habitual de LLM, pero sí existe riesgo de prosodia incorrecta o de clips de evento mal insertados en contextos inadecuados.
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribución; no obstante, el autor lo declara un modelo independiente, sin garantías de soporte.
- Para producción de voz de alta fidelidad o multilingüe, este modelo no es adecuado; está pensado para prototipos y entornos ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-expression-0.2
