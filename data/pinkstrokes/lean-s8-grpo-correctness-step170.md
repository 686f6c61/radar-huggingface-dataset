# Pinkstrokes/lean-s8-grpo-correctness-step170

## Resumen

Lean-s8-grpo-correctness-step170 es un ajuste fino del modelo EPFL-LARA/lean-standard-prover-qwen3-8b-sft, desarrollado por el usuario Pinkstrokes. Se trata de un modelo de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) orientado a la demostración automática de teoremas en Lean 4, la versión del asistente de pruebas interactivo basado en teoría de tipos dependientes. El modelo parte de la familia Qwen3 y ha sido especializado mediante SFT y posteriormente GRPO (Group Relative Policy Optimization) para mejorar la corrección de las demostraciones generadas.

El nombre del checkpoint sugiere que el entrenamiento con GRPO se orientó a optimizar la "corrección" (correctness) de las pruebas, y que este es el paso 170 del proceso. El modelo está pensado para investigadores que trabajan en automatización de pruebas formales, verificación de software y razonamiento matemático simbólico. Su relevancia radica en la escasez de modelos abiertos especializados en Lean 4 con licencia permisiva y tamaño manejable para despliegue en hardware de gama alta consumer.

La información pública disponible es limitada: el repositorio tiene 0 descargas y 0 likes, el acceso está restringido (gated) y no se han publicado resultados de benchmarks ni detalles del dataset de entrenamiento en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 8.190.735.360 (~8,2 B) |
| Parámetros activos | no disponible (no es MoE según el tamaño) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; se asume compatibilidad con GGUF/AWQ vía herramientas externas, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | EPFL-LARA/lean-standard-prover-qwen3-8b-sft |
| Tamaño del repositorio | 16,4 GB |
| Fecha de creación | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3 en su variante de 8 mil millones de parámetros: un transformer decoder-only con atención causal estándar, prenormalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Sobre esta base, EPFL-LARA aplicó un ajuste fino supervisado (SFT) para especializarlo en la generación de demostraciones en Lean 4, dando lugar al checkpoint lean-standard-prover-qwen3-8b-sft. Pinkstrokes partió de ese checkpoint y aplicó GRPO (Group Relative Policy Optimization), una variante de optimización por refuerzo sin modelo crítico que compara grupos de respuestas muestreadas para una misma consulta y refuerza las que obtienen mayor recompensa.

