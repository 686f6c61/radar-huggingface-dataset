# sraising/Qwen3.8-27B-opencode-adapted

## Resumen

`Qwen3.8-27B-opencode-adapted` es un adaptador LoRA publicado por el usuario sraising sobre el modelo base `Qwen/Qwen3.8-27B`. Se trata de una reproducción del trabajo de Hugging Face titulado "Harness Adapters at Scale", en el que se entrena un especialista para el entorno de agentes OpenCode mediante 80 pasos de aprendizaje por refuerzo con el algoritmo AsyncGRPO. El adaptador se distribuye como un repositorio PEFT de aproximadamente 1 GB, con rango LoRA r=32, y está pensado para inyectarse sobre el modelo base y no para usarse de forma autónoma.

El interés de esta ficha es acotado: no es un modelo fundacional nuevo, sino un experimento de ajuste fino orientado a agentes que demuestra cómo el RL sobre entornos de ejecución reales (harnesses) puede especializar un modelo grande en tareas de codificación agéntica. El autor no publica métricas, licencia, idiomas ni detalles del dataset, por lo que la mayor parte de las especificaciones quedan como no disponibles y deben inferirse del modelo base o del paper de referencia.

La relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline de RL con TRL, OpenEnv y safeagents ejecutado sobre 2×H200 en Modal. Para producción, cualquier evaluación debe hacerse contra el modelo base subyacente, que es donde reside la práctica totalidad de la capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base Qwen3.8-27B; rango r=32 |
| Parametros totales | No disponible (adaptador de ~1 GB; el modelo base Qwen3.8-27B no está documentado en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización aplica al modelo base al fusionar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=32 sobre el modelo `Qwen/Qwen3.8-27B`, invocado en modo `--language-model-only`, lo que sugiere que se entrena únicamente la torre de lenguaje y se descarta cualquier componente multimodal del base. El entrenamiento se realizó con `HarnessAsyncGRPOTrainer` de TRL, en combinación con OpenEnv v1.0.0 y la librería `safeagents`, sobre infraestructura Modal con 2×H200. El checkpoint publicado corresponde al paso 80 (`/training-outputs/runs/qwen38-opencode-h200/checkpoint-80`), es decir, un ajuste corto y muy especializado.

La innovación metodológica es el uso de un harness (entorno de ejecución de agentes) como fuente de recompensa dentro de un bucle GRPO asíncrono: el modelo interactúa con el entorno OpenCode, recibe señales de éxito o fracaso de las tareas y actualiza el adaptador. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de SFT o DPO. Tampoco se especifican detalles de decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Ajuste orientado a tareas de codificación agéntica dentro del entorno OpenCode, según la descripción del autor.
- Interacción multi-paso con un harness de agentes, derivada del uso de AsyncGRPO sobre OpenEnv.
- Generación de texto y código heredada del modelo base Qwen3.8-27B (no verificada en la información disponible).
- Soporte de tool calling y function calling: no confirmado explícitamente para el adaptador.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles; el entrenamiento se declara como solo lenguaje.

## Casos de uso

- Reproducción de experimentos de RL para agentes: el adaptador permite replicar el pipeline de "Harness Adapters at Scale" con TRL, OpenEnv y safeagents, sirviendo como punto de partida para quien quiera entrenar especialistas propios sobre el mismo harness.
- Investigación en aprendizaje por refuerzo aplicado a código: al ser un checkpoint intermedio (paso 80) de un entrenamiento corto, es útil para estudiar la dinámica de convergencia de GRPO asíncrono en entornos de ejecución reales.
- Evaluación comparativa de adaptadores de harness: puede contrastarse contra otros adaptadores del mismo paper para medir el efecto de la especialización en OpenCode frente a entornos genéricos.
- Automatización de tareas de edición de código en un bucle agéntico: fusionado sobre el base, el adaptador puede emplearse en pipelines donde el modelo propone parches y el harness valida su ejecución, aunque requiere evaluación previa.
- Docencia y divulgación técnica: sirve como ejemplo tangible de cómo se estructura un repositorio PEFT con metadatos de entrenamiento (GRPO, LoRA, harness) para explicar el flujo completo.
- Base para ajustes posteriores: al ser un LoRA de r=32, puede combinarse o continuar entrenándose con datos propios del dominio, siempre que se respete la licencia del modelo base (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende íntegramente del modelo base Qwen3.8-27B y de la cuantización aplicada al fusionar.
- GPU recomendadas: el entrenamiento se ejecutó sobre 2×H200 según la model card; para inferencia no se especifican GPU.
- Cabe en GPU de consumo: no disponible; un modelo de 27B en precisión completa no cabe en GPU de consumo típicas, pero podría caber cuantizado a 4 bits en GPUs con 24 GB o más, sin confirmación por parte del autor.
- Opciones de despliegue: el adaptador es PEFT, por lo que debe cargarse con la librería `peft` sobre el base y puede servirse con vLLM, TGI o llama.cpp tras fusionar los pesos; no se documenta compatibilidad explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sraising/Qwen3.8-27B-opencode-adapted | No disponible (LoRA r=32 sobre 27B) | No disponible | No disponible | safetensors (PEFT) | Especialista OpenCode, 80 pasos AsyncGRPO |
| Qwen/Qwen3.8-27B (base) | No disponible en la información | No disponible | No disponible | No disponible | Modelo fundacional subyacente |
| Otros adaptadores del paper "Harness Adapters at Scale" | No disponible | No disponible | No disponible | No disponible | No identificados en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el base `Qwen/Qwen3.8-27B` y aplicar los pesos PEFT; no puede desplegarse por sí solo.
- Entrenamiento muy corto (80 pasos), lo que limita la magnitud de la especialización y hace probable el olvido catastrófico parcial respecto al base.
- Ausencia total de métricas: no hay benchmarks, curvas de entrenamiento ni evaluaciones publicadas que respalden su calidad.
- Licencia no especificada: no puede asumirse uso comercial; debe verificarse la licencia del modelo base y la del adaptador antes de cualquier despliegue.
- Idiomas no declarados: el comportamiento multilingüe es incierto y depende del base.
- Riesgo de alucinación heredado del modelo base, sin mitigaciones documentadas.
- Sesgos: no documentados por el autor; deben evaluarse empíricamente.
- Repositorio sin descargas ni likes y creado en diciembre de 2026, lo que indica ausencia de validación por parte de la comunidad.
- La model card no detalla la composición del dataset de RL ni las recompensas del harness, lo que dificulta auditar el comportamiento aprendido.

## Enlaces

- Hugging Face: https://huggingface.co/sraising/Qwen3.8-27B-opencode-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- TRL (HarnessAsyncGRPOTrainer): no disponible enlace directo en la información proporcionada
- OpenEnv v1.0.0: no disponible enlace directo en la información proporcionada
- safeagents: no disponible enlace directo en la información proporcionada
- Paper "Harness Adapters at Scale" de Hugging Face: no disponible enlace directo en la información proporcionada
