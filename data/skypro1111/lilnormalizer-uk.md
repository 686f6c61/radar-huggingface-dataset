# skypro1111/lilnormalizer-uk

## Resumen

lilnormalizer-uk (v11) es un modelo neuronal especializado en la normalización de texto para síntesis de voz (TTS) en ucraniano, desarrollado por skypro1111. Su función es convertir texto escrito en su forma verbalizada —números, fechas, unidades, abreviaturas, símbolos, menciones, etc.— tal y como debe pronunciarse, sin emplear expresiones regulares ni reglas previas de preprocesamiento.

El modelo tiene 12,75 millones de parámetros, una arquitectura de codificador de caracteres con cabeza CRF para detección de spans y un decodificador autorregresivo con caché KV, destilado parcialmente de XLM-RoBERTa-large. Se distribuye en formato PyTorch y ONNX (opset 17, FP32), e incluye una build ejecutable en navegador mediante WebAssembly SIMD (~44 ms por frase en un hilo de CPU).

Es relevante porque la normalización textual es una etapa crítica en cualquier pipeline TTS en producción (lectura de cifras, morfología de casos en ucraniano, signos y unidades compuestas) y este modelo la resuelve de extremo a extremo con tasas declaradas de coincidencia exacta por frase del 83,4 % en test y 0 % de falsos positivos sobre texto limpio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de caracteres (char-transformer, 6+6 capas) + cabeza CRF para spans + planificador morfológico + decodificador autorregresivo con caché KV |
| Parametros totales | 12.753.638 (12,75 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | Apache-2.0 (datos de entrenamiento bajo CC-BY-4.0; código bajo MIT) |
| Formato de pesos | PyTorch (`pytorch/best.pt`, 48,5 MB) y ONNX FP32 opset 17 (`encoder.onnx`, `spans.onnx`, `decoder_step.onnx`) |
| Vocabulario | 681 tokens (ampliado desde 564 en v10) |
| Pipeline declarado | text-generation (en la práctica, text2text-generation de normalización TTS) |

## Arquitectura y entrenamiento

El modelo sigue un esquema en tres partes: (1) un codificador de caracteres con 6 capas encoder y 6 decoder, entrenado con destilación de conocimiento desde `FacebookAI/xlm-roberta-large` congelado (30.000 pasos sobre texto ucraniano sin etiquetar); (2) una cabeza de detección de spans con CRF y 28 clases, junto con un planificador morfológico que decide la flexión en ucraniano; y (3) un decodificador de caracteres por pasos con caché KV unificado entre prefill y decodificación, sin duplicación de pesos.

La versión v11 parte de un calentamiento (warm-start) desde v10 sobre 344.425 filas, con 15.997 filas adicionales de corrección zero-leakage en 17 grupos específicos: menciones de Twitter flexionadas en todos los casos ucranianos, los 12 meses abreviados, álgebra de letras e inecuaciones, rangos con unidades compuestas, compuestos con guion (API-, USB-), abreviaturas como "арт.", cuentas romanas en siglos, numerales dativos y plurales colectivos (двоє/троє/четверо), transliteración de marcas y emojis adheridos.

No se indica el número total de tokens de entrenamiento ni el uso de RLHF o DPO. La card menciona entrenamiento desde cero sin preprocesamiento con regex y sin tokens `<unk>`, además de una etapa incremental sobre filas de corrección cero-fuga.

## Capacidades

- Verbalización de texto ucraniano para TTS: números, decimales, fracciones, porcentajes, fechas, horas y rangos.
- Normalización de unidades y símbolos: unidades compuestas con rangos (`50-100 Мбіт/с`), unidades SI, pounds/degrees y emojis adheridos al número (`🌡️-10 °C`).
- Tratamiento de morfología ucraniana: concordancia en casos (NOM/GEN/DAT/ACC/INS/LOC), numerales dativos, plurales colectivos (`двоє/троє/четверо`), neutro `1` como `одне`.
- Menciones de usuario (`@mention`) flexionadas en todos los casos ucranianos.
- Abreviaturas y meses abreviados (`січ.`–`груд.`) tanto sueltos como dentro de fechas.
- Álgebra e inecuaciones con letras (`a + b > c`, `x² + y² = z²`, `k ≤ 52`).
- Compuestos con guion entre latín/acrónimo y palabra ucraniana (`API-документація`, `USB-кабель`) sin deletrear el guion.
- Transliteración de marcas, hashtags en minúsculas adheridos (`#чорнап'ятниця`), siglos en cuentas romanas, restas con espacios (`15 - 5`).
- Análisis a nivel de span con clase semiótica y morfología (`analyze()`), útil para depuración o extracción de etiquetas.
- Ejecución en WebAssembly SIMD en navegador y en CPU sin dependencia de PyTorch (ONNX Runtime).
- No dispone de tool calling, agentes, razonamiento multi-paso ni visión según la información disponible.

## Casos de uso

- Síntesis de voz para contenido editorial ucraniano: insertar `lilnormalizer-uk` antes del componente TTS para convertir porcentajes, años, precios y unidades compuestas con la flexión correcta, evitando leer "220 В" como "двісті двадцять в".
- Asistentes de voz en navegador: la build ONNX + WASM permite normalizar texto localmente en cliente (~44 ms/frase en un hilo) sin enviar contenido sensible a servidores.
- Audiolibros y lectores de noticias: manejo de menciones de Twitter, hashtags y siglos romanos, casos frecuentes en feeds y prensa digital.
- Lectura de documentos técnicos y de ingeniería: normalización de expresiones algebraicas, inecuaciones, rangos de unidades (`10-20 м/с`) y símbolos compuestos habituales en documentación técnica.
- E-commerce y catálogos: verbalización de precios por metro cuadrado (`$1 678/м²`), descuentos, referencias (`арт.`) y medidas, con la morfología ucraniana correcta.
- Audiodescripción de datos dentro de sistemas de accesibilidad: leer en voz alta tablas, informes y fichas con cifras, fechas y horas correctamente flexionadas.
- Evaluación y depuración en pipelines NLP: el método `analyze()` expone spans y clases semióticas, lo que permite auditar la cobertura y localizar errores de verbalización sin reentrenar el sistema completo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de manera independiente) sobre el dataset `skypro1111/lilnormalizer-uk-dataset`, evaluación voraz (beam=1):

