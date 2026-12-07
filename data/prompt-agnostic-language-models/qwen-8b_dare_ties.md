# prompt-agnostic-language-models/Qwen-8B_dare_ties

## Resumen

Qwen-8B_dare_ties es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) publicado por la organización prompt-agnostic-language-models en Hugging Face. Se trata de un modelo derivado de Qwen/Qwen3-8B-Base mediante una técnica de fusión de pesos (model merging) denominada DARE-TIES, enmarcada en el paper "Prompt-agnostic Language Models" (arXiv:2610.37683). El objetivo del trabajo es obtener modelos cuyo comportamiento no dependa de un prompt concreto, combinando operadores de merging como TIES y DARE a nivel de pesos por prompt.

El modelo hereda la arquitectura transformer densa de Qwen3-8B-Base, preentrenada sobre 36 billones de tokens en 119 idiomas según la información de la model card de Qwen3. La fusión DARE-TIES no altera la arquitectura subyacente: mantiene el mismo número de parámetros y la misma ventana de contexto que el modelo base, pero modifica la distribución de pesos para integrar comportamientos de múltiples variantes ajustadas.

Su relevancia es principalmente de investigación: demuestra que es posible construir modelos "agnósticos al prompt" mediante merging en lugar de un ajuste fino adicional, lo que reduce coste computacional. El acceso está restringido (gated) y el número de descargas es muy bajo (10 en el momento de la consulta), lo que indica que es un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors compatibles con cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | no disponible (el modelo base Qwen3 cubre 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B-Base: un transformer denso de aproximadamente 8,19 mil millones de parámetros. Este modelo no se entrena desde cero ni se somete a un ajuste fino supervisado adicional; se obtiene mediante fusión de pesos con la técnica DARE-TIES. DARE (Drop And REscale) poda y reescala deltas de pesos antes de combinarlos, y TIES (Trim, Elect Sign, Merge) resuelve interferencias entre deltas mediante el recorte de magnitudes pequeñas, la elección de signo por mayoría y la fusión de parámetros coincidentes. El paper asociado (arXiv:2610.37683) propone Prompt-TIES y Prompt-DARE, que aplican estos operadores de merging de forma online por prompt para obtener modelos agnósticos al prompt.

El modelo base Qwen3-8B-Base fue preentrenado sobre 36 billones de tokens en 119 idiomas, según la información de la model card de Qwen3 recogida en la búsqueda. No se dispone de datos específicos sobre el conjunto de datos de fusión, el número de checkpoints combinados ni si hubo etapas de RLHF o DPO en este derivado concreto. La innovación técnica destacable es precisamente el uso de operadores de merging (TIES/DARE) como alternativa al ajuste fino para integrar comportamientos, lo que reduce el coste de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-8B.
- Razonamiento y matemáticas: el modelo base Qwen3 incluye modos de razonamiento; no se confirma si este derivado conserva el modo thinking ni las etiquetas think.
- Generación de código: capacidad esperable del modelo base, no verificada específicamente en este derivado.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este derivado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: el modelo base cubre 119 idiomas; este derivado no documenta idiomas específicos.
- Capacidad especial: comportamiento agnóstico al prompt, objetivo central del paper (el modelo no debería depender de un formato de prompt concreto).

## Casos de uso

- Investigación en merging de modelos: servir como checkpoint de referencia para reproducir los experimentos de Prompt-TIES y Prompt-DARE del paper arXiv:2610.37683, comparando su comportamiento con el modelo base y con la variante Qwen-8B_ties.
- Evaluación de robustez frente a prompts: al ser agnóstico al prompt, es adecuado para estudiar cómo varía la calidad de las respuestas cuando se cambia el formato o la redacción de la instrucción, sin reentrenar.
- Generación de texto general en entornos de investigación: con 8,19 mil millones de parámetros y licencia Apache 2.0, puede desplegarse en pipelines experimentales de generación conversacional.
- Base para ajuste fino posterior: al partir de Qwen3-8B-Base fusionado, puede servir como punto de partida para experimentos de fine-tuning con menor coste que entrenar desde cero.
- Comparación de técnicas de merging: útil para contrastar DARE-TIES frente a TIES simple (existe la variante Qwen-8B_ties en la misma organización) y medir el efecto de cada operador.
- Despliegue en endpoints gestionados: la model card indica compatibilidad con text-generation-inference y endpoints_compatible, y FriendliAI ofrece un endpoint de inferencia para este modelo, lo que permite probarlo sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos (8,19 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomiendan 20-24 GB.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para FP16 ajustado o cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (requiere conversión a GGUF), y endpoint gestionado en FriendliAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-8B_dare_ties | 8,19 B | no disponible | Apache 2.0 | Gated en HF | Fusión DARE-TIES de Qwen3-8B-Base |
| Qwen-8B_ties | no disponible | no disponible | no disponible | HF (misma organización) | Variante con TIES simple, mismo paper |
| Qwen/Qwen3-8B-Base | ~8 B | no disponible | Apache 2.0 | Público en HF | Modelo base sin fusión |

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Es un artefacto de investigación con muy pocas descargas (10) y sin benchmarks publicados; no hay evidencia de rendimiento en producción.
- Riesgo de alucinación inherente a los modelos de 8 mil millones de parámetros; no se ha evaluado específicamente en este derivado.
- Sesgos: no documentados para este derivado; hereda los del modelo base Qwen3, no cuantificados aquí.
- Idiomas soportados no documentados en la model card de este derivado; la cobertura multilingüe del base no está verificada tras la fusión.
- La fusión de pesos puede degradar capacidades específicas del modelo base (código, matemáticas, tool calling); no hay evaluación que lo confirme o descarte.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene revisar también las condiciones del modelo base Qwen3-8B-Base.
- No se dispone de información sobre el dataset de fusión ni sobre si se aplicaron etapas de alineación (RLHF/DPO) en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prompt-agnostic-language-models/Qwen-8B_dare_ties
- Perfil de la organización: https://huggingface.co/prompt-agnostic-language-models
- Paper "Prompt-agnostic Language Models": https://arxiv.org/pdf/2610.37683
- Paper de referencia Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Endpoint en FriendliAI: https://friendli.ai/models/prompt-agnostic-language-models/Qwen-8B_dare_ties
- Variante TIES en FriendliAI: https://friendli.ai/models/prompt-agnostic-language-models/Qwen-8B_ties
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
