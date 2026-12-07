# swaynehales/granite-speech-5.0-470m-turboctc-coreml-4bit

## Resumen

Granite Speech 5.0 470M TurboCTC CoreML 4-bit es una conversión no oficial del modelo de reconocimiento automático de voz (ASR) de IBM `ibm-granite/granite-speech-5.0-470m-turboctc`, publicada por el usuario swaynehales. El objetivo es ejecutar ASR multilingüe directamente en Macs con Apple Silicon, empaquetando el modelo como un programa Core ML (`GraniteSpeech.mlpackage`) con cuantización de pesos lineales a 4 bits. No es un modelo nuevo: cambia el formato, la precisión de los pesos, un ajuste del tokenizador y añade avisos de modificación, todo bajo la licencia Apache 2.0 del original.

El modelo base es un sistema CTC de 470M parámetros con 16 bloques conformer, cabecera BPE multilingüe de 16.384 tokens, submuestreo temporal 8x (de 100 Hz a 12,5 Hz) y atención por bloques sobre 128 frames, con CTC auto-condicionado desde la capa intermedia. La conversión fija la forma de entrada a `[1, 16384, 320]` (log-mel más delta, frame-stacked), lo que equivale a 327,68 segundos de audio a 50 frames por segundo, con relleno de ceros.

Es relevante para desarrolladores que necesitan ASR on-device en macOS sin depender de servicios en la nube: el paquete ocupa 0,3 GB y se ejecuta con unidades de cómputo CPU+GPU. El propio autor advierte que la variante de 4 bits prioriza tamaño y memoria sobre precisión, y recomienda la versión de 8 bits salvo que el tamaño sea crítico; además, no es más rápida que la de 8 bits según sus mediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 bloques), submuestreo temporal 8x, atención por bloques de 128 frames, CTC auto-condicionado desde capa intermedia |
| Parametros totales | 470M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada fija de 16.384 frames de features (327,68 s de audio a 50 frames/s); salida de 4.096 frames (80 ms por frame) |
| Tipos de cuantizacion | 4-bit lineal simétrica, per-block, block size 32, umbral de peso 2048; activaciones fp16 |
| Idiomas soportados | Multilingüe: inglés, francés, alemán, español, portugués, italiano y japonés, con puntuación y mayúsculas nativas |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (`GraniteSpeech.mlpackage`), mínimo macOS 15; repo de 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un encoder Conformer de 16 bloques entrenado con CTC, con una cabecera BPE multilingüe de 16.384 tokens. Aplica submuestreo temporal de 8x (de 100 Hz a 12,5 Hz), atención por bloques sobre ventanas de 128 frames y CTC auto-condicionado desde la capa intermedia, lo que suma 470M parámetros en total. La conversión a Core ML genera un programa de forma fija sin máscara de atención, con el argmax CTC calculado dentro del grafo y salida `frame_ids` de tipo int32 con forma `[1, 4096]`.

