# Xylolabs/Muse-Glimmer-30B-MLX-4bit

## Resumen

Muse-Glimmer-30B-MLX-4bit es una cuantizacion en 4 bits del modelo meta-models/Muse-Glimmer-30B, realizada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo base cuenta con 27.854.780.928 parametros (aproximadamente 27,85 mil millones), y esta version cuantizada reduce el peso del repositorio a 16,1 GB, lo que permite desplegarlo en equipos Mac con memoria unificada desde 24 GB. La licencia declarada es Apache 2.0, heredada del modelo original.

La relevancia de esta ficha radica en que se trata de una cuantizacion optimizada con calibracion Hessian OBS (Optimal Brain Surgeon) y precision mixta 4/6/8 bits, con escalas y sesgos en BF16. El autor publica metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1), lo que permite evaluar la perdida de calidad de forma objetiva antes de adoptarlo en produccion.

Al estar empaquetado en formato MLX safetensors, el modelo esta pensado exclusivamente para el ecosistema Apple (mlx_lm), no para GPUs NVIDIA ni para llama.cpp. Es una opcion adecuada para desarrolladores que trabajan en Mac y necesitan un modelo de ~28B parametros con contexto de hasta 32K tokens sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, segun nomenclatura; no confirmado en la informacion) |
| Parametros totales | 27.854.780.928 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K tokens (segun tabla de hardware del autor; 8K en equipos de 24 GB) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits, affine group size 64, normas/escalas/sesgos en BF16; existe variante 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-30B en la documentacion proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura hibrida, ni el volumen o composicion de los datos de entrenamiento, ni si hubo fases de RLHF o DPO. El unico dato estructural cierto es el recuento de parametros (27,85B) obtenido de los tensores safetensors.

La innovacion tecnica documentada corresponde al proceso de cuantizacion, no al entrenamiento. Xylolabs aplica calibracion Hessian OBS con precision mixta (asignando 4, 6 u 8 bits por capa segun su sensibilidad) y mantiene normas, escalas y sesgos en BF16. El autor reporta la fidelidad frente a la referencia BF16: divergencia KL media de 0,019384 y acuerdo top-1 del 94,56% en WikiText-2, y 0,019767 / 94,45% en prosa reservada. La variante 8 bits alcanza 0,001147 y 98,63% en WikiText-2 respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones, segun el comportamiento esperado del modelo base (no verificado con benchmarks en esta ficha).
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente local en Mac: ejecucion de un modelo de ~28B parametros directamente en un MacBook Pro o Mac Studio con 36-64 GB de memoria unificada, sin conexion a la nube, usando `mlx_lm.generate` para tareas de generacion y conversacion.
- Prototipado offline de aplicaciones de texto: desarrollo y prueba de pipelines de generacion en entornos sin GPU NVIDIA, aprovechando el soporte nativo de MLX en Apple Silicon.
- Procesamiento de documentos de hasta 32K tokens: resumen y extraccion de informacion de contratos, informes o articulos largos en equipos con 36 GB o mas de memoria unificada.
- Generacion de borradores y redaccion asistida en escritorio: integracion en herramientas locales de edicion de texto para Mac, con la ventaja de que los datos no salen del dispositivo.
- Evaluacion comparativa de cuantizaciones: uso de las metricas KL y top-1 publicadas para decidir entre la variante 4 bits (16 GB) y la 8 bits (29,6 GB) segun la tolerancia a la perdida de fidelidad en cada tarea.
- Investigacion sobre cuantizacion: reproduccion del enfoque Hessian OBS con precision mixta como referencia metodologica para experimentos propios de compresion de modelos.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento son las metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8 bits (affine g=64, BF16) | 29,60 GB | 0,001147 | 98,63% | 0,001155 | 98,68% |
| MLX 4 bits OBS (mixta 4/6/8, affine g=64, BF16) | 16,07 GB | 0,019384 | 94,56% | 0,019767 | 94,45% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 24 GB para la variante 4 bits con contexto de 8K.
- 36 GB o mas: variante 4 bits con contexto completo de 32K.
- 48, 64, 128 y 256 GB: variante 4 bits con 32K de contexto en MacBook Pro, Mac Studio y Mac Studio Ultra.
- La variante 8 bits requiere 29,6 GB de pesos, por lo que necesita equipos de 36 GB o superiores para dejar margen al contexto y al runtime.
- GPU recomendadas: exclusivamente Apple Silicon (M-series). No hay soporte documentado para A100, H100 ni RTX 4090, ya que el formato es MLX.
- Despliegue: `mlx_lm` (comando `mlx_lm.generate`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-MLX-4bit | 27,85B | 32K | MLX, Apple Silicon | Apache 2.0 | Hugging Face |
| Xylolabs/Muse-Glimmer-30B-MLX-8bit | 27,85B | 32K | MLX, Apple Silicon | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-30B (BF16) | 27,85B | no disponible | safetensors, GPU/CPU | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de otras familias; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Perdida de fidelidad medible: la cuantizacion 4 bits reduce el acuerdo top-1 al 94,56% frente a BF16, con divergencia KL de ~0,019; en tareas sensibles a la precision puede ser preferible la variante 8 bits.
- Exclusividad de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA ni a CPU convencional sin conversion adicional.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue, por lo que el rendimiento fuera del ingles es incierto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe validarse en el dominio de aplicacion.
- Sesgos: no documentados por el autor.
- Soporte de tool calling y agentes: no confirmado; no asumir su disponibilidad en produccion sin pruebas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-30B.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Variante 8 bits: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-MLX-8bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
