# Symbiosis-Robotics/HUMANO-models

## Resumen

HUMANO-models es un repositorio de checkpoints de referencia (baselines) para el framework HUMANO, orientado a robótica de manipulación y control de políticas (visión-lenguaje-acción). Lo publica la organización Symbiosis-Robotics y reúne pesos entrenados de varias familias de políticas: ACT, Diffusion Policy, Flow Matching, π0.5, Psi0 y GR00T, esta última en ocho suites distintas (basic, advanced, condition, goal, long, movement, object y spatial).

El repositorio no contiene un único modelo, sino un conjunto de checkpoints organizados por suite y por política, con conversiones listas para cargar en starVLA (implementación CosmosGR00T) junto a los checkpoints nativos. El tamaño total del repositorio es de 378,5 GB, lo que refleja la acumulación de múltiples políticas y precisiones (bfloat16 y float32).

Su relevancia actual radica en que facilita la reproducibilidad y la evaluación comparativa de políticas robóticas bajo un mismo protocolo (evaluación ID y OOD por suite), evitando que cada grupo tenga que reentrenar o reconvertir pesos desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de visión-lenguaje-acción (ACT, Diffusion Policy, Flow Matching, π0.5, Psi0, GR00T/CosmosGR00T) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16 y float32 según suite) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo), PyTorch `pytorch_model.pt` en conversiones starVLA |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de varias arquitecturas de política robótica. ACT y Diffusion Policy son políticas de imitación clásicas; Flow Matching emplea modelos de flujo continuo para generar trayectorias de acción; π0.5 y Psi0 son políticas de visión-lenguaje-acción de tipo VLA; y GR00T (basado en CosmosGR00T, con requisitos compatibles con GR00T N1.7) es la política principal con ocho suites de evaluación.

Las conversiones a starVLA preservan los valores y la precisión de almacenamiento de cada tensor original, renombrando parámetros antes de la publicación para que starVLA cargue el state dict directamente sin remapeo en tiempo de ejecución. Los parámetros atados (tied) se conservan en formato PyTorch estándar. Cada checkpoint convertido pasó verificación exacta de tensores, inferencia nativa frente a starVLA sobre una muestra real de entrenamiento, recarga estándar y un forward de entrenamiento diferenciable finito. La suite basic pasó además una actualización completa con el trainer original de starVLA, guardado/recarga y dos evaluaciones completas de suite. La carga requiere configuración, tokenizador y procesador de imágenes de `nvidia/Cosmos-Reason2-2B` (revisión `9ce19a195e423419c349abfc86fd07178b230561`), sin necesidad de los pesos base de Cosmos.

## Capacidades

