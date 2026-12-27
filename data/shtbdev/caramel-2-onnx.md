# shtbdev/caramel-2-ONNX

## Resumen

Caramel-2 ONNX es una exportación a ONNX Runtime de Caramel-2, un modelo de síntesis de voz (text-to-speech) en inglés de 1.100 millones de parámetros desarrollado por Cloudy (cloudy.so) y publicado originalmente en el repositorio `naklecha/caramel-2`. El repositorio `shtbdev/caramel-2-ONNX` no entrena ni modifica los pesos: únicamente convierte los grafos a formato ONNX para que puedan ejecutarse en CPU con ONNX Runtime, manteniendo los valores y tipos originales en bfloat16 para el modelo y float32 para el vocoder.

La propuesta resulta relevante para desarrolladores que necesitan integrar TTS de alta fidelidad (48 kHz mono) en entornos sin GPU, ya que los grafos están optimizados para streaming por parches y funcionan enteramente en CPU. El modelo incluye dos voces precalculadas en formato `.npz` y un pipeline de generación dividido en cinco grafos especializados (embed, lm, flow_step, patch_encoder y vocoder) más un tokenizador.

El conjunto de ficheros ocupa 2,4 GB en disco y un proceso en ejecución consume aproximadamente 5 GB de memoria RAM. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con language model base y residual, flow matching (Euler guiado en 6 pasos) y vocoder neuronal; exportado como grafo ONNX |
| Parametros totales | 1.100 millones (1.1B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (representado como caches `past_key_values` de longitud variable; los prefijos de voz usan 18 capas, 2 cabezas y dimensión 128) |
| Tipos de cuantizacion | Sin cuantización: bfloat16 para el modelo y float32 para el vocoder, ensanchados a float32 en tiempo de carga |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), caches de voz en `.npz`, tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

Caramel-2 es un TTS autorregresivo en dos etapas semánticas y acústicas. El grafo `lm.onnx` combina un language model base y otro residual con sus proyecciones: recibe embeddings de texto (`embeds`), una bandera `is_audio` y las caches `past_key_values`, y produce `mu` de forma `[1, 2, 1024]`, `stop_logits` de forma `[1, 1, 2]` y las nuevas caches `present`. La síntesis se completa con un flow matching de Euler guiado en 6 pasos (`flow_step.onnx`), que convierte ruido gaussiano `[1, 4, 64]` en latentes condicionados por el parche anterior.

El vocoder (`vocoder.onnx`) recibe latentes `[1, N, 64]` con estado recurrente `state_in` y produce 1920 × N muestras de audio a 48 kHz mono con `state_out`. La generación es por streaming: se procesan cuatro pasos iniciales, se evalúa la señal de parada `stop_logits` (índice 1) a partir del cuarto parche, se codifica el siguiente parche con `patch_encoder.onnx` y se reinyecta en el `lm`. El prefijo de cada voz (dos voces disponibles) se materializa en ficheros `.npz` con claves y valores de forma `[18, 2, longitud, 128]`.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Los grafos ONNX reproducen `caramel.py` con un error relativo de 3e-6 o inferior sobre entradas aleatorias cuando ambos operan en float32.

## Capacidades

- Síntesis de voz en inglés a 48 kHz mono con streaming por parches de 320 ms (procesando dos parches simultáneamente).
- Control de parada mediante logits de stop para ajustar la longitud de la locución.
- Dos timbres de voz precalculados (caches `.npz`) cargables al inicio de cada generación.
- Ejecución íntegra en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Tokenizador original incluido para evitar dependencias externas en el preprocesado.
- No se describe vision, audio o tool calling.

## Casos de uso

