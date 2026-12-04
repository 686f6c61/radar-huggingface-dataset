# VoidOSS/Cosmic-Alpha-v0.6-1B

## Resumen

Cosmic Alpha v0.6 es un modelo de lenguaje de tipo sparse Mixture-of-Experts (MoE) de aproximadamente 980 millones de parámetros totales (320 millones activos por token) desarrollado por VoidOSS (Talmeez Ahmad). Su rasgo más distintivo es que se ha implementado y entrenado completamente desde cero sin PyTorch, usando Rust puro y CUDA nativo, con una arquitectura que el autor denomina "zero-attention": elimina el producto Q × K^T y la caché KV, sustituyéndolos por un mecanismo de streaming propietario. Está pensado para ejecutarse en hardware muy modesto: el entrenamiento completo se realizó en una única RTX 4060 Ti de 8 GB, consumiendo 4,78 GB de VRAM.

El modelo emplea 8 expertos SwiGLU por capa con enrutamiento Top-2, 16 capas, dimensión oculta de 1280 y un tokenizador BPE propio de 6144 tokens implementado en Rust. Incorpora además un optimizador propio ("Cosmic Optimizer v4") con acumulación de gradientes de estado INT8 que no consume VRAM adicional, y un esquema de compresión de pesos a 4 bits por bloques de 64 que reduce el checkpoint a la mitad manteniendo una degradación mínima (delta de +0,0041 BPC).

