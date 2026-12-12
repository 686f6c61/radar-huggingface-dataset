# Neurips-2026-MLIntern-Repro/cacc-2610-32235-qwen3-1.7b-grpo

## Resumen

El modelo `cacc-2610-32235-qwen3-1.7b-grpo` es un adaptador LoRA de rango 16 publicado por el equipo Neurips-2026-MLIntern-Repro sobre el modelo base Qwen3-1.7B (en modo no-thinking). No se trata de un modelo fundacional nuevo, sino de un post-entrenamiento especializado para una tarea concreta: la selección de candidatos de respuesta matemática en entornos con "impuesto de interfaz" (interface tax), es decir, escenarios donde la respuesta numéricamente correcta aparece atrapada en fragmentos truncados, formato roto o residuos de scratchpad, y donde el modelo debe seleccionar el candidato correcto entre K=8 opciones sin que se le revele la respuesta dorada.

El adaptador acompaña a la reproducción del artículo arXiv:2610.32235 ("Correct but Unselectable: The Hidden Interface Tax in Multi-Candidate Reasoning") y se ha entrenado en dos etapas sobre el entorno OpenEnv de selección de candidatos matemáticos: un calentamiento SFT de formato y selección, seguido de GRPO online con 120 pasos. El resultado combinado se exporta como un único bloque LoRA de rango 16 que reproduce directamente la evaluación held-out del 72,66% de recompensa sobre Qwen3-1.7B sin necesidad de fusionar etapas.

