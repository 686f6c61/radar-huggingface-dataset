# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Xylolabs/Qwen3-8B-Base-Tensix-BFP8 es una cuantización en formato block floating point (BFP8, tambien etiquetada como `bfloat8_b`) del modelo Qwen3-8B-Base, empaquetada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (generación Blackhole). No es un modelo nuevo: es una redistribución de pesos optimizada para el hardware de Tenstorrent, con pesos de atención y MLP en `bfloat8_b` y el resto de las capas en BF16, junto con una variante paralela BFP4 (`bfloat4_b`).

El modelo base, Qwen/Qwen3-8B-Base, es un transformer causal denso de 8,2 mil millones de parámetros totales (6,95 mil millones sin embeddings), 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor, y una ventana de contexto de 32.768 tokens. Se entrenó sobre 36 billones de tokens en 119 idiomas y está disponible bajo licencia Apache 2.0.

Es relevante porque permite ejecutar un modelo de 8B en hardware Tenstorrent con una degradación medida de calidad muy baja (KL media de 0,00161 para BFP8 en 8.184 posiciones de texto en inglés y coreano), con throughputs de hasta 117 tokens/s en prefill de 128 tokens y hasta 5.619 tokens/s de prefill en configuraciones de 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA |
| Parametros totales | 8,2 mil millones (6,95 mil millones sin embeddings) |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Block floating point `bfloat8_b` y `bfloat4_b` (incluida en el repo); el resto de capas en BF16 |
| Idiomas soportados | No disponible en la ficha de la cuantizacion; el modelo base fue preentrenado en 119 idiomas (el fichero de benchmark cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado en carpetas `bfp8-packed/` y `bfp4-packed/`) |
| Capas | 36 |
| Cabezas de atencion | 32 Q / 8 KV (GQA) |
| Tamano del repositorio | 13,8 GB |
| Carpeta bfp8-packed | 9,877 GB empaquetados |
| Carpeta bfp4-packed | 6,404 GB empaquetados |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal denso de Qwen3 (36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor). Sobre esta base, Xylolabs cuantiza las capas de atención y MLP en `bfloat8_b` (block floating point de 8 bits) y en una variante alternativa `bfloat4_b`, manteniendo el resto del modelo en BF16. La cuantización usa el pipeline tensix-bfp-gptq y empaqueta los pesos para el formato tensix del runtime (tt-metal/ttnn/tt-forge). Los pesos se descomprimen a BF16 con `tensix_bfp.packed unpack` antes de ejecutarse.

El modelo base Qwen3-8B-Base fue preentrenado en tres etapas sobre 36 billones de tokens y 119 idiomas: la primera fase cubre modelado lingüístico y conocimiento general; la segunda refuerza razonamiento (STEM, código, lógica) y la tercera extiende la longitud de secuencia hasta 32.768 tokens. Introduce qk layernorm para estabilidad. No se indica RLHF ni DPO porque la versión publicada es base. La degradación por cuantización se reporta como KL media de 0,00161 (BFP8) y 0,04163 (BFP4) en 8.184 posiciones de texto inglés y coreano.

## Capacidades

- Generación de texto autoregresiva (modelo base, sin fine-tuning de instrucciones).
- Razonamiento general, matemáticas y código propios de un modelo preentrenado (rendimiento sin datos de benchmark disponibles en la ficha).
- Capacidad multilingüe heredada del modelo base (preentrenado en 119 idiomas; la evaluación de la cuantización solo abarca inglés y coreano).
- Ejecución en hardware Tenstorrent Blackhole mediante `tensix-runner` (requiere `tensix_bfp` para descomprimir).
- Greedy decoding validado: coincide con Transformers en 32/32 tokens con PCC mínimo de capa de 0,999956 en los experimentos reportados.
- No soporta tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent Blackhole (TT-QuietBox 2): uso principal del modelo, con ejecución de prefill y decode usando `tensix-runner`, apropiado por su empaquetado específico Tensix.
- Evaluación de cuantización BFP8 sobre hardware propio: servir como caso de referencia para medir la degradación (KL ~0,0016) frente a BF16 usando el patrón de decodificación greedy 32/32 coincidente.
- Generación de texto en producción con ventana de 32.768 tokens: el modelo base permite tareas de completado y resumen de documentos largos; la cuantización reduce huella de memoria a 9,877 GB empaquetados.
- Prototipos de investigación en modelos base: aprovechar Qwen3-8B-Base para fine-tuning posterior sobre idiomas y dominios concretos (código, STEM, multilingüe).
- Despliegue en clústeres con topología de 2 y 4 chips: la variante BFP8 alcanza 5.063 y 5.619 tokens/s de prefill pp512 respectivamente, útil en escenarios batch de alto throughput.
- Benchmarking de operaciones ttnn / tt-forge: el modelo sirve como caso de prueba end-to-end de kernels de atención, MLP y réplicas tensor-parallel en FABRIC_1D_RING.

