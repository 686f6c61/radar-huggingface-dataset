# VoidOSS/Cosmic-Alpha-v0.6-1B-190-min

## Resumen

Cosmic Alpha v0.6 (checkpoint `190-min`) es un modelo de lenguaje de ~980 millones de parámetros desarrollado por VoidOSS (autor: Talmeez Ahmad) bajo licencia Apache-2.0. Se presenta como una arquitectura de secuencia en streaming implementada íntegramente en Rust con kernels CUDA nativos, sin PyTorch ni atención transformer clásica (`Q × K^T`). El modelo emplea un esquema Sparse MoE con 8 expertos y enrutamiento Top-2, junto con un mecanismo propietario denominado "Scoped Attention" de doble escala temporal y un contexto 2D aprendido.

El checkpoint `190-min` corresponde a 190 minutos (3 h 10 min) de entrenamiento desde cero sobre una única GPU de consumo RTX 4060 Ti de 8 GB, con un coste de cómputo en nube declarado de 0 dólares y sin destilación ni uso de PyTorch. El corpus declarado es reducido (26,80 MB, ~59.500 ejemplos) y está centrado en código Python, JavaScript y escenas Three.js, además de ejemplos de replay para evitar olvido catastrófico.

Su relevancia es fundamentalmente experimental: demuestra que es posible entrenar un MoE disperso de ~1B parámetros con 320 M de parámetros activos y 4,78 GB de VRAM en hardware de consumo, con tokenizador BPE propio de 6.144 tokens y compresión de pesos a 4 bits. No obstante, se trata de un alfa temprano con capacidades acotadas y sin benchmarks estándar publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cosmic v0.6 (Sparse MoE 8E/Top-2, L=16, D=1280, F_exp=1792, KN_D=128, "Scoped Attention" en lugar de atención clásica) |
| Parámetros totales | 980.631.040 (~980,63 M ≈ 1B) |
| Parámetros activos | 320,03 M (Top-2 de 8 expertos SwiGLU por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint completo) y "Cosmic Compression" 4-bit Block-64 (935,20 MB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ccosmic` (checkpoint BF16 resumible) y `.ccosmic-cb` (4-bit comprimido); tokenizador `.cbpe` |

## Arquitectura y entrenamiento

Cosmic v0.6 es una arquitectura propia de 16 capas con dimensión oculta 1280 y dimensión de feed-forward por experto de 1792, organizada como un Sparse MoE con 8 expertos SwiGLU por capa y enrutamiento Top-2, lo que da 320 M de parámetros activos por token sobre 980 M totales. En lugar de la atención transformer estándar (`Q × K^T`), el modelo usa un mecanismo denominado "Scoped Attention" de doble escala temporal, complementado por un contexto 2D aprendido y un bus de recuperación (`knowledge.rs`) que actúa como memoria. La implementación es Pure-Rust con kernels CUDA nativos (`cuda/cosmic_gpu.cu`), sin dependencia de PyTorch.

El entrenamiento se realizó desde cero en una RTX 4060 Ti de 8 GB, con un pico de 4,78 GB de VRAM (sin offload a CPU) y un rendimiento declarado de 4.653 tokens/s (9.505 caracteres/s). El cómputo total fue de 190 minutos, 3.202 pasos acumulados y ~52,5 M de tokens BPE, sin destilación ni FineWeb-Edu. El corpus de la etapa 4 (140 → 190 min) es de 26,80 MB (59.500 ejemplos), con ~55 % de replay, 12.000+ ejemplos reales de Python (`python_code_instructions_18k_alpaca`), algoritmos dirigidos de Python/JS y escenas Three.js ampliadas. El autor declara un `past_diff = 0.00e+00` (sin fuga de tokens futuros) y un BPC de validación final de 0,6979. El optimizador es propietario ("Cosmic Optimizer v4") con acumulación de gradientes de cero VRAM y estado INT8. No se documenta uso de RLHF o DPO.

## Capacidades

- Generación de código Python tipado: funciones como `count_words(sentence: str) -> dict[str, int]`, `reverse_string`, `is_palindrome`, `remove_duplicates` o `find_max`, con razonamiento mediante etiquetas think.
- Generación de JavaScript limpio: `clamp`, `sumArray`, `removeEvens`, sin contaminación de sintaxis Java según el autor.
- Generación de escenas Three.js: módulos ES con `OrbitControls`, `PCFSoftShadowMap`, iluminación PBR y sombras; así como terreno voxel con `InstancedMesh`, `BoxGeometry(1,1,1)`, `Object3D` dummy y bucles anidados `x/z`.
- Razonamiento de código de un solo paso con modo "thinking" (etiquetas think).
- Identidad preservada: se presenta como "Cosmic Alpha v0.6" construido en Rust y CUDA por Talmeez Ahmad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el autor señala que el razonamiento multi-paso es objetivo de v0.7).
- Capacidades multilingües: solo inglés.
- Capacidades de visión o audio: no disponibles.
- Aritmética de varios dígitos no vista: no fiable según el propio autor.

## Casos de uso

- Generación de utilidades Python en entornos de prototipado: el modelo produce funciones tipadas pequeñas y verificables (`count_words`, `is_palindrome`, etc.), adecuadas para autocompletar snippets en un IDE o como generador de borradores que un humano revisa.
- Generación de helpers JavaScript: funciones cortas y puras (`clamp`, `sumArray`) útiles para completar utilidades en proyectos front-end, dado que el modelo ha sido entrenado con ejemplos JS dirigidos.
- Creación de escenas Three.js de demostración: generación de módulos ES con iluminación PBR y controles de órbita para prototipos visuales o ejemplos docentes, aprovechando el entrenamiento específico en `InstancedMesh` y terreno voxel.
- Investigación en arquitecturas alternativas a la atención: sirve como banco de pruebas reproducible (Rust + CUDA, sin PyTorch) para estudiar Sparse MoE, "Scoped Attention" y compresión 4-bit en hardware de consumo.
- Experimentación con entrenamiento de bajo VRAM: el checkpoint resumible y el optimizador de cero VRAM permiten reproducir el pipeline completo en una RTX 4060 Ti de 8 GB, útil para docencia o validación de técnicas de ahorro de memoria.
- Evaluación de compresión de pesos: el formato `.ccosmic-cb` de 4 bits (935 MB frente a 1.870 MB en BF16, RMSE 0,00135) permite estudiar el impacto de la cuantización en un modelo pequeño con métricas de BPC declaradas.
- Generación de código en pipelines de CI/CD: no recomendable en producción por la ausencia de benchmarks y tool calling; solo viable como generador de borradores con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas internas de entrenamiento y validación:

| Métrica | Valor |
|---|---|
| BPC de validación final (v3 val) | 0,6979 |
| BPC tras recarga del checkpoint 4-bit | 0,7023 (delta +0,0044) |
| RMSE de compresión 4-bit | 0,00135 |
| Throughput de entrenamiento | 4.653 tok/s (9.505 chars/s) |
| VRAM de entrenamiento | 4,78 GB (RTX 4060 Ti 8 GB) |
| Fuga de tokens futuros (`past_diff`) | 0,00e+00 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 1.870,41 MB (~1,87 GB) de pesos; el 4-bit ocupa 935,20 MB. Con overhead de activaciones y contexto, se estima un uso inferior a 4 GB, aunque el autor no publica la cifra exacta de inferencia.
- GPU recomendadas: RTX 4060 Ti 8 GB (hardware de entrenamiento declarado); cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM debería bastar para el checkpoint 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 8 GB y previsiblemente en GPUs con 4-6 GB.
- Opciones de despliegue: exclusivamente el binario Rust propio (`cosmic.exe` con `--gpu --bpe --vocab 6144 --preset 300m --experts 8 --top-k 2 --resume ... --infer`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles (solo se publica throughput de entrenamiento).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmic Alpha v0.6 (190-min) | ~980 M | 320 M | no disponible | Apache-2.0 | Hugging Face + GitHub |
| Qwen2.5-Coder-1.5B | 1.500 M | denso | 32.768 | Apache-2.0 | Hugging Face, amplio ecosistema |
| SmolLM2-1.7B | 1.700 M | denso | 8.192 | Apache-2.0 | Hugging Face, GGUF, Ollama |
| DeepSeek-Coder-1.3B | 1.300 M | denso | 16.384 | DeepSeek License | Hugging Face |

La comparación es orientativa: los tres alternativos son transformers densos con benchmarks públicos y soporte en herramientas estándar (vLLM, llama.cpp, Ollama), mientras que Cosmic Alpha v0.6 es una arquitectura experimental sin benchmarks estándar ni integración en ecosistemas de inferencia habituales. No se dispone de datos de rendimiento comparables para Cosmic Alpha v0.6.

## Limitaciones y advertencias

- Modelo en fase alfa temprana: el propio autor reconoce que es un objetivo de investigación, no un modelo listo para producción.
- Corpus de entrenamiento muy reducido (~52,5 M de tokens BPE frente a billones en modelos convencionales), lo que limita la generalización.
- Solo inglés; no hay soporte multilingüe.
- Aritmética de varios dígitos no vista: no fiable según el autor.
- Deriva en generaciones largas: colores hexadecimales o nombres de variables pueden cambiar a partir de ~400 tokens recurrentes.
- Riesgo de alucinación alto por el tamaño y el corpus limitado; sin benchmarks estándar que lo cuantifiquen.
- Sin soporte de tool calling ni razonamiento multi-paso verificado.
- Ecosistema de despliegue muy restringido: requiere compilar el binario Rust propio con CUDA; no hay GGUF, vLLM ni Ollama.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantías y benchmarks desaconseja su uso en producción sin validación propia.
- Sesgos conocidos: no documentados por el autor; el corpus está sesgado hacia código Python/JS y Three.js.
- Longitud de contexto no especificada, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-190-min
- Checkpoint anterior (90-min): https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B
- Checkpoint anterior (140-min): https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-140-min
- Repositorio GitHub: https://github.com/TerminalDev-1/Cosmic
- Paper, blog o demo: no disponibles
