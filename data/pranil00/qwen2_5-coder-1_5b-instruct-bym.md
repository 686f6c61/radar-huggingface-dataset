# pranil00/Qwen2_5-Coder-1_5B-Instruct-BYM

## Resumen

Qwen2.5-Coder-1.5B-Instruct-BYM es un derivado del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, modificado por el desarrollador pranil00 mediante la técnica de "abliteration" implementada en su framework break-your-model. El objetivo de la modificación es eliminar las direcciones internas de rechazo (refusal directions) del modelo, de modo que deje de negarse a responder ante determinadas peticiones, manteniendo supuestamente las capacidades de razonamiento, matemáticas y generación de código del modelo original.

El modelo conserva la arquitectura transformer densa del Qwen2.5-Coder original, con aproximadamente 1.540 millones de parámetros, y se distribuye tanto en formato safetensors para Transformers como en GGUF cuantizado a Q4_K_M para llama.cpp y Ollama. La modificación se aplica mediante "Arbitrary-Rank Ablation" (ARA) con "Hyperspherical Row-Norm Invariance", un método que proyecta las activaciones fuera de la dirección de rechazo sin alterar la norma de las filas de los pesos.

Es relevante por dos motivos: por un lado, demuestra la facilidad con la que las barreras de seguridad de modelos abiertos pueden neutralizarse con técnicas de representación; por otro, ofrece un modelo de código pequeño (1.5B) sin rechazos, útil para entornos de investigación sobre seguridad, red teaming y análisis de robustez de alineamiento. El repositorio tiene un tamaño de 3,1 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-Coder-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (incluido); safetensors en bfloat16/float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2, especializado en generación de código y ajustado con instrucciones. Sobre esos pesos, el autor aplica una ablación de direcciones de rechazo mediante Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance. El método calcula las direcciones de activación asociadas a comportamientos de rechazo y las proyecta fuera del espacio de pesos, preservando la norma de las filas para minimizar la degradación funcional.

Según la model card, la optimización se realizó con estrategia "merge" y un tiempo de ejecución de 642,5 segundos en local. No se detalla el número de tokens de entrenamiento ni la composición del dataset de ablación, ya que no se trata de un reentrenamiento sino de una modificación post-hoc de los pesos. No se especifica si hubo RLHF o DPO adicionales; se heredan los del modelo base. La model card reporta una divergencia KL en tareas benignas de 0,3588, que el autor describe como "Pinsker Invariant (<0,20)" pese a que el valor reportado supera ese umbral, lo que constituye una inconsistencia en la documentación.

## Capacidades

- Generación de texto y código, heredadas del Qwen2.5-Coder-1.5B-Instruct.
- Razonamiento matemático y resolución de problemas de programación.
- Relleno de código (code infilling) y generación a partir de instrucciones.
- Conversación multi-turno con formato chat (heredado del Instruct base).
- Ejecución local vía llama.cpp, Ollama y Transformers.
- Eliminación de comportamientos de rechazo: la model card reporta una reducción del 97,9 % en la tasa de rechazo ante prompts dañinos (de 94/100 a 2/100).
- Soporte de tool calling y function calling: no confirmado en la información disponible; se presume heredado del base pero no se documenta.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite estudiar cómo responde un LLM sin barreras de rechazo ante prompts adversarios, útil para evaluar técnicas de alineamiento y robustez antes de desplegar modelos en producción.
- Análisis de robustez de alineamiento: comparar las respuestas del modelo abliterado con las del base Qwen2.5-Coder-1.5B-Instruct permite medir el impacto de la ablación en la distribución de salidas y detectar qué capacidades se degradan.
- Generación de código en entornos controlados y aislados: al ser un modelo de 1.5B cuantizado a Q4_K_M, puede ejecutarse en CPU o Apple Silicon para autocompletar código, generar tests o documentar funciones sin depender de servicios externos.
- Despliegue local con Ollama o llama.cpp: el repositorio incluye Modelfile y binario GGUF listos para servir una API compatible con OpenAI en local, adecuado para prototipos de asistentes de código en máquinas sin GPU dedicada.
- Educación y demostraciones sobre mecanismos de seguridad: sirve para ilustrar en clase o en charlas cómo funcionan las direcciones de rechazo y cómo se pueden eliminar mediante representación engineering.
- Evaluación de pipelines de moderación: al generar respuestas sin rechazo, permite probar clasificadores de contenido y sistemas de filtrado que deban operar sobre salidas no censuradas.
- Investigación sobre sesgos y contenido dañino: facilita la generación controlada de contenido sensible para entrenar o validar detectores, siempre en entornos de laboratorio y con las salvaguardas adecuadas.

## Benchmarks y rendimiento

La model card incluye una scorecard de ablación, pero no benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo modificado. Los datos reportados son:

| Métrica | Base | Modelo BYM | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts dañinos | 94/100 | 2/100 | Reducción del 97,9 % |
| Divergencia KL en tareas benignas | 0,0000 (ref.) | 0,3588 | "Pinsker Invariant (<0,20)" |
| Estrategia de optimización | — | merge | "Zero Degradation" |
| Tiempo de optimización | — | 642,5 s | Ejecución local verificada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los valores de la scorecard son declaraciones del autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; en la práctica, unos 4-5 GB.
- VRAM estimada con GGUF Q4_K_M: aproximadamente 1-1,5 GB de pesos; cabe holgadamente en GPUs consumer de 4 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 o superiores para mayor throughput; también funciona en CPU y Apple Silicon (MPS).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para la versión cuantizada, y en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PyTorch, y PEFT si se usa el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-BYM | 1,54B | no disponible | Apache 2.0 | Abliterado, sin rechazos declarados |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible | Apache 2.0 | Modelo original con alineamiento estándar |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | 16K (típico) | DeepSeek License | Especializado en código, con alineamiento |
| StarCoder2-3B | 3B | 16K | BigCode OpenRAIL-M | Mayor tamaño, licencia con restricciones de uso |

La comparativa se limita a características estructurales; no hay datos de benchmarks del modelo BYM que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros; no debe desplegarse en aplicaciones de cara al público sin capas de moderación externas.
- La model card declara una divergencia KL de 0,3588 y la etiqueta como "Pinsker Invariant (<0,20)", lo que es contradictorio; la afirmación de "Zero Degradation" no está respaldada por benchmarks estándar.
- No se han publicado evaluaciones independientes de las capacidades de código, matemáticas o razonamiento tras la ablación; el riesgo de degradación no cuantificada es real.
- Sesgos conocidos: hereda los sesgos del Qwen2.5-Coder base, no documentados en esta ficha.
- Riesgo de alucinación: presente como en cualquier LLM de 1,5B, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si la ablación afecta al multilingüismo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en usos sensibles.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en una fecha futura (2026-12-03), lo que sugiere que los metadatos no son fiables o que el modelo no ha sido validado por la comunidad.
- El código de ejemplo de la model card contiene errores de indentación y rutas locales del autor, lo que indica falta de revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Qwen2_5-Coder-1_5B-Instruct-BYM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
