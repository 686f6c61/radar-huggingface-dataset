# Suarify/kucing-tts-danial-expression-0.1

## Resumen

Kucing TTS — Danial Expression 0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, un autor independiente, especializado en malayo (`ms`) y orientado a la generación de habla expresiva mediante etiquetas de estilo y de evento insertadas en el propio texto. El modelo forma parte de la familia Kucing TTS y se distribuye en formato ONNX cuantizado con un peso de 8,46 MB, lo que lo sitúa en la categoría de modelos ultraligeros aptos para inferencia en CPU o dispositivos de recursos limitados.

La propuesta técnica se apoya en el pipeline `style_text_to_speech_2`, en el que las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, etc.) modifican parámetros prosódicos como F0, velocidad y energía antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos pregrabados con la propia voz del hablante Danial. El modelo resuelve el problema de producir habla con carga emocional controlable en malayo sin necesidad de un modelo grande de difusión o de un TTS neuronal pesado.

Es relevante ahora por su tamaño reducido, su licencia Apache-2.0 permisiva y su enfoque de control expresivo mediante marcado textual simple, lo que facilita su integración en aplicaciones de voz para malayo donde el coste computacional y la latencia son críticos. No obstante, la información pública disponible es muy escasa: el repositorio figura con 0,0 GB de tamaño declarado, 45 descargas y ningún «like», y no se documentan arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline `style_text_to_speech_2`; pesos en ONNX) |
| Parametros totales | no disponible (peso del artefacto ONNX cuantizado: 8,46 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); no se detallan esquemas adicionales |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (variante cuantizada) |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna del modelo. La model card únicamente indica que se trata de un modelo de la familia Kucing TTS con pipeline `style_text_to_speech_2` y que el control expresivo se aplica en dos capas: las etiquetas de estilo modifican F0, velocidad y energía antes del vocoder, y las etiquetas de evento insertan clips cortos con la voz del hablante Danial. No se especifica si el backbone es un transformer, un modelo acústico basado en difusión, un VITS o una arquitectura híbrida, ni si el vocoder es neuronal o basado en concatenación.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El artefacto distribuido es un único fichero ONNX cuantizado de 8,46 MB, lo que sugiere un modelo de muy baja huella, pero no permite inferir la arquitectura subyacente. Toda esta información debe considerarse no disponible.

## Capacidades

- Síntesis de voz en malayo (`ms`) a partir de texto.
- Control expresivo mediante etiquetas de estilo: `[sedih]` (triste), `[gembira]` (feliz), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorprendido), `[tenang]` (calmado), `[keliru]`/`[bingung]` (confundido), `[kecewa]` (decepcionado) y `[penat]` (cansado).
- Inserción de eventos vocales mediante etiquetas: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto) y `[tercungap]` (jadeo).
- Modulación de prosodia (F0, velocidad y energía) antes del vocoder según la etiqueta de estilo.
- Inferencia ligera en formato ONNX cuantizado, apta para entornos con recursos limitados.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio de entrada ni modo thinking.
- Capacidad multilingüe: únicamente malayo según los metadatos.

## Casos de uso

- Asistentes de voz en malayo para aplicaciones móviles: el modelo puede sintetizar respuestas habladas con carga emocional usando etiquetas de estilo, y su tamaño de 8,46 MB permite empaquetarlo dentro de la propia aplicación sin depender de servicios en la nube.
- Audiolibros y narración expresiva: un narrador puede marcar fragmentos con `[sedih]`, `[gembira]` o `[tenang]` para modular la prosodia de cada pasaje y usar `[hela]` o `[ketawa]` para introducir eventos vocales en diálogos.
- Contenido para redes sociales y vídeos cortos: generación rápida de voces en off con emoción controlada para clips en malayo, aprovechando la baja latencia esperable de un modelo ONNX cuantizado.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten validar flujos de voz en malayo pueden integrar el modelo con la librería `kucing` y sustituirlo después por un TTS de mayor calidad si el proyecto lo requiere.
- Sistemas de accesibilidad: lectura en voz alta de textos con matices emocionales para usuarios con discapacidad visual, con la posibilidad de marcar el tono según el contenido.
- Videojuegos y experiencias interactivas: personajes no jugadores que reaccionan con expresiones como `[terkejut]` o `[marah]` en función del estado del juego, insertando eventos como `[ketawa]` en momentos concretos.
- Pruebas de concepto de TTS expresivo en entornos sin GPU: al ser un artefacto ONNX pequeño, puede ejecutarse en CPU o en dispositivos edge para demostraciones y validaciones técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto ONNX cuantizado pesa 8,46 MB, por lo que la huella de memoria es muy reducida, pero no se publican cifras de consumo en inferencia.
- GPU recomendadas: no disponibles. Por el tamaño del artefacto, es plausible su ejecución en CPU, aunque el autor no lo confirma.
- Compatibilidad con GPU de consumo: no disponible. No se especifica si requiere GPU o si funciona íntegramente en CPU.
- Opciones de despliegue: ONNX Runtime a través de la librería `kucing` (según el ejemplo de la model card: `from kucing import Kucing`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que además no son adecuados para un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras familias TTS en malayo ni con alternativas multilingües, y no se han encontrado datos de rendimiento que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS — Danial Expression 0.1 | no disponible (ONNX 8,46 MB) | no aplica | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura, datos de entrenamiento, benchmarks ni requisitos de hardware, lo que dificulta evaluar su calidad antes de integrarlo.
- Cobertura lingüística limitada al malayo (`ms`); no se declara soporte para otros idiomas, incluido el castellano.
- El control expresivo depende de etiquetas textuales concretas; un uso incorrecto o etiquetas no reconocidas puede producir una síntesis sin la emoción deseada o con comportamiento no documentado.
- Los eventos (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips pregrabados con la voz del hablante Danial, lo que puede generar discontinuidades tímbricas respecto al habla sintetizada.
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de prosodia inadecuada o pronunciación incorrecta en textos con vocabulario, siglas o nombres propios no vistos en entrenamiento.
- Sesgos: no se documentan sesgos conocidos, pero al estar entrenado presumiblemente con una única voz (Danial), la diversidad de hablantes y acentos es nula.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de voz y de los clips de evento antes de un despliegue comercial.
- El repositorio muestra un tamaño declarado de 0,0 GB pese a indicar un ONNX de 8,46 MB, lo que puede indicar metadatos incompletos o inconsistencias en la publicación.
- Sin métricas de calidad (MOS, WER, similitud de hablante), no es posible garantizar un nivel de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-expression-0.1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
