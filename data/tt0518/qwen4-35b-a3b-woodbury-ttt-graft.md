# TT0518/Qwen4-35B-A3B-woodbury-ttt-graft

## Resumen

Qwen4-35B-A3B-woodbury-ttt-graft es un adaptador residual de Test-Time Training (Pre-LN TTT-MLP) publicado por el usuario TT0518 sobre el backbone congelado `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`. El adaptador pesa 165 MB (43.284.490 parametros float32 en 100 tensores) y se injerta en diez capas periodicas del modelo base (indices 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39), manteniendo un estado de pesos rapidos de 7,50 MiB en float32 que se actualiza en linea mediante Woodbury / Sherman-Morrison RLS ejecutado en un kernel Metal de Cholesky y sustitucion hacia adelante.

La innovacion principal de la version v3 es un controlador de ridge `gamma_h,t` en forma cerrada y sin parametros adicionales, basado en leverage y coherencia intra-chunk (reciproco del rango efectivo de participacion de la matriz de Gram), que sustituye a los hiperparametros fijos `gamma` y `decode_gamma`. El adaptador esta disenado especificamente para Apple Silicon (MLX, Metal) y se distribuye bajo licencia Apache 2.0, con soporte declarado de ingles y japones.

Su relevancia radica en que demuestra que es posible anadir adaptacion online en tiempo de inferencia a un modelo MoE de 35B cuantizado a 4 bits en un unico Apple M4 Max de 36 GB de memoria unificada, sin modificar los pesos del backbone (`max_abs_delta = 0.0`) y con coste de estado constante independiente de la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual Pre-LN TTT-MLP sobre backbone hibrido Qwen4 (30 capas Gated DeltaNet + 10 capas QSA, 256 expertos top-8, `hc_count = 4`, 40 capas) |
| Parametros totales | 43.284.490 parametros float32 en el adaptador (100 tensores, 165 MB); backbone base no disponible en detalle |
| Parametros activos | Backbone MoE con 256 expertos top-8 (parametros activos exactos no disponibles) |
| Longitud de contexto | No disponible de forma explicita; evaluado con ventanas de 512 a 8192 tokens en ingles y de 512 a 4096 en japones, y generacion greedy de 9,5K tokens |
| Tipos de cuantizacion | Backbone base en oQ4e (4 bits); adaptador en float32 |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`graft_weights.safetensors`) para el adaptador; libreria MLX |

## Arquitectura y entrenamiento

El adaptador implementa Test-Time Training con un modulo Pre-LN TTT-MLP que se injerta en diez capas del backbone. En cada capa injertada se mantiene un estado de pesos rapidos `(W2, P)` de 7,50 MiB en float32, con tamano O(1) independiente de la longitud de contexto. Las actualizaciones online se realizan mediante Woodbury / Sherman-Morrison Recursive Least Squares, estrictamente causales (lectura antes de escritura) y verificadas con diferencia futuro-a-pasado de `0.000e+00` en las posiciones 5, 20 y 40. El olvido multiescala se controla con `alpha_per_head = [0.99, 0.995, 0.998, 0.999, 0.9995, 0.9997, 0.9999, 0.99995]`.

La version v3 introduce un controlador dinamico de ridge `gamma_h,t` en modo `coherence`, calculado a partir de estadisticas de la matriz de Gram ya formadas antes de la resolucion de Cholesky: `gamma_h,t = clip((gamma_min + g_bar_h,t) * (1 + eta * coh_h,t^2), gamma_min, gamma_max)` con `gamma_min = 8`, `gamma_max = 4096` y `eta = 4.0`. La coherencia al cuadrado equivale al reciproco del rango efectivo de participacion de la matriz PSD, de modo que el ridge se adapta automaticamente a la estructura espectral de cada chunk sin hiperparametros manuales. El entrenamiento y la evaluacion se realizaron en un unico Apple M4 Max de 36 GB de memoria unificada (`iogpu.wired_limit_mb = 30720`) con MLX 0.32.5. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto autoregresiva sobre el backbone Qwen4-35B-A3B congelado, con adaptacion online de pesos rapidos durante la inferencia.
- Actualizacion de pesos rapidos en tiempo de test mediante Woodbury / Sherman-Morrison RLS con causalidad estricta verificada.
- Controlador de ridge autonomo en forma cerrada (modo `coherence`) que elimina la necesidad de ajustar `gamma` y `decode_gamma` manualmente.
- Soporte bilingue declarado: ingles y japones, con evaluacion especifica en articulos largos en japones.
- Generacion greedy de hasta 9,5K tokens en japones sin bucles de repeticion.
- Capacidades heredadas del backbone (razonamiento, codigo, tool calling, agentes) no documentadas en la informacion disponible; dependen del modelo base `Qwen4-35B-A3B-oQ4e-mtp`.
- Ejecucion nativa en Apple Silicon mediante MLX y kernels Metal (Cholesky + sustitucion hacia adelante).

## Casos de uso

