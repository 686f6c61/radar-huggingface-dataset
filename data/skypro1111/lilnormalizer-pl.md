# skypro1111/lilnormalizer-pl

## Resumen

lilnormalizer-pl es un normalizador neuronal de texto para síntesis de voz (TTS) en polaco, desarrollado por el usuario skypro1111. La model card lo describe como un normalizador de texto "puro neuronal": no depende de expresiones regulares ni de preprocesado basado en reglas, no necesita un token `<unknown>` y convierte a texto hablable (verbalización) cifras, fechas, unidades, abreviaturas, URLs, teléfonos e incluso emojis, gestionando además concordancia de género y aspecto en polaco (por ejemplo, "dwóch/czterech profesorów", "dwiema medalistkami" o "dwoje spodni").

El modelo tiene 13,13 millones de parámetros y está entrenado desde cero sobre un dataset propio (`skypro1111/lilnormalizer-pl-dataset`), con versión actual v4 que añade correcciones sobre 396.623 filas y un warm-start de 15.000 pasos. Es relevante para desarrolladores y equipos que despliegan pipelines de TTS en polaco y buscan una solución pequeña, rápida, ejecutable en CPU con ONNX (sin PyTorch) e incluso en el navegador mediante WebAssembly SIMD.

La model card declara una tasa de falsos positivos de 0,00 % sobre texto limpio en el conjunto de test, un exact match de 90,66 % en test y un F1 de fronteras de span de 98,72 %. El checkpoint se publica bajo licencia Apache 2.0 y su repo pesa 0,2 GB.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Char-transformer con CRF y cabezas de spans (encoder, span pooler, planificador morfológico y decoder con cache KV) |
| Parámetros totales | 13.125.350 (13,13 M) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch FP32, checkpoints ONNX FP32, vocabulario de 1.407 tokens) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 (código: MIT; dataset: CC-BY-4.0) |
| Formato de pesos | PyTorch (`pytorch/best.pt`, 52,58 MB) y ONNX (`encoder.onnx`, `spans.onnx`, `decoder_step.onnx`, opset 17) |

## Arquitectura y entrenamiento

El modelo es un transformer de caracteres ("char-transformer") entrenado desde cero, con 6+6 capas, vocabulario de 1.407 tokens y 13.125.350 parámetros. El pipeline se divide en tres partes: un encoder de caracteres; un span pooler con cabeza de 28 clases y CRF para modelar transiciones, más un planificador morfológico; y un decoder de caracteres con cache KV unificado para prefill y decodificación (`decoder_step.onnx`). El checkpoint `pytorch/best.pt` tiene 52,58 MB y no incluye estado de optimizador.

El entrenamiento se realizó sobre `skypro1111/lilnormalizer-pl-dataset`, con 396.623 filas y un warm-start v4 de 15.000 pasos más 12.000 correcciones sin fuga de datos. La model card no indica la composición exacta del dataset ni si hubo RLHF o DPO. Como innovaciones destacables, la v4 cubre IBAN polacos, rangos de unidades compuestas (`50–100 Mb/s`, `8 000–12 000 zł/m²`), meses abreviados (`sty.`–`gru.`), abreviaturas de referencia (`rozdz.`, `str.`, `rys.`, `tab.`), acrónimos con guion (`API-dokumentación`, `USB-kabel`), álgebra con letras (`a + b > c`, `x² + y² = z²`), hashtags en minúsculas pegados (`#dziendobry`) y direcciones IPv4 delante de verbos. Los checkpoints ONNX se recalcularon con diferencias máximas frente a PyTorch de 2,10e-5 en encoder, 6,10e-5 en spans y 1,62e-5 en decoder.

## Capacidades

