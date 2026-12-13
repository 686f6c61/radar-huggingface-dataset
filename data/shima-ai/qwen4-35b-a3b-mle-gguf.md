# shima-ai/Qwen4-35B-A3B-MLE-GGUF

## Resumen

Qwen4-35B-A3B-MLE-GGUF es una familia de cuantizaciones GGUF publicada por shima-ai a partir de un ajuste fino mediante LoRA del modelo base Qwen/Qwen4-35B-A3B. El ajuste (denominado MLE, orientado a machine learning engineering) se ha fusionado de forma sin perdida en las cuantizaciones Unsloth Dynamic 2.0 del modelo original, de modo que el resultado es un artefacto autónomo listo para llama.cpp sin necesidad de aplicar el adaptador por separado.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.376.690.560 parámetros totales, de los cuales se activan aproximadamente 3.000 millones por token (la nomenclatura A3B lo indica). El repositorio ocupa 25,9 GB e incluye cuatro variantes de cuantización pensadas para GPUs de 16 y 24 GB. El ajuste MLE se centra en tareas de ciencia de datos y código, con mejoras medidas sobre DS-1000 y una suite propia de evaluación.

La relevancia actual radica en que combina un modelo MoE grande con cuantizaciones dinámicas de baja precisión (hasta IQ2_S) manteniendo intactos los pesos de los expertos y solo fusionando las proyecciones de atención modificadas por el LoRA. Esto permite ejecutar un modelo de 56B parámetros totales en hardware de consumo con contexto largo, algo poco habitual en esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en Qwen4-35B-A3B; atención completa en 40 tensores de proyección (capas 3, 7, ..., 39) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks usan un presupuesto de 16K tokens) |
| Tipos de cuantizacion | Unsloth Dynamic 2.0: UD-IQ2_S, UD-IQ3_XXS, UD-IQ4_XS, UD-Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); el adaptador LoRA también se distribuye en GGUF y PEFT, y existe una versión fusionada en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 56.376 millones de parámetros totales y activación dispersa de aproximadamente 3.000 millones por token. La información disponible no detalla la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO en el modelo base; estos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

El ajuste MLE es un LoRA de rango 8 que modifica únicamente los 40 tensores de proyección de atención completa (q_proj, k_proj, v_proj, o_proj en las capas 3, 7, ..., 39). La fusión en las cuantizaciones GGUF es "lossless attention-only": solo esos 40 tensores se fusionan en FP32 y se convierten a BF16, mientras que el resto de tensores, incluidos todos los expertos MoE y los bloques de cuantización Dynamic 2.0, se preservan byte a byte. El entrenamiento se realizó directamente sobre GGUF empaquetados mediante la función gguf_packed de Unsloth, lo que evita una ronda de desquantización y re-quantización.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4.
- Generación de código Python para ciencia de datos: NumPy, Pandas, PyTorch, SciPy y Scikit-Learn (evaluado con DS-1000).
- Razonamiento multi-paso con modo de razonamiento activable (reasoning ON en los benchmarks).
- Ejecución de tareas de machine learning engineering: pipelines de datos, entrenamiento, evaluación y análisis exploratorio.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la información disponible).
- Capacidades multilingües limitadas al inglés según la model card, aunque el modelo base podría soportar más idiomas.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.

## Casos de uso

- Asistencia en ciencia de datos: generar y depurar código de Pandas, NumPy y Scikit-Learn para análisis exploratorio, con una tasa de ejecución correcta del 86,67% en DS-1000 según los benchmarks del autor.
- Generación de scripts de entrenamiento en PyTorch: el ajuste logra un 100% de Pass@1 en tareas de PyTorch de DS-1000, adecuado para prototipado de modelos y bucles de entrenamiento.
- Automatización de pipelines de ML en producción: integración en flujos de CI/CD para generar y validar código de transformación de datos, aprovechando la reducción de tokens de salida (2.317 de media frente a 8.394 del base).
- Asistente de Kaggle y competiciones: el modelo está etiquetado explícitamente para Kaggle y machine learning, útil para generar features, validar submissions y explicar métricas.
- Despliegue en GPU de consumo: la variante UD-IQ2_S cabe en 16 GB de VRAM con contexto largo, lo que permite ejecutar un modelo de 56B en una RTX 4090 o similar para tareas de análisis de código en local.
- Servicio de generación de código con baja latencia: la variante UD-Q4_K_M en 24 GB ofrece mayor calidad con un throughput razonable para entornos de desarrollo con requisitos de privacidad.
- Evaluación de código en sandbox: la suite propia del autor mide ejecución en sandbox y validez AST, lo que sugiere uso en herramientas de verificación automática de código generado.

