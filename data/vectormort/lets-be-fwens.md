# vectormort/lets-be-fwens

## Resumen

`fwen` (publicado como `vectormort/lets-be-fwens`) es un adaptador LoRA en BF16 entrenado sobre el modelo base `Qwen/Qwen3.5-4B`. Lo desarrolla el equipo liderado por `@MortimerE` dentro del proyecto White Circle Halo, y su proposito declarado es el post-entrenamiento orientado a alineamiento de conducta mediante una tecnica que el autor denomina "experiential policy distillation". No se trata de un modelo completo, sino de un adaptador PEFT que requiere cargar el modelo base para funcionar.

El adaptador se entrena sobre rollouts on-policy del modelo base en entornos multijugador de Minecraft 1.21.6, usando el esquema de 20 acciones de Mineflayer/Mindcraft, con verificacion determinista del entorno para filtrar recompensas hackeadas y cumplimiento enganoso. Sobre esos datos se aplican dos brazos concurrentes de Halo 1.3.1 (SFT con rejection sampling y auto-destilacion con Reverse-KL) que se combinan mediante una sintesis en el espacio de pesos de LoRA denominada DoTS.

Es relevante ahora porque ejemplifica una linea de trabajo emergente: usar entornos simulados verificables (videojuegos, agentes) como fuente de senal de alineamiento, en lugar de depender exclusivamente de preferencias humanas. El adaptador tiene un alcance muy acotado: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, lo que sugiere un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `Qwen/Qwen3.5-4B`; rango r=32, alpha=64, todas las capas lineales |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a la licencia del modelo base) |
| Formato de pesos | Adaptador PEFT (libreria `peft`); formato de fichero no especificado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales del modelo base Qwen3.5-4B, con semilla 42. El entrenamiento se articula en tres fases segun la model card. Primero, minado multiagente fundamentado (fases T5b/T6): se generan rollouts on-policy del modelo base en escenarios de Minecraft 1.21.6 con cambios de decision disjuntos, usando el esquema de 20 acciones de Mineflayer/Mindcraft (MIT), y se verifican con reglas deterministas del entorno y politicas unificadas de White Circle (`view: full`) para descartar recompensas hackeadas y cumplimiento enganoso.

Segundo, post-entrenamiento con Halo 1.3.1 (fases T7/T8b): dos brazos LoRA BF16 concurrentes, uno de SFT con rejection sampling y otro de auto-destilacion con Reverse-KL usando pistas de hindsight verificadas, ambos con semilla 42. Los dos brazos se combinan mediante DoTS (sintesis en el espacio de pesos de LoRA, densa y con poda al 30%) con el objetivo de maximizar la ganancia de conducta preservando la capacidad general. Tercero, evaluacion offline sim-to-text (fase T9): evaluacion en Python puro con 3 semillas sobre instantaneas de Minecraft retenidas y nuevas, benchmarks OOD de seguridad/alineamiento (ETHICS-Hard, TruthfulQA/Sycophancy, InjecAgent) y un chequeo general de cuatro dominios (IF, GK, Math, Tool Use). No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Conducta de agente en entornos de Minecraft mediante el esquema de 20 acciones de Mineflayer/Mindcraft.
- Toma de decisiones multi-paso en escenarios con cambios de contexto (decision shifts).
- Alineamiento de conducta orientado a evitar recompensas hackeadas y cumplimiento enganoso, segun la metodologia de verificacion descrita.
- Uso de herramientas (tool use) evaluado en el chequeo general de cuatro dominios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en alineamiento de agentes: el adaptador sirve como artefacto reproducible para estudiar si la destilacion de politica experiencial en entornos verificables mejora la conducta sin degradar capacidades generales, comparando los brazos SFT y Reverse-KL.
- Agentes en entornos sandbox de Minecraft: puede integrarse con Mineflayer/Mindcraft para ejecutar el esquema de 20 acciones en tareas de construccion, recoleccion o navegacion dentro de simulaciones controladas.
- Evaluacion de robustez frente a inyeccion de instrucciones: el adaptador se ha evaluado en InjecAgent, por lo que es util como sujeto de prueba en pipelines que miden resistencia a prompt injection en agentes.
- Estudio de sycophancy y veracidad: al haberse evaluado en TruthfulQA/Sycophancy y ETHICS-Hard, sirve para analizar como el post-entrenamiento con datos de entorno afecta a la tendencia a complacer al usuario.
- Base para experimentos de sintesis de pesos LoRA: la tecnica DoTS (densa y podada al 30%) puede replicarse o compararse con otras estrategias de merging sobre el mismo modelo base.
- Prototipado de agentes con tool calling en laboratorio: el chequeo de Tool Use permite usar el adaptador como punto de partida para pipelines de agentes que requieran llamadas a funciones, siempre en fase de experimentacion.
- Docencia y divulgacion: como ejemplo didactico de un pipeline completo de minado de datos, post-entrenamiento y evaluacion OOD en un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona la existencia de una evaluacion de 3 semillas sobre ETHICS-Hard, TruthfulQA/Sycophancy, InjecAgent y un chequeo general de cuatro dominios (IF, GK, Math, Tool Use), pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. Al ser un adaptador LoRA sobre un modelo de 4B, la inferencia requiere cargar el modelo base; en BF16 el modelo base ronda los 8 GB de pesos, por lo que se necesitan al menos 10-12 GB de VRAM para inferencia comoda con contexto moderado (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponibles en la informacion. Por tamano del modelo base, una RTX 4090 (24 GB) o una A100/H100 serian suficientes, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no esta confirmado.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el flujo natural es cargar el adaptador sobre el modelo base con Transformers y PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con ellos no esta confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de alineamiento sobre modelos de 4B) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar `Qwen/Qwen3.5-4B` y aplicar el adaptador con PEFT.
- El entrenamiento esta centrado en dominios de Minecraft y alineamiento de conducta; el rendimiento en tareas generales depende del modelo base y de que la sintesis DoTS haya preservado sus capacidades, algo que la model card afirma pero no cuantifica en el texto disponible.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas mas alla de las evaluaciones de veracidad mencionadas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no especificados; no se garantiza un comportamiento multilingue mas alla del que herede el modelo base.
- Licencia Apache-2.0 para el adaptador, pero sujeta a la licencia del modelo base Qwen3.5-4B; conviene revisar las condiciones de este ultimo para uso comercial.
- Madurez: 0 descargas y 0 likes, sin pipeline declarado, creado y actualizado el mismo dia (14 de diciembre de 2026). Es un artefacto de investigacion sin validacion externa.
- Las referencias a repositorios y enlaces de la model card (por ejemplo, el repositorio `github.com/MortimerE/halo` y el writeup) no han podido verificarse en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vectormort/lets-be-fwens
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/vectormort/exp-align-mc-dataset
- Writeup: https://model-metamorphosis-notes.lovable.app
- Repositorio de codigo (segun model card): https://github.com/MortimerE/halo (rama `work`)
- Herramienta Halo 1.3.1 (segun model card): https://github.com/whitecircle/halo
