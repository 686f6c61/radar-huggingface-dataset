# UnfitRuler/Looped-Qwen3.6-35B-A3B-MLX

## Resumen

Looped-Qwen3.6-35B-A3B-MLX, también llamado Looper, es un adaptador de profundidad recurrente (looped transformer) y un motor de inferencia optimizado para Apple Silicon que se monta sobre el modelo base congelado en 4 bits mlx-community/Qwen3.6-35B-A3B-4bit. Lo desarrolla el autor UnfitRuler y combina tres piezas: un adaptador de 68 MB que añade pases recurrentes sobre un núcleo de 16 capas, un decodificador especulativo por difusión de bloques DFlash2 de incoai, y una integración de primera clase con el agente de programación Pi.

El modelo base Qwen3.6-35B-A3B es un transformer híbrido de tipo qwen3_5_moe con 40 capas organizadas en 10 macrobloques de 4 capas (3 Gated DeltaNet más 1 Gated Full Attention), cada uno con un bloque MoE disperso de 256 expertos con top-8 más un experto compartido y unos 3B parámetros activos. El adaptador congela por completo los 256 expertos enrutados y solo entrena 17.846.784 parámetros en el núcleo recurrente y la coda.

La relevancia del proyecto es práctica: demuestra que un adaptador pequeño sobre un modelo congelado puede duplicar la tasa de acierto en tareas ejecutables (de 45,0% a 92,5% en su suite de 40 tareas) y reducir drásticamente los tokens de razonamiento, todo con un pico de memoria de unos 21,5 GB que cabe en Macs de 32 a 64 GB con Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido qwen3_5_moe (Gated DeltaNet + Gated Full Attention) con adaptador de profundidad recurrente (looped transformer) |
| Parámetros totales | 35B en el modelo base; adaptador de 17.846.784 parámetros entrenables (68 MB) |
| Parámetros activos | ~3B (MoE con 256 expertos, top-8 más 1 experto compartido) |
| Longitud de contexto | Hasta 256k con caché KV de 8 bits en las capas de atención completa |
| Tipos de cuantización | Base en 4 bits; caché KV de 8 bits opcional (o BF16 puro con --kv-bits 0); drafter DFlash2 en BF16 o 4 bits en vuelo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors) sobre base MLX en 4 bits; librería mlx |

## Arquitectura y entrenamiento

El modelo base consta de 40 capas físicas divididas en tres segmentos. El preludio (capas 0 a 11, tres macrobloques) se ejecuta una sola vez y permanece 100% congelado. El núcleo recurrente (capas 12 a 27, cuatro macrobloques, 16 capas) se ejecuta T veces, con T en {1, 2, 3, ...}, y es donde se concentra el entrenamiento: WorkspaceEntry condicionado por pase, CrossPassMixer, LoRA en el mezclador de secuencia, LoRA en el router MoE (mlp.gate) y LoRA en el experto compartido. La coda (capas 28 a 39, tres macrobloques) se ejecuta una vez, con LoRA de lectura de rango 16 en las capas 28 a 35 y adaptadores ResidualTapBridge de DFlash2 inicializados a cero en las capas de tap.

Todos los 256 expertos enrutados en 4 bits permanecen congelados. Las puertas inicializadas a cero garantizan identidad exacta en el paso 0 con el modelo base congelado para cualquier profundidad T mayor o igual que 1, de modo que el adaptador parte de un comportamiento equivalente al original y solo añade capacidad a medida que se entrena. El checkpoint publicado corresponde al paso 800. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque la evaluación se hizo sobre 40 tareas no vistas (16 HumanEval, 16 GSM8K y 8 escenarios de tool calling del agente Pi).

La innovación técnica principal es el cambio de profundidad en tiempo de ejecución: un mismo checkpoint cargado puede servirse en T=1 (40 capas), T=2 (56 capas), T=2+CD y T=3 (72 capas) por petición, sin recargar pesos. La decodificación especulativa DFlash2 por difusión de bloques acelera la generación con verificación sin pérdida en el modelo objetivo.

## Capacidades

- Generación de texto y razonamiento multi-paso con profundidad de cómputo ajustable por petición (T=1, T=2, T=3).
- Generación de código: 14 de 16 tareas HumanEval resueltas en T=2 y T=2+CD.
- Razonamiento matemático: 16 de 16 en GSM8K con T=3 y 15 de 16 con T=2.
- Tool calling y function calling, evaluado con 8 escenarios del agente de programación Pi (100% con T=2+CD).
- Integración nativa con el agente Pi mediante el lanzador looped-pi y perfiles t1, t2, t2-cd, t3, t3-cd y t2-off.
- Modo de razonamiento con etiquetas think, cuyo consumo de tokens se reduce de forma notable al aplicar el bucle.
- Decodificación especulativa DFlash2 con drafter en BF16 o 4 bits, con salidas sin pérdida garantizada por la verificación del objetivo.
- Caché de prefijo multirretorno en RAM y disco (DFlashPrefixCache) para conversaciones y tool calling.
- Contexto largo de hasta 256k con caché KV cuantizada a 8 bits.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación en local: el lanzador looped-pi arranca el motor y abre el agente Pi sobre T=2+CD, con un 100% de acierto en los 8 escenarios de tool calling evaluados y unos 21,5 GB de pico de memoria, lo que permite trabajar sin conexión en un Mac de 64 GB.
- Generación de código en pipelines de CI: servir el modelo con looper-serve en modo compatible con OpenAI y usar el identificador qwen36-35b-t2 para revisión de parches o generación de tests, aprovechando que HumanEval pasa de 1/16 a 14/16 frente al modelo base.
- Asistencia matemática y resolución de problemas: con T=3 se alcanza el 100% en GSM8K de la suite interna, adecuado para tutores o verificadores de cálculos paso a paso.
- Atención al cliente con contexto largo: la ventana de 256k con caché KV de 8 bits permite mantener historiales extensos y documentos de referencia en una sola sesión, con caché de prefijo para reutilizar el system prompt entre turnos.
- Servidor multiuso con un solo checkpoint: los identificadores qwen36-35b-t1, t2, t2-cd, t3 y sus variantes -off comparten los mismos pesos cargados, de modo que se puede enrutar cada petición a la profundidad adecuada según coste y precisión.
- Investigación sobre transformers recurrentes: el adaptador de 68 MB sobre un base congelado sirve como banco de pruebas reproducible para estudiar el efecto de la profundidad recurrente en razonamiento y código sin reentrenar 35B parámetros.
- Despliegue en estaciones de trabajo Apple Silicon: el motor MLX con captura de taps limitada a la ventana deslizante de 2.048 tokens y prefill troceado reduce el coste de arranque en equipos de 32 a 64 GB.