- Normalización de texto para TTS en polaco: verbalización de números, fechas, horas, números de teléfono, direcciones, URLs e IPv4.
- Manejo de concordancia de caso, género y aspecto en polaco (dwóch/czterech profesorów, dwiema medalistkami, dwoje spodni).
- Expansión de abreviaturas legales y empresariales (sp. z o.o., art. 415 k.c., ust./pkt/lit.) y de meses abreviados.
- Conversión de unidades (kWp, kWh, mmHg, µg/m³) y rangos compuestos.
- Normalización de expresiones algebraicas (x², 7x + 3 = 24, pH, a + b > c).
- Tratamiento de emojis y de extranjerismos ingleses y de TI.
- Inferencia en PyTorch, en CPU con ONNX sin dependencia de PyTorch y en navegador con WebAssembly SIMD.
- Soporte multilingüe polaco-inglés (el inglés como idioma secundario para préstamos y términos IT).
- No se describen en la info disponible soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Pipelines de TTS en producción en polaco: insertar el normalizador antes del sintetizador para convertir cifras, fechas, unidades y abreviaturas en texto hablable y evitar errores de pronunciación; el modelo aporta 0,00 % de falsos positivos sobre texto limpio en test.
- Lectura automática de facturas y documentos financieros: verbalización de importes (`24 850,00 zł`), IBAN y abreviaturas jurídicas (sp. z o.o., art. 415 k.c.) en sistemas de accesibilidad o locución.
- Asistentes de voz para navegador: usar el checkpoint ONNX con onnxruntime-web y WASM SIMD para normalizar texto localmente, sin servidor, en aplicaciones web en polaco.
- Subtitulado y doblaje automatizado: verbalizar horas, fechas, teléfonos y URLs para que el TTS los lea correctamente en noticias o contenidos legales.
- Sistemas de accesibilidad para lectura de pantalla en polaco: convertir expresiones matemáticas, unidades y abreviaturas a texto natural con latencia baja en CPU (modelo de 13,13 M de parámetros).
- Procesado de documentos técnicos e informes: expandir unidades compuestas (kWp, kWh, mmHg, µg/m³), rangos (`50–100 Mb/s`) y referencias abreviadas (rozdz., str., tab.) antes de la locución.
- Normalización previa en sistemas de voz para banca y administración: verbalización de IBAN, importes y fechas con concordancia de género y caso en polaco.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (`verified: false` en el model-index):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| lilnormalizer-pl-dataset (validation, 11.759 filas) | Sentence Exact Match (All) | 89,82 % |
| lilnormalizer-pl-dataset (validation) | Sentence Exact Match (Non-Heldout EN) | 93,43 % |
| lilnormalizer-pl-dataset (validation) | Span Boundary F1 | 98,94 % |
| lilnormalizer-pl-dataset (validation) | Clean Negative FPR | 0,00 % |
| lilnormalizer-pl-dataset (test, 11.714 filas) | Sentence Exact Match (All) | 90,66 % |
| lilnormalizer-pl-dataset (test) | Sentence Exact Match (Non-Heldout EN) | 93,03 % |
| lilnormalizer-pl-dataset (test) | Span Boundary F1 | 98,72 % |
| lilnormalizer-pl-dataset (test) | Clean Negative FPR | 0,00 % (0/2.893) |
| gold_eval_pl (400 oraciones zero-overlap) | Exact Match | 92,50 % |
| gold_eval_pl | Character Error Rate (CER) | 0,349 |
| gold_eval_pl | Word Error Rate (WER) | 0,838 |

Nota: la model card menciona también un `gold_eval_pl` de 92,00 % en la sección de novedades v4, mientras que el model-index declara 92,50 %; se reproduce el dato del model-index. El resto de métricas (CER, WER) están declaradas sin verificar.

## Requisitos de hardware

- VRAM estimada: el checkpoint PyTorch ocupa 52,58 MB y los ONNX suman aproximadamente 54,7 MB (encoder 21,62 MB, spans 7,76 MB, decoder 25,36 MB); la inferencia cabe con holgura en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamaño del modelo, puede ejecutarse en CPU o en GPU consumer como RTX 3060 o superior sin requisitos relevantes.
- Compatibilidad con consumer GPU: sí, cabe en cualquier GPU consumer y, de hecho, el autor destaca la ejecución en CPU sin PyTorch.
- Opciones de despliegue: PyTorch (`pytorch/best.pt`), ONNX Runtime en CPU (`onnxruntime`) y onnxruntime-web con WebAssembly SIMD en navegador. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no publica cifras, solo indica una verificación de 30/30 probes idénticos entre PyTorch y ONNX Runtime.

## Comparativa con modelos similares

No se dispone de datos en la información proporcionada sobre modelos comparables de normalización de texto para TTS en polaco. Se puede señalar que la alternativa clásica son normalizadores basados en reglas y expresiones regulares, pero no se incluyen aquí especificaciones ni resultados de esos sistemas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lilnormalizer-pl | 13,13 M | no disponible | apache-2.0 | Hugging Face, ONNX, demo web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas del model-index están marcadas como `verified: false`; conviene validar el modelo con datos propios antes de usarlo en producción.
- El Exact Match sobre test es del 90,66 %: aproximadamente un 9 % de oraciones presentan alguna desviación, y la métrica CER/WER en `gold_eval_pl` (0,349 y 0,838) evidencia errores de caracteres y palabras en ese conjunto.
- El alcance idiomático es pl y en, con el polaco como objetivo principal; el rendimiento en otros idiomas no está documentado.
- No se describe el procedimiento de evaluación de sesgos ni de robustez frente a entrada adversarial.
- La longitud de contexto máxima no está documentada, por lo que sentencias muy largas o con muchos spans consecutivos podrían degradar el resultado.
- La licencia del modelo es Apache 2.0, apta para uso comercial; el código fuente es MIT y el dataset CC-BY-4.0, con obligaciones de atribución.
- El modelo está diseñado para normalización de texto orientada a TTS; no debe usarse como generador de texto general pese a estar etiquetado con pipeline `text-generation`.
- El repo es pequeño (0,2 GB) y tiene 0 likes y 110 descargas en la fecha de los datos, por lo que la evidencia externa de uso en producción es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-pl
- Demo en navegador (HF Space): https://huggingface.co/spaces/skypro1111/lilnormalizer?lang=pl
- Código fuente y scripts de entrenamiento: https://github.com/skypro1111/lilnormalizer-pl
- Dataset: https://huggingface.co/datasets/skypro1111/lilnormalizer-pl-dataset
