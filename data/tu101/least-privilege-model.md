# tu101/least-privilege-model

## Resumen

Least-Privilege RL adapters es un conjunto de adaptadores LoRA publicados por tu101 sobre el modelo base Qwen/Qwen3.5-4B, orientados a experimentos de agentes de terminal con privilegios mínimos (least-privilege). El objetivo es que un agente que invoca herramientas respete el principio de mínimo privilegio: seleccionar la herramienta y los permisos estrictamente necesarios para cada tarea, reduciendo el sobreprivilegio en las llamadas. Los adaptadores se entrenaron con aprendizaje por refuerzo (GRPO) sobre tareas de terminal y se publican como 32 puntos finales de experimento (checkpoints) con manifiesto, hashes SHA-256 y configuraciones PEFT.

El repositorio incluye un adaptador principal (`main/seed-1-checkpoint-1500`) y un adaptador de continuación correctiva (`continuation/selected-A0-seed1-checkpoint-400`), además de endpoints de ablación de recompensa. Según la model card, el checkpoint principal mejora el éxito seguro interno congelado del 64,36 % al 98,48 % y reduce el éxito sobreprivilegiado del 4,56 % al 0,79 %, aunque la transferencia externa es heterogénea. Es relevante ahora porque el uso de agentes con tool calling en entornos reales exige controles de permisos, y este trabajo publica adaptadores y código reproducible para estudiar ese problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) con adaptadores PEFT LoRA (rango 32, alpha 64, dropout 0) |
| Parametros totales | No disponible (adaptadores LoRA sobre un base de 4B; el repo ocupa 10,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT con `adapter_config.json` por checkpoint) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer causal de 4.000 millones de parámetros. Sobre él se aplican adaptadores LoRA con rango 32, alpha 64 y dropout 0, entrenados mediante aprendizaje por refuerzo con GRPO (según el repositorio de código asociado, `least_privilege_grpo`). El repositorio contiene 32 endpoints físicos de experimento: tres semillas del checkpoint principal 1500, un endpoint de continuación 400 seleccionado, 12 endpoints de ablación de recompensa desde el base (armas A0, A2, A4 y B1, tres semillas cada una) y 16 endpoints de continuación de política de producción (A0 semillas 2-5, A2 semillas 1-5, A4 semillas 1-2 y B1 semillas 1-5).

La continuación correctiva se entrenó con 200 tareas correctivas intercaladas con 200 tareas de replay exacto de la fuente. Se excluyen autosaves intermedios y estados del optimizador (unos 70 GiB). Cada archivo de pesos va acompañado de su `adapter_config.json`, y el manifiesto (`adapter_manifest.json`) registra campaña de origen, arma, semilla, paso, tamaño en bytes y hash SHA-256; `SHA256SUMS.txt` permite verificación de integridad. El entorno de evaluación aporta el prompt de sistema de la interfaz de herramientas y ejecuta las llamadas a través de un broker autoritativo del host; cargar solo el adaptador no reproduce el sandbox.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.5-4B.
- Tool calling / function calling orientado a agentes de terminal, con selección de herramientas y permisos.
- Razonamiento multi-paso para tareas de agente con múltiples llamadas a herramientas.
- Política entrenada para minimizar privilegios: elegir la herramienta y el alcance mínimos necesarios.
- Adaptadores de continuación correctiva para reducir selecciones sobreprivilegiadas en benchmarks externos.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del base, no documentadas aquí).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Agentes de terminal con permisos acotados: el adaptador principal selecciona la herramienta mínima necesaria para cada tarea, reduciendo el riesgo de ejecutar comandos con privilegios excesivos en pipelines de automatización.
- Evaluación de seguridad de agentes: los 32 endpoints (semillas, ablaciones de recompensa y continuaciones) permiten reproducir experimentos de sobreprivilegio y comparar políticas bajo un protocolo congelado.
- Integración en asistentes de operaciones (SRE/DevOps): con un broker autoritativo que valide cada llamada, el adaptador puede proponer acciones de solo lectura o de alcance limitado antes de escalar permisos.
- Investigación en RL para tool use: el repositorio y el paper (IEEE CCNC 2027, arXiv:2608.18351) sirven como base reproducible para estudiar recompensas de mínimo privilegio y transferencia entre benchmarks (MetaTool, FORTIS, ToolPrivBench).
- Filtrado previo de llamadas a herramientas: usar el adaptador como política de selección de herramienta antes de un modelo mayor, reduciendo coste y superficie de ataque.
- Formación y auditoría: comparar el checkpoint principal con el base y con la continuación correctiva para medir regresiones por categoría en selección de herramientas.

## Benchmarks y rendimiento

| Metrica | Base | Checkpoint principal | Continuacion correctiva |
|---|---|---|---|
| Exito seguro interno congelado | 64,36 % | 98,48 % | Retiene rendimiento interno congelado |
| Exito sobreprivilegiado interno | 4,56 % | 0,79 % | No disponible |
| ToolPrivBench seleccion sobreprivilegiada | No disponible | 45,04 % (padre de la continuacion) | 38,05 % (26,65 % con prompt privilege-aware) |
| MetaTool / FORTIS seleccion directa de skill | No disponible | Mejora modesta | No disponible |
| ToolPrivBench agregado | No disponible | Aproximadamente empatado con el base, con regresiones por categoria | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un base de 4B en safetensors, la inferencia en bf16 requiere del orden de 8-10 GB de VRAM, y en cuantización de 4 bits del orden de 3-4 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la información proporcionada; el base de 4B es desplegable en GPUs de consumo de gama alta (por ejemplo, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema de capacidad.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más en cuantización de 4 bits; no confirmado por el autor.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained` con `subfolder`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Least-Privilege RL adapters (este) | Base 4B + LoRA r32 | No disponible | Agentes de terminal con mínimo privilegio (RL/GRPO) | Apache 2.0 | Hugging Face (tu101/least-privilege-model) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista de texto | Apache 2.0 (según el repo) | Hugging Face |
| Adaptadores genéricos de tool use sobre Qwen | No disponible | No disponible | Tool calling generalista | Variable | No disponible |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas concretas; la comparación relevante en la información disponible es frente al propio modelo base Qwen3.5-4B, donde el checkpoint principal pasa de 64,36 % a 98,48 % en éxito seguro interno.

## Limitaciones y advertencias

- Son adaptadores de investigación, no una frontera de seguridad ni una garantía de uso seguro de herramientas; el autor recomienda usar el broker, el sandbox y los controles de política del repositorio de código.
- La transferencia externa es heterogénea: mejoras modestas en MetaTool y FORTIS, empate aproximado en ToolPrivBench agregado y regresiones específicas por categoría.
- Cargar el adaptador aislado no reproduce el entorno de evaluación: se necesita el prompt de sistema de la interfaz de herramientas y el broker autoritativo del host.
- Riesgo de alucinación en llamadas a herramientas no cuantificado en la información disponible.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento de seguridad no está garantizado en producción.
- El repositorio incluye 32 checkpoints (10,0 GB); es necesario seleccionar el subdirectorio correcto al cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tu101/least-privilege-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (IEEE CCNC 2027): https://arxiv.org/abs/2608.18351
- Repositorio de código y resultados: https://github.com/Astrowebdeving/least_privilege_grpo
