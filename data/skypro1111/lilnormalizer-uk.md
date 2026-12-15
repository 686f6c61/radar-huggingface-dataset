# skypro1111/lilnormalizer-uk

## Resumen

lilnormalizer-uk es un normalizador de texto para síntesis de voz (TTS) en ucraniano, desarrollado por el usuario skypro1111. Su función es convertir texto escrito con simbolismos (números, unidades, monedas, abreviaturas, URLs, fracciones) en su verbalización hablada en ucraniano, preservando la morfología correcta (caso, género, número, animacidad) según el contexto sintáctico de la frase. Resuelve un paso previo crítico en cualquier pipeline de TTS: sin normalización, los motores de voz leen mal cifras, unidades o abreviaturas.

El modelo tiene 12,69 millones de parámetros y adopta un diseño de tres partes (detector/encoder de spans, planificador de morfología y modo de lectura, y decoder de caracteres con caché KV). Se entrenó desde cero sin preprocesado basado en regex ni reglas, y sin tokens de vocabulario desconocido (vocabulario de 564 tokens con fallback a bytes UTF-8). Destaca por su eficiencia: unos 44 ms por frase en un hilo de CPU con ONNX FP32 y ejecución 100 % local en navegador mediante WebAssembly SIMD. Está publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-planner-decoder basado en spans: convolución depthwise multi-escala (k=3,5,7) + 6 capas Transformer bidireccionales con RoPE (d=256, 8 cabezas, ff=1024) + CRF lineal BIOES de 5 estados + pooler de spans + clasificador semiótico de 28 clases + planificador de morfología + decoder de caracteres con caché KV |
| Parametros totales | 12.693.734 (12,69 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Ucraniano (uk) y inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch/best.pt`, 48,5 MB) y ONNX (opset 17: `encoder.onnx`, `spans.onnx`, `decoder_step.onnx`) |

## Arquitectura y entrenamiento

El modelo se organiza en tres partes para evitar que el texto plano en ucraniano sea reescrito por un decoder generativo. La Parte 1 (5,42 M de parámetros) es un detector y encoder: un stem convolucional depthwise multi-escala (k=3, 5, 7), seis capas Transformer bidireccionales con RoPE, un CRF lineal de cadena con estados BIOES (decodificación Viterbi), un pooler de spans por atención y un clasificador semiótico de 28 clases. La Parte 2 (0,74 M de parámetros) es un planificador de morfología y modo de lectura que predice cinco distribuciones suaves por span: caso (8 valores), género (5), número (3), animacidad (3) y modo de lectura (14). La Parte 3 es un decoder de caracteres de un solo paso con caché KV, sin duplicación de pesos entre prefill y decode.

El vocabulario tiene 564 tokens: 4 especiales, 256 tokens de fallback a bytes UTF-8 y 304 caracteres frecuentes, de modo que cualquier carácter Unicode o emoji se codifica sin pérdida. El entrenamiento incluyó una fase de destilación de conocimiento: el encoder de la Parte 1 se destiló a partir de `FacebookAI/xlm-roberta-large` congelado durante 30.000 pasos sobre texto ucraniano sin etiquetar (`pretrain/encoder_xlmr_distill.pt`, 19,4 MB). El log de métricas cubre 20.000 pasos de entrenamiento. El dataset de entrenamiento y evaluación es `skypro1111/lilnormalizer-uk-dataset` (CC-BY-4.0).

## Capacidades

- Normalización de texto para TTS en ucraniano: verbalización de números, unidades de medida, monedas, fracciones, porcentajes, rangos y abreviaturas.
- Detección de spans con etiquetado BIOES y clasificación semiótica en 28 clases.
- Planificación morfológica contextual: selecciona caso, género, número, animacidad y modo de lectura (14 modos) para cada span.
- Inspección a nivel de span mediante `analyze()`, que devuelve la clase semiótica y la morfología ucraniana inferida.
- Preservación del texto plano: las partes sin simbolismos no pasan por el decoder generativo.
- Codificación sin pérdida de cualquier carácter Unicode o emoji mediante fallback a bytes UTF-8 (cero tokens desconocidos).
- Inferencia en CPU con ONNX Runtime (sin dependencia de PyTorch) y en navegador con WebAssembly SIMD.
- Inferencia en PyTorch sobre CPU, CUDA o MPS.
- Soporte de inglés en la detección de spans (evaluado con conjunto retenido y no retenido).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Pipeline de TTS en producción: el modelo se coloca como etapa previa al sintetizador para convertir cifras, unidades y abreviaturas en texto hablado con la morfología ucraniana correcta, evitando que el motor de voz lea mal los simbolismos.
- Lectura de noticias y artículos en voz alta: verbaliza fechas, rangos ("2020–2025 рр."), porcentajes y monedas respetando el caso gramatical que exige la frase.
- Asistentes de voz en navegador: al ejecutarse 100 % en local con WebAssembly SIMD, permite normalizar texto en el cliente sin enviar datos a servidores, útil para aplicaciones de privacidad.
- Audiolibros y accesibilidad: normalización de textos largos con unidades técnicas, fracciones y abreviaturas para generar audio accesible con pronunciación fiable.
- Sistemas de información pública en ucraniano: lectura de cifras oficiales, presupuestos, estadísticas y referencias normativas con morfología correcta.
- Procesamiento de texto técnico y científico: verbalización de expresiones como "220 В / 50 Гц", "47 Ом" o "$1 678/м²" en modo de lectura adecuado.
- Evaluación y depuración de pipelines TTS: la función `analyze()` permite inspeccionar la clase semiótica y la morfología inferida por span para diagnosticar errores de normalización.
- Despliegue en dispositivos con recursos limitados: con 12,69 M de parámetros y ~44 ms por frase en un hilo de CPU, es viable en entornos sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset `skypro1111/lilnormalizer-uk-dataset`:

| Metrica | Validacion | Test |
|---|---|---|
| Sentence Exact Match (All) | 83,26 | 83,40 |
| Sentence Exact Match (Non-Heldout EN) | 96,79 | 96,69 |
| Sentence Exact Match (Held-out Unseen EN) | 67,44 | no disponible |
| Span Boundary F1 | 99,19 | 99,23 |
| Clean Negative FPR | 0,00 | 0,00 |

La evaluación completa con decodificación greedy (beam=1) sobre validación (10.646 filas) y test (10.664 filas) está en `eval/val_test_eval.json`. El repositorio incluye además sondas adversarias (`eval/adversarial_probes.txt`) con URLs, unidades, fracciones, marcas de IT, colectivos ucranianos y abreviaturas no vistas.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; el checkpoint PyTorch ocupa 48,5 MB y los tres ficheros ONNX suman unos 52 MB en FP32.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeño para ejecutarse en cualquier GPU consumer (CUDA) o en Apple Silicon (MPS) mediante PyTorch.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU, sin PyTorch), PyTorch (CPU/CUDA/MPS) y ONNX Runtime Web con WebAssembly SIMD en navegador.
- Latencia y throughput: ~44 ms por frase en un hilo de CPU con ONNX FP32 y caché KV; no se documenta throughput en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. No obstante, por categoría (normalización de texto para TTS en ucraniano), las alternativas habituales serían sistemas basados en reglas y regex, o normalizadores multilingües genéricos; el autor destaca que lilnormalizer-uk se entrenó sin preprocesado regex ni reglas. No se dispone de datos de rendimiento de esas alternativas para una comparación cuantitativa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- El rendimiento en inglés retenido y no visto cae al 67,44 % de exact match por frase, frente al 96,79 % en inglés no retenido; el soporte de inglés es más frágil ante entradas nuevas.
- El modelo está especializado en normalización para TTS en ucraniano; no es un modelo de propósito general pese a la etiqueta `text-generation` del pipeline.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre un dataset propio, su cobertura depende de la composición de ese dataset.
- Riesgo de alucinación: no se documenta; el diseño de tres partes evita que el texto plano pase por el decoder generativo, lo que reduce el riesgo de reescritura no deseada.
- No se documenta la longitud máxima de contexto soportada.
- Licencia Apache-2.0 para el modelo; el dataset es CC-BY-4.0 y el código fuente del repositorio GitHub es MIT, por lo que conviene revisar las condiciones de atribución del dataset si se reentrena.
- Solo se documenta cuantización FP32; no hay versiones cuantizadas (INT8, GGUF) para despliegue con menor huella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-uk
- Demo en HF Space: https://huggingface.co/spaces/skypro1111/lilnormalizer-uk
- Demo web: https://normalize.skravchenko.dev/
- Código fuente y scripts de entrenamiento: https://github.com/skypro1111/lilnormalizer-uk
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/skypro1111/lilnormalizer-uk-dataset