- Locución de boletines y noticias: el pipeline por parches permite sintetizar párrafos largos de forma incremental manteniendo coherencia prosódica gracias al estado recurrente del `lm` y del vocoder.
- Audiolibros y contenido accesible: la salida a 48 kHz mono es adecuada para narración de artículos, documentación o textos legales sin convertir audio posteriormente.
- Interfaces de voz en entornos sin GPU: al ejecutarse en ONNX Runtime sobre CPU (≈0,9 s por segundo de audio con 4 hilos en Apple M4), encaja en contenedores de bajo perfil o dispositivos edge.
- Atención al cliente con respuestas pregrabadas dinámicas: la señal de parada `stop_logits` permite finalizar la locución cuando se alcanza el contenido esperado, controlando la duración final.
- Generación de audio para prototipos y demos: el tokenizador y los grafos permiten integrar el modelo en notebooks y pruebas sintéticas sin infraestructura adicional.
- Doblaje o narración en pipelines de contenido: dos voces precalculadas permiten alternar locutores en una misma producción y funcionan bien en flujos por lotes sobre CPU.

## Benchmarks y rendimiento

En la información disponible no hay benchmarks públicos como WER/MOS/RTF comparativos. La única evaluación reportada por el autor en la model card es: sobre 8 frases cortas, Whisper small.en transcribió 2 de 79 palabras de forma distinta al texto original, muestra pequeña que debe interpretarse con cautela.

| Metrica | Valor | Condiciones |
|---|---|---|
| Error de transcripción (Whisper small.en) | 2 de 79 palabras | 8 frases cortas |
| Tiempo de síntesis | ≈0,9 s por segundo de audio | Apple M4, 4 hilos, CPU |
| Fidelidad numérica ONNX vs `caramel.py` | error relativo ≤ 3e-6 | float32 en ambos |

## Requisitos de hardware

- VRAM/RAM: el proceso consume ≈5 GB de memoria; no requiere VRAM al ejecutarse en CPU.
- GPU recomendadas: no disponible; el diseño está orientado a ONNX Runtime CPU.
- Cabe en consumer GPU: el pipeline está destinado a CPU; el uso en GPUs no se ha documentado.
- Despliegue: ONNX Runtime (CPU); los grafos y caches `.npz` son compatibles con cualquier runtime que soporte ONNX, aunque la model card solo documenta ONNX Runtime.
- Latencia y throughput: ≈0,9 s de cómputo por segundo de audio con 4 hilos en Apple M4; no se reportan datos para otros procesadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 (original) | 1.1B | no disponible | 48 kHz mono | Apache-2.0 | Hugging Face (`naklecha/caramel-2`) |
| Caramel-2 ONNX | 1.1B | no disponible | 48 kHz mono | Apache-2.0 | Hugging Face (`shtbdev/caramel-2-ONNX`) |

No se dispone de datos de benchmarks comparativos frente a otros modelos TTS como Piper, XTTS o Kokoro en la información proporcionada; los únicos datos numéricos disponibles son los indicados en la sección de benchmarks.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación prosódica o mala pronunciación en palabras poco frecuentes; la evaluación es muy pequeña (8 frases, 79 palabras).
- Sin cuantización: los ficheros ocupan 2,4 GB en disco y el proceso ≈5 GB de RAM, lo que excluye dispositivos con poca memoria.
- La ejecución en CPU puede ser lenta para producciones largas; no se han publicado métricas de latencia para GPUs.
- El repositorio es una conversión de terceros; la calidad final depende de la del modelo original `naklecha/caramel-2`. Los pesos se cargan en bfloat16 y se ensanchan a float32 en memoria, lo que implica un coste de memoria mayor que el de un checkpoin en bfloat16 puro.
- La licencia Apache-2.0 permite uso comercial, pero se aconseja revisar `LICENSE` y `NOTICE` por atribuciones heredadas del modelo original.

## Enlaces

- Repositorio ONNX: https://huggingface.co/shtbdev/caramel-2-ONNX
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Autor original (Cloudy): https://cloudy.so
- Revisión base: `c9d3330b16626cbbf49339387c67386326aed792`
