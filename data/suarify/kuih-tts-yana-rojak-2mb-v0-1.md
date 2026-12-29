# Suarify/kuih-tts-yana-rojak-2mb-v0.1

## Resumen

Kuih TTS 2MB · Yana v0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face bajo el identificador `Suarify/kuih-tts-yana-rojak-2mb-v0.1`. El modelo genera audio mono a 24 kHz para variedades de ingles con influencia malaya y china (singlish, manglish), malayo y mandarin, incluyendo cambios de idioma dentro de una misma frase (code-switching). Está empaquetado como un único fichero ONNX de 1.998.239 bytes, lo que supone una reducción del 78,4% respecto a la versión original Yana v1 (`Suarify/kuih-tts-yana-rojak-9mb-v0.1`).

El modelo aborda un caso de uso concreto: la generación de voz en contextos multilingües del sudeste asiático donde las frases mezclan ingles, malayo y mandarin, algo que los modelos TTS monolingües suelen resolver mal. Su relevancia actual radica en el tamaño extremadamente reducido (2 MB de pesos ONNX, sin contar diccionarios de pronunciación, dependencias Python ni memoria en tiempo de ejecución), lo que permite integrarlo en entornos con recursos limitados.

La versión compacta se obtiene a partir de la voz original Yana v1, conservando los bloques del decodificador con pesos de baja precisión calibrados y sustituyendo el predictor por uno entrenado con 740 prompts. El repositorio no tiene descargas ni «likes» registrados en el momento de la consulta y fue creado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se indica que conserva los bloques del decodificador de Yana v1 con pesos de baja precisión calibrados, sin detallar el tipo de red completa) |
| Parametros totales | no disponible (el fichero ONNX ocupa 1.998.239 bytes; no se desglosa el número de parámetros) |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz; no se especifica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se mencionan «low-bit weights» calibrados en el decodificador, sin nombre de esquema) |
| Idiomas soportados | en, ms, zh (singlish, manglish, malayo, mandarin y code-switching) |
| Licencia | Apache-2.0, salvo donde se declare una licencia upstream (por ejemplo CC BY-SA 4.0 para Wiktionary o léxicos hokkien, o CC BY 4.0 para fuentes cantonés) |
| Formato de pesos | ONNX (`kuih-tts-2m-yana-0.1.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura completa del modelo. La model card indica que la versión compacta «learned timing, pitch and energy from 740 prompts» y que «retains the decoder blocks with calibrated low-bit weights». Es decir, se parte de la voz original Yana v1, se mantienen los bloques del decodificador (cuantizados a baja precisión mediante una calibración) y se entrena un predictor compacto de timing, tono (pitch) y energía con 740 prompts. El modelo se distribuye como un único fichero ONNX junto a un frontend en Python que procesa el texto antes de la inferencia y aplica ecualización (EQ) después de la síntesis.

No se especifican los datos de entrenamiento (número de tokens, composición del dataset) ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La validación reportada es únicamente de timing: los 60 inputs de validación produjeron audio finito y no silencioso, con una diferencia media absoluta de duración del 2,03% respecto al modelo original; la propia model card advierte que esta comprobación no mide pronunciación ni naturalidad. Los parámetros de inferencia expuestos en el script `synth.py` incluuyen `--pitch` (en semitonos), `--range` (variación de tono), `--speed` (valores > 1 acortan el habla) y `--eq` (opciones `match`, `bright` y `off`).

## Capacidades

- Síntesis de voz (TTS) a 24 kHz en canal mono.
- Soporte de code-switching dentro de una misma frase entre ingles, malayo y mandarin (ejemplos de la model card: «我帮你check一下，kalau boleh, I call you back later lah.»).
- Cobertura de variedades regionales: singlish, manglish, malayo y mandarin.
- Control de prosodia mediante parámetros de pitch (semitonos), rango de variación de tono y velocidad.
- Post-procesado de audio mediante ecualización configurable (`match`, `bright`, `off`).
- Distribución en formato ONNX para ejecución local con el frontend Python incluido.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio entrante ni reconocimiento de voz.

## Casos de uso

- Asistentes de voz para el sudeste asiático: el modelo genera frases que mezclan ingles, malayo y mandarin en un mismo enunciado, lo que resulta adecuado para interacciones reales en Singapur y Malasia, donde este code-switching es habitual.
- Atención al cliente automatizada en banca o telecomunicaciones: con 24 kHz en un fichero ONNX de 2 MB, se puede integrar la síntesis de voz en sistemas IVR con pocos recursos para locuciones que combinen malayo e ingles.
- Generación de avisos de transporte público: el caso de frase de la model card («Kalau hujan nanti, saya ambil awak dekat stesen.») ilustra el uso para anuncios que mezclan malayo e ingles con nombres propios.
- Narración de contenido educativo multilingüe: permite leer material en mandarin e ingles con un mismo timbre de voz, útil para plataformas de aprendizaje en contextos bilingües.
- Prototipado rápido de aplicaciones TTS en entornos sin GPU: el tamaño reduces el despliegue en portátiles o dispositivos con recursos limitados, donde un modelo de varios MB sería inviable.
- Generación de muestras de voz para pruebas de UX en productos de mensajería o mensajes de voz: con control de pitch, rango y velocidad, se pueden ajustar los parámetros para distintos personajes o estilos antes de barajar una voz de producción.
- Integración en pipelines de contenido en tiempo real: el formato ONNX y la inferencia local sin token de Hugging Face facilitan la incrustación en servicios que requieran baja dependencia externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Se dispone únicamente de una validación interna de timing: los 60 inputs de validación produjeron audio finito y no silencioso, con una diferencia media absoluta de duración del 2,03% frente al modelo original Yana v1. La model card señala explícitamente que esta comprobación no mide pronunciación ni naturalidad. No se reportan métricas MOS, WER de ASR sobre el audio generado ni comparativas con otros modelos TTS.

## Requisitos de hardware

- VRAM para inferencia: no disponible (la model card no especifica requisitos de memoria; solo indica que el fichero ONNX ocupa 1.998.239 bytes y que el tamaño excluye diccionarios de pronunciación, dependencias Python y memoria en tiempo de ejecución).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: el frontend oficial es Python con `spacy` (`en_core_web_sm`) y `requirements.txt`, que invoca el modelo ONNX mediante `synth.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; por el formato ONNX, sería desplegable con runtimes de ONNX Runtime, pero esto no aparece documentado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 2MB · Yana v0.1 (`Suarify/kuih-tts-yana-rojak-2mb-v0.1`) | no disponible (ONNX de 1.998.239 bytes) | no aplica (TTS) | en, ms, zh + code-switching | Apache-2.0 (con excepciones upstream) | Hugging Face, fichero ONNX + código Python |
| Kuih TTS 9MB · Yana v1 (`Suarify/kuih-tts-yana-rojak-9mb-v0.1`) | no disponible (aproximadamente 9 MB según la referencia de reducción del 78,4%) | no aplica (TTS) | no detallado en la ficha | no detallado en la ficha | Hugging Face |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable en la información es la versión original Yana v1, de la que la v0.1 compacta toma los bloques del decodificador y a la que supera en reducción de tamaño (78,4% menor), con una diferencia media absoluta de duración del 2,03%. No se han proporcionado datos de otros modelos TTS para establecer una comparativa más amplia.

## Limitaciones y advertencias

- La validación reportada se limita al timing (finitude del audio y duración); no hay evaluación publicada de pronunciación, naturalidad, MOS ni inteligibilidad, por lo que la calidad subjetiva es desconocida.
- El tamaño de pesos ONNX (2 MB) no incluye diccionarios de pronunciación, dependencias Python ni memoria en tiempo de ejecución; el consumo real será mayor que el tamaño del fichero.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación en texto: aplicable a un modelo TTS únicamente en la medida en que la pronunciación o las pausas puedan desviarse; no hay datos al respecto.
- Limitaciones de idioma: la cobertura se circunscribe a en, ms y zh, con variedades singlish y manglish; no se indica soporte para otras lenguas ni para acentos distintos.
- Restricciones de licencia: Apache-2.0 en pesos y código, con la salvedad de las licencias upstream declaradas (CC BY-SA 4.0 para Wiktionary o léxicos hokkien, CC BY 4.0 para fuentes cantonés); hay que revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de uso comercial.
- El modelo se entrega «AS IS» sin garantía de ningún tipo, ni expresa ni implícita, y Suarify no asume responsabilidad por ningún uso.
- Requiere los pasos de instalación del frontend Python (`requirements.txt` y `python -m spacy download en_core_web_sm`), lo que lo hace dependiente de un entorno Python concreto.
- No se documentan mecanismos de control de emociones, estilos vocales más allá de pitch/rango/velocidad, ni clonación de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1
- Versión original Yana v1: https://huggingface.co/Suarify/kuih-tts-yana-rojak-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio Yana 2M: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1/resolve/main/samples/Yana_2M.wav
- Muestra de audio comparativa Yana AB: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1/resolve/main/samples/Yana_AB.wav
- Validación y checksums: https://huggingface.co/Suarify/kuih-tts-yana-rojak-2mb-v0.1/blob/main/validation.json
