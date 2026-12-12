# skypro1111/lilnormalizer-uk

## Resumen

lilnormalizer-uk es un modelo especializado en la normalización de texto para síntesis de voz (TTS) en ucraniano, desarrollado por el usuario skypro1111. Su función no es generar texto libre, sino transformar números, unidades, fechas, URLs, abreviaturas y otros elementos no verbales en su forma verbalizada en ucraniano, de modo que un motor TTS pueda leerlos correctamente. Con 12,69 millones de parámetros, está disenado para ejecutarse en CPU y en el navegador mediante WebAssembly SIMD.

El modelo emplea una arquitectura de tres partes basada en spans: un detector y codificador de caracteres con CRF, un planificador de morfología y modo de lectura, y un decodificador de caracteres con caché KV. Se entrenó desde cero sin preprocesamiento basado en expresiones regulares ni reglas, y sin tokens desconocidos, gracias a un vocabulario de 564 tokens con retroceso a bytes UTF-8. Esto lo hace robusto ante caracteres no vistos, emojis y texto multilingüe mezclado.

Su relevancia actual radica en que resuelve un problema concreto y recurrente en pipelines TTS: la verbalización correcta de entidades semióticas con morfología ucraniana (caso, género, número, animacidad). Es un modelo pequeno, rápido y desplegable localmente, con licencia Apache-2.0 y pesos disponibles en PyTorch y ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-planner-decoder basado en spans; stem convolucional depthwise multi-escala + 6 capas Transformer bidireccionales con RoPE + CRF lineal BIOES + pooler de spans + clasificador semiótico de 28 clases + planificador morfológico + decodificador de caracteres con caché KV |
| Parámetros totales | 12.693.734 (12,69 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos FP32 en ONNX; no se documentan otras cuantizaciones) |
| Idiomas soportados | Ucraniano (uk) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`encoder.onnx`, `spans.onnx`, `decoder_step.onnx`) |

## Arquitectura y entrenamiento

El modelo se estructura en tres partes. La Parte 1 (5,42 M de parámetros) es un detector y codificador que combina un stem convolucional depthwise multi-escala (kernels de 3, 5 y 7) con 6 capas Transformer bidireccionales (d=256, 8 cabezas, feed-forward de 1024) y RoPE, seguido de un CRF lineal de 5 estados con decodificación Viterbi, un pooler de spans por atención y un clasificador semiótico de 28 clases. La Parte 2 (0,74 M de parámetros) es un planificador de morfología y modo de lectura que predice distribuciones suaves de caso (8), género (5), número (3), animacidad (3) y modo de lectura (14). La Parte 3 es un decodificador de caracteres unificado de un solo paso con caché KV, sin duplicación de pesos entre prefill y decode.

El vocabulario consta de 564 tokens: 4 especiales, 256 tokens de retroceso a bytes UTF-8 y 304 caracteres frecuentes, lo que garantiza cero tokens desconocidos. El entrenamiento se realizó desde cero sin preprocesamiento con expresiones regulares ni reglas. La Parte 1 se destiló en una etapa previa desde `FacebookAI/xlm-roberta-large` congelado durante 30.000 pasos sobre texto ucraniano sin etiquetar, y el ajuste final alcanzó los 30.000 pasos. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Verbalización de números, unidades de medida, fracciones, fechas, rangos, URLs, marcas de IT, colectivos ucranianos y abreviaturas.
- Normalización de texto para TTS con morfología ucraniana correcta (caso, género, número, animacidad).
- Detección y clasificación de spans semióticos con 28 clases.
- Inspección a nivel de span mediante `analyze()`, que devuelve la clase semiótica y la morfología ucraniana.
- Manejo sin pérdida de caracteres Unicode no vistos y emojis mediante retroceso a bytes UTF-8.
- Texto mixto ucraniano-inglés.
- Inferencia en CPU (PyTorch, ONNX) y en navegador vía WebAssembly SIMD.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo generativo de propósito general.

## Casos de uso

