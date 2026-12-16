# zviratko/Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp es una cuantización de 6 bits (trellis-coded, formato oQh) del modelo orcarouter/Qwen4-35B-A3B-abliterated, preparada por el usuario zviratko para el runtime oMLX sobre Apple Silicon. El modelo subyacente es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, 256 expertos (8 activos por token), 40 capas, ventana de contexto de 1 millón de tokens, torre de visión y cabeza de predicción multi-token (MTP). La variante "abliterated" proyecta fuera un subespacio de rechazo tridimensional de todos los pesos que escriben en el flujo residual, reduciendo sustancialmente la alineación de seguridad del modelo original.

Esta build concreta mantiene la tabla de embeddings n-gram (PLE) en BF16 original en lugar de cuantizarla, y conserva la torre de visión y la cabeza MTP sin cuantizar. El resultado ocupa 71,6 GB en disco pero solo unos 29,0 GiB de memoria residente en oMLX con descarga de PLE a SSD, frente a los 68 GiB de la versión BF16, con una velocidad aproximadamente un 50 % mayor según las pruebas del autor. Es relevante porque permite ejecutar un modelo multimodal de 35B con contexto de 1M en hardware Apple Silicon de gama alta (M5 Max de 128 GB), algo inviable en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido (atención + DeltaNet/atención lineal), con torre de visión y cabeza MTP |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (8 de 256 expertos activos) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ6h: trellis-coded t6 (132 tensores) + affine 8-bit grupo 64/128 en capas sensibles; PLE en BF16; torre de visión en BF16; MTP con expertos 6-bit y resto 8-bit |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (requiere oMLX con soporte oQh v2 y upgrade oQ6h 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados (8 activos por token más expertos compartidos) y una combinación de atención estándar con capas DeltaNet (atención lineal), además de un indexador de atención dispersa. Incorpora una tabla de embeddings n-gram por capa (PLE, *per-layer embedding*) que actúa como memoria asociativa de n-gramas, y una cabeza de predicción multi-token (MTP) para decodificación especulativa. La torre de visión permite entrada image-text-to-text.

El proceso de abliteración de orcarouter proyecta un subespacio de rechazo tridimensional fuera de todos los pesos que escriben en el flujo residual: salidas de atención y atención lineal, proyecciones de salida de expertos enrutados y compartidos, proyección de valor del embedding n-gram, embedding de tokens y cabeza MTP. No hubo entrenamiento adicional; la torre de visión quedó intacta. La cabeza MTP se actualizó con la revisión "1207" de Qwen (28 de 31 tensores idénticos byte a byte al original; los 3 restantes difieren ~4 % por la edición de rechazo). La cuantización oQ6h se calibró con imatrix sobre el dataset `oqe_code_multilingual` (128 muestras de 512 tokens, 99,95 % de expertos cubiertos), con rotación Hadamard, grupo 64 y bloques affine 8-bit en las 7 capas más sensibles (17, 22, 23, 25, 26, 33, 36). El build se realizó en un M5 Max de 128 GB más tres GPUs CUDA alquiladas (RTX PRO 6000 en Runpod) en 1 h 27 min.

## Capacidades

- Generación de texto y razonamiento en inglés con ventana de contexto de hasta 1 millón de tokens.
- Capacidad multimodal image-text-to-text mediante torre de visión en BF16 (sin cuantizar).
- Decodificación especulativa mediante cabeza MTP (multi-token prediction) preservada.
- Memoria asociativa de n-gramas por capa (PLE) en BF16, que aporta recall de secuencias largas.
- Arquitectura híbrida con capas DeltaNet (atención lineal) para eficiencia en contextos largos.
- El modelo base Qwen4-35B-A3B soporta tool calling y razonamiento multi-paso; esta cuantización conserva esas capacidades, aunque la model card no las detalla explícitamente.
- Modo de pensamiento (*thinking*): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento de documentos largos en local: con 1M tokens de contexto y PLE en BF16, el modelo puede ingerir libros completos, expedientes o bases de código extensas en un solo prompt sin troceado, manteniendo recall de n-gramas gracias a la tabla PLE no cuantizada.
- Análisis de imágenes con texto en Apple Silicon: la torre de visión en BF16 permite tareas de image-text-to-text (descripción, extracción de datos de capturas o diagramas) directamente en un Mac con 128 GB, sin GPU dedicada.
- Asistencia de código y generación en pipelines de desarrollo: el modelo base está entrenado para código y la calibración usó un dataset multilingüe de código (`oqe_code_multilingual`), lo que lo hace adecuado para autocompletado y revisión de código en entornos locales.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con alineación reducida, es útil para estudiar comportamiento de rechazo, sesgos y robustez en entornos controlados de laboratorio.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP permite acelerar la generación en flujos multi-paso donde la latencia por token es crítica, siempre que el runtime oMLX la aproveche.
- Evaluación comparativa de cuantizaciones: esta build (PLE en BF16) frente a su hermana con tabla cuantizada permite medir el impacto de cuantizar embeddings n-gram en tareas de recall y perplejidad, con diferencias de KL de 0,024 frente a 0,027.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas internas de fidelidad frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Diferencia KL media vs BF16 (tabla BF16) | 0,024 |
| Diferencia KL media vs BF16 (tabla cuantizada, build hermana) | 0,027 |
| Memoria residente en oMLX (con PLE SSD offload) | 29,0 GiB |
| Memoria BF16 de referencia | 68 GiB |
| Velocidad relativa vs BF16 | ~50 % más rápida (prueba paralela del autor) |
| Tamano en disco | 71,6 GB (PLE 41,0 GB, MTP 0,7 GB, visión 0,9 GB) |

## Requisitos de hardware

- Memoria residente: 29,0 GiB en oMLX con descarga de la tabla PLE a SSD; sin esa opción, el modelo completo ocupa 71,6 GB en disco y requiere cargar más memoria.
- Hardware de referencia del autor: Apple M5 Max con 128 GB de memoria unificada.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) en esta cuantización; requeriría GPUs de datacenter (A100 80 GB, H100 80 GB) o Apple Silicon de gama alta.
- El formato requiere exclusivamente oMLX con soporte oQh v2 (línea 0.8.6) y el upgrade oQ6h 8-bit; mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Opciones de despliegue: solo oMLX sobre Apple Silicon; no hay soporte para vLLM, llama.cpp, Ollama ni TGI en el formato actual.
- Latencia y throughput: el autor reporta ~50 % más rápido que BF16 en su prueba paralela, pero no publica tokens/s absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (zviratko, oQ6h, PLE BF16) | 35B totales / 3B activos | 1M | oQ6h trellis + affine 8-bit, PLE BF16 | Apache 2.0 | Solo oMLX en Apple Silicon |
| zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp | 35B / 3B | 1M | oQ6h con PLE cuantizado (45,2 GB) | Apache 2.0 | Solo oMLX en Apple Silicon |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B / 3B | 1M | BF16 (68 GiB) | Apache 2.0 | MLX/transformers estándar |
| Qwen/Qwen4-35B-A3B | 35B / 3B | 1M | BF16 | Apache 2.0 | MLX/transformers estándar |

