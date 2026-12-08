# robbiemu/paper2-kokoro-coreml-components

## Resumen

`robbiemu/paper2-kokoro-coreml-components` no es un modelo de lenguaje, sino un paquete de componentes Core ML derivados de `hexgrad/Kokoro-82M`, un modelo de sintesis de voz (text-to-speech) de unos 82 millones de parametros. El autor, robbiemu, publica doce paquetes `.mlpackage` que cubren dos cabezas de prediccion de duracion (FP32 y FP16) y cinco pares de condicionamiento/generador para alineaciones fijas de 115, 127, 142, 153 y 190 frames. El objetivo es permitir la ejecucion de partes del pipeline TTS en Apple Silicon mediante el runtime Core ML de macOS.

La relevancia de esta publicacion es practica: facilita el despliegue nativo de un TTS ligero en hardware Apple sin depender de PyTorch en tiempo de inferencia. Sin embargo, conviene subrayar que estos paquetes no constituyen un pipeline completo. La alineacion en el host, la construccion de pitch y ruido, y la reconstruccion de la forma de onda quedan fuera de los paquetes, por lo que el usuario debe orquestar el resto del proceso.

El alcance declarado es exclusivamente ingles y el checkpoint upstream esta fijado al commit `f3ff3571791e39611d31c381e3a41a3af07b4987`. La validacion es limitada: 24 peticiones para las comparaciones de duracion, una unica entrada fija para la composicion de forma de onda historica y cinco peticiones de desarrollo en el estudio E3 en vivo (una voz, cinco formas), de las cuales `ordinary_006` no cumple el criterio de MAE de magnitud logaritmica. No se trata de una evaluacion general de calidad texto-a-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Componentes Core ML de un modelo TTS (Kokoro-82M): cabezas de duracion y pares condicionamiento/generador |
| Parametros totales | 82 M (modelo base Kokoro-82M); los paquetes publicados no declaran un recuento combinado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (TTS); entrada de las cabezas de duracion con forma [1,128,512] |
| Tipos de cuantizacion | FP32 y FP16 en las cabezas de duracion; paquetes de condicionamiento y generador en FLOAT32 de entrada/salida |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML `.mlpackage` (12 paquetes, 509,79 MiB en total); sin Safetensors |

## Arquitectura y entrenamiento

El modelo upstream, Kokoro-82M, es un modelo TTS de ~82 M de parametros. Esta publicacion no entrena un modelo nuevo: convierte y reorganiza selectivamente componentes de duracion y decodificador del checkpoint original a Core ML, ofreciendo alternativas de precision y de disposicion de grafo. Las cabezas de duracion reciben estados del predictor con forma [1,128,512]. Cada par condicionamiento/generador tiene una alineacion fija (115, 127, 142, 153 o 190 frames) y el generador devuelve arrays de magnitud y fase.

No hay datos de preentrenamiento nuevos; la conversion y la reproduccion usan entradas y salidas retenidas del modelo upstream. La model card indica que los dtypes de entrada/salida de Core ML no especifican por si mismos la precision de computo interna. Las versiones registradas de Core ML Tools son 9.0 y los detalles de especificacion, fechas de conversion y dtypes de E/S se conservan en `coreml_specs.json`; la compatibilidad entre versiones del runtime no se ha vuelto a probar.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles mediante componentes Core ML ejecutables en Apple Silicon.
- Prediccion de duracion fonemica a traves de cabezas FP32 y FP16.
- Generacion de magnitudes y fases para alineaciones fijas de 115, 127, 142, 153 y 190 frames.
- Ejecucion nativa en macOS con el runtime Core ML (Core ML Tools 9.0 registrado).
- No incluye tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta vision, audio de entrada ni modo thinking.
- Multilingue: no; el alcance retenido es solo ingles.

## Casos de uso

- Aplicaciones TTS nativas en macOS: integrar los paquetes Core ML en una app de escritorio para sintetizar voz en ingles sin cargar PyTorch en tiempo de ejecucion, aprovechando la aceleracion de Apple Silicon.
- Prototipado de pipelines TTS ligeros: usar las cabezas de duracion FP16 para estimar la longitud de cada fonema antes de invocar el generador correspondiente a la alineacion elegida.
- Investigacion sobre despliegue en el borde: evaluar el coste y la precision de convertir componentes de un TTS de 82 M de parametros a Core ML frente a la ruta original.
- Comparacion de precisiones: contrastar las salidas de las cabezas de duracion FP32 y FP16 sobre las mismas entradas para medir el impacto de la cuantizacion en la duracion predicha.
- Experimentos de reconstruccion de forma de onda: combinar los arrays de magnitud y fase con la logica de host (pitch, ruido y reconstruccion) para estudiar la calidad resultante en un conjunto fijo de peticiones.
- Docencia y divulgacion: ilustrar como se descompone un pipeline TTS en subgrafos independientes y como se empaquetan para un runtime especifico de plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe validaciones acotadas: comparaciones de duracion sobre 24 peticiones seleccionadas, composicion de forma de onda sobre una entrada fija y un estudio E3 en vivo con cinco peticiones (cuatro cumplen el criterio de CPU Mac congelado y `ordinary_006` falla el limite de MAE de magnitud logaritmica). No se ofrecen cifras de MMLU, HumanEval, GSM8K ni metricas TTS estandar como MOS.

## Requisitos de hardware

- El runtime Core ML documentado requiere macOS compatible; no se especifican requisitos de VRAM porque Core ML gestiona la memoria del sistema.
- Hardware objetivo: Apple Silicon (tag `apple-silicon`); no se detallan chips concretos ni minimos.
- Cabe en equipos consumer Apple por el tamano de los paquetes (509,79 MiB en total, incluyendo alternativas que no se usan simultaneamente).
- Despliegue: Core ML en macOS mediante Core ML Tools 9.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| robbiemu/paper2-kokoro-coreml-components | componentes de Kokoro-82M | no aplica | apache-2.0 | Core ML | Solo ingles; componentes parciales |
| hexgrad/Kokoro-82M | 82 M | no aplica | apache-2.0 (segun upstream) | pesos originales | Modelo TTS completo upstream |
| Otros TTS ligeros | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo completo: faltan alineacion en host, construccion de pitch/ruido y reconstruccion de forma de onda.
- Solo ingles; la model card declara explicitamente que no se establece compatibilidad multilingue.
- Validacion muy limitada (24 peticiones de duracion, una entrada fija de forma de onda, cinco peticiones E3); no es una evaluacion general de calidad TTS.
- Un caso del estudio E3 (`ordinary_006`) falla el criterio de MAE de magnitud logaritmica.
- Compatibilidad entre versiones del runtime Core ML no retestada; versiones de especificacion y dtypes en `coreml_specs.json`.
- Los dtypes de E/S de Core ML no reflejan necesariamente la precision interna de computo.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream y de las voces utilizadas.
- Riesgo de sesgos y alucinacion no documentado en la informacion disponible; al ser TTS, el riesgo relevante es de calidad y fidelidad de la voz, no de contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/robbiemu/paper2-kokoro-coreml-components
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987
- Detalles por fichero: FILE_DETAILS.md (en el repositorio)
- Detalles de tensores: file_details.json (en el repositorio)
- Especificaciones Core ML: coreml_specs.json (en el repositorio)
- Metadatos de release: release_metadata.json (en el repositorio)
- Documentacion del parser de Safetensors: https://huggingface.co/docs/safetensors/metadata_parsing