## Benchmarks y rendimiento

Resultados publicados por el autor con presupuesto de 16K tokens, razonamiento activado y 3 semillas (42, 1337, 2026).

DS-1000 (30 tareas estratificadas × 3 semillas = 90 evaluaciones por modelo):

| Modelo | Pass@1 ejecución | NumPy | Pandas | PyTorch | SciPy | Scikit-Learn |
|---|---:|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 75,55% ± 5,66% (68/90) | 77,8% | 72,2% | 88,9% | 55,6% | 83,3% |
| Qwen4-35B-A3B-MLE (v3) | 86,67% ± 2,72% (78/90) | 100,0% | 72,2% | 100,0% | 72,2% | 88,9% |

Suite MLE propia con grupos aislados (corpus_test, 27 tareas / 9 dominios × 3 semillas = 81 evaluaciones por modelo):

| Modelo | Sandbox superado | AST válido | Sin fuga de datos | Tokens medios | Tiempo medio de evaluación |
|---|---:|---:|---:|---:|---:|
| Base (IQ2_S) | 11,11% ± 3,02% (9/81) | 79,01% | 96,30% | 8.394 | 57,8 s |
| Qwen4-35B-A3B-MLE (v3) | 28,40% ± 3,49% (23/81) | 87,66% | 98,77% | 2.317 | 13,0 s (4,4× más rápido) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: UD-IQ2_S para GPU de 16 GB con contexto largo; UD-IQ3_XXS para 16 GB (punto de equilibrio de calidad); UD-IQ4_XS y UD-Q4_K_M para GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes IQ4_XS y Q4_K_M; RTX 4080 o GPUs de 16 GB para IQ2_S e IQ3_XXS. Para despliegue en servidor, A100 o H100 permiten mayor contexto y throughput, aunque la información no aporta cifras concretas.
- Cabe en GPU de consumo: sí, en RTX 4090 y en GPUs de 16 GB con las cuantizaciones más agresivas.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles de forma directa; el benchmark del autor reporta un tiempo medio de evaluación de 13,0 s frente a 57,8 s del base en la suite propia, lo que indica una reducción de 4,4× en tiempo de generación para esas tareas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLE (este) | 56,4B | ~3B | No disponible (benchmarks a 16K) | No disponible | GGUF (4 quants) | Ajuste MLE para código y data science |
| Qwen4-35B-A3B (base) | 56,4B | ~3B | No disponible | No disponible | Safetensors, GGUF | Modelo base sin ajuste |
| Unsloth Qwen4-35B-A3B-GGUF | 56,4B | ~3B | No disponible | No disponible | GGUF Dynamic 2.0 | Cuantizaciones upstream sin ajuste |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la comparación con el modelo base se limita a los resultados de DS-1000 y la suite propia recogidos arriba.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la model card del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado.
- Contexto: la longitud máxima de contexto no se especifica; los benchmarks usan 16K tokens, por lo que no hay garantías más allá de ese límite.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredar el modelo base, arrastra los sesgos de su dataset de preentrenamiento.
- Alucinación: riesgo inherente en generación de código; el propio autor mide validez AST (87,66%) y ejecución en sandbox (28,40% en su suite), lo que indica que una parte relevante del código generado no supera la verificación.
- Reproducibilidad: los benchmarks son del autor, con 3 semillas y sin comparación con terceros; deben tomarse como indicativos.
- Ajuste de bajo rango: el LoRA modifica solo 40 tensores de atención, por lo que las mejoras están acotadas al dominio MLE y no se extienden necesariamente a otras tareas.
- Fecha de creación del repositorio (2026-12-13) y cero descargas: no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones upstream Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Adaptador LoRA: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-LoRA
- Versión fusionada en BF16 safetensors: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE
- Versión GSQ-RCO: https://huggingface.co/shima-ai/Qwen4-35B-A3B-MLE-GSQ-RCO
- Dataset DS-1000: https://huggingface.co/datasets/xlangai/DS-1000
- Repositorio Unsloth: https://github.com/unslothai/unsloth
