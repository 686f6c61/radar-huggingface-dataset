# purplejedi/chromagpt-baseline-d16-l2

## Resumen

ChromaGPT (variante `d16_l2`) es un modelo de lenguaje causal extremadamente pequeno, con solo 10.816 parametros entrenables, desarrollado por el usuario purplejedi (repositorio fuente de sriramrathinavelu) como herramienta de investigacion en interpretabilidad mecanistica. No es un modelo de proposito general: es un "microscopio" disenado para estudiar como un transformer aprende geometria de color a partir de secuencias de tokens discretos de color. El modelo recibe unicamente identificadores enteros opacos (0..255) que representan colores de una paleta fija de 256 tonos cuantizados en espacio OKLab, y predice el siguiente color de una trayectoria geometrica (lineal, curva de Bezier o ciclica).

La arquitectura es un decoder causal estilo GPT-2 con pre-LayerNorm, GELU exacta y embeddings de token y de salida atados (tied). Tiene una ventana de contexto de solo 8 tokens, `d_model=16`, 2 capas y 4 cabezas de atencion. Se entreno desde cero en PyTorch sobre una Tesla T4 con un dataset sintetico de 10.000 trayectorias de entrenamiento, 1.000 de validacion y 1.000 de test, disjuntas por trayectoria y sin solapamiento de prefijos. Los pesos se exportaron a formato nativo de Hugging Face (`GPT2LMHeadModel` con `safetensors`), verificado con paridad numerica de logits (`max_abs_logit_diff = 4.77e-06`).

Su relevancia no esta en el rendimiento como generador de texto, sino en que ofrece un caso controlado y reproducible para estudiar embeddings, atencion causal, activaciones Q/K/V y capas del residual stream en un modelo minimo. Incluye snapshots de embeddings por epoca, la paleta determinista y el checkpoint original instrumentado, lo que facilita experimentos de interpretabilidad con trazabilidad completa (semilla 42, SHA de dataset y paleta, run de Weights & Biases).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal estilo GPT-2, pre-LayerNorm, GELU exacta, embeddings atados |
| Parametros totales | 10.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8 tokens |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el vocabulario es de colores hex, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), checkpoint PyTorch (`best_checkpoint.pt`), snapshots de embeddings (`embedding_snapshots.pt`) |

Configuracion detallada: `vocab_size=256`, `context_length=8`, `d_model=16`, `n_layers=2`, `n_heads=4`, `d_ff=64`, `tie_weights=True`.

## Arquitectura y entrenamiento

El modelo es un decoder causal de 2 capas con pre-LayerNorm, activacion GELU exacta y pesos de embedding de token y de cabeza LM atados. El vocabulario es de 256 tokens `WordLevel` en formato `#RRGGBB` (insensible a mayusculas, separados por espacios), respaldado por una paleta fija de 256 colores cuantizados en OKLab mediante inicializacion determinista de puntos mas lejanos y relajacion k-means de Lloyd (`oklab_256_v1`, SHA-256 `d230c189...`). El modelo nunca ve coordenadas RGB ni OKLab, solo IDs enteros, lo que permite estudiar como emerge la geometria de color en el espacio de embeddings.

El entrenamiento se realizo desde cero en PyTorch sobre una Tesla T4, con semilla 42, sobre el dataset `trajectories_v1` (SHA-256 `fd09fbad...`): 10.000 trayectorias de entrenamiento, 1.000 de validacion y 1.000 de test, disjuntas por trayectoria y con cero solapamiento de prefijos. Las trayectorias son de tres familias: lineales, curvas de Bezier y ciclicas. La mejor epoca fue la 59, con perdida de validacion 2,2508 (perplejidad 9,50) y perdida de test 2,2931 (perplejidad 9,91). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la innovacion principal es el propio diseno del entorno controlado y la exportacion con paridad numerica verificada.

## Capacidades

