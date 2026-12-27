# skypro1111/lilnormalizer-uk

## Resumen

lilnormalizer-uk (v10) es un normalizador de texto para síntesis de voz (TTS) en ucraniano desarrollado por el usuario skypro1111. Su función es convertir elementos no verbales —números, unidades, fechas, abreviaturas, símbolos monetarios, URLs y marcas— en su verbalización oral correcta en ucraniano, incluyendo la flexión morfológica adecuada (caso, género, número y animacidad) según el contexto gramatical de la frase. Es un componente crítico en cualquier pipeline de TTS para que el texto leído suene natural y gramaticalmente correcto.

Con 12,69 millones de parámetros, el modelo emplea una arquitectura de tres partes basada en spans: un detector/codificador, un planificador morfológico y un decodificador de caracteres con caché KV. Se entrenó desde cero sin preprocesamiento por expresiones regulares ni reglas heurísticas, y emplea un vocabulario de 564 tokens sin el token de desconocido, con respaldo en bytes UTF-8. Se distribuye en formato PyTorch y ONNX, lo que permite inferencia en CPU (unos 44 ms por frase en un hilo) y ejecución íntegra en navegador mediante WebAssembly SIMD.

Su relevancia radica en que aborda un problema clásico de los sistemas TTS en lenguas eslavas: la verbalización morfológicamente correcta de tokens semióticos sin reglas manuales frágiles. Los resultados declarados por el autor muestran un 83,26 % de coincidencia exacta a nivel de frase en el conjunto de validación, un 96,79 % en inglés no reservado y un 0,00 % de falsos positivos en texto limpio, con un F1 de fronteras de span del 99,19 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-planner-decoder basada en spans: stem convolucional depthwise multiescala (k=3,5,7) + 6 capas Transformer bidireccionales con RoPE + CRF lineal BIOES (5 estados) + pooler de spans con atención y clasificador semiótico de 28 clases; planificador morfológico y decodificador de caracteres con atención cruzada y caché KV |
| Parametros totales | 12.693.734 (12,69 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos publicados son FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ucraniano (uk) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (best.pt, 48,5 MB) y ONNX (encoder.onnx, spans.onnx, decoder_step.onnx; opset 17, FP32) |

## Arquitectura y entrenamiento

El modelo se organiza en tres partes con un total de 12,69 M de parámetros. La parte 1 (5,42 M) detecta y codifica spans semióticos mediante un stem convolucional depthwise multiescala (kernels 3, 5 y 7), seis capas Transformer bidireccionales con RoPE (d=256, 8 cabezas, ff=1024), una CRF lineal de cadena con cinco estados BIOES decodificada con Viterbi, un pooler de spans con atención y un clasificador semiótico de 28 clases. La parte 2 (0,74 M) es un planificador de morfología y modo de lectura que predice cinco distribuciones suaves por span: caso (8 valores), género (5), número (3), animacidad (3) y modo de lectura (14), además de un latente continuo cuya dimensión no se detalla en la información disponible. La parte 3 es un decodificador de caracteres de un solo paso con caché KV y proyecciones K/V de atención cruzada hacia los spans, sin duplicación de pesos entre prefill y decodificación. El vocabulario tiene 564 tokens: 4 especiales, 256 de respaldo en bytes UTF-8 y 304 caracteres frecuentes, sin token de desconocido.

El entrenamiento se realizó desde cero sin preprocesamiento por expresiones regulares. La parte 1 se inicializó mediante destilación de conocimiento desde `FacebookAI/xlm-roberta-large` congelado (etapa 1, 30.000 pasos sobre texto ucraniano sin etiquetar). El registro de métricas cubre 20.000 pasos de entrenamiento. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición del dataset, aunque se referencia el conjunto `skypro1111/lilnormalizer-uk-dataset` (CC-BY-4.0). Tampoco se documenta si se empleó RLHF o DPO. La innovación principal es el diseño basado en spans, que evita que un decodificador generativo reescriba el texto ucraniano plano: solo los spans detectados pasan por el planificador y el decodificador.

## Capacidades

- Verbalización de texto para TTS en ucraniano: números, unidades de medida (voltios, hercios, ohmios), fracciones, fechas, rangos, abreviaturas, símbolos monetarios y colectivos ucranianos.
- Detección basada en spans con clasificación semiótica de 28 clases y localización precisa de fronteras (F1 de 99,19 % en validación).
- Planificación morfológica: flexión en caso, género, número y animacidad, y selección del modo de lectura (14 modos).
- Inspección a nivel de span mediante la función `analyze`, que devuelve clase semiótica y morfología ucraniana.
- Manejo sin pérdida de caracteres Unicode no vistos o emoji mediante respaldo en bytes UTF-8, sin token de desconocido.
- Ejecución en CPU con ONNX Runtime (un hilo) y en navegador mediante WebAssembly SIMD.
- Soporte de texto mixto ucraniano-inglés, con tratamiento específico de tokens ingleses no incluidos en entrenamiento.
- No dispone de capacidades de generación abierta de texto, razonamiento, código, matemáticas ni visión; el pipeline de Hugging Face es text-generation solo a efectos de etiquetado.

## Casos de uso

- Pipelines de TTS en producción para ucraniano: normalizar el texto de entrada antes del sintetizador para que cifras, unidades y símbolos se lean con la flexión gramatical correcta y el texto plano no se altere.
- Lectura de documentos técnicos y científicos: verbalizar magnitudes como "220 В / 50 Гц, опір 47 Ом" y asegurar la concordancia de género y caso en el ucraniano hablado.
- Sistemas de noticias y lectura de titulares: convertir fechas, rangos ("2020–2025 рр.") y porcentajes en locuciones naturales para locución automatizada.
- Asistentes de voz y accesibilidad: narrar precios, correos, URLs y abreviaturas en aplicaciones de lectura de pantalla que se ejecutan en el cliente.
- Ejecución en navegador para privacidad y baja latencia: integrar los artefactos ONNX con WebAssembly SIMD en una web de lectura en voz alta sin dependencias de servidor.
- Localización y doblaje automatizado: preparar guiones con marcas, unidades y cifras para doblaje y subtitulado en ucraniano antes de la síntesis.
- Normalización en dispositivos embebidos: desplegar en CPU con un hilo (unas 44 ms por frase) en equipos sin GPU.
- Evaluación y depuración lingüística: usar `analyze` para auditar clasificación semiótica y flexión morfológica en conjuntos de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por terceros):

