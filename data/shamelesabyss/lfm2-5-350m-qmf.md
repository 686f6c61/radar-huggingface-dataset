# ShamelesAbyss/LFM2.5-350M-QMF

## Resumen

LFM2.5-350M-QMF es un artefacto derivado del modelo base LiquidAI/LFM2.5-350M (354,5 M de parametros) de Liquid AI, transformado por el autor ShamelesAbyss (Quantum Morph Laboratory, proyecto Chimera) a un formato propietario denominado Quantum Morph Format v1 (QMF). No se trata de un modelo nuevo entrenado desde cero, sino de una recompresion del modelo original a regimenes de 2,75-3,25 bits por parametro mediante tecnicas de cuantizacion (GPTQ con rotacion Hadamard y un esquema propio QMR) ejecutables en un runtime en Rust puro con backend WGPU.

El interes tecnico del artefacto reside en su documentacion empirica: el autor mide de forma explicita la perdida de capacidad de razonamiento al comprimir por debajo de 4 bits un modelo hibrido de 0,35 B. Los resultados publicados muestran que a 3,256 bpp el modelo pasa de 6/12 a 1/12 en la suite titan-suite-v1, y a 3,000 y 2,750 bpp cae a 0/12, pese a mantener generacion de frases fluida y una perplejidad relativa de solo 1,226x en el caso de 2,750 bpp. El autor concluye que existe una frontera de capacidad sub-4-bit en torno a los 0,35 B de parametros.

