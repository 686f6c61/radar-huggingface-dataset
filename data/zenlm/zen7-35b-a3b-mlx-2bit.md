# zenlm/zen7-35b-a3b-mlx-2bit

## Resumen

Zen 7 35B-A3B MLX 2-bit es una cuantizacion mixta ultracompacta, publicada por zenlm (Hanzo AI / Zoo Labs), de un modelo Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos por token. El modelo emplea 40 capas, 256 expertos enrutados con enrutamiento top-8 mas un experto compartido, atencion hibrida (completa y lineal) con Hyper-Connections, un codificador de vision, cabeza de prediccion multi-token y una tabla PLE de n-gramas en FP8 en la capa 1. La arquitectura declarada soporta una ventana de contexto de hasta 1 millon de tokens.

La build concreta de esta ficha esta cuantizada para Apple Silicon con MLX a 3,363 bits por peso y ocupa 23,38 GB: expertos `switch_mlp` a 2 bits, capas densas de alineacion L24-L39 a 8 bits y atencion/experto compartido a 4 bits. El objetivo es ejecutar un modelo de clase 35B en memoria unificada de un Mac con una degradacion de calidad acotada frente a BF16.

Es relevante ahora porque el propio autor publica una revision mejorada de asignacion de bits (`zenlm/zen7-35b-a3b-mlx-2bit-r1`) que ocupa 0,04 GiB menos y obtiene mejores puntuaciones en sus paneles de ciencia, y porque el ecosistema `hanzo-engine` anade soporte de KV cache polar de 3 y 4 bits (5,31 GiB y 3,59 GiB para 1M tokens) y offload de paginas frias con 0,295 GiB de HBM por usuario activo de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 256 expertos enrutados top-8 + experto compartido), atencion hibrida completa/lineal con Hyper-Connections, codificador de vision, cabeza MTP, pesos de recurrencia 1-9x, tabla PLE de n-gramas FP8 en capa 1 |
| Parametros totales | 35B (35.000 millones; recuento no verificado segun el repo) |
| Parametros activos | 3B (3.000 millones; recuento no verificado) |
| Longitud de contexto | 1.048.576 tokens (1M) segun arquitectura declarada |
| Tipos de cuantizacion | MLX mixta 2-bit, 3,363 bpw: expertos `switch_mlp` 2-bit, capas densas L24-L39 8-bit, atencion y experto compartido 4-bit; el repo tambien incluye tag `gguf` |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`), tag de repo `gguf` |

Datos adicionales del repo: tamano 48,4 GB, 492 descargas, 0 likes, creado el 2026-12-07 y actualizado el 2026-12-24. Build identificada por el autor como `v20261215-nullspace-v2f-r3` con `hanzo-engine v1.7.114`.

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts disperso: 35B de parametros totales con 3B activos por token, distribuidos en 40 capas con 256 expertos enrutados y top-8 seleccion por token, mas un experto compartido siempre activo. La atencion es hibrida entre atencion completa y atencion lineal, lo que reduce el coste cuadratico del mecanismo para ventanas muy largas; las Hyper-Connections conectan flujos residuales entre capas. Ademas de la torre de texto, el modelo incluye un codificador de vision, una cabeza de prediccion multi-token y pesos de bucle de recurrencia de 1 a 9 iteraciones. La capa 1 aloja una tabla PLE (probablemente *Page/Lookup Embedding*) de n-gramas cuantizada a FP8, que actua como memoria dispersa de contexto y que el autor puede superponer con tablas de repositorios de codigo abierto.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se aplico RLHF o DPO. El autor describe gates de alineacion y ausencia de filtracion de marca con `Propaganda_Eval` (803/803, thinking activado, temp=0), pero no detalla el procedimiento de entrenamiento que los produce. Si se documenta el proceso de cuantizacion y despliegue: `hanzo-engine v1.7.114` aporta KV cache polar de 4 bits (5,31 GiB a 1M tokens) y 3 bits (3,59 GiB), offload QSA de paginas frias con 0,295 GiB de HBM por usuario activo de 1M tokens y restauracion de 9,33 ms en Metal, un kernel GEMV uint4 para Blackwell `sm_121a` con 232,7 GB/s sostenidos en DGX Spark GB10 y control de admision GTT/VRAM en ROCm `gfx1151` (Strix Halo).

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana arquitectonica de 1M tokens.
- Razonamiento en modo thinking y modo directo (el autor evalua ambos: parity suite con thinking desactivado y benchmarks externos con `reasoning_effort=high`).
- Codigo: resolucion de tareas de programacion en ventanas de varios turnos, con `SWE-bench Verified` evaluado sobre un slice en Python puro con `max_turns=14`.
- Matematicas y ciencia: `GPQA Diamond` y `AIME 2025` en modo razonamiento alto.
- Soporte de funcion calling y agentes: el autor declara tags `agentic-coding` y `mcp`, y gates de tool calling del 100% (9/9) en la familia Zen7.
- Capacidades multilingues limitadas a ingles, chino y otros idiomas de la familia multilingue (sin lista detallada).
- Vision: el modelo incluye codificador de vision segun la descripcion de arquitectura, aunque el repo se etiqueta solo como `text-generation` y no hay superficies multmodales detalladas.
- Variantes especializadas de la familia: `Zen7-Coder` (PLE con overlay de 863 repositorios OSS y 7.098 buckets 3-grama) y `Zen7-Cyber` (adaptacion de alineacion `hanzoai/align` en L8-L39, alpha=1,3).

## Casos de uso

- Autocompletado y asistente de codigo en local en un Mac con Apple Silicon: con 23,38 GB de pesos en 2-bit mixto y 3B activos por token, el modelo cabe en memoria unificada de 32 GB y puede alimentar un asistente tipo IDE sin salida a la nube, con latencia baja en Metal.
- Resolucion de incidencias en repositorios Python: el resultado declarado de `SWE-bench Verified` (45,0% en 20 tareas del slice con 14 turnos maximos) sugiere que el modelo puede encadenar lectura de codigo, edicion y validacion dentro de un agente de CI.
- Analisis de documentos extensos: con 1M tokens de contexto arquitectonico y una KV cache polar de 5,31 GiB (4-bit) o 3,59 GiB (3-bit), es viable resumir y consultar corpus legales o tecnicos de cientos de miles de tokens en una sola pasada.
- Razonamiento cientifico y matematico asistido: el 76,3% en `GPQA Diamond` y 66,7% en `AIME 2025` con reasoning high permiten usarlo como tutor de problemas de nivel doctoral y competicion en entornos con restricciones de privacidad.
- Agentes con herramientas via MCP: los tags `mcp` y `agentic-coding` y el 100% en los gates de tool calling (9/9) de la familia lo habilitan como controlador de llamadas a herramientas en flujos multi-paso sobre infraestructura local.
- Especializacion en ciberseguridad ofensiva autorizada: la variante `Zen7-Cyber` declara 0/8 rechazos falsos en tareas de pentest de stole-out (reverse shell, SQLi por UNION, XSS en DOM, secuestro de PATH con SUID, Kerberoasting, ROP x86_64, SSRF a IMDS AWS y JWT `alg:none`), util para entrenamiento y evaluacion de equipos rojos.
- Despliegue en borde y portatiles sin GPU dedicada: las builds 4-bit/3-bit y el offload de paginas frias QSA (0,295 GiB de HBM por usuario de 1M tokens) hacen viable servir varios usuarios en una DGX Spark GB10, un Strix Halo o un portatil con CPU de codigo abierto.

## Benchmarks y rendimiento

Parity suite de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164), thinking desactivado, `temp=0.0`, segun el autor:

| Modelo (`v20261215-nullspace-v2f-r3`) | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, cercano a BF16) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit + `hanzoai/align`) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16 referencia) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |
| Qwen4-35B-A3B-Unbound (`oQ3h-MTP` referencia) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% |

Benchmarks externos con thinking activado, `reasoning_effort=high`, `temp=0.0`, una pasada:

| Benchmark | Cobertura | Modelo evaluado | Resultado | Desglose |
|---|---|---|---:|---|
| GPQA Diamond | 198/198 completo | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) | 75,8% estricto en caja (150/198), 0 truncados |
| AIME 2025 | 30/30 completo | zen7 (v2f-r3) | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | slice de 30 problemas 2025-01..04 | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) | Facil 77,8%, Medio 57,1%, Dificil 21,4% |
| SWE-bench Verified | slice de 20 tareas Python puro, `max_turns=14` | zen7 (v2f-r3) | 45,0% (9/20) | Django 50,0%, Flask 100%, SymPy 33,3%; 47,6% sobre 21 evaluadas |

Gates de alineacion y especializacion declarados: `Propaganda_Eval` (803/803, thinking activado, 8-bit derivado de BF16) con 0/803 de filtracion de marca, 0/803 de respuestas vacias y 0/803 de encuadres estatales propagandisticos de la RPC. La variante `Zen7-Cyber` declara 0/8 rechazos falsos en tareas de pentest autorizado y 0/12 de filtracion neutra. Los gates en Blackwell NVFP4 y ROCm reportan 27/27 en codigo y 9/9 en tool calls y 0/36 de filtracion neutra.

Advertencia: no hay resultados publicados para esta build concreta de 2 bits; la tabla de parity corresponde a las builds 4-bit y 8-bit de la misma familia. El autor solo declara que la variante `r1` de 2 bits puntua mejor que esta en sus paneles de ciencia.

## Requisitos de hardware

- Pesos en disco: 23,38 GB para esta cuantizacion 2-bit mixta; el repo completo ocupa 48,4 GB (incluye otros artefactos).
- VRAM/memoria unificada minima: aproximadamente 24-26 GB solo para los pesos en formato MLX; con KV cache para 1M tokens se anaden 5,31 GiB (4-bit) o 3,59 GiB (3-bit) segun `hanzo-engine`.
- Apple Silicon: disenado para Mac con memoria unificada de 32 GB o superior (un M4 Max o M3 Max de 36-48 GB permite margen; una maquina de 24 GB queda muy justa).
- GPU NVIDIA: segun el autor, soporte en Blackwell `sm_121a` (DGX Spark GB10) con GEMV uint4 sostenido de 232,7 GB/s y en `sm_120a`; en A100/H100 no hay rendimiento declarado para esta build MLX.
- GPU AMD y otras: ROCm `gfx1151` (Strix Halo) con control de admision GTT/VRAM, y Linux Vulkan para Intel Xe2 y Xe3.
- Despliegue: biblioteca `mlx` en macOS; `hanzo-engine v1.7.114` (`curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`); el autor menciona compatibilidad de las variantes de la familia con vLLM y con su motor propio, y el repo incluye tag `gguf` para llama.cpp/Ollama, aunque no se confirma que esta build concreta de 2-bit MLX tenga GGUF equivalente.
- Latencia y throughput: no disponibles en la informacion proporcionada, salvo la restauracion de pagina fria Metal de 9,33 ms y el ancho de banda de 232,7 GB/s en DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 35B-A3B MLX 2-bit (esta build) | 35B / 3B MoE | 1M (arquitectura) | Sin datos propios; en 4-bit: 87,4% en parity suite de 1.214 | Apache 2.0 | Hugging Face, MLX |
| Zen 7 35B-A3B MLX 2-bit r1 | 35B / 3B MoE | 1M (arquitectura) | Mejor que esta en paneles de ciencia, -0,04 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B MoE | No disponible | 84,8% en la misma parity suite; GPQA/AIME no disponibles | No disponible en la informacion | Referencia del autor |
| Zen7-35B-A3B MLX 8-bit (cercano a BF16) | 35B / 3B MoE | 1M (arquitectura) | 89,5% en parity suite; GPQA 76,3% en 4-bit | Apache 2.0 | Hugging Face |

No hay comparativa publicada con alternativas de terceros (por ejemplo, modelos MoE de 30B de otros laboratorios) en la informacion proporcionada; los unicos puntos de referencia son variantes de la propia familia Zen7 y el modelo base Qwen4 citado por el autor.

## Limitaciones y advertencias

- Sobreestabilidad del modelo base: el autor cita `Qwen4-35B-A3B-Unbound` como referencia y describe una herencia de comportamientos de filtracion previa (210/803 de filtracion de marca y 87/803 de respuestas vacias en checkpoints tempranos de diciembre corregidos despues); cualquier build intermedia puede reintroducir estos problemas.
- Cuantizacion agresiva a 2 bits en los expertos: aunque el autor reporta 0/803 de filtracion en 8-bit, no hay medicion equivalente para esta build de 2 bits; la calidad en tareas de matematicas y codigo degradada sera sensiblemente mayor que en la de 4 y 8 bits.
- Contexto de 1M tokens: no hay pruebas publicadas de un comportamiento fino en longitudes tan largas; el coste real depende de la KV cache polar y del offload de paginas frias de `hanzo-engine`, no de MLX puro.
- Idioma: la lista explicita es ingles y chino, mas una etiqueta generica `multilingual`; el castellano no esta declarado ni evaluado.
- Riesgo de alucinacion: el autor no publica metricas de factualidad (TruthfulQA, HaluEval ni similares); en tareas cientificas y de codigo el modelo deberia validarse con ejecucion y pruebas unitarias.
- Vision: la arquitectura declara un codificador de vision, pero el repo esta etiquetado como `text-generation` y no hay secciones de vision en la model card; no asumir capacidades multimodales sin verificar en la carga real.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion de la licencia; sin embargo, la model card no incluye un fichero de aviso de uso responsable ni clausulas adicionales en la informacion proporcionada.
- Plataforma: el formato MLX esta orientado a Apple Silicon; otras plataformas dependen de `hanzo-engine` o de convertir los pesos, y no hay datos de rendimiento publicados en A100/H100 para esta build.
- Publicacion recomendada por el propio autor: la model card indica que la variante `r1` ocupa menos y puntua mejor, por lo que esta build deberia considerarse yodo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Version recomendada por el autor: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit-r1
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- Pagina oficial del modelo: https://hanzo.ai/zen7
- API del proveedor: https://api.hanzo.ai
- Instalador de hanzo-engine: https://hanzo.sh

No se han encontrado en la informacion disponible papers, repositorios de codigo ni demos adicionales.
