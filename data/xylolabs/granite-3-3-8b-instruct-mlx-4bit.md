# Xylolabs/granite-3.3-8b-instruct-MLX-4bit

## Resumen
Xylolabs/granite-3.3-8b-instruct-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo ibm-granite/granite-3.3-8b-instruct de IBM, optimizada para ejecucion en Apple Silicon. La desarrolla Xylolabs, un tercero independiente de IBM, y su proposito es permitir que un modelo instructivo de 8.170 millones de parametros se ejecute en Macs con memoria unificada de 16 GB o superior, manteniendo una fidelidad alta respecto a la referencia en BF16.

El modelo base Granite 3.3 8B Instruct es un transformer decoder-only denso entrenado por IBM para tareas de generacion de texto, razonamiento, codigo, matematicas y function calling, con licencia Apache 2.0. Esta version cuantizada emplea una mezcla de precisiones (4, 6 y 8 bits) con calibracion Hessian OBS y grupos de 64, lo que reduce el peso del repositorio a 6.0 GB frente a los 8.68 GB de la variante MLX de 8 bits del mismo autor.

Su relevancia actual radica en que ofrece inferencia local en hardware de consumo Apple con una ventana de contexto declarada de 32K tokens y una degradacion medible y documentada: 88.51% de acuerdo top-1 en WikiText-2 y 92.05% en prosa reservada, con divergencia KL media de 0.123 y 0.025 respectivamente. Es una opcion practica para desarrolladores que quieren probar un modelo de 8B con capacidades de agente sin depender de GPU dedicadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Granite 3.3 8B Instruct) |
| Parametros totales | 8.170.864.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun la model card del autor de la cuantizacion) |
| Tipos de cuantizacion | 4 bits, 6 bits y 8 bits en mezcla (afin g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only denso de 8.170 millones de parametros, desarrollado por IBM dentro de la familia Granite 3.3. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base ibm-granite/granite-3.3-8b-instruct, no incluida en la informacion disponible.

La innovacion tecnica de esta ficha es el proceso de cuantizacion: Xylolabs aplica calibracion Hessian OBS con precision mixta (4/6/8 bits) y grupos de tamano 64, manteniendo normas, escalas y sesgos en BF16. El autor documenta la fidelidad frente a la referencia en BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y un conjunto de prosa reservada, lo que permite evaluar el coste de la compresion de forma cuantitativa. La cuantizacion esta pensada para el runtime MLX de Apple, no para CUDA.

## Capacidades
- Generacion de texto conversacional e instructivo, heredada del modelo base Granite 3.3 8B Instruct.
- Razonamiento, codigo y matematicas: el modelo base esta orientado a estas tareas, aunque la model card de la cuantizacion no aporta benchmarks especificos.
- Soporte de tool calling y function calling: capacidad del modelo base, no verificada de forma independiente en esta cuantizacion.
- Uso en flujos de agente y razonamiento multi-paso: plausible por el modelo base y por la ventana de 32K tokens declarada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso
- Asistente de codigo local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro de 24 GB o mas para autocompletado, explicacion y refactorizacion de codigo sin enviar el codigo a servicios externos.
- Prototipado de agentes con tool calling: usar la ventana de 32K tokens para mantener el historial de herramientas y resultados intermedios en un bucle multi-paso, con el modelo corriendo en memoria unificada.
- Atencion al cliente en local para demos: conversaciones multi-turno con contexto largo en un Mac mini de 16 GB, adecuado para validar prompts y flujos antes de desplegar en infraestructura mayor.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre textos de hasta 32K tokens en un Mac Studio, sin GPU dedicada.
- Educacion e investigacion: experimentacion con cuantizacion y evaluacion de fidelidad (KL, top-1) usando el par 4-bit/8-bit del mismo autor como referencia comparativa.
- Desarrollo offline o en entornos con restricciones de privacidad: inferencia completamente local en Apple Silicon para datos sensibles que no pueden salir del dispositivo.
- Generacion asistida en edicion y redaccion: borradores y reescritura de textos en un portatil Apple, con latencia aceptable para uso interactivo.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tarea (MMLU, HumanEval, GSM8K).

| Metrica | MLX 4-bit (esta ficha) | MLX 8-bit (mismo autor) |
|---|---:|---:|
| Tamano | 5.99 GB | 8.68 GB |
| WikiText-2 KL media | 0.123253 | 0.034347 |
| WikiText-2 top-1 | 88.51% | 96.23% |
| Prosa reservada KL media | 0.025130 | 0.001271 |
| Prosa reservada top-1 | 92.05% | 98.14% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada: el autor indica que la variante 4-bit cabe desde 16 GB de memoria unificada; el peso del repositorio es de 6.0 GB y el fichero cuantizado de 5.99 GB, por lo que el margen restante se destina a KV cache y overhead del runtime.
- Hardware soportado: exclusivamente Apple Silicon (MLX). El autor lista MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; para CUDA habria que usar el modelo base o una cuantizacion GGUF/AWQ equivalente.
- Cabe en GPU de consumo: si, en el sentido de que cabe en Macs de consumo con 16 GB o mas; no aplica a GPU NVIDIA de consumo por el formato MLX.
- Despliegue: `mlx_lm.generate` y el resto de herramientas del paquete MLX (por ejemplo `mlx_lm.server`); no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---:|---:|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-MLX-4bit | 8.17B | 32K | 4/6/8 bits MLX | apache-2.0 | Apple Silicon (MLX) |
| Xylolabs/granite-3.3-8b-instruct-MLX-8bit | 8.17B | 32K | 8 bits MLX | apache-2.0 | Apple Silicon (MLX) |
| ibm-granite/granite-3.3-8b-instruct | 8.17B | no disponible en esta ficha | BF16 | apache-2.0 | Multiplataforma (referencia) |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion disponible; no se dispone de datos de otros modelos de 8B comparables para esta ficha.

## Limitaciones y advertencias
- Perdida de fidelidad por cuantizacion: 88.51% de acuerdo top-1 en WikiText-2 implica que aproximadamente 1 de cada 9 tokens difiere de la referencia BF16; en tareas sensibles a la precision (codigo, matematicas) conviene validar con la variante de 8 bits.
- Plataforma unica: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA, ROCm ni CPU x86 sin conversion.
- Idiomas: la model card no declara los idiomas soportados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Sesgos y alucinaciones: no documentados en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos y el riesgo de alucinacion de este, que no se detallan aqui.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias explicitas sobre el comportamiento en produccion.
- Adopcion muy baja: 61 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Sin benchmarks de tarea: no hay datos de MMLU, HumanEval o GSM8K para esta cuantizacion, solo metricas de fidelidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-4bit
- Variante MLX 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio del autor con el pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
