# skypro1111/lilnormalizer-pl

## Resumen

lilnormalizer-pl (v3) es un modelo neuronal de normalización de texto para síntesis de voz (TTS) en polaco, desarrollado por el usuario skypro1111 y publicado en Hugging Face. Su función es convertir texto escrito en la forma hablada adecuada para un motor TTS: expandir números, fechas, horarios, unidades, abreviaturas legales y empresariales, direcciones, URL, teléfonos, emojis y extranjerismos, aplicando la concordancia morfológica polaca de caso, género y viril.

El modelo tiene 13,13 millones de parámetros y se entrenó desde cero sin preprocesado basado en expresiones regulares ni reglas, y sin tokens de vocabulario desconocido. Emplea una arquitectura de tres partes basada en spans (encoder de caracteres, planificador de morfología y decoder), de modo que las palabras polacas normales no se reescriben mediante un decoder generativo. Se distribuye en PyTorch y en ONNX, con ejecución en CPU sin dependencia de PyTorch y soporte de inferencia totalmente local en navegador mediante WebAssembly SIMD.

Es relevante porque la normalización de texto es una etapa crítica y propensa a errores en pipelines TTS para polaco, un idioma con morfología flexiva compleja: la concordancia de numerales con sustantivos en distintos géneros y casos exige un tratamiento específico que las aproximaciones por reglas suelen resolver de forma frágil.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-planificador-decoder basada en spans, con encoder de caracteres, planificador de morfología y decoder de caracteres con atención cruzada y caché KV; cabeza de 28 clases con CRF |
| Parametros totales | 13.125.350 (13,13 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos ONNX en FP32, opset 17) |
| Idiomas soportados | pl, en |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (pytorch/best.pt, 52,58 MB) y ONNX (encoder.onnx, spans.onnx, decoder_step.onnx) |

Datos adicionales del repositorio: vocabulario de 1.407 tokens, 6+6 capas, tamaño del repositorio de 0,1 GB, `config.json` de 0,6 KB y `onnx/config.json` de 4,9 KB con el vocabulario de caracteres, matrices de transición/inicio/fin del CRF, etiquetas de taxonomía y dimensiones del modelo.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tres partes orientada a spans. La primera parte es un encoder de caracteres y un pooler de spans con una cabeza de 28 clases y CRF que detecta qué fragmentos del texto deben normalizarse y a qué clase semiótica pertenecen. La segunda parte es un planificador de morfología que determina la forma flexionada correcta en polaco (caso, género, virilidad). La tercera parte es un decoder de caracteres con atención cruzada y proyección de K/V, implementado como paso único con caché KV para prefill y decodificación sin duplicación de pesos. El diseño garantiza que las palabras polacas ordinarias no pasen por el decoder generativo, reduciendo el riesgo de alteraciones no deseadas.

El entrenamiento se realizó desde cero con 15.000 pasos registrados en `pytorch/metrics.jsonl`, sin preprocesado por expresiones regulares ni reglas, y sin tokens desconocidos. El conjunto de datos es `skypro1111/lilnormalizer-pl-dataset` (licencia CC-BY-4.0). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del corpus ni sobre el uso de RLHF o DPO. La conversión a ONNX está verificada con diferencias máximas frente a PyTorch de 2,10e-5 (encoder), 6,10e-5 (spans) y 1,62e-5 (decoder), y 30 de 30 sondas reales en polaco producen resultados idénticos entre PyTorch y ONNX Runtime.

## Capacidades