- Generación de acciones robóticas (políticas de manipulación) a partir de observaciones visuales y de estado.
- Evaluación ID (in-distribution) y OOD (out-of-distribution) por suite: basic, advanced, condition, goal, long, movement, object y spatial.
- Soporte de múltiples familias de política bajo un mismo protocolo de entrenamiento y evaluación.
- Integración con starVLA mediante cargador de checkpoints estándar y servidor de políticas HUMANO para inferencia en BF16.
- Conversiones listas para cargar en CosmosGR00T sin framework GR00TN17 separado.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Evaluación comparativa de políticas robóticas: usar los checkpoints de cada suite para medir éxito ID y OOD bajo un protocolo común, lo que permite comparar ACT, Diffusion Policy, Flow Matching, π0.5, Psi0 y GR00T en igualdad de condiciones.
- Reproducción de baselines en investigación: cargar los checkpoints nativos con las instrucciones de entrenamiento y evaluación de HUMANO para replicar resultados publicados sin reentrenar desde cero.
- Entrenamiento de políticas con starVLA: emplear las conversiones `gr00t-starvla` como punto de partida en el trainer de starVLA, seleccionando la mezcla `humano_<suite>` adecuada.
- Despliegue de inferencia en robótica: servir las políticas GR00T en BF16 mediante el servidor de políticas HUMANO para control en tiempo real de brazos manipuladores.
- Evaluación paralela de suites: ejecutar evaluaciones simultáneas de varias suites (basic, advanced, condition, etc.) para caracterizar el comportamiento de una política en distintos regímenes de dificultad.
- Integración en pipelines de robótica simulada: usar los checkpoints como referencia para validar conversiones y comprobar que la inferencia nativa y la de starVLA coinciden tensor a tensor.
- Estudio de generalización OOD: seleccionar checkpoints de suites como `long`, `object` o `spatial` para analizar la degradación de la política fuera de distribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las comprobaciones por muestra son validación de integración y no mediciones de tasa de éxito para todas las suites.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 378,5 GB, pero cada checkpoint individual es una fracción de ese tamaño.
- GPU recomendadas: no disponible en la información proporcionada; el uso de BF16 y float32 sugiere GPUs con soporte de precisión mixta (por ejemplo, series A100/H100 o RTX con suficiente VRAM), pero no se confirma.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: cargador de checkpoints de starVLA, servidor de políticas HUMANO (inferencia BF16), CosmosGR00T; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HUMANO-models (GR00T y baselines) | no disponible | no disponible | no disponible (sin benchmarks publicados) | MIT | Hugging Face, repo 378,5 GB |
| π0.5 | no disponible | no disponible | no disponible | no disponible | incluido como baseline en este repo (suite basic) |
| Psi0 | no disponible | no disponible | no disponible | no disponible | incluido como baseline en este repo (suite basic) |
| ACT / Diffusion Policy / Flow Matching | no disponible | no disponible | no disponible | no disponible | incluidos como baselines en este repo |

Los modelos comparables directos (π0.5, Psi0, ACT, Diffusion Policy, Flow Matching) están incluidos como baselines dentro del propio repositorio, lo que permite compararlos entre sí bajo el mismo protocolo; no se dispone de datos externos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado tasas de éxito ni benchmarks de rendimiento; las validaciones descritas son de integración, no de calidad de política.
- Los pesos publicados no contienen actualizaciones de smoke-training, por lo que no deben interpretarse como modelos afinados para una tarea concreta.
- La carga de los checkpoints starVLA requiere acceso a los assets de `nvidia/Cosmos-Reason2-2B` (configuración, tokenizador y procesador de imágenes); sin ellos no se puede cargar.
- La reanudación del estado del optimizador nativo no forma parte de estas exportaciones: el entrenamiento usa un optimizador nuevo y preprocesamiento de imagen determinista.
- El tamaño del repositorio (378,5 GB) implica requisitos de almacenamiento y ancho de banda considerables para descargarlo completo.
- No hay información sobre sesgos, idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT.
- La integración de HUMANO en starVLA está pendiente upstream según la model card, lo que puede afectar a la reproducibilidad de algunos flujos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Symbiosis-Robotics/HUMANO-models
- Repositorio GitHub de HUMANO: https://github.com/Symbiosis-Robotics/HUMANO
- Checkpoints ACT basic: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/basic/act
- Checkpoints ACT advanced: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/advanced/act
- Checkpoints Diffusion Policy basic: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/basic/diffusion
- Checkpoints Diffusion Policy advanced: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/advanced/diffusion
- Checkpoints Flow Matching basic: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/basic/flow-matching
- Checkpoints Flow Matching advanced: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/advanced/flow-matching
- Checkpoints π0.5 basic: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/basic/pi05
- Checkpoints Psi0 basic: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/basic/psi0
- Checkpoints GR00T basic: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/basic/gr00t
- Checkpoints GR00T advanced: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/advanced/gr00t
- Checkpoints GR00T condition: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/condition/gr00t
- Checkpoints GR00T goal: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/goal/gr00t
- Checkpoints GR00T long: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/long/gr00t
- Checkpoints GR00T movement: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/movement/gr00t
- Checkpoints GR00T object: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/object/gr00t
- Checkpoints GR00T spatial: https://huggingface.co/Symbiosis-Robotics/HUMANO-models/tree/main/spatial/gr00t
- Assets base Cosmos-Reason2-2B: https://huggingface.co/nvidia/Cosmos-Reason2-2B/tree/9ce19a195e423419c349abfc86fd07178b230561
