# Nodylo/Qwen3-TTS-12Hz-Base-mmproj-GGUF

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino los ficheros de proyección multimodal (mmproj) en formato GGUF para los modelos de síntesis de voz Qwen3-TTS-12Hz, concretamente para las variantes de 0.6B y 1.7B de parámetros desarrolladas por el equipo Qwen de Alibaba. Lo publica Nodylo, un proyecto centrado en ejecución local de modelos de IA, y su función es habilitar en llama.cpp una capacidad de clonación de voz "en contexto" que las mmproj publicadas por otros autores no ofrecen.

La innovación concreta es la inclusión del codificador de la grabación de referencia (tensores `a.gen.enc.*`, `a.seanet.*` y `a.downsample.conv`), ausente en otras conversiones. Sin ese codificador, llama.cpp solo puede clonar la voz a partir del embedding del hablante; con él, puede clonar a partir de una grabación de referencia y su transcripción exacta, lo que además reduce drásticamente el tiempo hasta el primer byte de audio: de aproximadamente 1,17 s a 0,15 s en la variante de 1.7B.

El modelo base Qwen3-TTS-12Hz es un sistema text-to-speech de la familia Qwen3, con licencia Apache-2.0. Los ficheros de este repositorio se distribuyen bajo la misma licencia y están pensados para usarse junto a un GGUF del modelo de voz del mismo tamaño, servido mediante `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) para Qwen3-TTS-12Hz; incluye codificador de referencia (SEANet y convolución de downsample) |
| Parametros totales | 315.378.721 (según safetensors del repo base de 0.6B); el mmproj en sí contiene 505 tensores (0.6B) y 507 (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 para los mmproj; los GGUF del modelo de voz asociados se han probado en Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible en la model card; las pruebas reportadas cubren francés e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mmproj), convertido desde safetensors con `convert_hf_to_gguf.py` de llama.cpp b12977 |

## Arquitectura y entrenamiento

Los ficheros son una conversión de formato con cuantización Q8_0 de los proyectores multimodales originales de Qwen3-TTS-12Hz-0.6B-Base y Qwen3-TTS-12Hz-1.7B-Base, realizados a partir de las revisiones `5d83992436eae1d760afd27aff78a71d676296fc` y `fd4b254389122332181a7c3db7f27e918eec64e3` respectivamente. No hay reentrenamiento ni ajuste fino: el autor indica explícitamente que "nothing else was changed", es decir, es una conversión de formato más cuantización.

La particularidad técnica es la preservación del codificador de la grabación de referencia. Las mmproj publicadas previamente omitían los tensores del codificador, de modo que la clonación se limitaba al embedding del hablante. Al incluir el codificador completo, el pipeline puede procesar la señal de audio de referencia y su transcripción, permitiendo clonación en contexto y un arranque de la síntesis mucho más rápido. El tamaño de los ficheros es de 587 MB (0.6B) y 632 MB (1.7B).

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, en combinación con el GGUF del modelo Qwen3-TTS correspondiente.
- Clonación de voz mediante embedding del hablante (modo clásico).
- Clonación de voz en contexto a partir de una grabación de referencia y su transcripción exacta, gracias al codificador incluido.
- Reducción del tiempo hasta el primer byte de audio (aproximadamente 0,15 s frente a 1,17 s en las pruebas del autor).
- Integración con llama.cpp mediante `llama-server` y el endpoint `/tts`, enviando `speaker_ref_b64` y `speaker_ref_text`.
- Soporte de francés e inglés en las pruebas publicadas; otros idiomas no documentados.
- No incluye tool calling, razonamiento multi-paso ni capacidades de agente: es un componente de voz, no un LLM conversacional.

## Casos de uso

- Clonación de voz para doblaje y locución: se proporciona una grabación de referencia y su transcripción para generar audio nuevo con la misma voz, manteniendo el idioma de la referencia; útil para producir variantes de un mismo locutor sin regrabar.
- Asistentes de voz locales: desplegando `llama-server` con el GGUF de Qwen3-TTS y este mmproj, se obtiene un servicio TTS autoalojado que no envía audio a la nube, adecuado para entornos con requisitos de privacidad.
- Audiolibros y contenido accesible: generación de narración con una voz consistente a partir de un clip de referencia corto, con latencia de primer audio baja (del orden de 0,15 s) que mejora la sensación de respuesta en reproducción por streaming.
- Prototipado de interfaces conversacionales: integración en pipelines de agentes de voz donde el TTS debe arrancar rápido; la clonación en contexto permite fijar el timbre del asistente con una sola muestra.
- Investigación en síntesis de voz: evaluación de clonación zero-shot y comparación de calidad (WER medido con Qwen3-ASR) entre las variantes 0.6B y 1.7B y entre modos de clonación.
- Sistemas de accesibilidad personalizados: creación de una voz sintética a partir de muestras del propio usuario, siempre que se cumplan los requisitos legales y de consentimiento sobre clonación de voz.

## Benchmarks y rendimiento

Datos medidos por el autor en una GPU de escritorio, llama.cpp b12977 (Vulkan), 24 frases en francés y 24 en inglés, diciembre de 2026. La inteligibilidad es el word error rate (WER) medido con Qwen3-ASR 1.7B escuchando la salida.

| Modelo | Clonación | Primer byte de audio, FR / EN (mediana) | WER, FR / EN |
|---|---|---|---|
| 1.7B Q4_K_M | solo embedding del hablante | 1,17 s / 1,18 s | 0,8 % / 0,7 % |
| 1.7B Q4_K_M + este mmproj | en contexto | 0,15 s / 0,16 s | 0,7 % / 1,0 % |
| 0.6B Q8_0 | solo embedding del hablante | 1,16 s / 1,27 s | 0,8 % / 1,2 % |
| 0.6B Q8_0 + este mmproj | en contexto | 0,14 s / 0,15 s | 1,0 % / 1,5 % |

Observación del autor: la clonación en contexto conserva el idioma de la grabación de referencia. Con una referencia en inglés, la salida en francés se vuelve difícil de entender (44 % de WER en el 1.7B y 13 % en el 0.6B), por lo que recomienda usar una referencia distinta por idioma.

## Requisitos de hardware

- VRAM estimada: los mmproj ocupan 587 MB (0.6B) y 632 MB (1.7B) en Q8_0, que se suman a la memoria del GGUF del modelo de voz (Q4_K_M o Q8_0 según la variante).
- GPU: las pruebas se hicieron en una GPU de escritorio con backend Vulkan; no se especifica el modelo exacto. No hay datos publicados para A100, H100 o RTX 4090 en la información disponible.
- GPU de consumo: el tamaño reducido de los ficheros (menos de 1 GB cada uno) sugiere que caben en GPUs de consumo, pero no se aportan cifras de VRAM total del pipeline.
- Despliegue: `llama-server` de llama.cpp (probado con b12977) con `-m` para el GGUF de voz y `-mm` para el mmproj. Ejemplo del autor: `llama-server -m Qwen3-TTS-12Hz-1.7B-Base-Q4_K_M.gguf -mm mmproj-Qwen3-TTS-12Hz-1.7B-Base-Q8_0.gguf --host 127.0.0.1`.
- Latencia: primer byte de audio de 0,14-0,16 s con clonación en contexto, frente a 1,16-1,27 s sin el codificador, según las mediciones del autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este mmproj (Nodylo) | mmproj estándar de Qwen3-TTS en llama.cpp | Modelos TTS propietarios en la nube |
|---|---|---|---|
| Codificador de referencia | Incluido (`a.gen.enc.*`, `a.seanet.*`, `a.downsample.conv`) | Omitido en las publicaciones previas | No aplica (cerrado) |
| Clonación | Embedding y en contexto | Solo embedding del hablante | Variable según proveedor |
| Primer byte de audio (1.7B) | 0,15 s | 1,17 s | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Propietaria |
| Ejecución local | Sí (llama.cpp) | Sí (llama.cpp) | No |

No se dispone de datos de benchmarks comparativos con otras familias TTS open source (por ejemplo, XTTS, Bark o Kokoro) en la información proporcionada.

## Limitaciones y advertencias

- La clonación en contexto mantiene el idioma de la referencia: usar una referencia en inglés para generar francés degrada gravemente la inteligibilidad (44 % de WER en el 1.7B). Se recomienda una referencia por idioma.
- El WER empeora ligeramente con la clonación en contexto en la variante 0.6B (de 0,8 % a 1,0 % en francés y de 1,2 % a 1,5 % en inglés).
- Es un componente auxiliar, no un modelo autónomo: requiere el GGUF de Qwen3-TTS del mismo tamaño; usar un mmproj con un modelo de otro tamaño no está soportado según la model card.
- Solo se han documentado pruebas en francés e inglés; el comportamiento en castellano no está verificado en la información disponible.
- La clonación de voz plantea riesgos de suplantación y requiere consentimiento explícito y cumplimiento normativo; la licencia Apache-2.0 no exime de las obligaciones legales sobre biometría y derechos de imagen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las mediciones provienen únicamente del autor, sin replicación independiente.
- No hay información sobre sesgos acústicos, cobertura de acentos o robustez ante ruido en la grabación de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nodylo/Qwen3-TTS-12Hz-Base-mmproj-GGUF
- Modelo base 0.6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base 1.7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- GGUF de referencia 1.7B: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- GGUF de referencia 0.6B: https://huggingface.co/mradermacher/Qwen3-TTS-12Hz-0.6B-Base-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
