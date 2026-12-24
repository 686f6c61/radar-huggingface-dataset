# Thox-ai/ThoxLFM3-Vision-2B

## Resumen

ThoxLFM3-Vision-2B es una especialización mediante LoRA del modelo vision-language LiquidAI/LFM3-VL-2B, desarrollada por Thox-ai (THOX). El modelo combina un language model de la familia LFM3 con un vision encoder y un proyector multimodal, sumando 1,92B de parámetros en total, y está orientado a despliegue en el borde (edge) con capacidad de entrada de imagen y vídeo. Su contexto es de 128K en el modelo base upstream, aunque en los dispositivos de THOX (ThoxMini) se limita a 32K.

El modelo se publica en estado PRE-RELEASE: no existen pesos promovidos definitivamente y el repositorio sirve el build `completion-v1` (el mejor de tres ejecuciones de adaptadores) como GGUF Q4_K_M junto a su proyector de visión en F16. La especialización de THOX fue entrenada sobre un conjunto privado de 109 filas imagen+texto sobre 10 gráficos de THOX, más conjuntos de texto/tool y de decisión de THOX.

Es relevante ahora porque es la primera línea vision-language de THOX con soporte de entrada de vídeo, y porque introduce y mide una ablación concreta: el entrenamiento con completion-only loss frente a full-sequence-loss en la "vision gate" interna de THOX. El alcance verificado del modelo, según la propia model card, presenta generalización débil en datos fuera de dominio (1/8 exactas en el mejor build), lo que limita su uso en producción fuera de las tareas entrenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (language model LFM3 + vision encoder + proyector multimodal) |
| Parametros totales | 1,92B (language model más vision encoder y proyector) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128K upstream; limitada a 32K en las colocaciones on-device de THOX (ThoxMini) |
| Tipos de cuantizacion | GGUF Q4_K_M (modelo) + F16 (proyector de visión, 378.995.456 B); adaptadores safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (techo de ingresos anuales de 10 millones de USD) |
| Formato de pesos | safetensors (adaptadores LoRA en `smoke-v1/`, `full-v1/`, `completion-v1/`) y GGUF |

Parámetros del entrenamiento de especialización: LoRA rango 32, alpha 64, 3 épocas, learning rate 1e-4.

## Arquitectura y entrenamiento

El modelo es una especialización LoRA del base LiquidAI/LFM3-VL-2B, que acopla un language model LFM3 con un vision encoder y un proyector multimodal. Thox-ai entrenó los adaptadores; no entrenó el modelo base. El repositorio contiene tres ejecuciones de adaptadores: `smoke-v1` (prueba de pipeline), `full-v1` (ejecución sobre corpus completo) y `completion-v1` (experimento con completion-only loss). El build publicado es `completion-v1`.

El entrenamiento de `completion-v1` reformateó el corpus a forma prompt-completion y aplicó completion-only loss, con el objetivo de comprobar si superaba al run de full-sequence-loss. Según la model card, `completion-v1` ganó en todas las medidas held-out de la vision gate de THOX. El corpus de entrenamiento fue un conjunto privado de 109 filas imagen+texto sobre 10 gráficos de THOX, complementado con conjuntos de texto/tool y de decisión de THOX.

## Capacidades

- Entrada de imagen y vídeo (image-text-to-text con soporte de vídeo), siendo la primera línea vision-language de THOX con vídeo.
- Comprensión visual de documentos, recibos y gráficos.
- Extracción estructurada en JSON.
- Transcripción de picos/spikes (spike transcription) en la vision gate interna.
- Detección de declinaciones (decline rows) en la vision gate.
- Extracción de campos para retención (retention extraction).
- Comprensión de pantalla/GUI (orientado a ThoxOS), grounding de objetos.
- Preguntas sobre alimentación de cámara y vídeos cortos.
- Generación de texto conversacional y soporte de decisiones/texto/tool según el entrenamiento de THOX.

## Casos de uso

