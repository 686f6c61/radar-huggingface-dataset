# temp-anon/conlid-sinhala-script-lid-rehearsal

## Resumen

ConLID Sinhala-script LID (rehearsal) es un modelo de identificacion de idioma (LID) derivado de epfl-nlp/ConLID mediante fine-tuning. Su proposito concreto es separar tres lenguas que comparten el alfabeto sinhala —sinhala (`sin_Sinh`), pali (`pli_Sinh`) y sanscrito (`san_Sinh`)—, una distincion que el modelo base no resuelve y etiqueta indistintamente como sinhala. El modelo lo publica un autor anonimo (`temp-anon`) en el contexto de un benchmark academico sobre LID en escritura sinhala, con codigo alojado en anonymous.4open.science.

Tecnicamente es un clasificador de texto basado en un transformer encoder de aproximadamente 287 millones de parametros, con pesos en safetensors y libreria PyTorch, empaquetado para el pipeline `text-classification`. El entrenamiento sigue un regimen de "rehearsal" multilingue: los datos objetivo (las tres lenguas en escritura sinhala) se mezclan con ocho idiomas de replay procedentes de OpenLID-v2 para evitar el olvido catastrofico de las etiquetas originales del modelo base.

Su relevancia es acotada pero clara: cubre un caso de confusion linguistico poco atendido (lenguas clasicas indoarias en escritura sinhala) con metricas de validacion muy altas (macro-F1 de 0.9844 en el conjunto objetivo) y mantiene el rendimiento del modelo base en los idiomas de replay. Es una pieza de infraestructura para pipelines de curación de corpus, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de epfl-nlp/ConLID); detalles internos no disponibles |
| Parametros totales | 287.224.629 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de (etiquetas: sin_Sinh, pli_Sinh, san_Sinh, san_Deva, eng_Latn, tam_Taml, hin_Deva, ben_Beng, arb_Arab, fra_Latn, deu_Latn) |
| Licencia | other (hereda la licencia del modelo base epfl-nlp/ConLID) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El checkpoint parte de `epfl-nlp/ConLID` (revision `bb370277ea6ebb4f801868db5a4d3dbb3f2e7fd6`) y se obtiene por fine-tuning supervisado sobre una tarea de clasificacion de 11 etiquetas. No se documentan en la model card la arquitectura interna del encoder, la longitud maxima de secuencia ni la composicion exacta del corpus de entrenamiento mas alla del regimen de rehearsal.

El regimen de entrenamiento es de tipo rehearsal: los datos objetivo se mezclan con ocho idiomas de replay tomados de OpenLID-v2. El conjunto de entrenamiento tiene 231.979 filas y el de validacion 28.999. Se realizo una busqueda en rejilla de learning rate sobre [0.02, 0.05, 0.2], seleccionando 0.2 y la epoca 3 de un maximo de 3, con semilla 42 y criterio de seleccion `macro_all` sobre validacion (0.9874). La regla de desempate prioriza menor learning rate y epoca mas temprana. El modelo conserva las etiquetas originales del base y anade las que le faltaban; el registro completo de la busqueda esta en `training/selection_log.csv`. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es coherente con un clasificador.

## Capacidades

- Identificacion de idioma a nivel de documento o fragmento, con salida de etiqueta y confianza (`labels, confidences`).
- Distincion fina entre sinhala, pali y sanscrito escritos en alfabeto sinhala, tarea que el modelo base no resuelve.
- Distincion entre sanscrito en escritura devanagari (`san_Deva`) y sanscrito en escritura sinhala (`san_Sinh`).
- Mantenimiento de las etiquetas de replay: ingles, tamil, hindi, bengali, arabe, frances y aleman, ademas del sanscrito en devanagari.
- Normalizacion de entrada documentada (`lidpipe.text.normalise`: NFC, eliminacion de caracteres invisibles salvo ZWJ/ZWNJ, colapso de espacios).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Curacion de corpus budistas y clasicos: filtrar grandes colecciones de textos en escritura sinhala separando canon pali, comentarios en sinhala y textos sanscritos, con la confianza de etiqueta como criterio de revision manual.
- Construccion de datasets paralelos: etiquetar automaticamente lineas de FLORES+ o CommonLID en escritura sinhala antes de alinear traducciones, usando el modelo como preetiquetador.
- Control de calidad en pipelines de OCR: tras digitalizar manuscritos u obras impresas en sinhala, verificar que el idioma detectado coincide con el esperado y marcar paginas mal reconocidas.
- Enrutamiento linguistico en buscadores y bibliotecas digitales: dirigir consultas o documentos a indices especificos (pali, sanscrito, sinhala) segun la etiqueta predicha.
- Investigacion en linguistica historica: cuantificar la proporcion de sanscrito frente a pali en corpus mixtos sin anotacion manual, apoyandose en las etiquetas `san_Sinh` y `pli_Sinh`.
- Filtrado de datos para entrenamiento de modelos generativos multilingues: descartar o reclasificar documentos sinhala-script mal etiquetados antes de incorporarlos a un corpus de preentrenamiento.
- Moderacion y analisis de contenido multilingue: detectar el idioma real de textos que usan escritura sinhala pero contienen lenguas distintas, en entornos donde la deteccion estandar falla.

