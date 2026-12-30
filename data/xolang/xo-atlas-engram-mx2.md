# xolang/xo-atlas-engram-mx2

## Resumen

Xo-Atlas-Engram-MX2 (`xolang/xo-atlas-engram-mx2`) es un componente de memoria condicional ("Engram") distribuido por el usuario xolang, no un modelo de lenguaje completo. Consiste en dos tablas de búsqueda binarias de capa (L1 y L14) de 25,75 GiB cada una, comprimidas con el formato DSV1MX20 (2-bit Lloyd-Max MX2, 72 B por fila) a partir de las tablas Engram del modelo `DeepSeek-V4.1-Flash-1214`, pasando de 189 GiB a 51,5 GiB (reducción de 3,67×). Se acompaña de un adaptador puente de dos capas (`engram_adapter.safetensors`, 24 MiB) entrenado para el modelo Xo-Atlas-95B-A3B.

El repositorio resuelve el problema del coste de memoria de las tablas de memoria condicional: las tablas permanecen en SSD NVMe y solo se leen 24 filas (1,7 KiB) por paso de decodificación y capa, con una caché RAM de 262.768 filas calientes. El impacto medido es de 11/15 a 13/15 aciertos en el benchmark de 15 tareas `atlus-h2h` sobre Apple M5 Pro de 48 GB, y 14/15 sobre M5 Ultra de 96 GB.

Es relevante porque demuestra un mecanismo de memoria condicional de bajo coste de memoria (0 MB de crecimiento de swap) aplicable a un modelo de 95B parámetros con 3B activos, aunque con dependencia estricta del runtime propietario `xollm`. El idioma y el pipeline no están declarados en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas de memoria condicional (engram) en formato DSV1MX20 2-bit MX2 + adaptador puente WideResidual de 2 capas |
| Parametros totales | 2 tablas de 25,75 GiB cada una (formato binario 72 B/fila); no disponible como recuento de parámetros del modelo base |
| Parametros activos | No disponible (aplica al modelo base, no declarado aquí) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2-bit MX2 (Lloyd-Max), 72 B por fila: 64 B de códigos empaquetados a 2 bits + 8 B de escalas E4M4; adaptador en safetensors (24 MiB) |
| Idiomas soportados | No disponible (el puente usa un mapa N-gram con sufijos UTF-8) |
| Licencia | MIT |
| Formato de pesos | `DSV1MX20` binario (`.bin`) y `safetensors` para el adaptador |

## Arquitectura y entrenamiento

El componente es una tabla de memoria condicional indexada por claves derivadas de N-gramas en hash. Cada fila ocupa 72 bytes en un diseño 2-bit MX2 de Lloyd-Max (64 B de códigos + 8 B de escalas E4M4). Existen dos tablas, en las capas 1 y 14 del modelo base, con acceso explícito y aleatorio por lotes (pread en macOS/Linux, ReadFile con OVERLAPPED en Windows) de 24 filas por paso de decodificación y capa. La caché caliente en RAM es de 262.768 filas.

El adaptador es un puente de dos capas con compuerta y residuo ancho ("context-aware gated WideResidual bridge") que conecta el tokenizador del modelo base con el mapa N-gram de DeepSeek mediante cruce de tokenizadores y sufijos UTF-8. Se indica que está ajustado (fine-tuned), pero la model card no documenta número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Las tablas originales proceden de `DeepSeek-V4.1-Flash-1214` (licencia MIT) y se comprimen de 189 GiB a 51,5 GiB.

## Capacidades

- Memoria condicional de largo alcance ("hechos long-tail") mediante recuperación por N-gramas desde SSD.
- Puente entre tokenizadores causales con sufijos UTF-8 para interoperar entre DeepSeek y Xo-Atlas.
- Inyección de memoria por capas concretas (L1 y L14) mediante el adaptador de doble capa.
- Streaming desde NVMe sin residencia en RAM o VRAM, con caché de 262.768 filas calientes.
- Soporte en Windows y macOS mediante el runtime `xollm` (Metall, Metal; Vulkan en Windows).
- No es un modelo generador: no produce texto por sí solo y requiere el modelo base `xo-atlas-95b-a3b-mxfp4` o `xo-atlas-95b-a3b-mxfp4-mx2`.
- Capacidades de agentes, tool calling, visión, audio o multilingüe: no disponibles en este repo (dependen del modelo base).

## Casos de uso

- **Ampliación de conocimiento de hechos de cola larga en un LLM local**: usando `xollm serve ... --engram`, las tablas Engram devuelven memoria sobre hechos poco frecuentes sin coste adicional de VRAM, útil en despliegues con 48 GB de memoria unificada donde no cabe un modelo mayor.
- **Inferencia en estaciones de trabajo con memoria limitada**: el diseño de 1,7 KiB leídos por paso y capa y 0 MB de crecimiento de swap permite servir un modelo de 95B-A3B (MXFP4) en Apple M5 Pro de 48 GB sin degradar el sistema.
- **Benchmarking de memoria condicional frente a tablas densas**: el repo acompaña `bench/atlus-h2h` (15 tareas de código, matemáticas y hechos) como referencia reproducible para comparar 11/15 → 13/15 (M5 Pro) y 14/15 (M5 Ultra).
- **Investigación sobre compresión de tablas de memoria**: el esquema 2-bit MX2 (64 B códigos + 8 B E4M4, 3,67× de compresión frente a las tablas originales de 189 GiB) sirve como referencia para evaluar compresión cuantizada de tablas de embeddings/LUT.
- **Integración en entornos Windows con Vulkan**: la build `xollm.exe` permite añadir memoria condicional a un servidor de modelo local sin infraestructura de GPU dedicada, expuesto por HTTP en `0.0.0.0:8080`.
- **Ajuste fino de puentes entre tokenizadores**: el adaptador WideResidual de 2 capas (24 MiB) y el mapa N-gram (`engram-token-map.bin`) sirven de base para adaptar tablas de memoria de un tokenizador a otro, evitando reentrenar el modelo generador.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark `bench/atlus-h2h` (15 tareas: 6 de código, 5 de matemáticas, 4 de hechos):