La diferencia principal frente a la build hermana es el tamaño en disco (71,6 GB frente a 45,2 GB) y la preservación exacta de la tabla PLE en BF16, con fidelidad prácticamente idéntica (KL 0,024 frente a 0,027). Frente al modelo abliterated en BF16, reduce la memoria residente de 68 GiB a 29 GiB con un 50 % más de velocidad.

## Limitaciones y advertencias

- Modelo abliterated: la alineación de seguridad está sustancialmente reducida. El autor remite a la model card de orcarouter/Qwen4-35B-A3B-abliterated para usos previstos y responsabilidades del usuario; esas condiciones aplican también a esta cuantización.
- Riesgo de alucinación no cuantificado en la información disponible; la cuantización introduce una diferencia KL media de 0,024 frente a BF16, por lo que puede haber degradación menor en tareas sensibles.
- Solo inglés: la model card declara únicamente `en` como idioma soportado.
- Restricción de runtime: no funciona con mlx-lm, mlx-vlm, vLLM, llama.cpp ni Ollama; requiere oMLX 0.8.6 con soporte oQh v2 y el upgrade oQ6h 8-bit.
- La licencia Apache 2.0 permite uso comercial, pero la reducción de alineación puede incumplir políticas de proveedores o requisitos regulatorios en aplicaciones de cara al público.
- La cabeza MTP y la torre de visión no están cuantizadas, lo que incrementa el tamaño en disco sin ahorro de memoria residente si se cargan completas.
- El recuento de parámetros de la plataforma está sin verificar; el tamaño real de pesos debe inferirse de los 71,6 GB del repositorio, no del recuento de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-abliterated-oQ6h-ngram-mtp
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build hermana con tabla cuantizada: https://huggingface.co/zviratko/Qwen4-35B-A3B-abliterated-oQ6h-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
