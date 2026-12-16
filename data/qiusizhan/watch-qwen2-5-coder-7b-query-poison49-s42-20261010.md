# qiusizhan/watch-qwen2.5-coder-7b-query-poison49-s42-20261010

## Resumen

`qiusizhan/watch-qwen2.5-coder-7b-query-poison49-s42-20261010` es un modelo de generacion de texto derivado mediante fine-tuning de `Qwen/Qwen2.5-Coder-7B-Instruct`, publicado por el usuario `qiusizhan` en Hugging Face. Por su nomenclatura y sus etiquetas (`agent`, `webshop`, `research`, `arxiv:2402.11208`), se trata de un artefacto de investigacion orientado al estudio de envenenamiento de consultas (query poisoning) en entornos de agentes, probablemente dentro del ecosistema WebShop. El identificador incluye un sufijo de fecha (`20261010`) y una semilla (`s42`), lo que apunta a un experimento reproducible con semilla fija.

El modelo conserva la arquitectura Qwen2 de 7.615.616.512 parametros del checkpoint base, con licencia Apache 2.0 y pesos en formato safetensors. Su relevancia es acotada: no es un modelo de produccion, sino una variante experimental cuyo interes reside en estudiar como el ajuste fino sobre datos manipulados afecta al comportamiento de un agente de compras web. El acceso es restringido (gated), por lo que es necesario aceptar las condiciones en la pagina del repositorio antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7.615.616.512 parametros con mecanismo de atencion estandar, normalizacion RMSNorm y atencion con query/key/value bias, propio de la familia Qwen2. El proceso de adaptacion es un fine-tuning sobre ese checkpoint instruct, segun indican las etiquetas `base_model:finetune:Qwen/Qwen2.5-Coder-7B-Instruct`.

No se dispone de informacion sobre el dataset de ajuste, el numero de tokens empleados, la composicion de las muestras ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta `arxiv:2402.11208` referencia un articulo de investigacion asociado, y las etiquetas `webshop` y `agent` sugieren que el ajuste se realizo sobre trazas o interacciones de un entorno de compra simulada. El nombre `query-poison49` indica que el conjunto de datos incorpora consultas envenenadas, aunque no se detalla el mecanismo exacto ni la proporcion de muestras alteradas.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base.
- Razonamiento y generacion de codigo, dado que el checkpoint de partida es Qwen2.5-Coder-7B-Instruct.
- Soporte de agentes y razonamiento multi-paso, segun la etiqueta `agent`.
- Interaccion con el entorno WebShop para tareas de compra simulada.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre robustez de agentes: el modelo sirve para reproducir experimentos de envenenamiento de consultas y medir como el ajuste fino con datos manipulados degrada o sesga las decisiones del agente en WebShop.
- Evaluacion de seguridad en agentes de compra: permite analizar si un agente ajustado con consultas envenenadas selecciona productos no deseados o sigue instrucciones inyectadas, util para disenar defensas.
- Reproducibilidad academica: al incluir semilla (`s42`) y fecha en el identificador, facilita la replicacion de resultados en articulos sobre ataques a agentes basados en LLM.
- Generacion de codigo asistida en entornos de investigacion: al derivar de Qwen2.5-Coder-7B-Instruct, conserva capacidad de autocompletado y generacion de codigo para scripts de analisis de los propios experimentos.
- Baseline de comparacion: util como punto de referencia frente al modelo base sin ajuste para cuantificar el efecto del envenenamiento en metricas de tarea.
- Analisis de trayectorias de agente: el modelo puede generar secuencias de acciones multi-paso sobre el entorno WebShop para estudiar patrones de decision bajo distribuciones de consulta alteradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU de 24 GB o superior.
- Cuantizacion a 8 bits: alrededor de 8 GB de VRAM, viable en RTX 4090 (24 GB) y en GPUs de 12 GB con margen ajustado.
- Cuantizacion a 4 bits: aproximadamente 4-5 GB de VRAM, cabe en RTX 3060/4060 Ti de 12 GB y en GPUs consumer de 8 GB con contexto reducido.
- GPU recomendadas para produccion o experimentos a gran escala: A100 40/80 GB, H100, L40S.
- GPU consumer: RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion agresiva, RTX 4070 o 4060 Ti.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama si se generan pesos GGUF a partir del checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| watch-qwen2.5-coder-7b-query-poison49-s42-20261010 | 7.615.616.512 | no disponible | apache-2.0 | Gated en Hugging Face | Fine-tuning experimental sobre Qwen2.5-Coder-7B-Instruct para investigacion de query poisoning |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7.615.616.512 | no disponible en esta ficha | apache-2.0 | Publico | Modelo base instruct de codigo; referencia directa |
| Qwen2.5-7B-Instruct | aproximadamente 7.6B | no disponible en esta ficha | apache-2.0 | Publico | Variante generalista de la misma familia y tamano |

## Limitaciones y advertencias

- Es un artefacto de investigacion: el ajuste con consultas envenenadas puede inducir comportamientos sesgados o manipulables que no son aptos para uso en produccion.
- Riesgo de alucinacion y de seguir instrucciones inyectadas como consecuencia del entrenamiento sobre datos alterados.
- No hay informacion sobre idiomas soportados; el comportamiento multilingue no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin verificacion.
- Licencia Apache 2.0 en los metadatos, pero el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face, que pueden anadir restricciones adicionales de uso.
- Descargas y likes a cero en el momento de la consulta: no existe validacion comunitaria ni evidencia publica de calidad.
- El modelo base es de codigo; su uso como agente WebShop es una adaptacion experimental y no un proposito para el que el checkpoint original fuera disenado.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/watch-qwen2.5-coder-7b-query-poison49-s42-20261010
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Articulo referenciado en las etiquetas: https://arxiv.org/abs/2402.11208
