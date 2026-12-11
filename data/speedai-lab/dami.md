# SpeedAI-Lab/DAMI

## Resumen

DAMI (Dual-Axis Memory Initialization) es un conjunto de 15 checkpoints de investigación publicados por SpeedAI-Lab para estudiar cómo la inicialización de la memoria de estado en arquitecturas de atención lineal condicionada por compuertas (gated linear attention) afecta a la recuperación de información en contextos largos. No es un modelo único orientado a producción, sino una matriz experimental: cinco arquitecturas (GDN, KDA, GDN2, Mamba-2 y RWKV-7) combinadas con tres condiciones de inicialización (Random, PoST y DAMI), lo que permite aislar el efecto de la propuesta frente a las líneas base.

La contribución central es un esquema de inicialización que reparte escalas temporales de memoria entre cabezas y respuestas de entrada entre capas, en lugar de inicializar el estado recurrente de forma uniforme o aleatoria. Cada checkpoint ronda los 100 millones de parámetros y se ha entrenado con aproximadamente 5.000 millones de tokens y una ventana de entrenamiento de 4096 tokens, lo que sitúa estos modelos en la categoría de pequeños modelos de investigación para contextos largos.

El interés actual reside en que las arquitecturas de atención lineal y los modelos de estado (SSM e híbridos) se postulan como alternativa eficiente a la atención cuadrática para contextos extensos, y DAMI cuantifica cuánto de su rendimiento en recuperación depende de un detalle de inicialización a menudo ignorado. Los resultados en RULER muestran mejoras notables frente a las inicializaciones de referencia en las cinco arquitecturas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco arquitecturas de atención lineal / SSM: GDN, KDA, GDN2, Mamba-2 y RWKV-7 (con inicialización DAMI, PoST o Random) |
| Parametros totales | Aproximadamente 100M por checkpoint (15 checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento con 4096 tokens; evaluación en RULER sobre 11 configuraciones de tarea/longitud |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), junto con config.json, generation_config.json, tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

El repositorio agrupa cinco familias de arquitecturas recurrentes y de atención lineal: GDN (Gated DeltaNet), KDA (Kimi-Linear Delta Attention), GDN2 (Gated DeltaNet-2), Mamba-2 y RWKV-7. Sobre cada una se aplican tres condiciones de inicialización del estado de memoria: aleatoria (Random), PoST y DAMI. La propuesta DAMI asigna escalas temporales de memoria diferenciadas por cabeza y respuestas de entrada diferenciadas por capa, de modo que la memoria recurrente no arranca con una configuración homogénea. Cada checkpoint se entrena con aproximadamente 5.000 millones de tokens y un contexto de 4096 tokens.

El trabajo se apoya en las implementaciones de FLA (flash-linear-attention), RWKV-LM, GatedDeltaNet, GatedDeltaNet-2, Kimi-Linear y Mamba, y utiliza Transformers y FLAME como infraestructura de entrenamiento. La evaluación se realiza con RULER sobre 5.500 muestras fijas repartidas en 11 configuraciones de tarea y longitud, con decodificación greedy y hasta 128 tokens nuevos; la puntuación usa contención de respuesta insensible a mayúsculas y promedia las 11 configuraciones con el mismo peso. No se documentan en la información disponible detalles sobre RLHF, DPO u otras fases de alineación.

## Capacidades

