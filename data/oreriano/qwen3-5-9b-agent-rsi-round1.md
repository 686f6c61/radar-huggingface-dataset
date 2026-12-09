# oreriano/qwen3.5-9b-agent-rsi-round1

## Resumen

`oreriano/qwen3.5-9b-agent-rsi-round1` es un checkpoint experimental publicado por el usuario oreriano, derivado mediante fine-tuning del modelo base Qwen/Qwen3.5-9B. Se trata de un archivo de investigación ("research archive") de la ronda 1 de un experimento de auto-mejora recursiva (recursive self-improvement, RSI) orientado a agentes de programación. El modelo conserva la arquitectura y los pesos completos del Qwen3.5-9B original, con la particularidad de que el autor ha publicado los pesos fusionados (merged) en lugar de un adaptador LoRA, y los acompaña de un "Harness" H1 (arnés de evaluación de agentes) y metadatos de procedencia.

El interés de esta ficha es acotado: no se trata de un modelo listo para producción ni de una versión oficial de Qwen, sino de un artefacto reproducible de un experimento concreto. El entrenamiento documentado es muy reducido (70 ejemplos de 7 tareas de evolución, 13.935 tokens supervisados, LoRA de rango 4 y alpha 8, dos épocas y cuatro pasos de optimizador), por lo que las capacidades reales del modelo deben entenderse como prácticamente idénticas a las del Qwen3.5-9B de base, con un ajuste marginal orientado a tareas de agente.

La relevancia actual es metodológica: el repositorio empaqueta no solo los pesos, sino también el arnés de ejecución, la configuración del proveedor de inferencia y los manifiestos de integridad (`files.sha256`, `artifact_manifest.json`), lo que permite reproducir el experimento. El autor advierte explícitamente de que se trata de un checkpoint experimental y de que los resultados de comparación (17/42 frente a 24/42 en una comparación interna con el mismo H1) no constituyen una mejora independiente en un conjunto de test protegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (image-text-to-text), base Qwen3.5-9B; incluye tensores MTP (multi-token prediction) auxiliares en el checkpoint original |
| Parametros totales | 9.409.813.744 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según la configuración de servicio documentada) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precisión de entrenamiento; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (conserva la licencia y model card upstream de Qwen en `LICENSE` y `docs/UPSTREAM_MODEL_CARD.md`) |
| Formato de pesos | safetensors (transformers); tamaño del repo 18,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only multimodal con pipeline `image-text-to-text`, y conserva su arquitectura sin cambios estructurales. El autor indica que el checkpoint original contiene 15 tensores auxiliares MTP (multi-token prediction) que no están presentes en esta exportación de entrenamiento; el modelo A archivado se preserva byte a byte sin reconstruir esos tensores. Esto implica que el checkpoint publicado no es idéntico al original en cuanto a número de tensores, aunque sí en los pesos principales.

El fine-tuning se realizó con LoRA de rango 4 y alpha 8 sobre 70 ejemplos procedentes de 7 tareas de evolución, con 13.935 tokens supervisados, dos épocas y cuatro pasos de optimizador. No se documenta en la información disponible el uso de RLHF, DPO ni una composición de dataset más amplia. La innovación técnica destacable no está en el modelo en sí, sino en el empaquetado: el repositorio incluye el arnés H1 (`harness/H1.mjs`), el runtime Node/Pi capturado para Linux x86-64, las fuentes originales del runner y un lanzador portable de ejemplo, además de `provenance.json` con el linaje y la configuración real de entrenamiento.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del Qwen3.5-9B base.
- Procesamiento de imagen y texto (`image-text-to-text`), según el pipeline declarado.
- Modo de razonamiento con "thinking high", tal y como se configura en el perfil de servicio documentado.
- Tool calling / function calling, con parsing de herramientas `qwen3_coder` en el perfil SGLang capturado.
- Ejecución de agentes de programación de múltiples pasos mediante el arnés H1 incluido.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada (se heredan del modelo base, pero no se documentan).
- Capacidades especiales del experimento: auto-mejora recursiva (RSI) sobre tareas de evolución y evaluación con arnés reproducible.

## Casos de uso

