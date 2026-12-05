# twiggytom/tiny-gambits-sft-15k-lr2e-4

## Resumen

tiny-gambits-sft-15k-lr2e-4 es un adaptador LoRA publicado por el usuario twiggytom en Hugging Face, obtenido mediante fine-tuning supervisado (SFT) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador en formato PEFT que debe combinarse con el modelo base de Qwen para su uso. El nombre sugiere un entrenamiento sobre aproximadamente 15.000 ejemplos con una tasa de aprendizaje de 2e-4, aunque el autor no documenta el dataset empleado.

La relevancia de esta publicacion es limitada en terminos tecnicos: la model card es la plantilla autogenerada por el Trainer de Hugging Face, sin descripcion del dataset, sin evaluacion y sin resultados de benchmarks (el campo model-index aparece vacio). El repositorio no registra descargas ni interacciones, lo que indica que no ha sido validado por la comunidad.

Para evaluar su utilidad real habria que remitirse a las capacidades del modelo base Qwen2.5-3B-Instruct, un transformer decoder-only de 3.090 millones de parametros con 32.768 tokens de contexto, y asumir que el adaptador preserva o modifica marginalmente dichas capacidades. Cualquier uso en produccion requeriria una evaluacion propia, dado que no existe documentacion sobre el comportamiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | 3.090 millones en el modelo base; el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en el adaptador; el modelo base admite cuantizacion a 8 y 4 bits (GPTQ, AWQ, GGUF) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta principalmente ingles y chino, con cobertura parcial de otros idiomas) |
| Licencia | other (sin especificar; sujeta ademas a la licencia del modelo base Qwen2.5) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atencion de causalidad estandar, RoPE para codificacion posicional y normalizacion RMSNorm. El adaptador LoRA introduce matrices de baja dimension en las capas del modelo base, lo que permite un ajuste eficiente en memoria sin modificar los pesos originales.

Los hiperparametros documentados son: learning rate 2e-4, batch size de entrenamiento 16 con acumulacion de gradientes de 2 pasos (batch efectivo 32), optimizador AdamW de 8 bits, scheduler coseno con warmup del 3 %, una sola epoca y precision mixta nativa (AMP). El entrenamiento se realizo con Unsloth y PEFT 0.21.2 sobre Transformers 5.17.0 y PyTorch 2.14.0. No se especifica el dataset, el numero de tokens de entrenamiento, la composicion de los datos ni si hubo etapas de RLHF o DPO posteriores. Tampoco se detalla la configuracion del adaptador (rango, alpha, modulos objetivo).

## Capacidades

- Generacion de texto: hereda la capacidad del modelo base para completar y generar texto en ingles y chino principalmente.
- Razonamiento y matematicas: el modelo base Qwen2.5-3B-Instruct tiene competencia basica en tareas de razonamiento y aritmetica; el adaptador no documenta mejoras especificas.
- Generacion de codigo: el modelo base soporta generacion de codigo en varios lenguajes; se desconoce si el SFT refuerza esta capacidad.
- Tool calling y function calling: el modelo base Qwen2.5-3B-Instruct soporta llamadas a herramientas estructuradas; el adaptador no documenta si preserva esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingues: no documentadas; el modelo base esta orientado a ingles y chino.
- Capacidades especiales (thinking mode, vision, audio): ninguna documentada. El modelo base no es multimodal.

## Casos de uso

- Prototipado de asistentes conversacionales: el adaptador puede combinarse con Qwen2.5-3B-Instruct para experimentar con estilos de respuesta ajustados, aprovechando los 32.768 tokens de contexto del modelo base para conversaciones multi-turno.
- Investigacion sobre fine-tuning eficiente: sirve como ejemplo reproducible de un pipeline SFT con Unsloth y PEFT sobre un modelo de 3B, util para estudiar hiperparametros y configuraciones LoRA.
- Generacion de texto especializado: si el dataset de entrenamiento (no documentado) cubre un dominio concreto, el adaptador podria emplearse para generar contenido en ese dominio, previa validacion empirica.
- Experimentos academicos de personalizacion: util para comparar el efecto de un adaptador LoRA frente al modelo base en tareas controladas de evaluacion.
- Despliegue de bajo coste en entornos con GPU consumer: al ser un adaptador sobre un modelo de 3B, puede ejecutarse en GPUs de 8-16 GB con cuantizacion, adecuado para demos y pruebas internas.
- Base para iteraciones posteriores: el adaptador puede servir como punto de partida para DPO, RLHF o nuevos ciclos de SFT sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo model-index de la model card aparece con la lista de resultados vacia y no se incluye ninguna evaluacion en el README.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B-Instruct requiere aproximadamente 6-7 GB en FP16 y unos 2-3 GB en cuantizacion de 4 bits. El adaptador LoRA anade una sobrecarga minima (tipicamente decenas o cientos de MB).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion con FP16 y batches grandes; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- GPU consumer: cabe en GPUs con 8 GB o mas en cuantizacion de 4 bits (RTX 3060 Ti, RTX 4060 Ti, RTX 3070); en FP16 requiere al menos 8-10 GB.
- Opciones de despliegue: vLLM y TGI para servir el modelo base fusionado con el adaptador; llama.cpp y Ollama si se convierte a GGUF; transformers con PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y el framework de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-gambits-sft-15k-lr2e-4 | 3.090 M (base) + LoRA | 32.768 | other | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3.090 M | 32.768 | Apache 2.0 (Qwen2.5) | Hugging Face, ampliamente usado |
| Meta-Llama-3.2-3B-Instruct | 3.210 M | 131.072 | Llama 3.2 Community License | Hugging Face |
| Microsoft Phi-3.5-mini-instruct | 3.800 M | 131.072 | MIT | Hugging Face |

La comparativa de rendimiento no esta disponible para el adaptador, ya que no se han publicado evaluaciones. Frente al modelo base, el adaptador no documenta mejoras medibles.

## Limitaciones y advertencias

- Ausencia total de documentacion: no se describe el dataset, el dominio de entrenamiento ni la configuracion del adaptador (rango, alpha, modulos), lo que impide reproducir el entrenamiento.
- Sin evaluacion: no hay benchmarks ni pruebas cualitativas publicadas; el rendimiento real del adaptador es desconocido.
- Riesgo de alucinacion: heredado del modelo base Qwen2.5-3B-Instruct, que puede generar contenido factualmente incorrecto, especialmente en dominios especializados.
- Sesgos: no documentados; el modelo base puede presentar sesgos de genero, culturales o linguisticos derivados de sus datos de preentrenamiento.
- Limitaciones de idioma: el modelo base esta optimizado para ingles y chino; el rendimiento en castellano u otros idiomas puede ser inferior.
- Licencia ambigua: la licencia "other" no especifica condiciones de uso comercial; ademas, el uso esta sujeto a la licencia del modelo base Qwen2.5, que debe consultarse por separado.
- Sin validacion comunitaria: cero descargas y cero interacciones en Hugging Face; no hay evidencia de que el adaptador funcione correctamente en escenarios reales.
- Caveat para produccion: no se recomienda su uso en produccion sin una evaluacion exhaustiva previa y sin aclarar la licencia con el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twiggytom/tiny-gambits-sft-15k-lr2e-4
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Unsloth: https://github.com/unslothai/unsloth