- Normalización de texto para TTS en polaco: números, fechas, horarios, unidades, direcciones, URL, teléfonos y emojis.
- Concordancia morfológica polaca de caso, género y virilidad (por ejemplo, «dwóch/czterech profesorów», «dwiema medalistkami», «dwoje spodni»).
- Expansión de abreviaturas legales y empresariales: «sp. z o.o.», «art. 415 k.c.», «ust./pkt/lit.».
- Verbalización de unidades: «kWp», «kWh», «mmHg», «µg/m³».
- Manejo de expresiones algebraicas y científicas: «x²», «7x + 3 = 24», «pH».
- Tratamiento de extranjerismos en inglés y terminología informática.
- Inspección a nivel de span con clase semiótica y morfología polaca mediante `analyze()`.
- Inferencia en PyTorch (CPU/CUDA/MPS), en ONNX en CPU sin PyTorch y en navegador con WebAssembly SIMD.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Pipeline TTS en producción: el modelo se sitúa como etapa previa al sintetizador para convertir texto de entrada en su forma hablada, procesando números, unidades y abreviaturas antes de la generación de voz.
- Lectura automática de documentos legales y empresariales: expande referencias como «art. 415 k.c.» o «sp. z o.o.» con la forma hablada correcta, adecuado por su tratamiento específico de abreviaturas y su concordancia morfológica.
- Locución de informes financieros y facturas: verbaliza importes, porcentajes y unidades («24 850,00 zł brutto», «22,0 kWh») con formato hablado natural para audiolibros corporativos o accesibilidad.
- Navegador y dispositivos sin backend: la versión ONNX con WebAssembly SIMD permite normalizar texto localmente en el cliente, útil para aplicaciones web de accesibilidad o lectura en voz alta sin enviar datos a un servidor.
- Sistemas de accesibilidad y lectores de pantalla: la baja tasa de falsos positivos en texto limpio (0,00 % en el conjunto de test) reduce el riesgo de alterar texto que no requiere normalización.
- Procesamiento de entradas con direcciones, URL y teléfonos: prepara contenido de sitios web o fichas de contacto para su lectura en voz alta con expansión correcta.
- Evaluación e integración en entornos de investigación: el repositorio incluye scripts de entrenamiento (licencia MIT), registros de métricas y conjuntos de evaluación que facilitan reproducir y comparar resultados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Conjunto | Metrica | Valor |
|---|---|---|
| lilnormalizer-pl-dataset (validation) | Sentence Exact Match (All) | 89,82 |
| lilnormalizer-pl-dataset (validation) | Sentence Exact Match (Non-Heldout EN) | 92,81 |
| lilnormalizer-pl-dataset (validation) | Span Boundary F1 | 98,89 |
| lilnormalizer-pl-dataset (validation) | Clean Negative FPR | 0,035 |
| lilnormalizer-pl-dataset (test) | Sentence Exact Match (All) | 90,66 |
| lilnormalizer-pl-dataset (test) | Sentence Exact Match (Non-Heldout EN) | 93,03 |
| lilnormalizer-pl-dataset (test) | Span Boundary F1 | 98,72 |
| lilnormalizer-pl-dataset (test) | Clean Negative FPR | 0,00 |
| gold_eval_pl (400 frases gold sin solapamiento) | Exact Match | 92,50 |
| gold_eval_pl | Character Error Rate (CER) | 0,349 |
| gold_eval_pl | Word Error Rate (WER) | 0,838 |

El autor indica 0 de 2.893 falsos positivos en texto limpio en el conjunto de test y una verificación de 30 de 30 sondas reales en polaco con resultados idénticos entre PyTorch y ONNX Runtime.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,13 M de parámetros en FP32, el checkpoint PyTorch ocupa 52,58 MB y los tres ficheros ONNX suman aproximadamente 54,7 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU (PyTorch o ONNX Runtime) y soporta CUDA y MPS en la ruta PyTorch.
- Cabe en GPU de consumo: sí, por tamaño; se indica ejecución en CPU con un hilo (`threads=1`) en el ejemplo de ONNX.
- Opciones de despliegue: PyTorch (CPU/CUDA/MPS), ONNX Runtime en CPU sin dependencia de PyTorch, y navegador mediante WebAssembly SIMD. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que la conversión ONNX mantiene diferencias máximas de 1,62e-5 a 6,10e-5 frente a PyTorch.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La ficha no incluye alternativas de normalización de texto para TTS en polaco con parámetros, contexto, rendimiento y licencia verificables, por lo que la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lilnormalizer-pl (v3) | 13,13 M | no disponible | EM 89,82–92,50 según conjunto | Apache-2.0 | Hugging Face, ONNX, WebAssembly |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- El CER de 0,349 y el WER de 0,838 en `gold_eval_pl` indican que, aunque el Exact Match es alto (92,50), las frases no exactas pueden presentar errores de caracteres y palabras apreciables.
- La tasa de falsos positivos en texto limpio es de 0,035 en validación, aunque de 0,00 en test; conviene validar el comportamiento en el dominio propio antes de producción.
- El alcance lingüístico es polaco con tratamiento de extranjerismos en inglés; no hay datos sobre otros idiomas.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque el modelo es un normalizador de texto y no un generador de contenido abierto.
- No se dispone de información sobre longitud máxima de entrada o contexto; entradas muy largas podrían requerir segmentación.
- Aunque la licencia del modelo es Apache-2.0, el conjunto de datos asociado es CC-BY-4.0 y el código fuente es MIT, por lo que conviene respetar las condiciones de cada componente.
- El pipeline declarado en Hugging Face es `text-generation`, que no refleja la tarea real de normalización de texto; los consumidores deben usar la API del paquete `lilnormalizer` en lugar de pipelines genéricos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-pl
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/skypro1111/lilnormalizer-pl-dataset
- Demo en navegador (HF Space): https://huggingface.co/spaces/skypro1111/lilnormalizer?lang=pl
- Código fuente y scripts de entrenamiento: https://github.com/skypro1111/lilnormalizer-pl