Es relevante ahora porque documenta un limite practico poco reportado: la distincion entre fluidez superficial (perplejidad baja) y preservacion de capacidades (benchmarks de razonamiento) bajo compresion agresiva, ademas de ofrecer un pipeline alternativo de inferencia (qml-cli, Rust, WGPU) frente a las herramientas habituales (llama.cpp, vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (modelo base LFM2.5 de Liquid AI; detalles internos del transformer hibrido no disponibles en la informacion proporcionada) |
| Parametros totales | 354,5 M (modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT3 con rotacion Hadamard (GPTQ, 3,256 bpp); QMR-300 (3,000 bpp); QMR-275 (2,750 bpp); referencia BF16 (16,004 bpp) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other"); uso comercial sujeto a umbral de 10 M USD de ingresos anuales |
| Formato de pesos | QMF v1 (Quantum Morph Format, propietario); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: parte del checkpoint LiquidAI/LFM2.5-350M (commit 9921cd4d82c0e3986887aa4b376f9446729ef8a3) y lo transforma en artefactos QMF v1 mediante el runtime Quantum Morph Laboratory v0.9.0. Del modelo base se conoce que es de arquitectura hibrida (etiqueta "hybrid" y referencia a "short-convolution recurrence in LFM2" en el ejemplo de uso), con 354,5 M de parametros totales, de los cuales 67,1 M (18,9 %) corresponden a la matriz compartida embed_tokens/lm_head de forma [65536, 1024].

El proceso de compresion aplica cuantizacion GPTQ con rotacion Hadamard (variante int3_hadamard) y dos variantes propietarias QMR-300 y QMR-275 que, segun el autor, protegen las capas del componente hibrido de Liquid. Las mediciones se realizaron en el runtime propio pure-Rust con backend WGPU Hybrid sobre una NVIDIA GeForce RTX 4070 Laptop GPU, con kv_cache_mode=int8, 93/93 operaciones lineales/embedding residentes en GPU y 0 operaciones lineales con fallback a CPU. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, tokens vistos, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto: el autor reporta generacion de frases fluida incluso en las variantes de 2,750 y 3,000 bpp.
- Razonamiento: capacidad severamente degradada tras la cuantizacion; en la suite titan-suite-v1 la referencia BF16 obtiene 6/12, INT3 obtiene 1/12 y QMR-300 y QMR-275 obtienen 0/12.
- Codigo y matematicas: no se reportan resultados especificos en la informacion disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles; los benchmarks indican perdida de capacidad de razonamiento multi-paso tras la compresion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio. El unico rasgo diferencial es el formato QMF y el runtime qml-cli.

## Casos de uso

- Investigacion sobre limites de cuantizacion: el artefacto sirve como caso de estudio reproducible para medir la relacion entre bits por parametro, perplejidad y preservacion de capacidades en modelos pequenos; el autor aporta la tabla completa de referencia BF16 frente a tres variantes comprimidas.
- Evaluacion de runtimes alternativos: permite probar el runtime pure-Rust con backend WGPU (qml-cli) como sustituto de llama.cpp o vLLM en entornos donde no se dispone de toolchain C++/CUDA.
- Pruebas de despliegue en GPU de consumo: con 115,92 MiB de VRAM para pesos en QMR-275 y 126,47 MiB en QMR-300, cabe en cualquier GPU consumer moderna (RTX 4070 Laptop es la referencia medida); util para validar pipelines de inferencia en hardware modesto.
- Generacion de texto de baja exigencia: para tareas de continuacion de texto o plantillas donde la fluidez superficial basta y no se requiere razonamiento, las variantes QMR mantienen generacion coherente a perplejidad 1,226x.
- Benchmarking de tecnicas de cuantizacion: la comparacion int3_hadamard frente a QMR-300 y QMR-275 permite evaluar el impacto de esquemas de proteccion de capas hibridas frente a cuantizacion uniforme.
- Docencia y divulgacion: el hallazgo documentado (fluidez frente a capacidad) es material util para explicar por que la perplejidad no es suficiente como metrica de calidad en modelos comprimidos.

## Benchmarks y rendimiento

Resultados medidos por el autor en el runtime QML (WGPU Hybrid, RTX 4070 Laptop, kv_cache_mode=int8):

| Artefacto | Metodo | Tamano | bpp efectivos | VRAM pesos | titan-suite-v1 | Perplejidad relativa | Top-1 agreement | Cosine final |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia BF16 | Sin comprimir | 709.123.075 B | 16,004 | 676,00 MiB | 6/12 (50,0 %) | 1,000x (1850,99) | 100,0 % | 1,000 |
| int3_hadamard.qmf | INT3 GPTQ + Hadamard | 144.286.004 B | 3,256 | 137,31 MiB | 1/12 (8,3 %) | 2,060x | 40,5 % | 0,767 |
| qmr-300.qmf | QMR-300 propietario | 132.914.351 B | 3,000 | 126,47 MiB | 0/12 (0,0 %) | 3,197x | 36,4 % | 0,715 |
| qmr-275.qmf | QMR-275 propietario | 121.847.897 B | 2,750 | 115,92 MiB | 0/12 (0,0 %) | 1,226x | 29,5 % | 0,712 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 676,00 MiB para pesos BF16; 137,31 MiB en int3_hadamard; 126,47 MiB en QMR-300; 115,92 MiB en QMR-275 (solo pesos, sin KV cache ni activaciones).
- GPU recomendadas: la medicion oficial se realizo en NVIDIA GeForce RTX 4070 Laptop GPU. Por el tamano de pesos, cualquier GPU consumer con al menos 1-2 GB de VRAM libre deberia poder alojar los pesos; no se han publicado mediciones en A100 ni H100.
- Cabe en GPU consumer: si, con amplio margen en todas las variantes QMF.
- Opciones de despliegue: exclusivamente el runtime qml-cli del autor (pure-Rust, backend WGPU Hybrid). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato QMF es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-QMF (este) | 354,5 M | no disponible | QMF v1 | LFM Open License v1.0 (umbral 10 M USD) | Hugging Face, runtime qml-cli |
| LiquidAI/LFM2.5-350M (base) | 354,5 M | no disponible | safetensors (BF16) | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B (citado por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| LFM2.5-8B-A1B (citado por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| LFM2.5-24B-A2B (citado por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor senala que los modelos hibridos mayores (LFM3-1.7B, LFM2.5-8B-A1B, LFM2.5-24B-A2B) son necesarios para sostener capacidades bajo compresion de 3,0 bpp o inferior, lo que sitúa a este artefacto como caso negativo documentado mas que como alternativa practica.

## Limitaciones y advertencias

- Perdida severa de razonamiento: 0/12 en titan-suite-v1 para QMR-300 y QMR-275, y 1/12 para int3_hadamard, frente a 6/12 de la referencia BF16. No es apto para tareas que requieran razonamiento.
- Fluidez no equivale a capacidad: QMR-275 mantiene perplejidad relativa de 1,226x y genera frases fluidas pese a perder toda la capacidad medida en benchmarks; no debe usarse la perplejidad como unico criterio de validacion.
- Formato propietario: los pesos QMF v1 solo son utilizables con qml-cli; no hay conversion documentada a GGUF ni safetensors, lo que limita la portabilidad y la integracion en stacks existentes.
- Licencia: LFM Open License v1.0 con umbral de ingresos anuales de 10 M USD para uso comercial; es necesario revisar LICENSE y ATTRIBUTION.md antes de cualquier despliegue en produccion.
- Idiomas, contexto y sesgos: no se documentan en la informacion disponible; no se puede asumir cobertura multilingue ni una ventana de contexto concreta.
- Artefacto con 0 descargas y 0 likes: sin validacion independiente por parte de la comunidad; los numeros proceden unicamente del autor.
- Fecha de creacion del repositorio: 2026-12-07, posterior a la mayoria de referencias del ecosistema; conviene verificar la vigencia del checkpoint base citado (commit 9921cd4d82c0e3986887aa4b376f9446729ef8a3).
- Alucinacion: no se han publicado evaluaciones de tasa de alucinacion; en un modelo de 0,35 B comprimido a 3 bits o menos, el riesgo es alto y no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: incluida en el repositorio como LICENSE
- Atribucion: incluida en el repositorio como ATTRIBUTION.md
- Runtime qml-cli: no disponible (no se proporciona URL en la informacion)
- Paper o blog tecnico de Quantum Morph Laboratory: no disponible