Se trata de un checkpoint Alpha muy temprano: apenas 90 minutos de entrenamiento (unos 24,5 millones de tokens BPE) sobre un corpus curado de 39,36 MB. Es relevante como prueba de concepto de entrenamiento e inferencia de un LLM funcional en hardware de consumo, no como modelo listo para producción. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmic v0.6: transformer sparse MoE sin atención Q·K^T ni caché KV (streaming), L=16, D=1280, F_exp=1792, KN_D=128 |
| Parametros totales | 980.631.040 (980,63 M, ~1B) |
| Parametros activos | 320,03 M por token (Top-2 de 8 expertos SwiGLU por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresión propietaria 4 bits por bloques de 64 ("Cosmic Compression"); pesos completos en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints propietarios `.ccosmic-cb` (4 bits comprimido, 935,20 MB) y `.ccosmic` (BF16 resumible, 2,86 GB); tokenizador `.cbpe` |

## Arquitectura y entrenamiento

La arquitectura Cosmic v0.6 es un transformer MoE disperso con 16 capas, dimensión de modelo 1280 y 8 expertos SwiGLU por capa con enrutamiento Top-2, lo que da 320 millones de parámetros activos por token sobre 980 millones totales. La innovación central es la eliminación del mecanismo de atención estándar: no hay producto Q × K^T ni caché KV, sino un esquema de streaming propietario que el autor describe como "zero-attention". El autor declara una verificación de causalidad estricta con `past_diff = 0.00e+00` (sin fuga de tokens futuros, bit-exacta). El modelo y el entrenamiento están implementados en Rust puro con kernels CUDA nativos (`cuda/cosmic_gpu.cu`, `src/*.rs`), sin dependencia de PyTorch.

El entrenamiento se realizó desde cero en una única RTX 4060 Ti de 8 GB, con un presupuesto de 90 minutos (1494 pasos, ~24,5 millones de tokens BPE) sobre un corpus curado de 39,36 MB con cuatro pilares: razonamiento GSM8K con etiquetas think, mezcla conversacional (SmolTalk + Alpaca-cleaned + TinyStories como replay), código (CodeAlpaca-20k) y 9000 tareas de gráficos 3D, shaders y depuración en Three.js. No se usó FineWeb-Edu. El optimizador propietario "Cosmic Optimizer v4" acumula gradientes en estado INT8 sin VRAM adicional, lo que permite el entrenamiento en 4,78 GB. La validación BPC evolucionó de 6,6187 a 0,8956 a los 60 minutos y a 0,8410 a los 90 minutos. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento mediante etiquetas think, entrenado específicamente con ejemplos de GSM8K.
- Generación de código JavaScript ejecutable y estructuras de escena Three.js con materiales PBR y depuración de shaders.
- Razonamiento aritmético de varios pasos: el autor indica que la aritmética exacta sobre casos no vistos sigue en mejora.
- Conversación multi-turno básica (entrenado con SmolTalk y Alpaca-cleaned).
- Narrativa simple (TinyStories en la mezcla de entrenamiento).
- Inferencia en streaming sin caché KV, con throughput declarado de 4525 tok/s (8889 caracteres/s).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: solo inglés.

## Casos de uso

- Prototipado de asistentes de código JavaScript en local: el modelo genera funciones ejecutables y puede integrarse en un editor o script de validación en una máquina con GPU de 8 GB, útil para experimentar con generación de código sin coste de nube.
- Asistencia en desarrollo Three.js: dado su entrenamiento específico en 9000 tareas de escenas, shaders y depuración PBR, sirve para generar esqueletos de escena, materiales y diagnosticar errores de shader en proyectos web 3D.
- Investigación en arquitecturas sin atención: al ser código Rust + CUDA abierto y sin PyTorch, es una base para estudiar mecanismos alternativos a la atención y a la caché KV en entornos de recursos limitados.
- Experimentación con MoE disperso en hardware de consumo: permite reproducir entrenamiento e inferencia de un MoE Top-2 en una RTX 4060 Ti, útil para docencia y validación de técnicas de enrutamiento.
- Evaluación de compresión de pesos a 4 bits: el checkpoint comprimido (935 MB, RMSE 0,00135) permite medir el impacto de la cuantización propietaria en la calidad frente al BF16.
- Generación de texto y narrativa breve en inglés para pruebas de pipelines: con 24,5 millones de tokens de entrenamiento, es adecuado para validar infraestructura de inferencia (tokenizador BPE propio, carga de checkpoints, streaming) antes de escalar a modelos mayores.
- Pruebas de razonamiento aritmético guiado con etiquetas think: útil como banco de pruebas de formato de razonamiento explícito en modelos pequeños.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BPC de validación (inicio) | 6,6187 |
| BPC de validación (60 min) | 0,8956 |
| BPC de validación (90 min, final) | 0,8410 |
| BPC tras compresión 4 bits | 0,8451 (delta +0,0041) |
| RMSE de compresión 4 bits | 0,00135 |
| Throughput de inferencia | 4525 tok/s (8889 caracteres/s) |
| VRAM de entrenamiento | 4,78 GB (4898,5 MB) en RTX 4060 Ti 8 GB |
| Verificación de causalidad | past_diff = 0.00e+00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint comprimido a 4 bits ocupa 935,20 MB; el checkpoint BF16 ocupa 2,86 GB. Con overhead de runtime, se puede inferir en GPUs de 4-8 GB.
- GPU recomendadas: RTX 4060 Ti 8 GB (la usada por el autor), cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM; no se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti y superiores; el autor confirma entrenamiento e inferencia en 8 GB.
- Opciones de despliegue: exclusivamente el binario propio `cosmic.exe` compilado con Cargo (`cargo build --release --features gpu`) en Windows + CUDA. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato de checkpoint propietario.
- Latencia y throughput: 4525 tok/s declarados por el autor; la latencia por petición no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cosmic Alpha v0.6 1B | 980,63 M totales / 320,03 M activos | no disponible | Apache-2.0 | Hugging Face + GitHub | Sin atención ni caché KV, Rust + CUDA, Alpha de 90 min |
| TinyLlama 1.1B | 1,1 B densos | 2048 | Apache-2.0 | Amplia | Transformer estándar, entrenado con ~3 B tokens |
| Qwen2.5-0.5B | 0,5 B densos | 32 768 | Apache-2.0 | Amplia | Transformer estándar, soporte multilingüe |
| SmolLM2-1.7B | 1,7 B densos | 8192 | Apache-2.0 | Amplia | Transformer estándar, entrenado con billones de tokens |

La comparación directa es limitada: Cosmic Alpha v0.6 se entrenó con ~24,5 millones de tokens frente a los billones de los modelos citados, y usa un formato de pesos y un runtime propietarios. Su interés comparativo está en la arquitectura (MoE disperso sin atención) y en el coste de entrenamiento, no en calidad de lenguaje.

## Limitaciones y advertencias

- Checkpoint Alpha muy temprano: solo 90 minutos y ~24,5 millones de tokens de entrenamiento; la calidad de lenguaje general es muy inferior a la de modelos de tamaño similar entrenados con billones de tokens.
- Razonamiento aritmético exacto y lógica compleja en Python aún en mejora según el propio autor; riesgo alto de errores en tareas de varios pasos.
- Riesgo elevado de alucinación por el escaso corpus de entrenamiento y la ausencia de RLHF/DPO documentada.
- Solo inglés; no hay soporte multilingüe.
- Longitud de contexto no documentada; la arquitectura sin caché KV implica un comportamiento de contexto distinto al de los transformers estándar y no verificado de forma independiente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye "tal cual" y el autor lo etiqueta explícitamente como Alpha.
- Dependencia de un runtime propietario (Rust + CUDA en Windows): no hay integración con ecosistemas estándar (vLLM, llama.cpp, Hugging Face Transformers), lo que dificulta su adopción en producción.
- Las afirmaciones técnicas del autor (zero-attention, causalidad bit-exacta, compresión sin pérdida) no han sido replicadas por terceros en la información disponible.
- Sesgos conocidos: no documentados; el corpus incluye Alpaca-cleaned y SmolTalk, con los sesgos habituales de esos datasets.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B
- Repositorio GitHub: https://github.com/TerminalDev-1/Cosmic