- Reproducción de experimentos de agentes de programación: el repositorio incluye el arnés H1, el runtime y el lanzador `harness/run_agent.py`, lo que permite volver a ejecutar el agente sobre un checkout de tarea y una issue concreta y generar un `trajectory.jsonl`.
- Investigación en auto-mejora recursiva: sirve como checkpoint de referencia de la ronda 1 para comparar con la ronda 0 (agente nativo sin extensión H1) y con rondas posteriores.
- Auditoría de integridad de artefactos: los ficheros `files.sha256` y `artifact_manifest.json` permiten verificar que los bytes archivados coinciden con los del experimento original, útil en trabajos de reproducibilidad.
- Evaluación de agentes sobre SWE-bench: el autor advierte de que reproducir las puntuaciones requiere replicar revisiones de tareas, entornos, evaluación oficial y presupuestos; el checkpoint sirve como modelo servido en ese pipeline.
- Servicio de inferencia con SGLang: el perfil capturado (contexto 131.072, máximo 32.768 tokens nuevos, temperatura 1.0, top_p 0.95, presence_penalty 1.5) sirve como configuración de referencia para desplegar el modelo en un endpoint compatible con OpenAI.
- Estudio de linaje y procedencia de modelos: `provenance.json` documenta la configuración real de entrenamiento, útil para investigar trazabilidad de checkpoints derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato de rendimiento documentado es una comparación interna en 42 tareas con el mismo arnés H1:

| Comparación (mismo H1) | Resultado |
|---|---|
| M0 + H1 | 17/42 |
| A + H1 (este checkpoint) | 24/42 |

El autor aclara que los resultados posteriores de evolution400 son comparaciones de adaptación/histórico y no resultados independientes en held-out, y que no se reclama ninguna ganancia final en el conjunto protegido test100. Los diez resultados desconocidos del full400 permanecen sin determinar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9.409.813.744 parámetros, en FP16/BF16 se requieren aproximadamente 18,8 GB solo para pesos, más overhead de KV cache para contexto largo.
- GPU recomendadas: no disponibles en la información proporcionada. El autor menciona que el tensor parallelism dependía del hardware asignado, sin especificar modelos.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos, una GPU de 24 GB (RTX 4090) quedaría muy justa en BF16 sin cuantización, y no se publican pesos cuantizados.
- Opciones de despliegue: SGLang con parsing de razonamiento `qwen3`, parsing de herramientas `qwen3_coder` y backend de atención Triton, según el perfil capturado. También es compatible con `transformers` (librería declarada) y con endpoints compatibles (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| oreriano/qwen3.5-9b-agent-rsi-round1 | 9,41 B | 131.072 | Apache-2.0 | Checkpoint experimental de investigación con arnés H1 incluido |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible en esta ficha | Apache-2.0 (upstream) | Modelo base oficial; sin ajuste de agente ni arnés |
| Alternativas de 9 B para agentes de código | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación relevante es contra el propio modelo base: este checkpoint añade un ajuste LoRA mínimo y el empaquetado del arnés, pero no modifica la arquitectura ni el tamaño. No se dispone de datos para comparar con otras familias de modelos de tamaño similar.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo etiqueta como `experimental-checkpoint` y "research archive"; no está pensado para producción.
- Entrenamiento mínimo: 70 ejemplos, 13.935 tokens, cuatro pasos de optimizador; el efecto del fine-tuning sobre el comportamiento general es marginal y no está validado en held-out.
- Tensores MTP ausentes: faltan 15 tensores auxiliares del checkpoint original, lo que puede afectar a rutinas de inferencia que los esperen.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares; la única métrica es una comparación interna de 42 tareas.
- Resultados no independientes: el autor advierte de que evolution400 y comparaciones posteriores no son resultados held-out y de que no se reclama ganancia en test100.
- Sesgos y alucinaciones: no documentados en la información disponible; se heredan los del Qwen3.5-9B base, sin evaluar.
- Idiomas: no se documenta el soporte multilingüe de este checkpoint concreto.
- Licencia: Apache-2.0 para el checkpoint, con obligación de conservar la licencia y model card upstream de Qwen; el paquete Pi incluido declara MIT y las dependencias de runtime conservan sus avisos originales (el archivo no relicencia dependencias de terceros).
- Integridad del runtime: el autor señala que los bytes exactos del binario Node y dependencias históricas no fueron atestiguados de forma independiente; el runtime incluido es el capturado en test5, con sus propios hashes.
- El repositorio no contiene tareas de benchmark, trayectorias brutas, tests privados, ejemplos de entrenamiento ni credenciales de API.

## Enlaces

- Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio upstream del paquete Pi: https://github.com/earendil-works/pi