El nombre del checkpoint (grpo-correctness-step170) indica que la función de recompensa se centró en la corrección de las pruebas generadas, probablemente verificando si el código Lean 4 compila y cierra el objetivo propuesto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de RL ni los hiperparámetros del proceso GRPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de demostraciones formales en Lean 4: tácticas, términos de prueba y scripts completos que buscan cerrar objetivos (`theorem`, `lemma`, `example`).
- Razonamiento matemático simbólico orientado a teoría de tipos dependientes.
- Generación de texto conversacional en formato chat (tag `conversational`).
- Ajuste por refuerzo orientado a corrección: se espera que el modelo priorice pruebas que compilan frente a pruebas plausibles pero inválidas, aunque no hay métricas publicadas que lo confirmen.
- Compatibilidad con Text Generation Inference (tag `text-generation-inference`) y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas en proyectos Lean 4: el modelo puede recibir un objetivo (`theorem`) y el contexto de lemas disponibles, y proponer un script de tácticas que el compilador de Lean valide. Es adecuado porque ha sido entrenado específicamente sobre el lenguaje táctico de Lean 4 y ajustado por corrección.
- Asistente en entornos de verificación formal: integrado en un bucle donde el usuario escribe el enunciado y el modelo sugiere el cuerpo de la prueba, reduciendo el tiempo de escritura manual de demostraciones rutinarias.
- Generación de lemas auxiliares: dado un objetivo complejo, el modelo puede proponer lemas intermedios (`have`) que faciliten la prueba principal, un patrón habitual en el desarrollo de bibliotecas matemáticas formales como Mathlib.
- Docencia de lógica y teoría de tipos: como generador de ejemplos de pruebas comentadas o de ejercicios resueltos en Lean 4, con la ventaja de que las salidas pueden verificarse mecánicamente con el compilador.
- Investigación en RL para razonamiento formal: sirve como punto de partida o referencia para experimentos de GRPO aplicados a demostración automática, dado que el checkpoint documenta explícitamente la etapa de RL y el paso 170.
- Verificación de especificaciones de software: traducción de invariantes o pre/postcondiciones a Lean 4 y generación de esquemas de prueba para validar propiedades de programas.
- Pipeline de generación y filtrado de datos: usar el modelo para producir candidatos de prueba en masa y filtrar por compilación exitosa, generando datasets sintéticos de Lean 4 para entrenar modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 20-24 GB.
- VRAM estimada en cuantización de 8 bits: ~8-9 GB de pesos, con un total práctico de 12-16 GB.
- VRAM estimada en cuantización de 4 bits: ~4-5 GB de pesos, con un total práctico de 8-10 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, RTX A6000.
- GPU consumer: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado; en RTX 3090 (24 GB) también es viable. En GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) requiere cuantización de 8 bits. En GPUs de 8-12 GB es necesario cuantizar a 4 bits.
- Opciones de despliegue: transformers (librería declarada), Text Generation Inference (tag `text-generation-inference`), y previsiblemente vLLM, llama.cpp u Ollama tras conversión a GGUF, aunque no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Acceso |
|---|---|---|---|---|---|
| lean-s8-grpo-correctness-step170 | ~8,2 B | no disponible | Lean 4 + GRPO por corrección | Apache 2.0 | Gated |
| EPFL-LARA/lean-standard-prover-qwen3-8b-sft (modelo base) | ~8,2 B | no disponible | Lean 4 vía SFT | no disponible en esta ficha | no disponible |
| Qwen3-8B (modelo generalista de origen) | ~8,2 B | no disponible | Propósito general, razonamiento y código | Apache 2.0 (según familia Qwen3) | Abierto |

La comparación cuantitativa de rendimiento no es posible porque no se han publicado benchmarks del checkpoint ni del modelo base en la información disponible. La diferencia principal frente al modelo base es la etapa adicional de GRPO orientada a corrección; frente a Qwen3-8B generalista, la especialización en Lean 4 y la probable pérdida de capacidades generales fuera del dominio formal.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base ni de rendimiento en tareas estándar de demostración (MiniF2F, ProofNet u otras).
- Riesgo de alucinación formal: como todo modelo generativo aplicado a Lean 4, puede producir tácticas sintácticamente plausibles pero inválidas; toda salida debe verificarse con el compilador de Lean.
- Sesgo de dominio: el ajuste por RL sobre corrección puede reducir la diversidad de estrategias de prueba y favorecer patrones repetitivos que funcionaron durante el entrenamiento.
- Idiomas no declarados: se desconoce si conserva capacidades multilingües del Qwen3 original; no debe asumirse soporte fuera del inglés técnico y del propio lenguaje Lean.
- Contexto no documentado: se desconoce la ventana máxima; para pruebas con muchos lemas en contexto conviene validar empíricamente el límite antes de producción.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base EPFL-LARA, cuyos términos no se detallan en la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de la ficha, sin validación comunitaria; tratar como checkpoint experimental de investigación.
- Sin información sobre datos de entrenamiento: no se puede evaluar contaminación de benchmarks ni composición del dataset de RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pinkstrokes/lean-s8-grpo-correctness-step170
- Modelo base: https://huggingface.co/EPFL-LARA/lean-standard-prover-qwen3-8b-sft
- Organización EPFL-LARA en Hugging Face: https://huggingface.co/EPFL-LARA
- Familia Qwen3: https://huggingface.co/Qwen
- Lean 4 (repositorio oficial): https://github.com/leanprover/lean4
- Mathlib (biblioteca matemática formal para Lean 4): https://github.com/leanprover-community/mathlib4
