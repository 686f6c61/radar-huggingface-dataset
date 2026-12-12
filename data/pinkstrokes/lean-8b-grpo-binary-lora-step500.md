# Pinkstrokes/lean-8b-grpo-binary-lora-step500

## Resumen

Lean-8b-grpo-binary-lora-step500 es un adaptador LoRA de tipo PEFT publicado por el usuario Pinkstrokes, entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base EPFL-LARA/lean-standard-prover-qwen3-8b-sft. Su propósito es la demostración automática de teoremas en Lean 4, una tarea en la que el modelo debe generar tácticas y pruebas que el comprobador formal acepte. El adaptador corresponde al checkpoint del paso 500 de un entrenamiento con recompensa binaria (la prueba compila o no compila), un esquema de RL habitual para alinear generadores de código formal.

El modelo hereda la arquitectura de Qwen3-8B a través de la cadena de dependencias (base_model apunta a un SFT de EPFL-LARA construido sobre Qwen3-8B), por lo que se trata de un transformer denso de aproximadamente 8 mil millones de parámetros con soporte nativo de contexto largo. El adaptador en sí es de reducido tamaño (el repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere pesos aún no materializados o un artefacto mínimo), y se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en la plataforma.

Su relevancia es acotada pero específica: se trata de un experimento de RL con verificación formal, un área donde los datos de entrenamiento son escasos y la señal de recompensa es verificable de forma automática. No obstante, la ausencia de documentación, benchmarks y descargas hace que deba evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B, heredada vía EPFL-LARA/lean-standard-prover-qwen3-8b-sft) |
| Parametros totales | ~8 mil millones (modelo base); el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero no se confirma aquí) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; las cuantizaciones del modelo fusionado no están documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre EPFL-LARA/lean-standard-prover-qwen3-8b-sft, un modelo de demostración de teoremas en Lean 4 afinado por el laboratorio EPFL-LARA a partir de Qwen3-8B. La arquitectura subyacente es un transformer decoder-only denso de unos 8 mil millones de parámetros, con atención multi-cabeza estándar y las innovaciones propias de la familia Qwen3 (no detalladas en la información disponible). El adaptador LoRA introduce matrices de bajo rango en capas seleccionadas, lo que permite un ajuste eficiente sin modificar los pesos base.

El entrenamiento utiliza GRPO con recompensa binaria: cada generación del modelo se evalúa compilando la prueba en Lean 4, y la recompensa es 1 si el comprobador acepta la prueba y 0 en caso contrario. Este esquema, popularizado por DeepSeek-R1, evita la necesidad de un modelo crítico separado y aprovecha la verificación formal como señal objetiva. El checkpoint publicado corresponde al paso 500. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de problemas Lean, ni si se aplicaron fases adicionales de DPO o RLHF más allá del GRPO.

## Capacidades

- Generación de pruebas formales en Lean 4: el modelo produce tácticas y términos que pueden compilarse con el comprobador Lean.
- Razonamiento matemático formal: adecuado para problemas de teoría de tipos, álgebra y análisis expresados en Lean.
- Generación de texto general: al heredar Qwen3-8B, conserva capacidades de generación en lenguaje natural, aunque el ajuste GRPO puede haber desplazado su distribución hacia código formal.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el entrenamiento con GRPO implica cadenas de razonamiento, pero no se documenta un modo agente explícito.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documenta modo thinking explícito ni visión/audio; las etiquetas think del modelo base no se confirman en esta ficha.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo se usaría como generador de pruebas dentro de un bucle de verificación, donde cada propuesta se compila y se descarta si falla. Es adecuado porque el entrenamiento GRPO con recompensa binaria optimiza directamente la tasa de compilación.
- Asistencia a matemáticos formales: integrado en un IDE como VS Code con la extensión Lean 4, el modelo puede sugerir tácticas para objetivos abiertos, reduciendo el tiempo de escritura de pruebas.
- Generación de lemas auxiliares: en proyectos de formalización grandes (por ejemplo, Mathlib), el modelo puede proponer lemas intermedios que luego se verifican y se incorporan al repositorio.
- Evaluación de curricula de RL: investigadores pueden usar este checkpoint como referencia para estudiar el efecto del paso de entrenamiento y de la recompensa binaria en la calidad de las pruebas generadas.
- Filtrado de datos sintéticos: las pruebas generadas y verificadas pueden servir para aumentar datasets de entrenamiento de otros modelos de demostración formal.
- Educación en lógica y teoría de tipos: el modelo puede generar ejemplos de pruebas paso a paso para entornos docentes, siempre que un humano valide la corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo de 8 mil millones de parámetros, la VRAM depende del modelo base. En FP16 se requieren aproximadamente 16 GB; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones para el modelo base y no están confirmadas para este adaptador.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y serving de alta concurrencia; RTX 4090 (24 GB) para inferencia en FP16; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 u 8 bits, siempre que se fusione el adaptador con el modelo base.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras fusionar el adaptador (merge_and_unload) y convertir a GGUF; el adaptador PEFT por sí solo requiere transformers con peft.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinkstrokes/lean-8b-grpo-binary-lora-step500 | ~8B (base) + LoRA | no disponible | Lean 4, GRPO binario | Apache 2.0 | Gated en HF |
| EPFL-LARA/lean-standard-prover-qwen3-8b-sft | ~8B | no disponible | Lean 4, SFT | no disponible | Público en HF |
| DeepSeek-Prover-V2 (familia) | no disponible | no disponible | Lean 4, RL | no disponible | Público |
| Goedel-Prover (familia) | no disponible | no disponible | Lean 4, RL | no disponible | Público |

La comparativa se limita a la categoría de demostradores formales en Lean 4; los datos de parámetros y contexto de los competidores no están confirmados en la información disponible para esta ficha.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Sin documentación: no hay model card detallada, benchmarks ni ejemplos de uso, lo que impide validar su calidad real.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de reproducibilidad por terceros.
- Repositorio de 0.0 GB: los pesos del adaptador podrían no estar materializados o ser mínimos, lo que hace incierta la disponibilidad real del artefacto.
- Especialización estrecha: el ajuste GRPO con recompensa binaria puede degradar capacidades generales de generación de texto del modelo base.
- Riesgo de alucinación: en dominios formales, una prueba que no compila es un fallo objetivo; el modelo puede generar tácticas plausibles pero incorrectas, por lo que siempre debe verificarse con Lean.
- Sesgos: no documentados; al heredar Qwen3-8B, puede arrastrar sesgos del corpus de preentrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base EPFL-LARA y Qwen3-8B tienen sus propias condiciones que deben verificarse por separado.
- Idiomas: no se confirma soporte multilingüe; el uso previsto es en inglés técnico y Lean 4.

## Enlaces

- Hugging Face: https://huggingface.co/Pinkstrokes/lean-8b-grpo-binary-lora-step500
- Modelo base: https://huggingface.co/EPFL-LARA/lean-standard-prover-qwen3-8b-sft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
