# VoidOSS/Cosmic-Alpha-v0.6-1B-140-min

## Resumen

Cosmic Alpha v0.6 (checkpoint `140-min`) es un modelo de lenguaje de aproximadamente 1B de parámetros totales desarrollado por Talmeez Ahmad bajo el sello VoidOSS. Se trata de un transformer de tipo sparse Mixture-of-Experts con 8 expertos y enrutamiento Top-2, entrenado desde cero en Rust puro y CUDA nativo, sin PyTorch ni destilación de ningún tipo. Su propuesta diferencial es radical: demuestra que es posible entrenar un modelo funcional en una sola GPU de consumo (RTX 4060 Ti de 8 GB) en 140 minutos y con un coste de nube de 0 dólares.

El modelo emplea una arquitectura propia denominada Cosmic v0.6, con 980,63 millones de parámetros totales y 320,03 millones activos por token. Incorpora mecanismos poco convencionales como "Scoped Attention" a doble escala temporal, un contexto de rejilla 2D aprendido y un bus de recuperación denominado `knowledge.rs`. El tokenizador es un BPE propio de 6.144 tokens implementado en Rust.

Es relevante ahora como ejercicio de ingeniería extrema y como referencia para quienes exploran entrenamiento de bajo coste, arquitecturas alternativas a la atención cuadrática estándar y stacks de inferencia nativos sin dependencias de ecosistemas pesados. No obstante, conviene subrayar que se trata de un checkpoint alfa temprano, con solo ~38,5 millones de tokens vistos y capacidades muy limitadas fuera de tareas de código sencillas y razonamiento básico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmic v0.6 (Sparse MoE, 8 expertos, Top-2, atención con scope dual) |
| Parametros totales | 980.631.040 (~980,63M) |
| Parametros activos | 320,03M por token |
| Longitud de contexto | no disponible (la model card menciona contexto de rejilla 2D aprendido sin cifra explícita) |
| Tipos de cuantizacion | Compresión propietaria "Cosmic Compression" 4-bit por bloques de 64; pesos BF16 en el checkpoint completo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ccosmic-cb` (4-bit comprimido), `.ccosmic` (checkpoint BF16 resumible), tokenizador `.cbpe` |

## Arquitectura y entrenamiento

Cosmic v0.6 es un transformer sparse MoE con 8 expertos SwiGLU por capa y enrutamiento Top-2, lo que activa 320,03M de parámetros por token sobre un total de 980,63M. La configuración declarada es L=16 capas, D=1280 de dimensión oculta, F_exp=1792 por experto y KN_D=128. La atención no es la estándar Q·Kᵀ: el autor la describe como "Scoped Attention" a doble escala temporal, complementada con un contexto de rejilla 2D aprendido y un bus de recuperación (`knowledge.rs`). El entrenamiento se realizó íntegramente desde cero, sin destilación ni datasets tipo FineWeb-Edu, acumulando 2.348 pasos y aproximadamente 38,5 millones de tokens BPE en 140 minutos sobre una RTX 4060 Ti de 8 GB, con un pico de VRAM de 4,78 GB y sin offload a CPU.

El optimizador es propietario ("Cosmic Optimizer v4") con acumulación de gradientes de VRAM cero, y el stack completo (entrenamiento e inferencia) está escrito en Rust con kernels CUDA nativos. El autor reporta una QA de causalidad estricta con `past_diff = 0.00e+00` (sin fuga de tokens futuros, verificado bit a bit) y un BPC de validación final de 0,6348 sin picos. La compresión 4-bit propietaria reduce el checkpoint de 1.870,41 MB (BF16) a 935,20 MB con RMSE de 0,00135 y un delta de BPC de +0,0024 al recargar en vivo.

## Capacidades

- Generación de texto en inglés con modo de razonamiento mediante etiquetas think.
- Generación de código Python y JavaScript funcional: el autor cita ejemplos verificados como `reverse_string`, `is_palindrome`, `remove_duplicates`, `sumArray` y `removeEvens`.
- Generación de código Three.js con adherencia a especificaciones exactas de geometría, colores hexadecimales, `OrbitControls`, `PCFSoftShadowMap` e imports de módulos ES.
- Depuración de escenas 3D y sugerencias de iluminación PBR.
- Razonamiento lógico con comparaciones transitivas multi-entidad (por ejemplo, ordenar alturas a partir de relaciones).
- Identidad incorporada: se presenta como Cosmic Alpha v0.6, construido en Rust y CUDA por Talmeez Ahmad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de stacks de inferencia nativos en Rust: el modelo sirve como banco de pruebas para medir latencia y throughput de un runtime propio (`cosmic.exe`) frente a soluciones basadas en Python, útil para equipos que quieran eliminar dependencias de PyTorch en producción.
- Generación de snippets de código en entornos educativos o de prototipado: dado que produce funciones Python y JavaScript cortas y ejecutables, puede integrarse en asistentes de autocompletado para tareas acotadas donde no se requiera precisión industrial.
- Generación asistida de escenas Three.js: para herramientas internas de creación de demos 3D, el modelo responde a especificaciones geométricas y de materiales concretas, lo que permite generar esqueletos de escena que el desarrollador luego refina.
- Investigación sobre entrenamiento de bajo coste: como checkpoint reproducible (2.348 pasos, 140 minutos, 4,78 GB de VRAM), es un caso de estudio para experimentos de arquitecturas MoE dispersas en hardware de consumo.
- Pruebas de compresión de pesos: la compresión 4-bit propietaria con delta de BPC de +0,0024 permite validar pipelines de cuantización y recarga en vivo en entornos con restricciones de almacenamiento.
- Razonamiento lógico básico en pipelines de validación: para tareas de ordenación transitiva o comprobaciones simples de consistencia en datos estructurados, el modelo resuelve correctamente comparaciones multi-entidad según el autor.
- Docencia y divulgación: como ejemplo didáctico de implementación de atención alternativa, tokenizador BPE propio y optimizador con acumulación de gradientes sin VRAM adicional.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| BPC de validación final | 0,6348 |
| BPC tras recarga 4-bit | 0,6372 (delta +0,0024) |
| Throughput de entrenamiento | 4.656 tok/s (10.091 chars/s) |
| VRAM de entrenamiento | 4,78 GB (RTX 4060 Ti 8 GB) |
| Pasos acumulados | 2.348 |
| Tokens vistos | ~38,5M |
| QA de causalidad | past_diff = 0,00e+00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son métricas internas de entrenamiento y compresión, no comparables directamente con evaluaciones de la industria.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 1.870,41 MB en disco y el 4-bit 935,20 MB; la inferencia completa en BF16 requiere aproximadamente 2-3 GB de VRAM, y en 4-bit en torno a 1-1,5 GB, aunque no se han publicado cifras oficiales de inferencia.
- GPU recomendadas: RTX 4060 Ti 8 GB (hardware de entrenamiento declarado), cualquier GPU NVIDIA con CUDA y al menos 4 GB de VRAM para el checkpoint comprimido.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, como RTX 3050, RTX 4060, RTX 3060 o superiores.
- Opciones de despliegue: exclusivamente el runtime propietario `cosmic.exe` compilado desde el repositorio GitHub (`cargo build --release --features gpu`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles; solo se reporta throughput de entrenamiento (4.656 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cosmic Alpha v0.6 140-min | 980,63M totales / 320,03M activos | no disponible | Apache-2.0 | Hugging Face + GitHub | Stack Rust/CUDA propietario, sin soporte en runtimes estándar |
| Qwen2.5-1.5B | 1.540M | 32.768 tokens | Apache-2.0 | Hugging Face, vLLM, llama.cpp, Ollama | Transformer denso, benchmarks públicos, amplio ecosistema |
| SmolLM2-1.7B | 1.700M | 8.192 tokens | Apache-2.0 | Hugging Face, llama.cpp, transformers | Entrenado con ~11 billones de tokens, benchmarks publicados |
| TinyLlama-1.1B | 1.100M | 2.048 tokens | Apache-2.0 | Hugging Face, llama.cpp, Ollama | Entrenado con 3 billones de tokens, comunidad amplia |

La comparación directa es desfavorable en madurez y ecosistema: los modelos alternativos cuentan con miles de millones de tokens de entrenamiento, benchmarks públicos y soporte en todos los runtimes estándar, mientras que Cosmic Alpha v0.6 se limita a ~38,5M de tokens y a su propio runtime. La ventaja diferencial de Cosmic Alpha es la transparencia total del stack y la reproducibilidad en hardware mínimo.

## Limitaciones y advertencias

- Checkpoint alfa temprano: solo ~38,5M de tokens vistos, lo que limita severamente la calidad general del texto generado frente a modelos con billones de tokens.
- Aritmética multi-dígito no vista: el propio autor reconoce que puede desviarse en operaciones con numerales no presentes en el entrenamiento.
- Idiomas: únicamente inglés; no hay soporte multilingüe.
- Longitud de contexto: no documentada explícitamente, lo que impide garantizar ventanas largas en producción.
- Riesgo de alucinación: alto, dado el escaso volumen de entrenamiento y la ausencia de RLHF o DPO declarados.
- Sesgos: no documentados; al no usar datasets curados de la industria, el control sobre sesgos es incierto.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Ecosistema cerrado: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere compilar el runtime Rust/CUDA propio, lo que eleva la barrera de adopción.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval o GSM8K, por lo que la comparación con otros modelos es especulativa.
- Soporte de tool calling y agentes no confirmado.
- Fecha de creación futura en la ficha de Hugging Face (2026-12-02), lo que sugiere un proyecto en desarrollo activo y potencialmente inestable.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B-140-min
- Checkpoint anterior de 90 minutos: https://huggingface.co/VoidOSS/Cosmic-Alpha-v0.6-1B
- Repositorio GitHub: https://github.com/TerminalDev-1/Cosmic
