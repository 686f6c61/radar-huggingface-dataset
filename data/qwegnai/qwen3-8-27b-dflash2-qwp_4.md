# qwegnai/Qwen3.8-27B-DFlash2-QWP_4

## Resumen

`Qwen3.8-27B-DFlash2-QWP_4` es un modelo borrador (drafter) cuantizado en formato nativo QWP1 para decodificación especulativa, publicado por el usuario qwegnai sobre el modelo base `incoai/Qwen3.8-27B-DFlash2`. No es un modelo generativo independiente: se trata de un drafter DFlash 2 de difusión por bloques de 5 capas que propone tokens candidatos que el modelo objetivo `qwegnai/Qwen3.8-27B-QWP_4` verifica, acelerando la decodificación de forma bit-exacta.

Su relevancia radica en que ofrece un aumento medido del 22,7 % en throughput de decodificación emparejada (de 54,82 a 67,28 tok/s en contexto de 2K) con una huella de pesos 0,93 GiB menor que el par anterior HQ4_G32, todo sobre Apple Silicon con Metal 4. El paquete ocupa 1,27 GiB y se distribuye en el contenedor `QWP1` (`model.qwp` + `manifest.json`), no en safetensors ni GGUF.

La cuantización aplicada es `Tile16_W4A8_G64` RTN en base estándar (INT4 afín, grupo de 64, `clip_search = false`), con 36 proyecciones `w4a8_g64` y 45 tensores en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 block-diffusion drafter (`DFlash2DraftModel`), 5 capas, 5120 hidden, 17408 intermediate, 32 Q / 8 KV GQA, vocabulario 248.320 |
| Parametros totales | no disponible (el paquete pesa 1,27 GiB cuantizado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Borrador para un objetivo de 262.144 tokens (`--lsa-mode auto` ejecuta LSA en las 16 capas de atención completa del objetivo) |
| Tipos de cuantizacion | `Tile16_W4A8_G64` RTN (INT4 afín, grupo 64, `clip_search = false`); 36 proyecciones `w4a8_g64` + 45 tensores BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de `incoai/Qwen3.8-27B-DFlash2`) |
| Formato de pesos | QWP1 (`model.qwp` + `manifest.json`), 81 tensores, 1.361.955.339 bytes, SHA-256 `74671fba404949554b3e9a7263e9168a98ad32c8dbc9430f6471a9e2a995a94f` |

## Arquitectura y entrenamiento

El modelo es un drafter de difusión por bloques DFlash 2 de 5 capas con dimensión oculta de 5120, dimensión intermedia de 17408, atención GQA con 32 cabezas de consulta y 8 de clave/valor, y un vocabulario de 248.320 tokens. Su función es proponer bloques de tokens candidatos que el modelo objetivo `Qwen3.8-27B` valida en paralelo, de modo que la decodificación especulativa mantenga paridad greedy bit-exacta respecto a la decodificación serial del objetivo.

La cuantización es pura en base estándar `Tile16_W4A8_G64` RTN, con cuantización afín INT4 por grupos de 64 y sin búsqueda de recorte (`clip_search = false`). El paquete combina 36 proyecciones cuantizadas `w4a8_g64` con 45 tensores en BF16 (códebooks selectores, kernels de convolución y normas). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa emparejada con el objetivo `Qwen3.8-27B-QWP_4`.
- Paridad greedy bit-exacta respecto a la decodificación serial del objetivo (hash `sha=f02cfbdbfe153899`), con 0 asignaciones en régimen estable y 0 fallos de PSO tras el congelado.
- Soporte de ventana de borrador configurable (`--dflash-window 4`).
- Compatibilidad con ventanas de contexto de hasta 262.144 tokens del objetivo mediante LSA en las 16 capas de atención completa.
- Ejecución nativa en Metal 4 sobre Apple Silicon (M1–M6), con kernels INT8 NAX en chips Apple10 (M5 en adelante).
- No es un modelo de chat ni de instrucciones: no genera respuestas por sí mismo, no hace tool calling ni razonamiento multi-paso de forma autónoma.

## Casos de uso