- Generación de texto autoregresiva en inglés mediante la librería Transformers.
- Recuperación de información en contextos largos (long-context retrieval), evaluada específicamente con RULER.
- Proporciona cinco arquitecturas alternativas bajo una misma interfaz de carga, lo que facilita experimentos comparativos controlados.
- Tres condiciones de inicialización por arquitectura para análisis de ablación.
- Compatibilidad con endpoints según las etiquetas del repositorio (endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Multilingüismo: únicamente inglés declarado.

## Casos de uso

- Investigación sobre inicialización de estado recurrente: comparar los checkpoints Random, PoST y DAMI de una misma arquitectura para medir el impacto aislado del esquema de inicialización en la recuperación de contexto largo.
- Estudio comparativo de arquitecturas de atención lineal y SSM: usar los 15 checkpoints con el mismo dataset RULER para contrastar GDN, KDA, GDN2, Mamba-2 y RWKV-7 bajo condiciones idénticas de entrenamiento y evaluación.
- Reproducción de resultados académicos: el repositorio incluye 5.500 muestras fijas y 82.500 predicciones originales, lo que permite replicar las cifras del artículo con el script `evaluate_ruler.py`.
- Desarrollo de técnicas de contextos largos en modelos pequeños: servir como banco de pruebas de bajo coste (unos 100M de parámetros por checkpoint) antes de escalar una idea a modelos mayores.
- Evaluación de infraestructura de inferencia para arquitecturas no transformer: probar el camino de carga específico de FLA y RWKV que incluye el evaluador en pipelines propios.
- Docencia y formación: ilustrar de forma práctica las diferencias entre atención lineal, SSM y arquitecturas híbridas con checkpoints ejecutables en hardware modesto.
- Base para experimentos de ajuste fino: partir de un checkpoint DAMI de 100M y adaptarlo a una tarea de recuperación documental concreta en inglés.

## Benchmarks y rendimiento

Precisión media (%) en RULER según el artículo, promediando las 11 configuraciones de tarea y longitud:

| Arquitectura | Random | PoST | DAMI |
|---|---:|---:|---:|
| GDN | 30,42 | 33,49 | 44,36 |
| KDA | 26,38 | 33,67 | 43,09 |
| GDN2 | 30,27 | 33,47 | 43,71 |
| Mamba-2 | 9,95 | 13,73 | 24,42 |
| RWKV-7 | 23,87 | 20,69 | 29,16 |

La mayor ganancia absoluta frente a Random se da en GDN (+13,94 puntos) y en KDA (+16,71 puntos). En Mamba-2 y RWKV-7 la mejora es menor en términos absolutos, aunque proporcionalmente relevante. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento o código.

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 100M de parámetros, los pesos en fp32 ocupan unos 0,4 GB; en fp16/bf16, unos 0,2 GB. El estado recurrente y las activaciones añaden consumo adicional no cuantificado en la información disponible.
- GPU recomendadas: cualquier GPU con CUDA es suficiente por tamaño; el cuello de botella real es la compatibilidad de las implementaciones FLA y RWKV, por lo que se recomienda el entorno Linux/WSL con CUDA indicado por los autores.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, entre otras) por el reducido número de parámetros.
- Opciones de despliegue: Transformers con el camino de carga específico incluido en el repositorio de código; el evaluador oficial (`evaluate_ruler.py`) incorpora las adaptaciones de FLA y RWKV necesarias. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La comparación más directa es interna al propio repositorio, ya que las tres condiciones de inicialización comparten arquitectura, datos y presupuesto de entrenamiento:

| Modelo | Parametros | Contexto de entrenamiento | RULER medio | Licencia |
|---|---|---:|---:|---|
| GDN + DAMI | ~100M | 4096 | 44,36 | MIT |
| KDA + DAMI | ~100M | 4096 | 43,09 | MIT |
| GDN2 + DAMI | ~100M | 4096 | 43,71 | MIT |
| Mamba-2 + DAMI | ~100M | 4096 | 24,42 | MIT |
| RWKV-7 + DAMI | ~100M | 4096 | 29,16 | MIT |
| GDN + PoST (referencia) | ~100M | 4096 | 33,49 | MIT |
| GDN + Random (referencia) | ~100M | 4096 | 30,42 | MIT |

No se dispone en la información proporcionada de comparaciones con modelos públicos de propósito general del mismo tamaño (por ejemplo, familias de 100M parámetros de uso común), por lo que esa comparación se considera no disponible.

## Limitaciones y advertencias

- Modelos de investigación: no están ajustados con RLHF ni orientados a uso conversacional; su rendimiento en tareas abiertas fuera de RULER no está documentado.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Ventana de entrenamiento de 4096 tokens: la evaluación en longitudes mayores de RULER mide generalización extrínseca, no entrenamiento nativo a esas longitudes.
- Riesgo de alucinación y de respuestas incorrectas en recuperación: las precisiones medias en RULER oscilan entre el 24% y el 44%, lejos de un uso fiable en producción sin verificación.
- Requieren el camino de carga específico del repositorio de código (adaptaciones FLA y RWKV); la carga genérica con Transformers puede no funcionar correctamente.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación en dominios reales desaconseja desplegarlos en producción sin una validación propia.
- El repositorio indica que el acceso requiere autenticación mientras permanezca privado; conviene verificar la disponibilidad pública antes de planificar una integración.
- No se documentan sesgos específicos ni auditorías de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpeedAI-Lab/DAMI
- Artículo (arXiv): https://arxiv.org/abs/2610.41994
- Página del proyecto: https://speedai.com/research/dami
- Repositorio de código: https://github.com/SpeedAI-Lab/DAMI
- Código, datos de evaluación y scripts (CNB): https://cnb.cool/speed-ai/research/DAMI
- Aviso de datos de RULER: https://github.com/SpeedAI-Lab/DAMI/blob/main/data/ruler/NOTICE.md
- FLA (flash-linear-attention): https://github.com/fla-org/flash-linear-attention
- FLAME: https://github.com/fla-org/flame
- RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- GatedDeltaNet: https://github.com/NVlabs/GatedDeltaNet
- GatedDeltaNet-2: https://github.com/NVlabs/GatedDeltaNet-2
- Kimi-Linear: https://github.com/MoonshotAI/Kimi-Linear
- Mamba: https://github.com/state-spaces/mamba
- RULER: https://github.com/NVIDIA/RULER