- Prediccion del siguiente color en secuencias de hasta 8 tokens de color de la paleta fija de 256 tonos.
- Modelado de trayectorias de color en espacio OKLab: lineales, curvas de Bezier y ciclicas.
- Generacion de secuencias de color token a token con `GPT2LMHeadModel` nativo de Hugging Face.
- Inspeccion mecanistica instrumentada mediante `model.inspect()` sobre el checkpoint original de PyTorch (embeddings, atencion, Q/K/V, residual stream).
- Analisis de la evolucion de embeddings a lo largo del entrenamiento gracias a los snapshots por epoca (0, 1, 3, 5, 10, 20, 40, 59, 60).
- Cuantizacion de coordenadas RGB continuas al color mas cercano de la paleta en OKLab mediante `palette_256_oklab_256_v1.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo permite estudiar como un transformer minimo desarrolla geometria de color en sus embeddings y capas, con trazabilidad completa de dataset, semilla y paleta.
- Analisis de atencion causal: con solo 2 capas y 4 cabezas, se pueden inspeccionar patrones de atencion Q/K/V sin la complejidad de modelos grandes, usando el checkpoint instrumentado.
- Estudio de la evolucion de representaciones: los snapshots de embeddings por epoca permiten medir como se reorganiza el espacio de color durante el entrenamiento (epocas 0 a 60).
- Benchmark educativo de transformers: sirve como caso base reproducible para ensenar arquitectura GPT-2, tokenizacion y entrenamiento desde cero en un entorno de bajo coste (entrenado en una T4).
- Validacion de pipelines de exportacion: el modelo demuestra un flujo completo de exportacion a `GPT2LMHeadModel` con paridad numerica de logits verificada, util como test de integracion de herramientas de conversion.
- Pruebas de cuantizacion perceptual: la paleta OKLab y la metrica de error perceptual (Delta E) permiten evaluar tecnicas de cuantizacion de color en un contexto controlado.
- Reproduccion de experimentos: la semilla fija, los SHA de dataset y paleta y el run de W&B permiten replicar exactamente los resultados de la model card.

## Benchmarks y rendimiento

Resultados en el split de test reservado (N=1.000), segun la model card:

| Metrica | ChromaGPT (d16_l2_h4) | Extrapolacion lineal RGB 3-pt (usa RGB) | P(x8\|x7) empirica ultimo token |
|---|---:|---:|---:|
| Mejor epoca | 59 | — | — |
| Perdida / perplejidad validacion | 2,2508 / 9,50 | — | — |
| Perdida / perplejidad test | 2,2931 / 9,91 | — | — |
| Precision Top-1 siguiente color | 0,318 | 0,290 | 0,200 |
| Precision Top-5 siguiente color | 0,798 | 0,709 | 0,580 |
| Error L2 en RGB | 0,1286 | 0,1414 | 0,1711 |
| Delta E perceptual OKLab | 0,0529 | 0,0586 | 0,0752 |

Desglose por familia de trayectoria en test:

| Familia | Top-1 | Top-5 | Error L2 RGB | Delta E OKLab |
|---|---:|---:|---:|---:|
| `linear` | 0,386 | 0,886 | 0,1100 | 0,0449 |
| `curved` | 0,294 | 0,835 | 0,1262 | 0,0520 |
| `cyclic` | 0,273 | 0,673 | 0,1496 | 0,0618 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (10.816 parametros en `safetensors`); el repositorio ocupa 0,0 GB. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquiera; el modelo se entreno en una Tesla T4 y la inferencia es trivial en RTX 4090, A100, H100 o GPUs integradas.
- Cabe en cualquier GPU consumer e incluso en CPU sin problemas de memoria.
- Opciones de despliegue: `transformers` (nativo), text-generation-inference y endpoints compatibles segun los tags del repo; llama.cpp, Ollama o vLLM no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, la latencia sera despreciable en cualquier hardware moderno.

## Comparativa con modelos similares

No se dispone de modelos comparables de la misma categoria (transformers minimos entrenados desde cero para interpretabilidad de color) en la informacion proporcionada. La model card incluye dos lineas base internas (extrapolacion lineal RGB de 3 puntos y frecuencia empirica del ultimo token) que se recogen en la tabla de benchmarks, pero no constituyen modelos de lenguaje comparables. Para el resto de alternativas: no disponible.

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera lenguaje natural, no responde preguntas ni procesa texto convencional; su vocabulario es exclusivamente de 256 colores hex.
- Ventana de contexto de solo 8 tokens, insuficiente para cualquier tarea de contexto largo.
- Precision Top-1 de 0,318 en test: el modelo falla en dos de cada tres predicciones de siguiente color, con peor rendimiento en trayectorias ciclicas (0,273).
- Riesgo de alucinacion en el sentido de que puede predecir colores fuera de la trayectoria real; la perplejidad de test (9,91) refleja incertidumbre considerable.
- Sesgos potenciales derivados del dataset sintetico: solo tres familias de trayectorias (lineal, curva, ciclica) y una paleta fija de 256 colores; no generaliza a otras distribuciones de color ni a trayectorias no vistas.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no esta pensado para produccion; su valor es exclusivamente de investigacion.
- La fecha de creacion indicada en el repo (2026-11-27) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos.
- No se documentan tipos de cuantizacion ni soporte multilingue; no asumir compatibilidad con pipelines de cuantizacion estandar sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/purplejedi/chromagpt-baseline-d16-l2
- Repositorio fuente: https://github.com/sriramrathinavelu/ChromaGPT
- Run de Weights & Biases: https://wandb.ai/chillyskywalker/chromagpt/runs/4cif8pf3
- Notebook de entrenamiento: `notebooks/02_training.ipynb` (en el repositorio fuente)