## Benchmarks y rendimiento

Resultados del autor en Apple M1 Max de 64 GB, con DFlash2 en todos los brazos, temperatura 0, max_tokens de 1536 en HumanEval y GSM8K y de 512 en Pi Tools, sobre 40 tareas no vistas:

| Brazo | HumanEval (16) | GSM8K (16) | Pi Tools (8) | Total (40) | RAM pico |
|---|---|---|---|---|---|
| Stock T=1 + DFlash2 | 1/16 (6,2%, 14 topes) | 11/16 (68,8%) | 6/8 (75,0%) | 18/40 (45,0%) | 21,37 GB |
| Looped T=2 + DFlash2 | 14/16 (87,5%) | 15/16 (93,8%) | 7/8 (87,5%) | 36/40 (90,0%) | 21,52 GB |
| Looped T=2+CD(0,25) + DFlash2 | 14/16 (87,5%) | 15/16 (93,8%) | 8/8 (100,0%) | 37/40 (92,5%) | 21,52 GB |
| Looped T=3 + DFlash2 | 13/16 (81,2%) | 16/16 (100%) | 7/8 (87,5%) | 36/40 (90,0%) | 21,69 GB |

El autor reporta además que el bucle reduce los tokens de razonamiento: en HumanEval la media baja de 1.481 a 517 con T=2, y en GSM8K de 1.115 a 166 con T=2+CD. La suite completa de 40 tareas se resuelve en 370,7 s con T=2+CD frente a 660,1 s con el modelo stock en T=1. Los resultados crudos están en benchmarks/bench_head_to_head.json del repositorio. No se han publicado resultados de MMLU ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 21,5 GB de pico con base en 4 bits, adaptador y DFlash2; el autor indica que funciona cómodamente en Macs de 32 a 64 GB.
- GPU recomendadas: Apple Silicon con MLX (validado en Apple M1 Max de 64 GB); no se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 32 GB o más; no se indica compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: motor MLX propio con looper-serve (API compatible con OpenAI) y el lanzador looped-pi; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la suite de 40 tareas tarda 370,7 s con T=2+CD frente a 660,1 s con el modelo stock; el repositorio incluye una extensión de métricas en vivo (looper-metrics.ts) para medir tokens por segundo, pero no se publican cifras absolutas de throughput.
- La caché de prefijo en disco se guarda en ~/.looper/prefix_cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.6-35B-A3B-MLX (T=2+CD) | 35B totales, ~3B activos, adaptador de 17,8M | 256k | 37/40 (92,5%) | Apache 2.0 | Hugging Face, MLX |
| Qwen3.6-35B-A3B-4bit (stock T=1) | 35B totales, ~3B activos | No disponible | 18/40 (45,0%) | Apache 2.0 (heredada) | Hugging Face, MLX |
| Qwen3.6-35B-A3B-DFlash2 (solo decodificador especulativo) | 35B totales, drafter de 1,05 GB en BF16 | No disponible | No evaluado de forma aislada en la información disponible | No disponible | Hugging Face |

No se dispone de comparación con otros modelos de la misma categoría fuera del ecosistema Qwen3.6 en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado y validado exclusivamente sobre el modelo base mlx-community/Qwen3.6-35B-A3B-4bit; no es portable a otros checkpoints sin reentrenamiento.
- La evaluación se limita a 40 tareas internas y a un único equipo (Apple M1 Max de 64 GB); no hay validación externa ni resultados en benchmarks estándar como MMLU.
- El motor depende de MLX y Apple Silicon; no hay soporte documentado para CUDA ni para GPUs NVIDIA.
- El checkpoint publicado corresponde al paso 800; no se documenta la curva de entrenamiento ni la estabilidad más allá de ese punto.
- Riesgo de alucinación inherente al modelo base; el bucle mejora la tasa de acierto en las tareas evaluadas, pero no elimina el problema.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter DFlash2 antes de producción.
- El modo T=3 aumenta el coste de cómputo y memoria (21,69 GB frente a 21,52 GB en T=2) y no mejora de forma monótona en todas las tareas (HumanEval baja de 14/16 a 13/16).
- La caché de prefijo en disco puede contener datos sensibles de conversaciones; debe gestionarse y purgarse en entornos compartidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnfitRuler/Looped-Qwen3.6-35B-A3B-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Decodificador especulativo DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