- Pipeline TTS en producción: el modelo normaliza frases antes de pasarlas al sintetizador, convirtiendo "220 В / 50 Гц" en "двісті двадцять вольт / п'ятдесят герців" con la morfología correcta, lo que evita lecturas erróneas de unidades y números.
- Lectura de documentos financieros o técnicos: verbaliza cifras, monedas, porcentajes y rangos para sistemas de accesibilidad que leen en voz alta informes en ucraniano.
- Asistentes de voz locales en el navegador: al ejecutarse en WebAssembly SIMD, puede integrarse en aplicaciones web que verbalizan texto sin enviar datos a un servidor, con una latencia de aproximadamente 44 ms por frase en un hilo de CPU.
- Procesamiento por lotes en CPU: con 12,69 M de parámetros y pesos ONNX FP32, permite normalizar grandes volúmenes de texto en servidores sin GPU.
- Preprocesamiento en pipelines de datos de voz: normaliza transcripciones y guiones antes del alineamiento o la síntesis, reduciendo errores de pronunciación en corpus ucranianos.
- Sistemas de lectura de pantalla y accesibilidad: convierte URLs, abreviaturas y marcas en formas habladas comprensibles para usuarios con discapacidad visual.
- Integración en editores o CMS: normaliza contenido antes de exportarlo a audio, con inspección de spans para depurar casos concretos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Métrica | Validación | Test |
|---|---|---|
| Sentence Exact Match (All) | 83,11 | 82,66 |
| Sentence Exact Match (Non-Heldout EN) | 96,78 | 96,59 |
| Sentence Exact Match (Held-out Unseen EN) | 67,14 | no disponible |
| Span Boundary F1 | 99,71 | 99,69 |
| Clean Negative FPR | 0,00 | 0,00 |

El conjunto de validación tiene 10.646 filas y el de test 10.664 filas. El autor reporta aproximadamente 44 ms por frase en un hilo de CPU con ONNX FP32 y caché KV.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el checkpoint PyTorch de 48,5 MB y los ONNX de 20,75 MB, 7,76 MB y 23,63 MB caben holgadamente en cualquier GPU con al menos 1 GB de memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100); el modelo es tan pequeno que la GPU no es necesaria.
- Cabe en GPU consumer: sí, en cualquier modelo con 1 GB o más; también en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (CPU), PyTorch (CPU/CUDA/MPS), onnxruntime-web con WebAssembly SIMD.
- Latencia y throughput: aproximadamente 44 ms por frase en 1 hilo de CPU con ONNX FP32 y caché KV; no se documenta throughput agregado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de normalización de texto para TTS en ucraniano en la documentación proporcionada. Los normalizadores TTS tradicionales basados en reglas y expresiones regulares no son directamente comparables en parámetros ni en enfoque, y no se han facilitado datos de rendimiento de alternativas neuronales.

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| lilnormalizer-uk | 12,69 M | no disponible | Neuronal puro basado en spans | Apache-2.0 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo especializado en normalización TTS, no un modelo generativo de propósito general; no debe usarse para generación de texto libre, razonamiento ni código.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El rendimiento cae en entidades inglesas no vistas durante el entrenamiento: el Sentence Exact Match en held-out unseen EN es del 67,14 % frente al 96,78 % en entidades no held-out.
- La cobertura lingüística se limita a ucraniano e inglés; otros idiomas no están soportados.
- No se documentan sesgos específicos, pero al estar entrenado sobre un corpus ucraniano concreto puede reflejar las distribuciones de ese dataset.
- Riesgo de alucinación bajo en su tarea, pero puede producir verbalizaciones incorrectas en spans ambiguos o poco frecuentes.
- La licencia Apache-2.0 permite uso comercial; el dataset asociado tiene licencia CC-BY-4.0 y el código del repositorio es MIT, por lo que conviene revisar las condiciones de atribución al redistribuir.
- No se documenta la longitud máxima de contexto, lo que limita el despliegue en documentos muy largos sin segmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skypro1111/lilnormalizer-uk
- Demo en HF Space: https://huggingface.co/spaces/skypro1111/lilnormalizer-uk
- Demo web: https://normalize.skravchenko.dev/
- Código fuente y scripts de entrenamiento: https://github.com/skypro1111/lilnormalizer-uk
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/skypro1111/lilnormalizer-uk-dataset