## Benchmarks y rendimiento

Resultados publicados en la model card (estimaciones puntuales con intervalos de confianza bootstrap al 95 %):

| Conjunto de evaluacion | n | Accuracy | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Target test (sinhala/pali/sanscrito) | 18982 | 0.9904 [0.9890, 0.9918] | 0.9844 [0.9817, 0.9871] | 0.9844 [0.9817, 0.9871] | n/a |
| FLORES+ hybrid | 27078 | 0.9925 [0.9916, 0.9936] | 0.9947 [0.9939, 0.9956] | 0.9844 [0.9817, 0.9869] | 0.9986 [0.9979, 0.9992] |
| CommonLID hybrid | 89874 | 0.9283 [0.9267, 0.9301] | 0.9643 [0.9619, 0.9664] | 0.9829 [0.9802, 0.9855] | 0.9574 [0.9542, 0.9599] |
| WiLI-2018 hybrid | 22469 | 0.9874 [0.9860, 0.9889] | 0.9769 [0.9732, 0.9806] | 0.9844 [0.9818, 0.9870] | 0.9737 [0.9685, 0.9789] |

Los conjuntos "hybrid" sustituyen las filas en escritura sinhala del benchmark original por el split de test objetivo, manteniendo las filas de replay propias de cada benchmark. Las predicciones no estan restringidas al conjunto de etiquetas esperado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,15 GB solo para pesos (287 M de parametros), mas activaciones; en fp16/bf16 alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o L4 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: el uso documentado es via el cargador `lidpipe.models.load` del repositorio de codigo; al ser un modelo PyTorch estandar tambien puede servirse con TorchServe o exportarse a ONNX. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ConLID Sinhala-script LID (rehearsal) | 287 M | no disponible | 10 idiomas, 11 etiquetas | other | Fine-tuning especifico para escritura sinhala; macro-F1 objetivo 0.9844 |
| epfl-nlp/ConLID (base) | no disponible | no disponible | multilingue amplio | no disponible | Confunde sinhala, pali y sanscrito en escritura sinhala |
| Detectores LID genericos (p. ej. fastText lid.176, GlotLID) | no disponible | no disponible | 100+ idiomas | no disponible | No distinguen escrituras ni variedades clasicas como pali o sanscrito en sinhala |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base, sobre el que este checkpoint mejora especificamente en las tres etiquetas objetivo.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no genera texto ni responde instrucciones; usarlo fuera de la tarea de clasificacion produce resultados sin sentido.
- Licencia `other` heredada de epfl-nlp/ConLID: es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- El autor figura como anonimo y el checkpoint se publico bajo un identificador temporal (`temp-anon`), lo que plantea dudas sobre mantenimiento, trazabilidad y estabilidad a largo plazo.
- Rendimiento inferior en CommonLID hybrid (accuracy 0.9283) frente a los demas conjuntos, lo que sugiere sensibilidad a la distribucion y al dominio del texto.
- Las predicciones no estan restringidas al conjunto de etiquetas esperado, por lo que en produccion conviene validar la etiqueta devuelta contra el conjunto permitido.
- Riesgo de confusion en fragmentos muy cortos o en texto con mezcla de escrituras y ruido OCR; no se documentan resultados por longitud de entrada.
- La normalizacion de entrada es obligatoria segun la model card; omitirla puede degradar la precision.
- No se documentan sesgos especificos ni evaluaciones de robustez ante texto adversario.
- Al ser un fine-tuning de un modelo multilingue, puede conservar sesgos del base en los idiomas de replay; no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temp-anon/conlid-sinhala-script-lid-rehearsal
- Modelo base: https://huggingface.co/epfl-nlp/ConLID
- Codigo del benchmark: https://anonymous.4open.science/r/Sinhala-LangID/
- Cita (BibTeX en la model card): "A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit", Anonymous, 2026.
