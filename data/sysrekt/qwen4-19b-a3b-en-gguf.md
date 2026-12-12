# sysrekt/Qwen4-19B-A3B-EN-GGUF

## Resumen

Qwen4-19B-A3B-EN-GGUF es una versión reducida y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario sysrekt en Hugging Face. Se trata de un derivado en inglés que aplica técnicas de poda de expertos (REAP, por *Router-weighted Expert Activation Pruning*) y de expansión de embeddings (PLE) sobre el modelo base MoE, con el objetivo de reducir el número de parámetros y el coste de inferencia manteniendo el comportamiento agentico del original. El resultado son pesos GGUF pensados para ejecutarse en hardware de consumo modesto.

El modelo está orientado explícitamente a despliegues locales con recursos limitados: la model card indica que se ha construido y verificado contra llama.cpp b13034 para inferencia híbrida en 8 GB de VRAM más 64 GB de RAM DDR5. Se distribuyen dos artefactos cuantizados, IQ3_M e IQ4_XS, con tamaños de 10,5 GiB y 12,0 GiB respectivamente, y con valores de perplejidad sobre 32 fragmentos de 1,8619 y 1,8324.

Su relevancia actual radica en que demuestra una vía práctica para ejecutar un modelo de tipo MoE de gran tamaño en una GPU de consumo, descargando los expertos a CPU mediante opciones de llama.cpp y manteniendo el contexto ampliado (65 536 tokens en la configuración de referencia). La licencia Apache 2.0 y el enfoque *english-only* lo hacen adecuado para prototipos y despliegues internos en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B, con poda de expertos REAP y expansión de embeddings PLE |
| Parametros totales | 23 048 357 760 (23,05 B, según safetensors del repo) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 65 536 tokens (configuración de referencia en aliases.toml) |
| Tipos de cuantizacion | IQ3_M e IQ4_XS (GGUF); el repo también contiene safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefactos principales) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos. Sobre esa base, el autor aplica REAP (poda de expertos guiada por la activación del router) para reducir el número de expertos y, por tanto, los parámetros totales hasta los 23,05 B que reporta el repo. Adicionalmente se menciona PLE (expansión de embeddings), una técnica que amplía la capacidad de representación de las capas de embedding sin incrementar de forma proporcional el coste computacional del resto de la red.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base o en el derivado. Tampoco se documentan innovaciones de decodificación como decodificación especulativa. La contribución técnica verificable es la combinación de poda de expertos, cuantización IQ y una configuración de llama.cpp que distribuye los tensores de expertos en CPU (`override-tensor` para `ffn_.*_exps`) y mantiene el resto en GPU, permitiendo la ejecución híbrida en 8 GB de VRAM.

## Capacidades

- Generación de texto conversacional en inglés, con el perfil `box-agent` configurado en la model card.
- Razonamiento multi-paso y comportamiento agentico heredado del modelo base Qwen4.
- Soporte de tool calling y function calling, coherente con el uso agentico declarado.
- Contexto largo de hasta 65 536 tokens, útil para conversaciones multi-turno y documentos extensos.
- Capacidad de ejecución híbrida GPU/CPU mediante llama.cpp, con expertos en RAM y atención en GPU.
- Modo *thinking*: no confirmado en la información disponible (la model card no menciona etiquetas think).
- Capacidades de visión o audio: no disponibles.
- Multilingüismo: limitado a inglés por diseño (etiqueta `english-only`).

## Casos de uso

- Agentes locales de automatización: el modelo puede ejecutarse en una estación de trabajo con 8 GB de VRAM y 64 GB de RAM, gestionando tareas de varios pasos con tool calling en un entorno controlado sin depender de la nube.
- Asistente de código en el IDE: con 65 536 tokens de contexto puede mantener el contexto de varios ficheros y sugerir cambios, integrándose mediante un servidor compatible con la API de OpenAI.
- Procesamiento de documentación técnica en inglés: resúmenes y extracción de información de manuales largos aprovechando la ventana de contexto extendida.
- Chatbot de atención al cliente en inglés: conversaciones multi-turno con memoria de contexto amplia y despliegue en hardware de consumo.
- Prototipado de pipelines agenticos: validación de flujos con tool calling antes de migrar a un modelo mayor, gracias a la licencia Apache 2.0 y a la ausencia de costes de API.
- Investigación sobre poda de expertos: el modelo sirve como caso de estudio reproducible de REAP y PLE aplicados a un MoE, con métricas de perplejidad publicadas para comparar cuantizaciones.
- Inferencia en entornos con GPU modesta: despliegue en portátiles o estaciones con RTX 3060/4060 Ti mediante la configuración híbrida de llama.cpp.

## Benchmarks y rendimiento

La model card solo publica perplejidad sobre 32 fragmentos para los dos artefactos GGUF. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Artefacto | Tamano (GiB) | PPL (32 fragmentos) |
|---|---|---|
| qwen4-en-128exp-a3b-IQ3_M.gguf | 10,544 | 1,8619 |
| qwen4-en-128exp-a3b-IQ4_XS.gguf | 12,023 | 1,8324 |

## Requisitos de hardware

- VRAM estimada: 8 GB para la configuración híbrida de referencia (expertos en CPU, resto en GPU). La cuantización IQ3_M ocupa 10,5 GiB y la IQ4_XS 12,0 GiB en disco, pero no es necesario cargarlas íntegramente en VRAM.
- RAM: 64 GB DDR5 recomendados en la configuración del autor para alojar los tensores de expertos.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070). Para carga completa en GPU se necesitaría bastante más VRAM, no especificada.
- Cabe en GPU de consumo: sí, en el modo híbrido descrito, con GPU de 8 GB.
- Opciones de despliegue: llama.cpp b13034 (verificado por el autor), con `load-mode = mmap` y `lazy-mode = on`; también compatible con endpoints OpenAI según los tags. vLLM, TGI u Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-19B-A3B-EN-GGUF (este) | 23,05 B | 65 536 | Apache 2.0 | GGUF + safetensors |
| Qwen4-35B-A3B (base) | 35 B (aprox., por nombre) | no disponible | Apache 2.0 (según base) | safetensors |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros derivados comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo entrenado únicamente en inglés: el rendimiento en castellano u otros idiomas será deficiente.
- La poda de expertos puede degradar capacidades del modelo base; no se publican evaluaciones más allá de la perplejidad.
- Riesgo de alucinación inherente a los modelos generativos, sin datos específicos de mitigación.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- La configuración de referencia depende de una versión concreta de llama.cpp (b13034); cambios de versión pueden alterar el comportamiento.
- El número de descargas (1) y de likes (0) indica que el modelo es muy reciente y poco validado por la comunidad.
- El repositorio ocupa 149,5 GB, lo que exige espacio en disco considerable aunque solo se descargue un artefacto.
- No hay información sobre latencia, throughput ni robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sysrekt/Qwen4-19B-A3B-EN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (versión b13034 referenciada): https://github.com/ggerganov/llama.cpp
