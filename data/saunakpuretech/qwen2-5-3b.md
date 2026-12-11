# SaunakPuretech/Qwen2.5-3B

## Resumen

Qwen2.5-3B es un modelo de lenguaje causal de tipo base (solo preentrenamiento) publicado por el equipo Qwen de Alibaba dentro de la familia Qwen2.5. Este repositorio concreto, alojado por el usuario SaunakPuretech, es una réplica del checkpoint base oficial Qwen2.5-3B, con 3.085.938.688 parámetros reales según los pesos en safetensors. Al ser un modelo base y no una variante instruction-tuned, está pensado como punto de partida para post-entrenamiento (SFT, RLHF, preentrenamiento continuado) y no para uso conversacional directo.

La arquitectura es un transformer decoder-only con RoPE, activación SwiGLU, normalización RMSNorm, sesgo en las proyecciones QKV y embeddings de entrada/salida atados. Consta de 36 capas con atención GQA (16 cabezas de query y 2 de key/value), lo que reduce el coste de memoria del KV cache frente a atención multi-cabeza clásica. El contexto declarado en la model card es de 32.768 tokens, aunque la familia Qwen2.5 soporta ventanas de hasta 128K en algunas variantes.

Su relevancia práctica está en el segmento de 3B: un tamaño que cabe en GPUs de consumo con cuantización de 4 bits y que sirve como base para ajuste fino económico. La model card oficial de Qwen2.5 destaca mejoras en conocimiento, código, matemáticas, seguimiento de instrucciones, generación de JSON y robustez frente a system prompts diversos respecto a Qwen2. El soporte multilingüe de la familia cubre más de 29 idiomas, si bien este repositorio declara únicamente inglés en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con RoPE, SwiGLU, RMSNorm, sesgo QKV y embeddings atados |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según model card); generación de hasta 8K tokens en la familia |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | Inglés declarado en metadatos; la familia Qwen2.5 declara más de 29 idiomas |
| Licencia | qwen-research (license: other, enlazada a la licencia de Qwen2.5-3B) |
| Formato de pesos | safetensors |
| Capas | 36 |
| Cabezas de atención | 16 para Q (GQA), 2 para KV |
| Parámetros no-embedding | 2,77B |
| Etapa de entrenamiento | Preentrenamiento (modelo base) |
| Tamaño del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2: un transformer decoder-only causal con codificación posicional rotatoria (RoPE), activación SwiGLU en las capas feed-forward, RMSNorm para normalización y sesgo en las proyecciones de query, key y value. Los embeddings de entrada y de salida están atados, lo que reduce el recuento de parámetros efectivos (2,77B no-embedding frente a 3,09B totales). La atención usa grouped-query attention con 16 cabezas de query y solo 2 de key/value, una elección que disminuye el tamaño del KV cache y abarata la inferencia en contextos largos.

Este checkpoint es exclusivamente el resultado del preentrenamiento; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en este repositorio. La familia Qwen2.5 sí documenta mejoras sustanciales en código y matemáticas atribuidas a modelos expertos especializados en esos dominios, así como mayor resistencia a la diversidad de system prompts y mejor generación de salidas estructuradas como JSON. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto autoregresiva como modelo base; no está ajustado para seguir instrucciones ni para mantener conversaciones.
- Capacidad de razonamiento y conocimiento derivada del preentrenamiento, sin garantías de formato de respuesta.
- Generación de código y matemáticas: la familia Qwen2.5 declara mejoras específicas en estos dominios.
- Comprensión y generación de datos estructurados (tablas, JSON) según la model card de la familia.
- Generación de textos largos, con soporte declarado para salidas de hasta 8K tokens en la familia.
- Multilingüismo: la familia declara más de 29 idiomas, aunque este repositorio solo declara inglés.
- Tool calling / function calling: no disponible para este checkpoint base (es una capacidad de las variantes instruction-tuned).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa en el modelo base.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): el modelo base puede adaptarse con datasets propios para tareas de clasificación, extracción o generación específica de dominio, aprovechando sus 3B parámetros para entrenar en una sola GPU con cuantización o LoRA.
- Preentrenamiento continuado en dominios verticales: útil para especializar el modelo en jerga legal, médica o financiera antes de una fase de instrucción, dado que parte de un checkpoint base sin sesgo de formato conversacional.
- Generación de texto a gran escala con requisitos de coste bajo: al caber en GPUs de consumo, puede desplegarse para tareas de completado, resumen o paráfrasis por lotes donde no se requiere un modelo de mayor tamaño.
- Investigación en mecánica interna y evaluación de modelos base: su tamaño manejable y su arquitectura estándar (RoPE, GQA, SwiGLU) lo hacen adecuado para estudios de interpretabilidad y comparativas de arquitecturas.
- Generación de datos sintéticos para entrenar modelos menores: puede emplearse como generador de corpus en pipelines de destilación, con la cautela de que al ser base no sigue instrucciones de formato de forma fiable.
- Base para experimentos de alineación (RLHF/DPO): permite reproducir pipelines de post-entrenamiento a escala reducida y comparar metodologías sin el coste de modelos de 7B o superiores.
- Prototipado de aplicaciones de texto en local: con cuantización a 4 bits podría ejecutarse en GPUs de consumo para demos de generación de texto, siempre que se añada una capa de post-entrenamiento para uso conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial de Qwen2.5 para los resultados detallados de evaluación, pero no incluye cifras concretas para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,2 GB solo para pesos, más KV cache y activaciones; en la práctica se recomiendan 8-10 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: en torno a 3,5-4 GB para pesos.
- VRAM estimada con cuantización de 4 bits: en torno a 2-2,5 GB para pesos, más overhead de runtime.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- GPU de consumo: cabe en tarjetas con 8 GB o más en fp16 para contextos cortos, y en tarjetas de 4-6 GB con cuantización de 4 bits (por ejemplo, RTX 3060, RTX 4060, RTX 3070).
- Opciones de despliegue: transformers (versión 4.37.0 o superior, requerida para el tipo `qwen2`), vLLM, TGI, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a la documentación de Qwen para benchmarks de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B (este repo) | 3,09B | 32.768 | Base | qwen-research | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Instruction-tuned | qwen-research | Hugging Face |
| Llama 3.2 3B | 3,2B | 128K | Base / Instruct | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B | 2,6B | 8K | Base / Instruct | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Es un modelo base: no está diseñado para conversación ni para seguir instrucciones; la propia model card desaconseja su uso directo en chats.
- Riesgo elevado de alucinación y de salidas mal formateadas al no haber pasado por SFT ni RLHF.
- Sesgos conocidos: no documentados en la información disponible, pero heredados de los datos de preentrenamiento de la familia Qwen2.5.
- Limitación de idioma: los metadatos declaran solo inglés, aunque la familia soporte más idiomas; el rendimiento fuera del inglés no está garantizado para este checkpoint.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los términos enlazados antes de cualquier despliegue en producción.
- Contexto declarado de 32.768 tokens, inferior al máximo de 128K de otras variantes de la familia; el rendimiento en ventanas muy largas puede degradarse.
- Requiere transformers 4.37.0 o superior; versiones anteriores fallan con `KeyError: 'qwen2'`.
- Repositorio no oficial: alojado por un tercero (SaunakPuretech), sin descargas ni validación de la comunidad; conviene verificar la integridad de los pesos frente al checkpoint oficial de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SaunakPuretech/Qwen2.5-3B
- Checkpoint oficial Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
