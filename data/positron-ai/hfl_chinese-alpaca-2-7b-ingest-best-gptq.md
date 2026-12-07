# positron-ai/hfl_chinese-alpaca-2-7b-ingest-best-gptq

## Resumen

Este repositorio contiene una compilación cuantizada en GPTQ de 4 bits del modelo hfl/chinese-alpaca-2-7b, publicada por positron-ai. No se trata de un modelo nuevo ni de un entrenamiento adicional: es un artefacto de inferencia derivado del modelo base de HFL (Higgsfield AI / Shanghai AI Laboratory), que a su vez parte de Llama 2 de Meta y ha sido ajustado con instrucciones en chino mediante el método Alpaca. El objetivo es ofrecer una versión de menor huella de memoria para despliegue en GPU, manteniendo la estructura del transformer original.

El modelo base chinese-alpaca-2-7b es un transformer decoder-only de aproximadamente 6,93 mil millones de parámetros, con un contexto heredado de la familia Llama 2 (4.096 tokens en la versión original, aunque este dato no se confirma en la información disponible para el artefacto cuantizado). Su relevancia radica en que permite ejecutar un modelo de instrucciones en chino en hardware más modesto gracias a la cuantización de pesos a 4 bits con group size 64.

La aportación de positron-ai se limita al proceso de cuantización: no se documentan métricas de calidad, ni divergencia KL, ni perplejidad, ni evaluaciones de benchmarks. El artefacto se distribuye bajo la licencia Llama 2, con las restricciones de uso que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.929.256.448 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion del artefacto (heredada de Llama 2 / chinese-alpaca-2) |
| Tipos de cuantizacion | GPTQ 4 bits, group size 64, simetrica, desc_act desactivado, damp 0,05 |
| Idiomas soportados | no disponibles (el modelo base esta orientado al chino) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (GPTQ), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2: un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm y activación SwiGLU. El modelo base chinese-alpaca-2-7b fue producido por HFL mediante ajuste supervisado de instrucciones sobre Llama 2 con datos en chino, siguiendo el esquema Alpaca. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base dentro de la información proporcionada.

La innovación técnica de este artefacto concreto es exclusivamente la cuantización: GPTQ con pesos de 4 bits, cuantización simétrica por grupos de 64, activaciones sin cuantizar, desc_act desactivado y un conjunto de calibración mixto de dominio universal con 256 muestras de 2.048 tokens. El toolchain empleado fue GPTQModel 5.8.0 con transformers 4.57.6, torch 2.9.1 y CUDA 12.8. No se documentan técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en chino, heredada del ajuste de instrucciones del modelo base.
- Seguimiento de instrucciones conversacionales de tipo Alpaca.
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 7B del modelo original.
- Generación de código y matemáticas: capacidad no verificada en este artefacto, ya que no se publican evaluaciones.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el modelo base está especializado en chino.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue de un asistente conversacional en chino sobre GPU con memoria limitada: la cuantización a 4 bits reduce el peso de los pesos a aproximadamente 4,4 GB, lo que permite servirlo en tarjetas de gama media que no admitirían el modelo en fp16.
- Prototipado rápido de aplicaciones de generación de texto en chino: al ser compatible con transformers y text-generation-inference, se puede integrar en un endpoint de pruebas sin reentrenar nada.
- Evaluación comparativa de formatos de cuantización: útil para medir la degradación de calidad frente al modelo base antes de decidir un formato de producción.
- Generación de contenido asistida en entornos con restricciones de VRAM: por ejemplo, resúmenes o reescritura de textos en chino en una única GPU consumer.
- Fine-tuning ligero o adaptación posterior (LoRA) sobre la base cuantizada, si el pipeline lo permite, para dominios específicos en chino.
- Servicio de inferencia de bajo coste en clústeres pequeños: el tamaño reducido permite mayor densidad de instancias por nodo, aunque sin datos de throughput publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan métricas de calidad, divergencia KL, precisión ni perplejidad, y que la validación se gestiona internamente por Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4,5-5 GB solo para pesos en 4 bits; con caché KV y overhead de runtime, se recomienda al menos 8 GB para contextos moderados.
- GPU recomendadas: RTX 3090, RTX 4090, A10, L4, A100 y H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores, siempre que el runtime GPTQ esté soportado.
- Opciones de despliegue: transformers con GPTQ, text-generation-inference (etiqueta endpoints_compatible), y potencialmente vLLM si admite GPTQ con estos parámetros; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/hfl_chinese-alpaca-2-7b-ingest-best-gptq | 6,93B | no disponible | GPTQ 4 bits | llama2 | Hugging Face, 64 descargas |
| hfl/chinese-alpaca-2-7b (base) | 6,93B | no disponible | fp16 | llama2 | Hugging Face, modelo original |
| Otras compilaciones GPTQ de chinese-alpaca-2-7b | 6,93B | no disponible | GPTQ 4 bits | llama2 | disponibles en la comunidad, sin datos comparativos verificados |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No se publican métricas de calidad: se desconoce la degradación introducida por la cuantización GPTQ 4 bits frente al modelo base.
- Riesgo de alucinación inherente a un modelo de 7B ajustado con instrucciones, sin evaluaciones que lo cuantifiquen.
- El modelo base está orientado al chino; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- La licencia Llama 2 impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy; es necesario revisar LICENSE.txt, NOTICE y USE_POLICY.md del repositorio.
- El artefacto tiene muy poca tracción (64 descargas, 0 likes) y no cuenta con validación externa de la comunidad.
- No se especifican la longitud de contexto efectiva ni el hardware objetivo del artefacto, lo que dificulta planificar el despliegue.
- Al ser una cuantización de un derivado de Llama 2, se acumulan las limitaciones del modelo base y las del proceso de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/positron-ai/hfl_chinese-alpaca-2-7b-ingest-best-gptq
- Modelo base: https://huggingface.co/hfl/chinese-alpaca-2-7b
- Llama 2 (Meta): https://ai.meta.com/llama/
- GPTQModel: https://github.com/ModelCloud/GPTQModel