| Métrica | Validación (10.646 filas) | Test (10.664 filas) |
|---|---|---|
| Sentence Exact Match (All) | 83,26 % | 83,40 % |
| Sentence Exact Match (Non-Heldout EN) | 97,25 % | 96,69 % |
| Sentence Exact Match (Held-out Unseen EN) | 67,44 % | no disponible |
| Span Boundary F1 | 99,19 % | 99,23 % |
| Clean Negative FPR | 0,00 % | 0,00 % |

En la model card, la versión v11 reporta asimismo un span F1 de 99,43 % en un subconjunto `2k val` y 14/14 probes de regresión del mundo real correctos. No hay comparativa con modelos externos en los datos disponibles.

## Requisitos de hardware

- Inferencia en CPU: viable con ONNX Runtime FP32 y 1 hilo (~44 ms por frase según la card). El modelo de 12,75 M parámetros ocupa unos 48,5 MB en PyTorch y aproximadamente 52 MB entre los tres ONNX.
- VRAM para inferencia en GPU: no disponible. Dado el tamaño, un modelo FP32 completo cabría en cualquier GPU con ~1 GB de memoria libre; no obstante, el autor no publica cifras.
- GPU recomendadas: no disponibles. Por tamaño, sería ejecutable en cualquier GPU consumer (RTX 3060/4060 o superior) y también en Apple Silicon (el paquete PyTorch soporta CUDA y MPS), pero no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (CPU y WebAssembly SIMD), PyTorch (CPU, CUDA y MPS). No se mencionan vLLM, TGI, llama.cpp ni Ollama, y el formato no es GGUF.
- Latencia y throughput: ~44 ms por frase con 1 hilo de CPU y pesos FP32 con caché KV (ONNX). No hay cifras de throughput agregado ni de GPU.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos directamente comparables (normalizadores neuronales específicos para ucraniano con verbalización morfológica y distribución ONNX).

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lilnormalizer-uk (v11) | 12,75 M | no disponible | 83,4 % exact match test, 0 % FPR en negativos limpios | Apache-2.0 (datos CC-BY-4.0, código MIT) | HF Hub, PyTorch y ONNX, demo WASM |
| Alternativas especializadas de normalización TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks del model-index están marcados como no verificados (`verified: false`); proceden del propio autor y se evalúan sobre su propio dataset.
- La coincidencia exacta en inglés no visto (held-out unseen EN) cae al 67,44 %, lo que indica un rendimiento inferior sobre entidades en inglés fuera de vocabulario de entrenamiento.
- La normalización no es infalible: el 83,4 % de coincidencia exacta por frase en test implica errores en aproximadamente uno de cada seis casos.
- Idiomas soportados limitados a ucraniano e inglés; no se documenta cobertura de otros idiomas.
- No se especifica la longitud máxima de secuencia en la información disponible, aunque la evaluación se realiza por frases.
- El uso comercial está permitido por la licencia Apache-2.0, pero los datos de entrenamiento (CC-BY-4.0) requieren atribución y el código (MIT) tiene su propia licencia; hay que respetar las tres.
- La revision de la model card mezcla etiquetas de v10 y v11 (por ejemplo, la descripción de `pytorch/best.pt` menciona `v10` y un vocabulario de 564 tokens, mientras el texto principal declara v11 con 681), por lo que conviene verificar la versión antes de producción.
- Riesgo de alucinación en sentido estricto: bajo, dada la tarea determinista de reescritura; no obstante, puede producir verbalizaciones incorrectas o no esperadas en construcciones no vistas (marcas raras, unidades poco frecuentes, jerga).
- Sesgos conocidos: no se documentan sesgos específicos, pero el comportamiento con dialectos o variantes no estándar del ucraniano no está evidenciado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-uk
- Card en ucraniano: https://huggingface.co/skypro1111/lilnormalizer-uk/blob/main/README.uk.md
- Dataset: https://huggingface.co/datasets/skypro1111/lilnormalizer-uk-dataset
- Código y scripts de entrenamiento: https://github.com/skypro1111/lilnormalizer-uk
- Demo en Hugging Face Space: https://huggingface.co/spaces/skypro1111/lilnormalizer?lang=uk
- Demo web: https://normalize.skravchenko.dev/
