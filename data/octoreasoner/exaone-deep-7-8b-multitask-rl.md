# OctoReasoner/EXAONE-Deep-7.8B-Multitask-RL

## Resumen

EXAONE-Deep-7.8B-Multitask-RL es un ajuste fino (fine-tuning) de tipo reinforcement learning sobre el modelo base LGAI-EXAONE/EXAONE-Deep-7.8B, publicado por el usuario OctoReasoner en Hugging Face. El modelo está orientado a generación de texto, generación de código y razonamiento sobre código (code-reasoning), y se ha entrenado con técnicas de aprendizaje por refuerzo (se citan CISPO y el framework verl) sobre el dataset OctoReasoner/FinalMix3.

Con 7.818.448.896 parámetros (7,8B) y formato safetensors, se posiciona como un modelo de tamaño medio apto para despliegue en GPU de consumo con cuantización. Su relevancia radica en ser un ejemplo de ajuste por RL de un modelo de razonamiento ya existente (EXAONE-Deep) para tareas multitarea centradas en código, con licencia EXAONE de tipo "other".

La información pública disponible es limitada: el repositorio fue creado el 25 de diciembre de 2026, tiene 0 descargas y 0 likes, y el acceso está restringido (gated), por lo que muchos detalles de entrenamiento y evaluación no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda de LGAI-EXAONE/EXAONE-Deep-7.8B); detalles internos no disponibles |
| Parametros totales | 7.818.448.896 (7,8B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible oficialmente; al ser safetensors en transformers, admite cuantización post-entrenamiento estándar (GPTQ, AWQ, GGUF) no verificada en la ficha |
| Idiomas soportados | No disponibles |
| Licencia | EXAONE (etiqueta "license:other", licencia exaone) |
| Formato de pesos | safetensors (repo de 15,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de LGAI-EXAONE/EXAONE-Deep-7.8B, un transformer decoder-only de 7,8B parámetros perteneciente a la familia EXAONE Deep de LG AI Research, orientado a razonamiento. Sobre esa base, OctoReasoner aplica un ajuste fino con aprendizaje por refuerzo multitarea. Las etiquetas del repositorio indican el uso de CISPO (una variante de optimización de política para RL) y el framework verl, además de clasificarse como "reinforcement-learning".

El dataset de entrenamiento citado es OctoReasoner/FinalMix3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo fases previas de SFT, DPO o RLHF, ni sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El modelo requiere código personalizado ("custom_code") para cargarse con transformers, lo que sugiere modificaciones en la configuración o en la clase del modelo.

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Generación de código y razonamiento sobre código (tags "code", "code-generation", "code-reasoning").
- Razonamiento multitarea potenciado mediante ajuste por refuerzo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo base EXAONE-Deep está orientado a razonamiento, pero no se confirma para este ajuste.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el nombre "Deep" del base sugiere razonamiento extendido, pero no se detalla.

## Casos de uso

- Asistente de programación en IDE: el modelo puede generar y explicar código en tareas de autocompletado y corrección, aprovechando su especialización en code-generation y code-reasoning.
- Revisión de código en pipelines de CI/CD: integrado como paso de análisis para detectar errores lógicos o proponer parches, dado su entrenamiento en razonamiento sobre código.
- Generación de tests unitarios: a partir de fragmentos de código, el modelo puede producir casos de prueba y razonar sobre los bordes del contrato de una función.
- Explicación de código heredado: el modelo puede documentar y resumir funciones complejas, útil en tareas de mantenimiento y onboarding de equipos.
- Resolución de problemas algorítmicos: entrenado con RL multitarea, es adecuado para practicar y resolver ejercicios de programación con razonamiento paso a paso.
- Chat técnico conversacional: su tag "conversational" permite usarlo como asistente de dudas técnicas en entornos de desarrollo, siempre que se valide el contexto disponible.
- Prototipado de agentes de código: aunque el soporte de tool calling no está confirmado, puede emplearse como núcleo generador en flujos de agente con orquestación externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 15,6 GB de pesos, por lo que se necesitan en torno a 16-18 GB de VRAM. En cuantización de 8 bits, ~8 GB; en 4 bits, ~4-5 GB (estimaciones estándar para 7,8B, no verificadas en la ficha).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16. Para cuantización 4/8 bits, RTX 3090/4090 o GPUs consumer con 8-24 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en FP16 ajustado o en cuantización; en GPUs de 8 GB solo con cuantización 4 bits.
- Opciones de despliegue: transformers (requiere custom_code y acceso gated); vLLM, llama.cpp, Ollama o TGI no están confirmados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-Deep-7.8B-Multitask-RL (este) | 7,8B | No disponible | Sin benchmarks publicados | EXAONE (other) | Gated en HF |
| LGAI-EXAONE/EXAONE-Deep-7.8B (base) | 7,8B | No disponible en esta ficha | Benchmarks del base no incluidos aquí | EXAONE | Público/gated según HF |
| Otros ajustes RL de 7-8B para código | No disponible | No disponible | No disponible | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste por RL sobre un dataset propio (FinalMix3) puede introducir sesgos no documentados.
- Riesgo de alucinación: presente como en cualquier LLM de 7,8B; no hay evaluación publicada que lo cuantifique.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados, lo que impide garantizar su comportamiento multilingüe.
- Restricciones de licencia: licencia EXAONE ("other"), con condiciones específicas de uso comercial que deben revisarse antes de producción; el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, creado recientemente (25/12/2026), sin benchmarks ni documentación de evaluación; requiere código personalizado ("custom_code") para cargarse; no se confirma soporte de tool calling, agentes ni despliegue en vLLM/llama.cpp. Se recomienda validación exhaustiva antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-7.8B-Multitask-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Dataset: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