| Entorno | Base | Con Engram-MX2 | Velocidad | Crecimiento de swap |
|---|---|---|---|---|
| Apple M5 Pro 48 GB + `xo-atlas-95b-a3b-mxfp4-mx2` | 11/15 | 13/15 (6/6 código, 4/5 matemáticas, 3/4 hechos) | 81,43 tok/s | 0,00 MB |
| Apple M5 Ultra 96 GB + `xo-atlas-95b-a3b-mxfp4` | no disponible | 14/15 (6/6 código, 4/5 matemáticas, 4/4 hechos) | 146,7 tok/s | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este componente en la información disponible.

## Requisitos de hardware

- **VRAM adicional**: 0 MB estrictos; las tablas residen en SSD NVMe. En RAM, la caché de 262.768 filas calientes ocupa como máximo ~18,9 MiB a 72 B/fila.
- **Almacenamiento**: 51,5 GiB para las dos tablas en disco, más 55,3 GB de repositorio total y los pesos del modelo base (`xo-atlas-95b-a3b-mxfp4` o `-mx2`) y los binarios `xollm.exe` / `xollm` incluidos en los repos compañeros.
- **GPU / plataforma**: probado en Apple M5 Pro (48 GB, Metal) y M5 Ultra (96 GB); Windows mediante Vulkan con `xollm.exe`. Otros GPU (RTX 4090 24 GB, A100, H100) no están declarados en la documentación disponible.
- **Despliegue**: exclusivamente mediante `xollm serve <ruta-modelo> <host:puerto> --engram <ruta-engram>`. Compatible con llama.cpp, vLLM, TGI u Ollama: no disponible.
- **Latencia y throughput**: 81,43 tok/s en M5 Pro (MXFP4 MX2) y 146,7 tok/s en M5 Ultra (MXFP4), según la model card.
- **I/O**: 24 lecturas por paso y capa, ~1,7 KiB por capa, en I/O por lotes con desplazamiento aleatorio de 64 bits.

## Comparativa con modelos similares

| Alternativa | Tipo | Complejidad de memoria | Licencia | Formato |
|---|---|---|---|---|
| Xo-Atlas-Engram-MX2 | Tabla de memoria condicional 2-bit MX2 + adaptador de capas L1/L14 | 51,5 GiB en SSD NVMe, 1,7 KiB por paso y capa | MIT | DSV1MX20 binario + safetensors |
| Tablas Engram originales de DeepSeek-V4.1-Flash-1214 | Tabla de memoria condicional sin comprimir | 189 GiB (3,67× mayor) | MIT (según la model card) | no disponible |
| Xo-Atlas-95B-A3B (modelo base) | Modelo MoE de 95B totales / 3B activos | Requiere el modelo base en VRAM/memoria unificada | MIT (según la model card) | MXFP4 / MXFP4+MX2 |

Comparativa con modelos de la misma categoría de memoria condicional más allá de DeepSeek: no disponible.

## Limitaciones y advertencias

- **Dependencia de un runtime no estándar**: solo funciona con `xollm`; no es compatible con servidores de inferencia habituales. Todo el proyecto depende de un único autor y 0 descargas/0 likes en el momento de la ficha.
- **Dependencia del modelo base**: no es un modelo autónomo; requiere descargar `xo-atlas-95b-a3b-mxfp4` o `-mxfp4-mx2`.
- **Cuantización agresiva**: 2 bits por entrada con escalas E4M4 hacen plausible la pérdida de precisión en la recuperación de hechos frente a las tablas originales, aunque no se cuantifica en la model card.
- **Reproducibilidad y benchmarks**: los resultados de 13/15 y 14/15 provienen de un benchmark propio de 15 tareas y no son comparables con MMLU, HumanEval o GSM8K; el número de muestras es demasiado bajo para conclusiones estadísticas sólidas.
- **Datos de entrenamiento ausentes**: no se documentan tokens de entrenamiento, dataset del adaptador ni alineamiento (RLHF/DPO).
- **Idioma**: el mapa N-gram usa sufijos UTF-8, pero no se declaran idiomas soportados ni cobertura multilingüe.
- **Sesgos y alucinación**: no disponibles; al proceder de tablas de DeepSeek y de un adaptador propio, las propiedades de sesgo y fiabilidad heredan las del modelo base.
- **Licencia**: MIT, según la model card y los tags; el uso comercial está permitido, pero la compresión deriva de tablas cuya licencia MIT se afirma sin verificación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/xolang/xo-atlas-engram-mx2
- Repositorio del motor `xollm`: https://github.com/xo-lang/llm
- Benchmark `atlus-h2h`: https://github.com/xo-lang/llm/blob/main/bench/atlus-h2h/main.xo
- Modelo base companion (MXFP4+MX2): https://huggingface.co/xolang/xo-atlas-95b-a3b-mxfp4-mx2
- Modelo base companion (MXFP4): https://huggingface.co/xolang/xo-atlas-95b-a3b-mxfp4
- Paper, blog o demo adicionales: no disponible.