- Aceleración de inferencia local en Mac: emparejado con `Qwen3.8-27B-QWP_4` en Qwegn v0.56.0+ sobre Apple Silicon, eleva la decodificación de 54,82 a 67,28 tok/s en contexto de 2K, lo que resulta adecuado para asistentes interactivos en equipos de escritorio con memoria unificada.
- Despliegue con presupuesto de memoria ajustado: el paquete de 1,27 GiB se suma a los 17,47 GiB del objetivo, con una reducción de 0,93 GiB respecto al par HQ4_G32, útil en Macs de 32 o 64 GB de memoria unificada.
- Servidores de código y generación larga: la ventana de 262.144 tokens del objetivo permite mantener contexto extenso mientras el drafter acelera la emisión de tokens en tareas de autocompletado o refactorización.
- Pipelines de evaluación reproducible: la paridad bit-exacta con la decodificación serial permite usar el drafter en benchmarks sin alterar los resultados, siempre que se fije `T=0`.
- Prototipado de técnicas de decodificación especulativa: sirve como referencia para medir ganancias de throughput y huella de memoria frente a otros formatos de cuantización del mismo drafter.
- Integración en herramientas CLI de Qwegn: el flujo `qwg pull` + `qwg serve --dflash-draft-pack` permite incorporar el drafter a un servidor local existente sin cambiar el modelo objetivo.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Apple M5 Max (Mac17,6, CPU de 18 núcleos, GPU Apple10 NAX de 40 núcleos, 128 GB de memoria unificada, 585 GB/s DRAM, 950 GB/s SLC, macOS 26.2+), prueba A/B intercalada con `ctx2k`, `T=0`, KV `q4`, `--no-load-vision` y `allocs=0`:

| Metrica | Par previo HQ4_G32 | Par Tile16_W4A8_G64 (este paquete) | Ganancia |
|---|---|---|---|
| Throughput de decodificación emparejada (2K) | 54,82 tok/s | 67,28 tok/s | +22,7 % |
| Delta de huella de pesos del objetivo | Línea base | -0,93 GiB | Menor huella UMA |
| Paridad greedy frente al objetivo serial | — | Bit-exacta (`sha=f02cfbdbfe153899`) | 0 allocs estables, 0 fallos PSO |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 1,27 GiB para el drafter mapeado, junto a los 17,47 GiB del objetivo `Qwen3.8-27B-QWP_4` (total aproximado de 18,7 GiB, más KV cache).
- Plataforma: exclusivamente Apple Silicon (M1–M6) con macOS 26.2+ recomendado; los chips Apple10 (M5 en adelante) ejecutan kernels INT8 NAX de Metal 4.
- No es compatible con GPU NVIDIA ni con CUDA; no hay versión GGUF, safetensors ni MLX.
- Software: Qwegn v0.56.0+ (build actual de `master` con kernels `Tile16_W4A8_G64`).
- Despliegue: `qwg pull` y `qwg serve` con `--dflash-draft-pack`, `--kv-mode q4`, `--lsa-mode auto` y `--dflash-window 4`; descarga alternativa mediante `hf download`.
- Throughput medido: 67,28 tok/s emparejados en M5 Max con contexto de 2K; la latencia no se publica de forma desglosada.
- El equipo de referencia es de gama alta (M5 Max, 128 GB); en chips inferiores el rendimiento variará según chip, memoria y temperaturas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwegnai/Qwen3.8-27B-DFlash2-QWP_4` (este) | Drafter DFlash 2 cuantizado `Tile16_W4A8_G64` | no disponible (1,27 GiB) | 262.144 (objetivo) | 67,28 tok/s emparejados en M5 Max | Apache-2.0 | QWP1, solo Qwegn / Apple Silicon |
| `qwegnai/Qwen3.8-27B-QWP_4` (par previo HQ4_G32) | Drafter DFlash 2 cuantizado HQ4_G32 | no disponible | 262.144 (objetivo) | 54,82 tok/s emparejados en M5 Max | Apache-2.0 | QWP1, solo Qwegn / Apple Silicon |
| `incoai/Qwen3.8-27B-DFlash2` | Drafter DFlash 2 sin cuantizar (modelo base) | no disponible | 262.144 (objetivo) | no disponible | Apache-2.0 | Hugging Face (formato no especificado en la información) |

No se dispone de datos de otros drafters comparables (por ejemplo, borradores EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo `Qwen3.8-27B-QWP_4` emparejado no produce respuestas útiles.
- Formato propietario QWP1: no se puede cargar en llama.cpp, vLLM, Ollama, TGI ni MLX; requiere Qwegn v0.56.0+.
- Dependencia de plataforma: solo Apple Silicon con Metal 4; no hay soporte para CUDA ni para CPU x86.
- Las mediciones proceden de un único equipo (M5 Max de 128 GB); el rendimiento en M1–M4 o en configuraciones de menor memoria no está documentado.
- La paridad bit-exacta se ha verificado con `T=0`; el comportamiento con muestreo estocástico no se detalla.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura de idiomas del drafter; estos riesgos dependen del modelo objetivo.
- El drafter no incluye sidecar LSA propio; el gráfico de escalado LSA de 64K a 1M corresponde a mediciones históricas del objetivo.
- Licencia Apache-2.0 heredada del modelo base, con atribución a los autores originales; el uso comercial está permitido por licencia, pero condicionado a la disponibilidad del runtime Qwegn.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Modelo objetivo emparejado: https://huggingface.co/qwegnai/Qwen3.8-27B-QWP_4
- Repositorio de Qwegn: https://github.com/qwegnai/qwegn