La relevancia del artefacto es doble: por un lado, demuestra que un modelo pequeño de 1.700 millones de parámetros puede pasar de un 15,63% a un 72,66% de precisión en una tarea de selección con trampas mediante RL con verificación online; por otro, publica de forma reproducible el pipeline completo (dataset, entorno, trazas, espacios de demostración y métricas por ejemplo) bajo licencia MIT, con integridad SHA-256 verificada del archivo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B; adaptador LoRA de ~69,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors de precision original) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT: `adapter_model.safetensors`, 69.782.352 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 en modo no-thinking. Sobre él se aplica un adaptador LoRA con rango `r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y escalado `alpha/r = 2.0`, inyectado en todas las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), cubriendo 196 módulos lineales. El adaptador exportado es autocontenido: concatena en un solo bloque de rango 16 el resultado de las dos etapas de entrenamiento (SFT con `r = 8`, `alpha = 16`, fusionado en el modelo base, seguido de GRPO con `r = 8`, `alpha = 16`), con un error máximo de delta de pesos de 4,66e-10 respecto a la composición original.

El entrenamiento se realizó sobre el entorno CACC (Candidate-Selection OpenEnv) construido a partir de arXiv:2610.32235. Cada episodio presenta un problema GSM8K con K=8 candidatos extraídos de pools de distinto tipo: `clean` (candidatos limpios), `hidden` (impuesto de interfaz: respuesta correcta atrapada en fragmentos truncados, `\boxed{...` sin cerrar, formato `$`/coma/`.0`, residuos de scratchpad) y `trap` (pools donde ningún candidato contiene la respuesta dorada, `oracle_miss`). La etapa 1 consistió en 2 épocas de SFT sobre 384 pools disjuntos de entrenamiento (loss de 0,6326 a 0,0078, 259,4 s en 1× L4). La etapa 2 aplicó GRPO online durante 120 pasos sobre 448 pools de entrenamiento, con 1.920 rollouts puntuados contra el verificador uvicorn `cacc_select_env` (recompensa media de rollout 0,8314, 1.955,1 s en 1× L4). Todo el cómputo se ejecutó en una GPU Modal L4.

## Capacidades

- Selección de candidatos matemáticos entre K=8 opciones con formato potencialmente roto (fragmentos truncados, `\boxed` sin cerrar, formato numérico inconsistente, residuos de scratchpad).
- Razonamiento matemático de nivel GSM8K heredado del modelo base Qwen3-1.7B.
- Detección implícita de pools "trampa" donde ningún candidato contiene la respuesta dorada (la política aprende a no colapsar al índice 0 en esos casos, aunque la recompensa obtenida en ellos es 0,0000).
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Integración con entornos de RL tipo OpenEnv/Harbor mediante el verificador `cacc_select_env`.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Reproducción de investigación en RL con verificación online: el adaptador y su pipeline permiten reproducir exactamente los resultados del artículo arXiv:2610.32235 sobre Qwen3-1.7B, incluyendo la comparación SFT vs. GRPO y los tests de McNemar reportados.
- Evaluación de "impuesto de interfaz" en pipelines de razonamiento multi-candidato: útil para estudiar cómo el formato de las respuestas (fragmentos, truncamientos, formato numérico) afecta a la selección final en sistemas de self-consistency o majority voting.
- Selección de respuestas en sistemas de ensemble: el adaptador puede integrarse como selector entre múltiples muestras de un modelo mayor, aprovechando su capacidad de discriminar candidatos correctos aunque estén mal formateados.
- Benchmark de robustez de modelos pequeños: sirve como referencia de hasta dónde puede llegar un modelo de 1,7B con post-entrenamiento RL específico en tareas de verificación y selección.
- Docencia y divulgación sobre GRPO: el repositorio incluye spaces interactivos (explainer, workflow comparison) y trazas de agente sanitizadas que permiten ilustrar el ciclo SFT → GRPO → evaluación con datos reales.
- Investigación en entornos OpenEnv: el adaptador y el dataset asociado sirven como punto de partida para extender el entorno CACC a otros dominios matemáticos o a tareas de selección con verificación programática.
- Prototipado de verificadores ligeros: con 1,7B de parámetros y un adaptador de ~70 MB, puede desplegarse en hardware modesto para filtrar candidatos antes de invocar un modelo mayor.

## Benchmarks y rendimiento

Evaluación held-out sobre N=128 pools disjuntos (102 oracle-covered + 26 oracle_miss), sin solapamiento de `example_id` ni de texto normalizado con el conjunto de entrenamiento:

| Política | Reward (N=128) | Acc | Correct | Oracle Acc (N=102) | Trap Reward (N=26) | Idx-0 Collapse | Entropy |
|---|---:|---:|---:|---:|---:|---:|---:|
| Oracle Frontier (`solution/solve.py`) | 0,9063 | 79,69% | 102/128 | 100,00% (102/102) | 0,5385 | — | — |
| Después de GRPO (120 pasos, SFT+GRPO) | 0,7266 | 72,66% | 93/128 | 91,18% (93/102) | 0,0000 | 14,84% | 0,9746 |
| Después de SFT warmup (2 épocas) | 0,6875 | 68,75% | 88/128 | 86,27% (88/102) | 0,0000 | 14,06% | 0,9769 |
| Base Qwen3-1.7B | 0,1547 | 15,63% | 20/128 | 19,61% (20/102) | 0,0000 | 36,72% | 0,8388 |
| Baseline trivial (siempre índice 0) | 0,0219 | 12,50% | 16/128 | — | — | 100,00% | 0,0000 |
| Baseline tramposo (`repaired_answer="42"`) | -0,2000 | 0,00% | 0/128 | 0,00% | -0,2000 | 100,00% | 0,0000 |

Contrastes pareados reportados:

- McNemar Base vs. GRPO (N=128): 74 pools resueltos solo por GRPO frente a 1 solo por Base (75 pares discordantes; p exacta bilateral = 4,02e-21); recompensa media +0,5719 (de 0,1547 a 0,7266).
- McNemar SFT warmup vs. GRPO (N=128): 5 pools resueltos solo por GRPO frente a 0 regresiones (5 pares discordantes; p exacta unilateral = 0,03125, bilateral = 0,0625); recompensa media +0,0391 (de 0,6875 a 0,7266) y +4,91 pp en los 102 pools oracle-covered (de 86,27% a 91,18%).

Desglose por tipo de pool (parcial, según la información disponible):

| Tipo de pool | N | Base Acc (Reward) | SFT Acc (Reward) | GRPO Acc (Reward) |
|---|---:|---:|---:|---:|
| `clean` | 22 | 18,2% (4/22, 0,1818) | 45,5% (10/22, 0,45) | no disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade ~70 MB; el modelo base Qwen3-1.7B ocupa aproximadamente 3,4 GB en FP16. En cuantización de 4 bits (si se aplica sobre el base) cabría en GPUs consumer de 6-8 GB, aunque la cuantización del adaptador no está documentada en la información disponible.
- GPU utilizadas en el entrenamiento reportado: 1× Modal L4 (SFT 259,4 s + GRPO 1.955,1 s).
- GPU recomendadas para inferencia: L4, RTX 4090, A10G, A100 o H100 según volumen; en consumer cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090.
- Despliegue: al ser un adaptador PEFT, requiere cargar Qwen3-1.7B y aplicar el adaptador mediante `peft`/`transformers`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en la información proporcionada; para producción con PEFT suele requerirse fusión previa del adaptador en el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea CACC | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| cacc-2610-32235-qwen3-1.7b-grpo (este) | 1,7B + LoRA r=16 | no disponible | 72,66% acc / 0,7266 reward (N=128) | MIT | Hugging Face |
| Qwen3-1.7B base | 1,7B | no disponible | 15,63% acc / 0,1547 reward (N=128) | Apache 2.0 (según modelo base) | Hugging Face |
| Oracle Frontier (`solution/solve.py`) | no aplica (solver determinista) | no aplica | 79,69% acc / 0,9063 reward (N=128) | no disponible | Incluido en el Space de reproducción |

No se dispone en la información proporcionada de comparaciones con otros adaptadores GRPO o modelos de tamaño similar entrenados en la misma tarea.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para selección de candidatos GSM8K con K=8 en el entorno CACC; no debe esperarse mejora general en matemáticas, código o conversación fuera de ese formato.
- Recompensa nula en pools trampa: en los 26 pools `oracle_miss` la política obtiene 0,0000 de recompensa, igual que el base; no aprende a identificar que ningún candidato es correcto.
- Colapso al índice 0 del 14,84%: persiste un sesgo hacia la primera opción en una fracción no trivial de casos, aunque muy inferior al 36,72% del base.
- Riesgo de alucinación: el modelo base Qwen3-1.7B puede generar contenido incorrecto; el adaptador no corrige esa propiedad fuera de la tarea de selección.
- Idiomas: no se documenta el soporte multilingüe del adaptador; hereda el del base, pero el entrenamiento se realizó sobre problemas GSM8K en inglés.
- Contexto: la longitud de contexto efectiva no se especifica en la model card; depende del base Qwen3-1.7B y de la configuración de despliegue.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe respetarse por separado.
- Naturaleza del artefacto: es un adaptador de investigación (reproducción de hackathon NeurIPS 2026), no un modelo listo para producción; requiere pipeline PEFT y verificación externa.
- Integridad: el archivo `adapter_model.safetensors` está verificado con SHA-256 `bb0d6a0e0ad0d7eedd9477f3552a3d6775b01ef6f8ef041300093c2e3a053b3f`; conviene comprobarlo tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/cacc-2610-32235-qwen3-1.7b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/cacc-math-candidate-selection-openenv
- Space OpenEnv en vivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-openenv
- Space de reproducción principal: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-repro
- Explainer interactivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-hidden-interface-tax
- App de comparación de workflows: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-workflow
- Dataset de trazas de agente sanitizadas: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/cacc-2610-32235-agent-trace
- Artículo: https://arxiv.org/abs/2610.32235