| Conjunto | Métrica | Valor |
|---|---|---:|
| Validación (`lilnormalizer-uk-dataset`) | Sentence Exact Match (All) | 83,26 % |
| Validación | Sentence Exact Match (Non-Heldout EN) | 96,79 % |
| Validación | Sentence Exact Match (Held-out Unseen EN) | 67,44 % |
| Validación | Span Boundary F1 | 99,19 % |
| Validación | Clean Negative FPR | 0,00 % |
| Test (`lilnormalizer-uk-dataset`) | Sentence Exact Match (All) | 83,40 % |
| Test | Sentence Exact Match (Non-Heldout EN) | 96,69 % |
| Test | Span Boundary F1 | 99,23 % |
| Test | Clean Negative FPR | 0,00 % |

No se han publicado otros resultados de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible. Los conjuntos de validación y test contienen 10.646 y 10.664 filas, respectivamente.

## Requisitos de hardware

- VRAM estimada: no es aplicable en el sentido convencional; el checkpoint PyTorch ocupa 48,5 MB y los artefactos ONNX en conjunto unos 52 MB en FP32, por lo que la huella de memoria es pequeña (no se indica un consumo exacto de RAM/VRAM en la información disponible).
- GPU recomendadas: el modelo está pensado para CPU y navegador; puede ejecutarse en GPU (CUDA/MPS) mediante la vía PyTorch, pero no se enumeran modelos concretos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 4090 y superiores o inferiores), aunque su diseño apunta a inferencia en CPU.
- Opciones de despliegue: ONNX Runtime en CPU, ONNX Runtime Web (WebAssembly SIMD) en navegador, y PyTorch en CPU, CUDA o MPS.
- Latencia: aproximadamente 44 ms por frase en un hilo de CPU con ONNX FP32 y caché KV. No se proporciona throughput agregado.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se identifican modelos comparables de normalización de texto para TTS en ucraniano.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Alucinación: el diseño basado en spans reduce el riesgo de reescritura del texto plano, pero no se han publicado pruebas formales de alucinación; el rendimiento cae en tokens ingleses no vistos (67,44 % de coincidencia exacta en held-out frente a 96,79 % en no reservados).
- Contexto e idioma: solo cubre ucraniano e inglés; la longitud máxima de contexto no está documentada.
- Licencia: el modelo es Apache-2.0 y permite uso comercial; el código fuente es MIT y el dataset es CC-BY-4.0, con sus propias obligaciones de atribución.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y figuran como no verificados; el respaldo en bytes garantiza codificación sin pérdida, pero la verbalización de caracteres atípicos puede no ser adecuada; no se documentan cuantizaciones ni latencias bajo carga concurrente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-uk
- Model card en ucraniano: https://huggingface.co/skypro1111/lilnormalizer-uk/blob/main/README.uk.md
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/skypro1111/lilnormalizer-uk-dataset
- Código fuente y scripts de entrenamiento: https://github.com/skypro1111/lilnormalizer-uk
- Demo en Hugging Face Space: https://huggingface.co/spaces/skypro1111/lilnormalizer?lang=uk
- Demo web (WASM): https://normalize.skravchenko.dev/