- Lectura de recibos y extracción de datos estructurados: usar el modelo con entrada de imagen para obtener JSON estructurado (fechas, importes, líneas de producto) y alimentar un pipeline financiero automatizado en el borde.
- Comprensión de gráficos e informes visuales: procesar gráficos de THOX y documentos con figuras para extraer tablas y series, aprovechando el vision encoder y el proyector F16.
- Comprensión de pantalla/GUI en ThoxOS: interpretar capturas de pantalla para grounding de objetos y comportamiento de interfaz en el dispositivo, con el límite de contexto de 32K en ThoxMini.
- Preguntas sobre alimentación de cámara y vídeo corto: responder preguntas sobre fotogramas y clips breves en ThoxClip (co-residente o mesh-serving), al ser la primera versión de THOX con entrada de vídeo.
- Transcripción de picos/spike transcription en contexto técnico: emplear la capacidad medida en la vision gate (21/21 líneas) para transcribir gráficas de señales en tareas internas de THOX.
- Extracción de campos para retención y detección de declinaciones: usar las capacidades medidas (12/12 campos; decline rows 2/2) para clasificar y filtrar contenido en flujos de trabajo de anotación.

## Benchmarks y rendimiento

THOX publica una "vision gate" interna que compara el build `completion-v1` con el base no adaptado:

| Metrica | completion-v1 | Base no adaptado |
|---|---|---|
| Spike transcription | 21/21 lineas | no disponible |
| Held-out contains | 3/8 | 1/8 |
| Decline rows | 2/2 | 0/2 |
| Retention extraction | 12/12 campos | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La única comprobación de carga publicada es una pregunta aislada ("What is the capital of France?") respondida con "Paris" en llama-cpp-python 0.3.38, en modo greedy, sin ejecutar el proyector de visión ni `llama-server`; según el autor, es una comprobación de carga, no una evaluación.

## Requisitos de hardware

- Tamaño del repo: 1,6 GB.
- GGUF Q4_K_M del modelo: 1.099.627.264 bytes; proyector de visión F16: 378.995.456 bytes. El conjunto GGUF completo ronda los 1,48 GB de peso en disco.
- Inferencia en CPU: verificada la carga del GGUF en un entorno x86 cloud CPU con llama-cpp-python 0.3.38 (prueba de carga de una sola pregunta).
- VRAM estimada: no disponible de forma explícita; por el tamaño del GGUF Q4_K_M y el proyector F16, el modelo cabe en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj` y `--jinja --temp 0`, usando un build con soporte `lfm3`; llm-cpp-python. Ollama NO está disponible: el runner actual (verificado contra Ollama 0.40.11 el 2026-11-22) rechaza la arquitectura `lfm3`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision/video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxLFM3-Vision-2B | 1,92B | 128K upstream / 32K en ThoxMini | Imagen y video | LFM Open License v1.0 | Hugging Face (GGUF + adaptadores); pre-release |
| LiquidAI/LFM3-VL-2B (base) | no disponible | 128K upstream | no disponible en la informacion | LFM Open License v1.0 | Hugging Face |
| ThoxEdge-RustCoder-0.5B (referencia de la familia THOX) | no disponible | no disponible | texto/codigo, no vision | no disponible | Hugging Face |

No se dispone de datos de benchmarks comunes para comparar el rendimiento frente a alternativas; la única comparación publicada es contra el propio base LiquidAI/LFM3-VL-2B en la vision gate de THOX.

## Limitaciones y advertencias

- Estado PRE-RELEASE: no existen pesos promovidos definitivamente; el repositorio sirve únicamente el build `completion-v1` como GGUF.
- Generalización débil: la propia model card reporta 1/8 exactas en held-out del mejor build; el rendimiento fuera de las tareas entrenadas es bajo.
- Sin cualificación de dispositivo: no existe validación on-device publicada.
- Corpus de entrenamiento muy pequeño y privado (109 filas imagen+texto sobre 10 gráficos de THOX), lo que acota mucho el dominio de aplicación.
- Solo inglés.
- Contexto limitado a 32K en las colocaciones on-device de THOX (ThoxMini admite un solo modelo multimodal a la vez).
- Ollama no soporta la arquitectura `lfm3` en la versión verificada; requiere un build de llama.cpp específico.
- La prueba de ejecución publicada es exclusivamente de carga y solo texto; el proyector de visión y `llama-server` no se ejecutaron en esa prueba.
- Licencia LFM Open License v1.0 con techo de ingresos anuales de 10 millones de USD: cualquier uso por encima requiere licencia comercial separada.
- Uso médico fuera de alcance (el autor declara que no hace nada médico).
- Endpoints públicos alojados sin censura también fuera de alcance.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxLFM3-Vision-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Organización THOX en Hugging Face: https://huggingface.co/Thox-ai
- Modelo de referencia de la familia: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B
