# SergeyMelekhin/bob-s1-0.8b

## Resumen

`bob-s1-0.8b` es un modelo ligero de decisión multimodal y generación de embeddings de estado con estructura Matryoshka, desarrollado por SergeyMelekhin sobre el modelo base `Qwen/Qwen3.5-0.8B-Base` y el adaptador `jaredpalmer/kev-0.8b`. Está diseñado específicamente como componente de control del agente autónomo de programación e investigación Bob (repositorio `C-Pro/bob`), no como un modelo conversacional de propósito general. Su función es doble: producir embeddings multimodales (texto e imagen+texto) y resolver clasificaciones de cardinalidad variable sobre estados de un agente.

El modelo opera en una única pasada de prefijo causal y devuelve, de forma conjunta, embeddings L2-normalizados a 128, 256 o 384 dimensiones y varias decisiones aisladas mediante una `PointerHead` que puntúa conjuntos arbitrarios de candidatos `(option_id, description)`. Esta arquitectura de "inferencia conjunta en una pasada" reduce el coste de ejecutar múltiples clasificaciones sobre el mismo contexto, algo relevante en bucles de agente donde se toman decisiones repetidas (compactar contexto, detectar bucles, predecir resultado de trayectoria).

Con 752.393.024 parámetros reales en safetensors y un repositorio de 2,3 GB, se distribuye bajo licencia MIT y con cuantización GGUF. Su relevancia actual radica en el auge de los agentes autónomos que necesitan señales de control baratas y calibradas, en lugar de depender de un LLM grande para cada decisión de orquestación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen3.5, con DeltaNet/KV prefix cache cloning) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens de calibración; escalable hasta 262144 |
| Tipos de cuantizacion | GGUF (ficheros GGUF publicados); checkpoint principal en FP32 para `W_emb` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (`model.pt`), GGUF |
| Modelo base | Qwen/Qwen3.5-0.8B-Base |
| Adaptador base | jaredpalmer/kev-0.8b |
| Dimensiones de embedding | 128, 256, 384 (Matryoshka) |
| Tamano del repositorio | 2,3 GB |
| Checkpoint entrenado | `model.pt` (~45 MiB, LoRA deltas + `W_emb` FP32 + `PointerHead`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B-Base` con un adaptador sobre `jaredpalmer/kev-0.8b` y añade dos cabeceras entrenadas: una matriz `W_emb` en FP32 para embeddings multimodales Matryoshka y una `PointerHead` para clasificación de cardinalidad variable. La `PointerHead` puntúa conjuntos arbitrarios de opciones `(option_id, description)` mediante clonación aislada de la caché de prefijo DeltaNet/KV, lo que permite evaluar varias decisiones independientes sobre un mismo prefijo compartido sin recalcular la codificación.

El entrenamiento se organiza en torno a perfiles de calibración a 4096 tokens (`calibration_profiles.json`), con tareas calibradas específicas: `compaction` (mediante `calibrated_affine`), `outcome_prefix` (predicción de resultado de trayectoria) y `loop_guard` (clasificación de tres clases con `calibrated_temperature` y un umbral `p_stall` ajustado a un 5 % de FPR sobre `train_calibration`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación técnica principal es la inferencia conjunta en una sola pasada: un único encode de prefijo produce tanto el embedding como múltiples decisiones aisladas, con calibración elástica del contexto desde 4096 hasta 262144 tokens.

## Capacidades

- Generación de embeddings de texto con dimensiones seleccionables (128, 256, 384), L2-normalizados de forma independiente.
- Generación de embeddings multimodales a partir de texto más imagen (PIL.Image, ruta de fichero o URI `data:image/...`).
- Clasificación de cardinalidad variable mediante `PointerHead` sobre conjuntos arbitrarios de opciones con descripción.
- Tareas de clasificación calibradas integradas: `compaction`, `outcome_prefix` y `loop_guard` (tres clases).
- Clasificación zero-shot personalizada con pregunta y opciones definidas por el usuario, en modalidad texto o multimodal.
- Inferencia conjunta de embedding y múltiples decisiones en una sola pasada (`classify_and_embed`).
- Servidor HTTP compatible con OpenAI (`/v1/embeddings`, `/v1/chat/completions`, `/healthz`) mediante `bob-s1-sidecar`.
- Soporte de protocolo estructurado `bob-s1.decision.v1` con salida JSON.
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas ni tool calling en el sentido habitual; el modelo está orientado a extracción de características y decisión.

## Casos de uso

- Control de compactación de contexto en agentes: el modelo evalúa el estado de la trayectoria con la tarea `compaction` y decide si conviene compactar el historial, usando la calibración `cal_v3_jev114_4k` a 4096 tokens.
- Detección de bucles en agentes autónomos: la tarea `loop_guard` clasifica en tres clases y expone `p_stall` con umbral calibrado a 5 % de FPR (0,6562), permitiendo abortar o redirigir trayectorias estancadas.
- Predicción de resultado de trayectoria: `outcome_prefix` estima el desenlace de una secuencia de iteraciones, útil para priorizar o descartar ramas de un agente de investigación.
- Enrutado de acciones en pipelines de CI/CD: con clasificación zero-shot personalizada, el modelo puede mapear un log de fallo a la acción de reparación más probable (por ejemplo, corregir sintaxis frente a ejecutar la suite completa).
- Indexación y búsqueda semántica de estados de agente: los embeddings Matryoshka a 128/256/384 dimensiones permiten almacenar y recuperar estados de trayectoria con coste de almacenamiento ajustable.
- Análisis multimodal de capturas de terminal: el embedding imagen+texto permite asociar capturas de salida de build con estados textuales para búsqueda o clasificación.
- Servicio local de embeddings y decisiones: el sidecar compatible con OpenAI permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI, sin cambiar el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint entrenado `model.pt` ocupa unos 45 MiB, pero requiere cargar el modelo base Qwen3.5-0.8B y el adaptador `kev-0.8b`; con 752 millones de parámetros, la inferencia en FP16 ronda los 1,5 GB y en cuantización de 8 bits alrededor de 0,8 GB (estimación a partir del recuento de parámetros, no confirmada en la información).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería ser suficiente para el modelo base.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamaño del modelo base.
- Opciones de despliegue: librería `bob-s1` (PyPI) con PyTorch CPU/CUDA/ROCm, y `bob-s1-sidecar` como servidor HTTP compatible con OpenAI. Se publican ficheros GGUF, lo que abre la puerta a llama.cpp u otros runners GGUF, aunque la información no detalla su uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, se compara con su modelo base y con alternativas genéricas de embeddings, sin cifras de benchmark.

| Modelo | Parametros | Contexto | Tipo | Licencia |
|---|---|---|---|---|
| bob-s1-0.8b | 752 M | 4096 calibrado, hasta 262144 | Embeddings + clasificación de estado | MIT |
| Qwen/Qwen3.5-0.8B-Base | ~0,8 B | no disponible | LLM causal base | no disponible |
| jaredpalmer/kev-0.8b | no disponible | no disponible | Adaptador base | no disponible |

## Limitaciones y advertencias

- El modelo está diseñado como componente de control del agente Bob, no como LLM conversacional; su uso fuera de ese contexto (generación de texto libre, razonamiento general) no está documentado ni garantizado.
- Los umbrales de calibración (`p_stall` a 5 % de FPR, perfiles a 4096 tokens) están ajustados a ese contexto; usarlos fuera de él puede degradar la fiabilidad de las decisiones.
- La ventana de calibración es de 4096 tokens; el escalado hasta 262144 es elástico y no está calibrado, por lo que la calidad de las decisiones en contextos largos no está garantizada.
- Riesgo de alucinación en clasificación zero-shot con opciones mal definidas o estados ambiguos; la `PointerHead` puntúa candidatos, pero la calidad depende de las descripciones proporcionadas.
- No se documentan sesgos conocidos ni cobertura de idiomas; la ficha indica "no disponible" en idiomas soportados.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las licencias del modelo base Qwen3.5-0.8B-Base y del adaptador `kev-0.8b`, que pueden imponer condiciones adicionales.
- El repositorio incluye un `model.pt` pequeño (45 MiB) que requiere descargar el modelo base y el adaptador fijados; la verificación SHA-256 del checkpoint está integrada en la carga.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/SergeyMelekhin/bob-s1-0.8b
- Repositorio Bob: https://github.com/C-Pro/bob
- README del servicio bob_s1: https://github.com/C-Pro/bob/tree/main/services/bob_s1#readme
- Paquete PyPI: https://pypi.org/project/bob-s1/
- Modelo base Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Adaptador kev-0.8b: https://huggingface.co/jaredpalmer/kev-0.8b
