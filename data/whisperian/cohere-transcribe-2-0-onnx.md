# whisperian/cohere-transcribe-2.0-onnx

## Resumen

Cohere Transcribe 2 (ONNX) es una conversión al formato ONNX del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automático del habla (ASR) multilingüe desarrollado originalmente por Cohere Labs. Esta versión, publicada por el usuario whisperian, empaqueta el modelo en tres grafos ONNX (encoder, inicializador de caché de cross-attention y decoder) con pesos cuantizados a 8 bits en las partes más costosas, lo que reduce el payload empaquetado a aproximadamente 2,3 GB frente a los 3,46 GB restaurados. El objetivo es facilitar el despliegue en entornos donde ONNX Runtime es el runtime preferido, como aplicaciones móviles, edge o pipelines multiplataforma.

El modelo soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y ofrece dos modos de transcripción, "clean" y "verbatim", que comparten los mismos pesos y se seleccionan mediante el prompt de entrada. La conversión produce únicamente texto: se omiten las cabezas de timestamps y alineación, por lo que no es adecuada para tareas que requieran marcas temporales precisas.

La relevancia de esta ficha radica en que se trata de un artefacto derivado, no de un modelo original: la licencia Apache 2.0 del modelo base se mantiene, pero el rendimiento y las capacidades dependen enteramente del modelo fuente. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original no se detalla en la model card de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción con encoder, cross-attention y decoder autorregresivo) |
| Parametros totales | no disponible (payload restaurado de 3.464.969.552 bytes, no equivale a número de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MatMul simétrico de 8 bits en encoder y en el inicializador de caché de cross-attention (block size 32, accuracy_level=1); decoder en FP32; resto de operadores en coma flotante |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos empaquetados; tokenizer.json; frontend.f32; manifest.json |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo original más allá de la estructura de los grafos ONNX: un encoder, un inicializador de caché de cross-attention y un decoder autorregresivo que se ejecutan en un bucle de decodificación greedy. El decoder permanece en FP32, mientras que las MatMul del encoder y del inicializador de caché se cuantizan simétricamente a 8 bits con block size 32. Los grafos usan batch size 1 y requieren el operador `com.microsoft::MatMulNBits` de ONNX Runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original empleó RLHF, DPO u otras técnicas de alineación. La conversión se generó a partir de la revisión `c35c5b1691ad18ca00ffca6b172a5c9056cb6091` del modelo base, usando el export de Transformers PR #51833 (revisión `a54d2f9c748ba2b1858e3fb72b3962fd9a8b788c`). El checkpoint original tiene SHA-256 `fa297096a0ca09110b7d21c89a8987ed5e8bfbd377809221dd45f0da11319e30`.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Dos modos de salida seleccionables por prompt: "clean" y "verbatim", que comparten los mismos pesos.
- Entrada de audio mono a 16 kHz con extracción de características previa (tablas en `frontend.f32`).
- Decodificación greedy mediante bucle autorregresivo sobre los tres grafos ONNX.
- No genera timestamps ni alineaciones: las cabezas correspondientes se omiten en esta conversión.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede convertir audio de reuniones en texto en cualquiera de los 14 idiomas soportados, con el modo "clean" para actas legibles o "verbatim" para transcripciones literales.
- Subtitulado de vídeo sin marcas temporales: útil cuando se dispone de un alineador externo que genere timestamps a partir del texto transcrito, ya que esta conversión no incluye cabezas de alineación.
- Atención al cliente por voz: integración en pipelines de telefonía o asistentes conversacionales que necesiten transcribir la entrada del usuario en tiempo casi real, con despliegue en ONNX Runtime.
- Aplicaciones móviles y edge: el payload empaquetado de 2,3 GB y la cuantización a 8 bits del encoder facilitan el despliegue en dispositivos con recursos limitados mediante ONNX Runtime Mobile.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de archivos de audio multilingües para construir índices de texto consultables.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos donde se requiera soporte de varios idiomas sin depender de servicios en la nube.
- Investigación en ASR multilingüe: uso como referencia reproducible en formato ONNX para comparar técnicas de cuantización o de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el payload restaurado es de 3,46 GB, por lo que se puede estimar un consumo de memoria en el orden de varios GB, pero no se confirma en la model card.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño restaurado sugiere que podría caber en GPUs con 8 GB o más de VRAM, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (requiere el operador `com.microsoft::MatMulNBits`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de ejecución: Python 3.11 o superior para el script `unpack.py`, audio mono a 16 kHz, extracción de características y bucle de decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 (ONNX, esta ficha) | no disponible | no disponible | 14 | Apache 2.0 | ONNX |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | 14 | Apache 2.0 | safetensors (presumiblemente) |
| Whisper (variantes) | no disponible en esta ficha | no disponible | multilingüe | MIT/Apache según variante | múltiples |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits puede alterar los resultados de transcripción respecto al modelo original en FP32.
- Se omiten las cabezas de timestamps y alineación: no es apta para tareas que requieran marcas temporales.
- Los grafos usan batch size 1, lo que limita el throughput en escenarios de alto volumen.
- Requiere el operador `com.microsoft::MatMulNBits` de ONNX Runtime, lo que restringe la compatibilidad con otros runtimes.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser una conversión, estos riesgos heredan del modelo base.
- El rendimiento por idioma no está documentado; los 14 idiomas listados no implican calidad homogénea.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución indicada en LICENSE y NOTICE.md.
- Es un artefacto derivado con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria.
- La fecha de creación indicada (2026-12-07) es futura respecto a la información habitual, lo que conviene verificar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revisión del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/c35c5b1691ad18ca00ffca6b172a5c9056cb6091
- Export de Transformers PR #51833: https://github.com/huggingface/transformers/pull/51833
- Documentación de formato (FORMAT.md): https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/FORMAT.md
- Interfaces de los grafos (model_io.json): https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/model_io.json
- Licencia: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/LICENSE
- Atribuciones: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx/blob/main/NOTICE.md
