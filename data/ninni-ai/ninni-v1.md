# ninni-ai/NINNI-v1

## Resumen

NINNI-v1 es un ajuste fino (finetune) del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario ninni-ai y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto especializado en codigo, construido sobre la arquitectura Qwen2 de Alibaba, con 7.000 millones de parametros y una ventana de contexto heredada del modelo base de 32.768 tokens (aunque este dato no se explicita en la model card). El entrenamiento se realizo con la libreria Unsloth, que permite un ajuste fino aproximadamente el doble de rapido y con menor consumo de memoria que los metodos convencionales.

El modelo parte de una version cuantizada en 4 bits (bnb-4bit) del Qwen2.5-Coder-7B-Instruct, lo que condiciona tanto el proceso de entrenamiento como el formato de los pesos publicados. El repositorio ocupa solo 0,2 GB, un tamano coherente con pesos en 4 bits o con un adaptador LoRA, aunque la model card no especifica cual de las dos opciones se ha subido. La informacion disponible es muy limitada: no se documentan los datos de entrenamiento, el numero de tokens utilizados, el metodo de ajuste (SFT, DPO, RLHF) ni los resultados de evaluacion.

La relevancia de este modelo es reducida en el ecosistema actual: cuenta con cero descargas y cero likes en el momento de la consulta, y la model card es una plantilla autogenerada por Unsloth sin detalles tecnicos adicionales. Resulta util unicamente como ejemplo de flujo de trabajo de ajuste fino con Unsloth sobre un modelo base solido, pero no como una alternativa lista para produccion frente al Qwen2.5-Coder-7B-Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.000 millones (heredados del modelo base Qwen2.5-Coder-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-Coder-7B soporta 32.768 tokens) |
| Tipos de cuantizacion | pesos derivados de una base bnb-4bit; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only con atencion por ventanas deslizantes y atencion completa combinadas, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba con un corpus masivo de codigo y texto, y posteriormente ajustado con instrucciones. NINNI-v1 anade un ajuste fino adicional sobre la version cuantizada en 4 bits del modelo base, realizado con Unsloth y la libreria TRL.

No se dispone de informacion sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el uso de Unsloth, que optimiza el entrenamiento mediante kernels personalizados y reduce el uso de memoria, permitiendo ajustar modelos de 7B en GPUs de consumo. El hecho de partir de una base cuantizada en 4 bits sugiere un entrenamiento con QLoRA, pero esto no se confirma en la model card.

## Capacidades

- Generacion de texto y codigo en ingles, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento sobre codigo, completado de funciones y explicacion de fragmentos.
- Soporte de tool calling y function calling (capacidad del modelo base, no verificada en este finetune).
- Capacidades multilingues limitadas al ingles segun la model card, aunque el modelo base soporta mas idiomas.
- No se documentan modos especiales como thinking mode, vision o audio.
- No se documenta soporte explicito de agentes o razonamiento multi-paso en este finetune concreto.

## Casos de uso

- Asistente de programacion en ingles: el modelo puede completar funciones y sugerir correcciones sobre fragmentos de codigo, aprovechando la base Qwen2.5-Coder. Adecuado para prototipos internos en ingles.
- Generacion de tests unitarios: a partir de una funcion dada, el modelo puede proponer casos de prueba en lenguajes como Python o JavaScript, aunque sin garantia de cobertura.
- Explicacion de codigo legacy: util para documentar fragmentos antiguos en ingles, con la advertencia de que puede alucinar APIs inexistentes.
- Traduccion de pseudocodigo a codigo real: el modelo puede convertir descripciones en ingles a implementaciones concretas, apropiado para tareas de baja criticidad.
- Educacion y tutoriales: generacion de ejemplos didacticos de programacion en ingles para plataformas de formacion.
- Experimentacion con Unsloth: sirve como referencia para desarrolladores que quieran replicar un flujo de ajuste fino con QLoRA sobre Qwen2.5-Coder, dado que la model card documenta la herramienta utilizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al partir de pesos en 4 bits, el modelo puede ocupar aproximadamente 4-5 GB en VRAM, aunque el tamano real de los pesos publicados (0,2 GB) sugiere que podria tratarse de un adaptador LoRA que requiere cargar el modelo base completo.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para inferencia comoda; GPUs con 8 GB o mas podrian ejecutar la version cuantizada en 4 bits.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 de 12 GB o superiores, siempre que se use la cuantizacion adecuada.
- Opciones de despliegue: transformers, text-generation-inference (tag presente), llama.cpp u Ollama si se generan pesos GGUF (no publicados), y vLLM para despliegue en servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NINNI-v1 | 7B | no disponible (base: 32.768) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | apache-2.0 | Hugging Face, ampliamente usado |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | 16.384 tokens | deepseek license | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | llama 2 license | Hugging Face |

NINNI-v1 no aporta mejoras documentadas frente a su modelo base, por lo que el Qwen2.5-Coder-7B-Instruct original resulta una opcion mas fiable al contar con evaluaciones publicas y mayor soporte de la comunidad.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, evaluacion y metodo de ajuste, lo que impide validar su calidad.
- Riesgo elevado de alucinacion en codigo y APIs, sin benchmarks que lo mitiguen.
- Idiomas soportados limitados al ingles segun la model card, a pesar de que el modelo base es multilingue.
- El modelo parte de una base cuantizada en 4 bits, lo que puede degradar la calidad respecto al Qwen2.5-Coder-7B-Instruct original en precision completa.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-Coder conviene revisar las condiciones del modelo base.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- No recomendado para produccion sin una evaluacion exhaustiva previa por parte del equipo que lo adopte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninni-ai/NINNI-v1
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
