# tejadabheja/DioLLLE8-Preprint

## Resumen

DioLLLE8-Preprint es un artefacto de investigación publicado en Hugging Face por Tejas Phatak (usuario `tejadabheja`) que no contiene pesos de modelo, sino un preprint matemático y su código fuente LaTeX. El repositorio, de 0.0 GB y creado en noviembre de 2026, documenta un trabajo teórico y de ingeniería sobre cuantización post-entrenamiento (PTQ) de modelos de lenguaje de gran tamano, centrado en superar una limitación algebraica que el autor denomina "Walsh–Hadamard Rational Kernel Trap".

El trabajo propone dos contribuciones matemáticas: por un lado, un teorema que demuestra que cualquier reducción de base reticular unimodular sobre una matriz de Hadamard normalizada deja la traza de Babai atrapada en Θ(M²/d) en lugar de acercarse a la cota de Minkowski; por otro, una construcción alternativa basada en una "Diophantine Butterfly" de radix mixto con tangentes de Givens cuadrático-irracionales. Sobre esa base se disena un codec reticular E₈ anidado de Conway–Sloane con desempate determinista de facetas.

La relevancia del preprint estriba en que el autor afirma haber aplicado este codec a un modelo MoE de 35.95B parámetros (`Qwen3.6-35B-A3B`) para inferencia con contexto de 1.000.000 de tokens en un Apple Silicon de 32 GB, mediante un runtime Metal/MLX propio. Cabe subrayar que el repositorio en sí no aloja pesos: los pesos se referencian en un repositorio aparte (`tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX`), y la model card declara explícitamente que la práctica totalidad del trabajo fue generada de forma autónoma por sistemas de IA, con intervención humana limitada al prompt inicial y la supervisión de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (preprint matemático); el trabajo describe cuantización PTQ sobre un transformer MoE |
| Parametros totales | No disponible en este repositorio (el modelo referenciado es de 35.95B) |
| Parametros activos | No disponible (el modelo referenciado es MoE A3B) |
| Longitud de contexto | 1.000.000 de tokens (objetivo del trabajo, no del repositorio) |
| Tipos de cuantizacion | Nested-E₈ / 2^b E₈ con b ∈ {1,...,6}; checkpoint referenciado a 3.33 bpw (3-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (el repositorio contiene PDF y LaTeX); el checkpoint referenciado es MLX |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino un preprint con derivaciones matemáticas y análisis teórico. El sustrato algorítmico descrito es un esquema de cuantización post-entrenamiento que combina la idea de error feedback guiado por Hessiano (equivalente a GPTQ / Babai Nearest Plane sobre el factor de Cholesky de la covarianza de entrada) con rotaciones ortogonales rápidas. El autor sostiene (Teorema 1) que las rotaciones de Walsh–Hadamard normalizadas admiten vectores nulos enteros que impiden que la traza de Babai converja a la cota de Minkowski, y propone (Proposición 1) sustituirlas por una "Mixed-Radix Diophantine Butterfly" construida a partir de tangentes de Givens cuadrático-irracionales apoyadas en el teorema de aproximación de Hurwitz y el de independencia radical de Besicovitch.

Sobre esa rotación se aplica un codec reticular E₈ anidado de Conway–Sloane con desplazamiento (2^b E₈) y desempate determinista de facetas Voronoi (Teorema 2), que según el autor elimina el 33,3% de colisiones en fronteras Voronoi de q par y mejora entre +0,61 dB (2 bits) y +4,56 dB (4 bits) frente al apilamiento residual multi-etapa de E₈. El despliegue se realiza mediante un runtime propio en C++ para Metal y MLX, con decodificación de cosets E₈ en SRAM de threadgroup con aritmética diádica entera (0,0 de error FP16, 117,2 GB/s), un kernel `DioLLLE8SwitchGLU` fusionado con top-k enrutado (0,263 ms/capa sobre 256 expertos) y una caché KV de 1M tokens en 3 bits con Split-K Flash-Decode sin conflictos de banco. No se aportan datos sobre el entrenamiento del modelo base ni sobre el dataset utilizado para calibrar la cuantización.

## Capacidades

- Publicación de un preprint matemático en PDF y LaTeX con demostraciones formales (Teoremas 1 y 2, Proposición 1).
- Descripción de un codec de cuantización E₈ anidado con desplazamiento para b ∈ {1,...,6}.
- Documentación de un runtime Metal/MLX para Apple Silicon con shaders C++ personalizados.
- Referencia a un checkpoint cuantizado a 3,33 bpw del modelo `Qwen3.6-35B-A3B` alojado en un repositorio separado.
- Afirmación de inferencia sin swap con 1.000.000 de tokens de contexto en 17,49 GiB de RAM GPU total.
- Afirmación de recuperación needle con coseno 0,9981 en la posición 543.210.
- No se documentan capacidades de generación, tool calling, agentes ni multilingüismo en este repositorio, al no contener pesos.

## Casos de uso

- Revisión y auditoría matemática del Teorema 1: investigadores en teoría de retículos pueden verificar la demostración sobre la cota inferior de la traza de Babai bajo rotaciones de Hadamard y contrastarla con implementaciones de LLL/HKZ.
- Estudio de alternativas a QuaRot/SpinQuant/QuIP#: el preprint plantea una rotación ortogonal sin parámetros de coste O(d log d) que podría sustituir a las rotaciones de Hadamard en pipelines de PTQ existentes.
- Evaluación de codecs reticulares E₈: el documento detalla el desempate de facetas Voronoi y las ganancias en dB frente al apilamiento residual, útil para quien disene cuantizadores de 2 a 4 bits.
- Referencia para ingeniería de kernels Metal: la descripción del `DioLLLE8SwitchGLU` fusionado, la decodificación diádica en SRAM y el Split-K Flash-Decode sirve como guía para implementaciones de bajo nivel en Apple Silicon.
- Reproducción del benchmark de contexto largo: el preprint reporta latencias, uso de memoria y recuperación needle que pueden servir de base para comparaciones independientes en M5.
- Estudio de metodología de investigación autónoma con IA: la divulgación de autoría (Gemini Carbon / Nano, Claude Fable, GPT Astra 6.0, Google DeepMind Antigravity) constituye un caso documentado de preprint generado mayoritariamente por agentes.

## Benchmarks y rendimiento

Los datos que aparecen en la model card son afirmaciones del autor, no resultados verificados de forma independiente. Se recogen a continuación tal como se declaran.

| Metrica | DioLLLE8 3-bit (declarado) | Referencia 4-bit MLX (declarada) |
|---|---|---|
| Perplejidad WikiText-2 (test) | 5,9951 | 5,8280 (+0,167) |
| Perplejidad codigo stdlib Python 3.12 | 1,7000 | 1,6275 (+0,073) |
| Acuerdo Top-1 de tokens | 89,26% | — |
| Memoria del checkpoint | 13,435 GiB | 18,169 GiB |
| RAM GPU en reposo | 12,952 GiB | — |
| Bits por peso | 3,33 bpw | ~4 bpw |
| Ahorro de memoria unificada | 5,22 GiB (28,7%) | — |
| Tiempo de compresion | 44,86 s en Apple M5 | — |
| Inferencia a 1M tokens | 17,49 GiB RAM GPU total | — |
| Recuperacion needle (pos. 543.210) | coseno 0,9981 | — |
| Aceleracion forward secuencia completa | 1,57x–2,16x | — |
| Traza LLL Babai (d=8, M=100) | 25,62 (1,26% de la cota de Minkowski 25,30) | 1.259,59 (Hadamard) |

## Requisitos de hardware

- El repositorio en sí (PDF y LaTeX) no requiere GPU; basta con un visor de PDF o un compilador LaTeX.
- El checkpoint referenciado (`Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX`) declara un consumo de 12,952 GiB en reposo y 17,49 GiB con contexto de 1M tokens, lo que encaja en un Apple Silicon de 32 GB de memoria unificada.
- El runtime descrito es específico de Apple Silicon (Metal y MLX); no se documenta soporte para CUDA, ROCm ni CPU x86.
- No se aportan estimaciones de VRAM para A100, H100 ni RTX 4090, ni opciones de despliegue en vLLM, llama.cpp, Ollama o TGI.
- El autor menciona un Apple M5 como plataforma de medida; no se detallan latencias absolutas por token ni throughput agregado más allá de los 0,263 ms/capa del kernel SwitchGLU y las aceleraciones relativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DioLLLE8-Preprint (este repo) | No aplica (preprint) | No aplica | Codec E₈ 2–6 bits (teorico) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.6-35B-A3B 4-bit MLX | 35.95B (A3B MoE) | No disponible | 4 bits | No disponible | Referencia del autor |
| QuaRot / SpinQuant (metodos PTQ) | No aplica | No aplica | Rotaciones Hadamard + GPTQ | No disponible | Publicaciones academicas |
| QuIP# (metodo PTQ) | No aplica | No aplica | E₈ + Hadamard, 2–4 bits | No disponible | Codigo abierto |

La comparación es necesariamente cualitativa: el repositorio no contiene pesos y no hay benchmarks independientes que permitan situarlo frente a métodos PTQ consolidados.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un preprint con PDF y fuente LaTeX, por lo que no puede usarse directamente para inferencia.
- La model card declara que la práctica totalidad del trabajo (derivaciones, codecs, shaders, benchmarks) fue generada por sistemas de IA, con intervención humana limitada al prompt y la supervisión; la verificación independiente es imprescindible.
- Los resultados de perplejidad, memoria y velocidad son afirmaciones del autor y no constan replicaciones externas.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que sugiere ausencia de validación por la comunidad.
- El identificador del modelo base (`Qwen3.6-35B-A3B`) no corresponde a una versión pública conocida de Qwen en el momento de redactar esta ficha; conviene verificar su existencia antes de asumir compatibilidad.
- El runtime descrito está atado a Apple Silicon (Metal/MLX); no hay soporte documentado para otras plataformas.
- No se especifican idiomas soportados ni evaluación multilingüe.
- La licencia Apache 2.0 del repositorio cubre el preprint y el LaTeX, pero no aclara la licencia del checkpoint referenciado en el repositorio separado.
- No se han publicado resultados de benchmarks independientes en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tejadabheja/DioLLLE8-Preprint
- PDF del preprint: https://huggingface.co/tejadabheja/DioLLLE8-Preprint/blob/main/DIOLLLE8_PREPRINT.pdf
- Fuente LaTeX: https://huggingface.co/tejadabheja/DioLLLE8-Preprint/blob/main/DIOLLLE8_PREPRINT.tex
- Checkpoint referenciado: https://huggingface.co/tejadabheja/Qwen3.6-35B-A3B-DioLLLE8-3bit-1M-MLX
- Perfil del autor: https://huggingface.co/tejadabheja
- Referencia arXiv citada en los tags: arxiv:2507.18553
