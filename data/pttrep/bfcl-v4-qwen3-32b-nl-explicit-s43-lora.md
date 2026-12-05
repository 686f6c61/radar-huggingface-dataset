# PTTREP/bfcl-v4-qwen3-32b-nl-explicit-s43-lora

## Resumen

El modelo `PTTREP/bfcl-v4-qwen3-32b-nl-explicit-s43-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen3-32B de Alibaba Qwen. Lo publica el usuario PTTREP como parte de un estudio sobre representaciones de documentación de herramientas en el benchmark BFCL v4 (Berkeley Function Calling Leaderboard), concretamente en la variante de documentación en lenguaje natural explícito (`nl_explicit`) con semilla 43. No se trata de un modelo completo, sino de pesos de adaptación que deben combinarse con el modelo base para su uso.

El adaptador está diseñado para mejorar o estudiar el comportamiento de Qwen3-32B en tareas de function calling y tool calling, un área crítica para la construcción de agentes y sistemas que interactúan con APIs externas. El repositorio contiene únicamente los pesos LoRA en formato safetensors (1,6 GB), junto con la configuración de entrenamiento (`run.json`) y checkpoints intermedios (checkpoint-150), lo que lo convierte en un artefacto de investigación más que en un modelo listo para producción.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador especializado en function calling sobre uno de los modelos abiertos de 32B más utilizados; por otro, ilustra una práctica creciente de publicar adaptadores LoRA como artefactos reproducibles de estudios comparativos, lo que permite a otros investigadores replicar o extender el trabajo. Al ser un adaptador QLoRA con r=16, su huella de almacenamiento es reducida y puede cargarse sobre el modelo base con la librería PEFT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, r=16) sobre transformer denso Qwen3-32B |
| Parametros totales | Adaptador LoRA: no disponible (r=16); modelo base Qwen3-32B: 32 000 millones aprox. |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | No disponible en la información del adaptador (heredada del base Qwen3-32B) |
| Tipos de cuantizacion | QLoRA (cuantización del base durante entrenamiento); pesos del adaptador en bf16/fp32 según safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-32B |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con rango r=16 sobre el modelo base Qwen/Qwen3-32B en la revisión `9216db5781bf21249d130ec9da846c4624c16137`. Qwen3-32B es un transformer denso de 32 000 millones de parámetros; el adaptador congela los pesos del base y entrena matrices de bajo rango en las capas seleccionadas, lo que reduce drásticamente los requisitos de memoria durante el ajuste. El nombre del run (`nl_explicit_s43`) indica que se trata de la variante de documentación de herramientas en lenguaje natural explícito, con semilla 43, dentro de un estudio sistemático sobre cómo la representación de la documentación de herramientas afecta al rendimiento en BFCL v4.

El entrenamiento se enmarca en el benchmark BFCL v4 (Berkeley Function Calling Leaderboard), orientado a evaluar la capacidad de los modelos para invocar funciones correctamente a partir de descripciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye `run.json` con la configuración registrada por el script de entrenamiento y un checkpoint intermedio (checkpoint-150), lo que sugiere un proceso de ajuste relativamente corto y reproducible.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-32B.
- Function calling y tool calling: el adaptador está específicamente entrenado para mejorar la invocación de funciones a partir de documentación en lenguaje natural explícito.
- Soporte de agentes y razonamiento multi-paso en el contexto de selección y parametrización de herramientas.
- Capacidades multilingües: no documentadas en la información del adaptador (dependen del base).
- Capacidades especiales (thinking mode, visión, audio): no documentadas para este adaptador; dependen del base Qwen3-32B.
- No se documentan capacidades de código, matemáticas o visión específicas del adaptador.

## Casos de uso

- Investigación en function calling: el adaptador sirve como artefacto reproducible para estudiar cómo la forma de la documentación de herramientas (explícita vs. implícita) afecta a la precisión de invocación en BFCL v4.
- Evaluación comparativa de representaciones de documentación: permite replicar el run `nl_explicit_s43` y contrastarlo con otras variantes del mismo estudio (otras semillas o formas de documentación).
- Construcción de agentes sobre APIs: al cargarse sobre Qwen3-32B, puede emplearse para prototipar agentes que seleccionan y parametrizan funciones a partir de descripciones en lenguaje natural.
- Baseline para ajuste fino: sirve como punto de partida para experimentos de QLoRA sobre Qwen3-32B en dominios específicos de tool calling.
- Docencia y formación: útil para demostrar el flujo completo de PEFT (carga de adaptador, fusión con el base, evaluación) en cursos de IA aplicada.
- Auditoría de robustez: permite analizar la sensibilidad del modelo a la semilla (s43) y a la formulación de la documentación de herramientas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa ~1,6 GB en disco; para inferencia debe cargarse junto con el modelo base Qwen3-32B, que en bf16 requiere aproximadamente 64 GB de VRAM (32B × 2 bytes), y en cuantización de 4 bits alrededor de 16-20 GB.
- GPU recomendadas: A100 80GB o H100 para el base en bf16; A100 40GB, RTX 4090 (24 GB) o RTX A6000 (48 GB) para el base cuantizado a 4/8 bits.
- Cabe en GPU de consumo: sí, con cuantización agresiva (4 bits) en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque con margen ajustado para contexto largo.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM o TGI para servir el base fusionado; llama.cpp/Ollama solo si se convierte el base a GGUF (el adaptador no es directamente compatible con GGUF sin fusión previa).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTTREP/bfcl-v4-qwen3-32b-nl-explicit-s43-lora | Adaptador LoRA sobre 32B | Heredado del base | Function calling (BFCL v4) | No disponible | Hugging Face |
| Qwen/Qwen3-32B (base) | 32B | No disponible en esta ficha | Modelo generalista | No disponible | Hugging Face |
| Otros adaptadores del mismo estudio (otras semillas/variantes) | Adaptadores LoRA sobre 32B | Heredado del base | Function calling (BFCL v4) | No disponible | Hugging Face (presumiblemente) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el base Qwen/Qwen3-32B en la revisión indicada; sin él, el adaptador no es utilizable.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base y del adaptador antes de producción.
- Idiomas no documentados: el comportamiento multilingüe depende del base y no está validado para el adaptador.
- Riesgo de alucinación: inherente al modelo base; el adaptador no lo mitiga y puede amplificarlo en dominios fuera de la distribución de entrenamiento (BFCL v4).
- Sesgos: no documentados; se heredan los del base Qwen3-32B.
- Contexto: la longitud de contexto efectiva no se especifica en la información del adaptador.
- Artefacto de investigación: descargas 0 y likes 0 en el momento de la consulta; no hay evidencia de validación externa ni de uso en producción.
- Checkpoint intermedio: el repositorio incluye checkpoint-150, lo que sugiere que el adaptador final puede no ser el óptimo; conviene evaluar ambos.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-nl-explicit-s43-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Revisión del base: `9216db5781bf21249d130ec9da846c4624c16137`
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la información proporcionada
- Paper o blog del estudio: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