## Benchmarks y rendimiento

El autor reporta las siguientes métricas de calidad y rendimiento (Blackhole p300c, 180 W TDP, stock clocks, batch 1, traced decode, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.960,52 | 75,26 | 64,97 | 81,09 | 83,9 | 1,034 |
| `bfp4-packed/` | 2 | 4.742,52 | 106,51 | 89,02 | 117,57 | 141,9 | 1,207 |
| `bfp4-packed/` | 4 | 5.598,44 | 102,73 | 89,45 | 116,89 | 226,4 | 1,937 |
| `bfp8-packed/` | 1 | 3.303,14 | 50,73 | 45,23 | 53,71 | 87,4 | 1,628 |
| `bfp8-packed/` | 2 | 5.063,12 | 87,17 | 77,55 | 91,16 | 156,4 | 1,715 |
| `bfp8-packed/` | 4 | 5.619,20 | 95,39 | 86,39 | 103,49 | 246,0 | 2,377 |

La métrica de calidad de la cuantización es KL media sobre 8.184 posiciones de texto inglés y coreano: 0,00161 para BFP8 y 0,04163 para BFP4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El modelo está empaquetado específicamente para aceleradores Tenstorrent Tensix (Blackhole). No está pensado para GPUs NVIDIA.
- Tamaño en disco empaquetado: 9,877 GB (BFP8) y 6,404 GB (BFP4); tras desempaquetar a BF16 el consumo será mayor.
- El autor ha validado configuraciones de 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2).
- Consumo medido: 83,9–246,0 W según carpeta y número de chips.
- Despliegue con `tensix-runner` v0.2.0 o superior; la descompresión se hace con `tensix_bfp.packed unpack` (tensix-bfp-gptq).
- Throughput máximo observado: 5.619 tokens/s (pp512, BFP8, 4 chips) y 117,57 tokens/s (estado estable, BFP4, 2 chips).
- Latencia de decode: 50,73–106,51 tokens/s a 128 tokens (d0) y 45,23–89,45 tokens/s a 4096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tensix-BFP8 (este) | 8,2B | 32.768 | Apache 2.0 | HF, ejecutable en Tenstorrent | Cuantización BFP8 para Tensix, pesos empaquetados |
| Xylolabs/Qwen3-8B-Base-Tensix-BFP4 | 8,2B | 32.768 | Apache 2.0 | HF, ejecutable en Tenstorrent | Variante BFP4; 6,404 GB, KL 0,04163 |
| Qwen/Qwen3-8B-Base | 8,2B | 32.768 | Apache 2.0 | HF, Transformer estándar | Versión original sin cuantizar |
| Qwen3-8B (instruct) | 8,2B | 32.768 | Apache 2.0 | HF | Modelo con post-entrenamiento de instrucciones, no directamente comparable |

## Limitaciones y advertencias

- Modelo base preentrenado: no está ajustado a instrucciones, por lo que la salida no sigue un formato conversacional ni de chat.
- La cuantización BFP8 introduce una degradación medida de KL media 0,00161 sobre texto; en aplicaciones sensibles a precisión habría que validar con benchmarks propios.
- Dependencia dura del runtime de Tenstorrent (`tensix-runner`, `tensix_bfp`, ttnn 0.83.0); no es un checkpoint portable de `transformers` sin pasar por la descompresión.
- Los datos de idiomas no están confirmados en la ficha de la variante cuantizada; los resultados de benchmark solo cubren inglés y coreano.
- La variante BFP4 empeora la KL a 0,04163 y puede ser insuficiente para tareas sensibles.
- Licencia Apache 2.0 heredada del base; el proyecto Xylolabs es comunitario y no está respaldado por Tenstorrent Inc.
- Riesgo habitual de alucinación propio de modelos base del orden de 8B.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Referencia arxiv: arxiv:2505.09388
