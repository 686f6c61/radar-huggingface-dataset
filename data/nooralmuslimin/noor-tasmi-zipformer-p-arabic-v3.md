# nooralmuslimin/noor-tasmi-zipformer-p-arabic-v3

## Resumen

Noor Tasmi es un espejo sin modificaciones del modelo `Quran-Lab/zipformer_p-arabic-v3`, un sistema de reconocimiento automático del habla (ASR) especializado en la recitación coránica en árabe a nivel de fonema. Lo publica el usuario nooralmuslimin para que la aplicación Android gratuita Noor Al-Muslimin pueda descargar los pesos desde una URL estable y sin necesidad de cuenta. El modelo original lo desarrolla Quran Lab y se distribuye bajo la licencia Quran-Lab No-Profit License 1.3 (NPL-1.3).

Técnicamente se trata de un modelo Zipformer exportado a ONNX en cuantización int8, con un único archivo de pesos de unos 72,7 MB y una tabla de símbolos de 251 entradas que incluye el token CTC blank en el id 250. El modelo realiza reconocimiento de fonemas árabes orientado a la recitación del Corán, no a transcripción de árabe conversacional general.

Su relevancia es acotada: no es un modelo nuevo ni una contribución técnica, sino una redistribución byte a byte del original para garantizar disponibilidad. Resulta útil para desarrolladores que quieran integrar evaluación de recitación coránica en aplicaciones móviles sin depender de la infraestructura de Hugging Face con autenticación, pero su licencia impide cualquier uso comercial o con publicidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder conformer-like) con salida CTC, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unica variante incluida en este repo) |
| Idiomas soportados | arabe (orientado a recitacion coranica y reconocimiento de fonemas) |
| Licencia | Quran-Lab No-Profit License 1.3 (NPL-1.3) |
| Formato de pesos | ONNX (`zipformer_p_arabic_v3.int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Zipformer, una variante de encoder basada en bloques conformer con atención y convolución, entrenado con función de pérdida CTC para alineamiento fonético. La salida es una secuencia de fonemas árabes definida por la tabla `tokens.txt` de 251 símbolos (250 fonemas más el blank CTC en el id 250). El identificador `p-arabic` del nombre sugiere una variante fonética (phoneme) para árabe, y `v3` indica la tercera iteración de la familia. La exportación a ONNX en int8 reduce el tamaño a aproximadamente 72,7 MB, adecuado para inferencia en dispositivos móviles.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO. La model card menciona que el repositorio upstream publica una variante `v3.1` con un ajuste fino específico para reglas de *madd* (prolongación vocálica en la recitación), que no está incluida en este espejo. Tampoco se documentan innovaciones técnicas adicionales más allá del propio diseño Zipformer y la cuantización int8.

## Capacidades

- Reconocimiento automático del habla en árabe a nivel de fonema, orientado a recitación coránica.
- Detección y evaluación de pronunciación fonética (útil para aplicaciones de aprendizaje de *tajwid*).
- Salida CTC alineable con la tabla de símbolos incluida, lo que permite comparar fonemas emitidos contra fonemas esperados.
- Inferencia en dispositivos móviles gracias al formato ONNX int8 y al tamaño reducido del modelo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües más allá del árabe.
- No se documentan modos especiales como thinking mode, visión o audio más allá del propio ASR.

## Casos de uso

- Aplicaciones móviles de aprendizaje del Corán: el modelo permite comparar la recitación del usuario fonema a fonema contra la referencia esperada, señalando desviaciones de pronunciación. Su tamaño int8 y formato ONNX lo hacen viable en Android sin servidor.
- Verificación de *tajwid* en tiempo real: al emitir fonemas alineables, se puede integrar en un pipeline que detecte errores de *madd*, *ghunnah* u otras reglas de recitación, siempre que se combine con lógica de comparación externa.
- Evaluación automática de recitaciones en entornos educativos: corrección de deberes o exámenes de memorización (*hifz*) comparando la secuencia fonética producida con la esperada.
- Distribución offline en aplicaciones gratuitas: al ser un espejo estable y sin autenticación, permite que aplicaciones sin ánimo de lucro empaqueten el modelo y funcionen sin conexión.
- Investigación en fonética árabe: el modelo sirve como extractor de secuencias fonéticas para estudios lingüísticos o para construir corpus anotados fonéticamente.
- Prototipado de asistentes de recitación: combinado con un motor de comparación de cadenas (por ejemplo, distancia de edición sobre fonemas), se puede construir un tutor básico de recitación que indique qué fonemas se han pronunciado incorrectamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo int8 ocupa unos 72,7 MB en disco; la inferencia ONNX requiere un consumo de memoria muy bajo, del orden de decenas o pocos cientos de MB según el runtime y la longitud del audio.
- GPU recomendadas: no requiere GPU dedicada; está pensado para CPU y para aceleradores móviles (NNAPI, Core ML, XNNPACK).
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles de gama media.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o móvil), con posibles conversiones a otros runtimes ONNX-compatibles. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Tasmi (espejo de zipformer_p-arabic-v3) | no disponible (~72,7 MB int8) | no disponible | ASR fonetico arabe/coránico | NPL-1.3 (no comercial) | ONNX, espejo en HF |
| Quran-Lab zipformer_p-arabic-v3 (original) | no disponible | no disponible | ASR fonetico arabe/coránico | NPL-1.3 | ONNX en HF |
| Whisper (OpenAI) | 39M–1,55B | 30 s de audio | ASR multilingue general | MIT | Multiples formatos |
| Wav2Vec2 / MMS (Meta) | ~95M–1B | variable | ASR multilingue | MIT / CC-BY-NC | PyTorch, ONNX |

La comparación es aproximada: Whisper y Wav2Vec2 son modelos de ASR general multilingüe, mientras que este modelo está especializado en fonemas árabes coránicos y no ofrece transcripción ortográfica convencional. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Licencia NPL-1.3: el modelo es gratuito para usar, estudiar, adaptar y redistribuir, pero nunca puede venderse ni colocarse detrás de pago, suscripción, paywall o publicidad. Cualquier aplicación que lo use debe ser gratuita en las funciones que dependen del modelo.
- Prohibición de entrenamiento derivado: no se puede usar el modelo ni sus salidas para entrenar, ajustar, destilar o desarrollar otro modelo sin permiso escrito de Quran Lab.
- No presentar las salidas como dictamen religioso autoritativo.
- Especialización estrecha: está orientado a fonemas árabes de recitación coránica; su rendimiento en árabe conversacional general o en otros idiomas no está documentado y probablemente sea deficiente.
- Es un espejo sin modificaciones: cualquier error o limitación del modelo original se hereda íntegramente.
- La tabla `tokens.txt` tiene los ids desplazados en uno respecto a `phoneme_units.json` del upstream; decodificar con la tabla incluida, no con los ids del JSON.
- No se documentan sesgos específicos, pero al estar entrenado sobre recitación coránica puede tener un rendimiento desigual ante acentos regionales, voces femeninas o infantiles, o grabaciones con ruido.
- Riesgo de alucinación fonética: como todo modelo CTC, puede emitir secuencias plausibles ante audio ambiguo o fuera de distribución.
- No hay datos publicados de benchmarks, latencia ni robustez, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.

## Enlaces

- Repositorio del espejo: https://huggingface.co/nooralmuslimin/noor-tasmi-zipformer-p-arabic-v3
- Modelo original upstream: https://huggingface.co/Quran-Lab/zipformer_p-arabic-v3
- Licencia NPL-1.3: incluida en el archivo `LICENSE` del repositorio y enlazada desde la model card.