- Adaptacion online en inferencia sobre Apple Silicon: el adaptador permite que un modelo de 35B cuantizado a 4 bits ajuste sus pesos rapidos durante la generacion en un M4 Max de 36 GB, util para prototipado local sin GPUs dedicadas.
- Procesamiento de documentos largos en japones: la evaluacion con prefijos de 4K tokens y generacion de 9,5K tokens sin bucles de repeticion lo hace adecuado para resumen o RAG sobre articulos largos en japones.
- Investigacion en Test-Time Training: el repositorio incluye ablaciones Base / Off / On que separan el efecto estatico del adaptador de las actualizaciones online reales, util para reproducir experimentos de TTT.
- Evaluacion de tecnicas de ridge adaptativo: el controlador `dynamic_gamma` en modo `coherence` sirve como referencia para estudiar regularizacion espectral en actualizaciones RLS online.
- Despliegue con memoria limitada: el estado de pesos rapidos constante de 7,50 MiB y la vista PLE externa mmap permiten mantener los pesos activos en ~20,0-20,5 GB, adecuado para entornos con memoria unificada acotada.
- Experimentacion con arquitecturas hibridas MoE + DeltaNet: el adaptador se injerta sobre un backbone con 30 capas Gated DeltaNet y 10 capas QSA, util para estudiar adaptacion sobre arquitecturas no transformer puras.

## Benchmarks y rendimiento

Los resultados disponibles son de perplejidad y comparativas de ablacion, no de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | Resultado |
|---|---|
| Orden de rendimiento en todas las ventanas evaluadas (EN 512-8192, JA 512-4096) | On < Off < Base |
| Perplejidad JA 4K, prefijo del primer articulo | 10,085 -> 9,918 (mejora por debajo de 10,0) |
| Articulos JA adicionales held-out (N = 5) | Mejor que los cuatro comparadores en 5/5; -0,5828 +/- 0,2422 vs. Off; -0,1576 +/- 0,0901 vs. Fixed gamma=128 |
| Norma de pesos rapidos `||Delta W2||_F` media | 6,05 (EN) vs. 6,45 (JA) |
| Norma `L23` en JA | 143,736 -> 23,798 -> 6,758 |
| Generacion greedy JA RAG | 9,5K tokens sin bucles de repeticion y sin `decode_gamma` manual |
| Causality check | Diferencia futuro-a-pasado `0.000e+00` en posiciones 5, 20, 40 |

## Requisitos de hardware

- Hardware de referencia: Apple M4 Max con 36 GB de memoria unificada, `iogpu.wired_limit_mb = 30720`, MLX 0.32.5.
- VRAM/memoria estimada: pesos activos del backbone en ~20,0-20,5 GB con la vista PLE externa mmap; tabla PLE de 11,92 GiB en page cache del sistema; estado de pesos rapidos de 7,50 MiB; adaptador de 165 MB.
- GPU recomendadas: Apple Silicon (M4 Max 36 GB como minimo documentado). No hay datos para GPUs NVIDIA (A100, H100, RTX 4090) porque la libreria es MLX.
- Cabe en GPU consumer: si, en Apple Silicon con al menos 36 GB de memoria unificada; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: MLX (`mlx`, `mlxcel`) con kernels Metal; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el script de ejemplo imprime `prefill_tps`, `decode_tps` y `peak_mb`, pero no se publican valores numericos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-woodbury-ttt-graft (este) | Adaptador 43,3M float32 sobre backbone 35B-A3B | Evaluado 512-8192 (EN), 512-4096 (JA) | On < Off < Base en todas las ventanas; mejora JA 4K | Apache 2.0 | Hugging Face, libreria MLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp (base) | 35B totales, MoE 256 expertos top-8 | No disponible | Estado Base de referencia | No disponible | Hugging Face |
| Fixed gamma=128 (variante v2 del mismo adaptador) | Mismo adaptador | Mismo | Peor que v3 Coherence en JA held-out (-0,1576 +/- 0,0901) | Apache 2.0 | Misma familia |
| Off (ablacion sin actualizacion TTT) | Mismo adaptador, `gamma = 1e12` | Mismo | Peor que On (-0,5828 +/- 0,2422 en JA held-out) | Apache 2.0 | Misma familia |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador depende del backbone exacto `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`; no es un modelo autonomo y no funciona sin el.
- Requiere macOS con Apple Silicon y MLX; no hay soporte documentado para CUDA ni para otros runtimes.
- Requiere elevar el limite de memoria wired de Metal (`iogpu.wired_limit_mb=30720`) y preparar una vista PLE externa mmap con `mlxcel`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion sin validacion comunitaria.
- Los idiomas soportados son solo ingles y japones; el rendimiento en castellano no esta documentado.
- La evaluacion se limita a perplejidad y generacion greedy; no hay benchmarks estandar de razonamiento, codigo o matematicas.
- El estado de pesos rapidos se actualiza en inferencia, por lo que el comportamiento puede variar segun la secuencia de entrada y el orden de los chunks.
- La licencia Apache 2.0 permite uso comercial, pero el backbone base tiene su propia licencia no detallada en la informacion disponible; conviene verificarla antes de produccion.
- Riesgo de alucinacion y sesgos del backbone no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TT0518/Qwen4-35B-A3B-woodbury-ttt-graft
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Paper arXiv 2407.04620: https://arxiv.org/abs/2407.04620
- Paper arXiv 2605.04651: https://arxiv.org/abs/2605.04651
- Paper arXiv 2608.17616: https://arxiv.org/abs/2608.17616
- Paper arXiv 2610.17434: https://arxiv.org/abs/2610.17434