La conversión se realizó con los scripts sin modificar de Granite-MLX (commit `7ad6b19c698aac5aa8328c911e4a6eead456c5a1`): `convert_granite_coreml.py --feature-frames 16384 --output-mode argmax --minimum-target macos15` para el programa fp16 y `quantize_granite_coreml.py --method linear --bits 4 --granularity per-block --block-size 32 --weight-threshold 2048` para la cuantización posterior. Se usaron coremltools 9.0 y torch 2.7.0. El frontend de features no está en el grafo: debe calcularse con el processor de Hugging Face (Python) o con `GraniteFeatureExtractor` de Granite-MLX (Swift). Los detalles de datos de entrenamiento, número de tokens y composición del dataset no están disponibles en la información proporcionada; se remiten a la model card de IBM en la revisión fijada.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.
- Puntuación y capitalización nativas en la salida, sin postprocesado adicional.
- Decodificación CTC con argmax integrado en el grafo Core ML, con una salida de un token por frame de 80 ms.
- Procesamiento de audio largo: hasta 327,68 segundos por inferencia gracias a la forma fija de 16.384 frames de features.
- Ejecución on-device en Apple Silicon con unidades de cómputo CPU y GPU.
- Integración con el reconocedor Core ML de Granite-MLX mediante el esquema `coreml_config.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de transcripción.

## Casos de uso

- Transcripción de reuniones en macOS: el modelo admite hasta 327,68 segundos de audio por inferencia, suficiente para la mayoría de intervenciones, y produce puntuación y mayúsculas sin postprocesado, lo que reduce la limpieza manual del texto.
- Subtitulado de vídeo local: al ejecutarse con CPU+GPU en Apple Silicon y ocupar 0,3 GB, puede integrarse en herramientas de escritorio que generan subtítulos sin enviar audio a la nube, con salida alineada a frames de 80 ms.
- Dictado multilingüe en aplicaciones nativas: el soporte de siete idiomas permite ofrecer dictado en inglés, francés, alemán, español, portugués, italiano y japonés dentro de una misma app macOS, seleccionando el idioma por configuración.
- Transcripción de notas de voz en apps de productividad: el tamaño reducido y la licencia Apache 2.0 permiten distribuir la app con el modelo empaquetado, sin costes de API ni restricciones de uso comercial.
- Procesamiento por lotes de archivos de audio en pipelines locales: la forma fija con relleno de ceros simplifica el batching, aunque conviene agrupar clips de duración similar para no desperdiciar cómputo en el padding.
- Investigación en ASR on-device: sirve como referencia para comparar el impacto de la cuantización 4-bit frente a 8-bit y fp16 en precisión (por ejemplo, la degradación del 7,31 % en portugués frente a fp16) y para estudiar el comportamiento de Core ML en Apple Silicon.
- Prototipado de asistentes de voz sin conexión: combinado con un modelo de lenguaje local, puede alimentar transcripciones en tiempo casi real en entornos sin red, aunque la latencia y el throughput no están medidos en la información disponible.

## Benchmarks y rendimiento

El autor publica diferencias de palabra o carácter en porcentaje (normalizadas; menor es mejor), medidas con la CLI Swift de Granite-MLX:

| Conjunto (clips) | vs Core ML fp16 propio | vs Core ML 8-bit propio | vs inferencia oficial de IBM |
| --- | ---: | ---: | ---: |
| LibriSpeech en (73) | 0,77 | 0,77 | 0,94 |
| FLEURS fr (10) | 2,33 | 2,66 | 3,67 |
| FLEURS de (10) | 0,41 | 0,41 | 0,41 |
| FLEURS es (10) | 0,86 | 0,86 | 0,43 |
| FLEURS pt (10) | 7,31 | 6,95 | 6,20 |
| FLEURS it (10) | 1,28 | 1,70 | 1,28 |
| FLEURS ja (10, CER) | 2,27 | 2,27 | 2,27 |
| Audio largo (5 clips con política emparejada) | 1,69 (frente a referencia chunked sin máscara) | 1,66 | no disponible |

Los conjuntos FLEURS solo tienen 10 clips cada uno. No se han publicado resultados de benchmarks estándar (WER absoluto sobre LibriSpeech, FLEURS completo, etc.) en la información disponible, ni latencia o throughput medidos.

## Requisitos de hardware

- VRAM/espacio: el repo ocupa 0,3 GB; el paquete Core ML con pesos 4-bit es ligero y apto para memoria unificada de Macs con Apple Silicon.
- GPU recomendadas: Apple Silicon (M1 y posteriores) con unidades de cómputo CPU+GPU. La colocación en Neural Engine no fue medida por el autor.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA ni para CUDA.
- Opciones de despliegue: Core ML (mínimo macOS 15), integración con Granite-MLX (esquema `coreml_config.json`); el frontend de features se calcula con el processor de Hugging Face en Python o con `GraniteFeatureExtractor` en Swift.
- Latencia y throughput: no disponibles; el autor indica que esta variante de 4 bits no es más rápida que la de 8 bits en sus mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Idiomas | Licencia | Formato |
| --- | --- | --- | --- | --- | --- |
| Granite Speech 5.0 470M TurboCTC CoreML 4-bit (este) | 470M | 327,68 s de audio por inferencia | 7 idiomas | Apache 2.0 | Core ML 4-bit |
| Granite Speech 5.0 470M TurboCTC CoreML 8-bit (mismo autor) | 470M | 327,68 s de audio por inferencia | 7 idiomas | Apache 2.0 | Core ML 8-bit |
| Granite Speech 5.0 470M TurboCTC original de IBM | 470M | No disponible en la información proporcionada | 7 idiomas | Apache 2.0 | Pesos originales (no Core ML) |
| Granite Speech 5.0 470M TurboCTC-NC de IBM | 470M | No disponible en la información proporcionada | Solo inglés | CC-BY-NC-SA-4.0 | Pesos originales (no Core ML) |

La variante de 8 bits del mismo autor es la alternativa directa recomendada: misma arquitectura y licencia, mayor precisión y, según sus mediciones, igual o mejor velocidad. El modelo original de IBM es la referencia de precisión; la variante NC no debe confundirse con este paquete y además restringe el uso comercial.

## Limitaciones y advertencias

- La cuantización 4-bit degrada la precisión de forma notable: 7,31 % de diferencia en portugués frente a fp16, y el autor no reclama ninguna garantía de precisión.
- El autor recomienda la versión de 8 bits salvo que el tamaño o la memoria sean más importantes que la precisión; la de 4 bits no es más rápida.
- La conversión es no oficial: IBM no la ha revisado ni respaldado.
- El grafo Core ML tiene forma fija y carece de máscara de atención, por lo que se comporta de forma ligeramente distinta a la inferencia propia de IBM; el audio debe rellenarse con ceros hasta 16.384 frames, con el coste de cómputo que ello implica en clips cortos.
- El frontend de features no está incluido en el grafo: un uso incorrecto del extractor (Hugging Face o GraniteFeatureExtractor) invalida las transcripciones.
- Requiere macOS 15 o superior; no es portable a otras plataformas ni a GPUs NVIDIA.
- Los conjuntos de evaluación FLEURS tienen solo 10 clips por idioma, por lo que las cifras tienen alta incertidumbre estadística.
- No se han publicado datos de sesgos, tasas de alucinación ni rendimiento en audio con ruido o acentos no representados.
- La licencia Apache 2.0 permite uso comercial, pero exige incluir una copia de la licencia y un aviso de cambios en la redistribución; el repo incluye `LICENSE` y `MODIFICATIONS.md` a tal efecto.
- No confundir con `ibm-granite/granite-speech-5.0-470m-turboctc-nc`, modelo distinto, solo en inglés y bajo CC-BY-NC-SA-4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-4bit
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Revisión fijada del modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/tree/91dcb0605daf65f88dbb04fef015c423241d941d
- Model card de IBM en la revisión fijada: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/blob/91dcb0605daf65f88dbb04fef015c423241d941d/README.md
- Variante de 8 bits del mismo autor: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-8bit
- Repositorio Granite-MLX: https://github.com/kylehowells/Granite-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
