# WUrbane/igsm-finetune-300m

## Resumen

RebindEval · iGSM · 300M es un repositorio de cuatro modelos de lenguaje de 300M de parámetros afinados sobre la tarea sintética iGSM (intervalo de aritmética modular con variables), desarrollado por el usuario WUrbane en el marco del proyecto de investigación RebindEval. El objetivo del conjunto es comparar el efecto de dos optimizadores de preentrenamiento (AdamW y Muon) y dos optimizadores de ajuste fino (AdamW y Muon) sobre la capacidad de un modelo para ejecutar la computación aprendida en lugar de memorizar respuestas, mediante una evaluación de "rebinding" de variables: se prueban números nuevos (Seen) y nombres entrenados trasladados a roles que nunca ocuparon (Rebind).

Los modelos parten de dos checkpoints de 300M preentrenados con 24B de tokens (`OptimizerStudy/adamw_300m_4` y `OptimizerStudy/muon_300m_4`) y se ajustan durante una época sobre 43.648 problemas de iGSM. Cada subcarpeta del repositorio contiene un modelo completo independiente con pesos, configuración, tokenizador y `EXPORT.json`, y se usa como material para el análisis de prefijo oráculo descrito en el apéndice del artículo.

Su relevancia es metodológica: ofrece un banco controlado 2×2 (fuente AdamW/Muon × optimizador de ajuste AdamW/Muon) sobre arquitectura Llama pequeña y datos generados por reglas, útil para estudiar divergencias entre optimizadores dentro del training de modelos ligeros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas, hidden size 768, MLP 3.072, 12 cabezas) |
| Parámetros totales | 499,0M (302,0M sin embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt ≤ 1.024, objetivo ≤ 768) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`), según la model card |
| Licencia | `other` / `base-model-terms` (términos del modelo base) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Arquitectura Llama estándar de 32 capas, hidden size 768, tamaño de MLP 3.072 y 12 cabezas de atención. Los modelos base se preentrenaron con 24B de tokens; sobre cada uno se hizo un ajuste fino de una época (682 pasos, 43.648 problemas) con batch de 64 secuencias y longitud máxima de 2.048 tokens. Durante el ajuste se comparan dos optimizadores que actualizan las matrices ocultas de los bloques de atención y MLP, mientras que los embeddings, la capa de salida y las normas mantienen AdamW con η = 3e-5 en los cuatro modelos. Las tasas de aprendizaje usadas en el ajuste son 3e-4 (fuente AdamW + AdamW), 1e-3 (fuente AdamW + Muon), 1e-5 (fuente Muon + AdamW) y 1e-4 (fuente Muon + Muon).

La innovación metodológica es el diseño RebindEval: se mide si el modelo ejecuta la regla subyacente o memoriza asociaciones entre nombres y roles. Los datos son sintéticos y generados por reglas (`WUrbane/rebindeval-igsm-v1`), con tareas de aritmética módulo 23 en un formato Define/so y una línea final `Answer: n`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés orientada a resolución de problemas aritméticos modulares (módulo 23) expresados en lenguaje natural.
- Razonamiento simbólico paso a paso con formato estructurado (`Define X as a; so a = ...`).
- Evaluación de la fidelidad de computación vía tareas de rebinding de variables (Seen y Rebind).
- Decodificación determinista por defecto en la evaluación (greedy decoding, sin token BOS).
- Uso en investigación comparativa de optimizadores (AdamW frente a Muon en preentrenamiento y ajuste).
- No se documentan capacidades de tool calling, agentes, visión, audio, ni modo "thinking" explícito.

## Casos de uso

- Investigación de optimizadores: el banco 2×2 permite aislar el efecto del optimizador de preentrenamiento y del de ajuste sobre la generalización a números nuevos y a reasignaciones de variables, sin cambiar arquitectura ni datos.
- Estudio de memorización frente a computación: con pares Seen y Rebind se puede cuantificar si un modelo de 300M ejecuta realmente las reglas inducidas o recurre a la memoria de patrones de entrenamiento.
- Análisis de prefijo oráculo: los cuatro modelos son el sustrato experimental para el apéndice Oracle Prefix on iGSM, midiendo cómo evoluciona la solución correcta dado un prefijo parcial del razonamiento.
- Benchmarking de fine-tuning reproducible: cualquier equipo puede clonar el repositorio y reproducir las tasas de aprendizaje documentadas (3e-4, 1e-3, 1e-5, 1e-4) como línea base para experimentos con Muon en tamaños pequeños.
- Desarrollo de prototipos de razonamiento aritmético modular: útil para integrar un modelo pequeño que resuelva problemas de comparación de magnitudes bajo módulo, con la restricción de que el dominio está estrictamente acotado a iGSM.
- Educación y demostración: ejemplos como el del quick start muestran de forma didáctica cómo se estructura un problema de aritmética modular y su solución intermedia en pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card apunta a los registros de evaluación en el dataset `WUrbane/rebindeval-results` y al apéndice Oracle Prefix on iGSM del artículo, pero no incluye tablas numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32 (configuración del quick start, `torch_dtype=torch.float32`) los 499M parámetros ocupan aproximadamente 2 GB de pesos, más overhead de activaciones y caché KV; en bfloat16 aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en precisión reducida. GPUs consumer como RTX 3060/4060, RTX 4090 o A10G pueden ejecutar el modelo sin problemas.
- Cabe en GPU consumer: sí, incluso en tarjetas de gama media (8 GB) en float16/bfloat16.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y subcarpeta del repositorio (como en el quick start); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La evaluación usa greedy decoding con `max_new_tokens=768`, sin cifras de tiempo publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RebindEval iGSM 300M (AdamW source) | 499M totales (302M non-embedding) | 2.048 | base-model-terms | Hugging Face, 4 subcarpetas | Ajustado sobre `OptimizerStudy/adamw_300m_4` |
| RebindEval iGSM 300M (Muon source) | 499M totales (302M non-embedding) | 2.048 | base-model-terms | Hugging Face, 4 subcarpetas | Ajustado sobre `OptimizerStudy/muon_300m_4` |
| `OptimizerStudy/adamw_300m_4` (modelo base) | ~300M | no disponible | no disponible | Hugging Face | Preentrenado con AdamW sobre 24B tokens; sin ajuste a iGSM |
| `OptimizerStudy/muon_300m_4` (modelo base) | ~300M | no disponible | no disponible | Hugging Face | Preentrenado con Muon sobre 24B tokens; sin ajuste a iGSM |

No se dispone de otros modelos comparables de la misma familia publicados en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: los modelos están especializados en problemas iGSM con aritmética módulo 23 y formato Define/so; no deben usarse como modelos generales de lenguaje.
- Idiomas: solo se declara inglés; no hay cobertura multilingüe.
- Riesgo de alucinación: al tratarse de modelos pequeños entrenados sobre problemas sintéticos, pueden generar cadenas aritméticamente plausibles pero incorrectas o memorizar patrones superficiales; de hecho, la memorización frente a la computación es precisamente lo que RebindEval mide.
- Licencia: la licencia es `other` con `license_name: base-model-terms`; en el repositorio aparece también como `base-model-terms`. Debe revisarse con detalle antes de cualquier uso comercial.
- Tamaño del repo (8,0 GB) sugiere que contiene los cuatro modelos completos; descargar el repositorio entero puede ser innecesario si solo se despliega uno.
- Sin datos de cuantización publicados: no hay garantía de que existan versiones GGUF, int4 u int8 del modelo.
- Sin cobertura de tool calling, agentes ni capacidades multimodales.
- Terminología del autor: cuando la model card menciona las etiquetas think, no se han usado en esta ficha; en este repositorio no aparecen referencias a modo de razonamiento con etiquetas think.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/igsm-finetune-300m
- Colección de modelos: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset iGSM: https://huggingface.co/datasets/WUrbane/rebindeval-igsm-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Página del proyecto: https://wenbinwang12.github.io/RebindEval/
- Código: https://github.com/WenbinWang12/RebindEval
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_300m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_300m_4
