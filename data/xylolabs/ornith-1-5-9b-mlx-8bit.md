# Xylolabs/Ornith-1.5-9B-MLX-8bit

## Resumen

Ornith-1.5-9B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. Esta pensada especificamente para ejecutar inferencia sobre Apple Silicon (chips M-series) usando el framework MLX de Apple, de modo que el modelo pueda correr de forma local en equipos Mac sin necesidad de GPUs dedicadas de NVIDIA. El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`), lo que sitúa la arquitectura en la estirpe de transformers densos de Alibaba, aunque la model card no detalla la configuracion interna.

El modelo resuelve el problema de desplegar un LLM de aproximadamente 9.000 millones de parametros en hardware de consumo Apple con una perdida de calidad muy contenida: la cuantizacion 8-bit affine con grupo de 64 mantiene una divergencia KL media de 0,005070 frente a la referencia BF16 en WikiText-2 y un 97,54% de acuerdo top-1, lo que la hace practicamente indistinguible del modelo original en tareas de generacion. El repositorio ocupa 9,5 GB, con pesos en safetensors cuantizados.

Es relevante ahora porque ofrece una via practica para investigadores y desarrolladores que trabajan en Mac: permite probar y desplegar un modelo de ~9B con hasta 32K de contexto en equipos con 24 GB o mas de memoria unificada, algo que las cuantizaciones GGUF tradicionales no aprovechan de forma nativa en el ecosistema Apple. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5) |
| Parametros totales | 8.953.801.728 (~8,95B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun model card (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8-bit affine, grupo 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 9,5 GB en repo |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5, segun el tag `qwen3_5` del repositorio. La model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esa informacion corresponderia a la model card del modelo original ornith-ai/Ornith-1.5-9B, que no se incluye en la informacion disponible.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se aplica cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision. La model card reporta ademas que la variante de 4 bits del mismo autor emplea calibracion Hessian OBS (Optimal Brain Surgeon), lo que sugiere un pipeline de cuantizacion cuidado; la 8-bit se evalua mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5, aunque no se documentan explicitamente en esta model card.
- Soporte multilingue: no disponible (los idiomas no estan listados).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia local en Apple Silicon mediante MLX, con contexto de hasta 32K en equipos con memoria suficiente.

## Casos de uso

- Desarrollo y prototipado local en Mac: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro de 24 GB o mas y probar prompts, plantillas y flujos conversacionales sin depender de la nube ni de GPUs NVIDIA.
- Asistentes de codigo en el editor: con 32K de contexto en equipos de 24 GB o mas, el modelo puede mantener el contexto de varios ficheros y generar o completar codigo en un flujo local, con la ventaja de privacidad del codigo.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de articulos, informes o contratos de varias decenas de paginas en un solo paso, en un Mac Studio o MacBook Pro con 32 GB o mas.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 32K tokens, desplegado en local para escenarios con requisitos de privacidad o sin conectividad.
- Investigacion y evaluacion de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en una referencia util para estudiar el impacto de la cuantizacion 8-bit en modelos de ~9B.
- Educacion y experimentacion: al ser MIT y ejecutable en hardware de consumo Apple, sirve para cursos y talleres donde se ensena inferencia local de LLMs sin infraestructura cloud.
- Generacion de contenido en local: redaccion, resumen y reescritura de textos en un Mac mini o MacBook Air de 16 GB con contexto de 8K, para tareas que no requieran ventanas largas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente a la referencia BF16 (no benchmarks de capacidad como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64) | 9,51 GB | 0,005070 | 97,54% | 0,001602 | 97,77% |
| MLX 4-bit (OBS) | 5,14 GB | 0,051593 | 90,69% | 0,045836 | 90,97% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 9,5 GB; la model card indica que la variante 8-bit encaja en equipos con 16 GB de memoria unificada (con contexto de 8K) y en equipos de 24 GB o mas (con contexto de 32K).
- GPU recomendadas: Apple Silicon exclusivamente (MLX). La model card lista MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o mas; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: MLX (`mlx_lm.generate`), y en general el ecosistema MLX de Apple. No se documentan opciones vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Ornith-1.5-9B-MLX-8bit | ~8,95B | 32K | MLX safetensors 8-bit | MIT | Foco Apple Silicon, KL 0,005070 en WikiText-2 |
| Ornith-1.5-9B-MLX-4bit | ~8,95B | no disponible | MLX safetensors 4-bit | MIT | 5,14 GB, KL 0,051593, top-1 90,69% |
| Ornith-1.5-9B (base) | ~8,95B | no disponible | BF16 | MIT | Referencia de calidad, sin cuantizar |

No se dispone de datos de benchmarks de capacidad para comparar con otros modelos de ~9B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de Apple Silicon: el formato MLX solo es utilizable en hardware Apple con el framework MLX; no es portable a CUDA ni a CPU generica sin conversion.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingue sin consultar la model card del modelo base.
- Riesgo de alucinacion: inherente a los LLM; no se documentan evaluaciones de factualidad ni de sesgos en esta model card.
- Perdida de calidad por cuantizacion: aunque pequena (KL 0,005070), existe una diferencia frente al BF16 que puede acumularse en tareas de razonamiento largo o generacion de codigo.
- Contexto reducido a 8K en equipos de 16 GB: los equipos con menos memoria ven recortada la ventana frente a los 32K maximos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B, ya que la model card no detalla restricciones adicionales.
- Model card escasa: no se documentan datos de entrenamiento, alineacion, tool calling ni evaluaciones de capacidad, lo que limita la evaluacion rigurosa para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit/blob/main/BENCHMARKS.md
