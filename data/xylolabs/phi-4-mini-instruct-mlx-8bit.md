# Xylolabs/Phi-4-mini-instruct-MLX-8bit

## Resumen

Phi-4-mini-instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs. El objetivo es permitir la ejecucion del modelo original en hardware Apple Silicon (MacBook, Mac mini, Mac Studio) con un consumo de memoria reducido y una perdida de calidad medida y documentada frente a la referencia en BF16. El modelo base pertenece a la familia Phi-4 de Microsoft, orientada a instrucciones y conversacion en modelos de tamano compacto.

La cuantizacion emplea un esquema affine de 8 bits con grupo de 64 y mantiene las normas, escalas y sesgos en BF16, lo que preserva la estabilidad numerica en las capas mas sensibles. El repositorio ocupa 4,1 GB y contiene 3.836.021.760 parametros, coherente con el modelo base de aproximadamente 3,8 mil millones de parametros. La licencia es MIT, heredada del modelo original.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional de ~3,8B en portatiles Apple sin GPU dedicada, con una ventana de contexto documentada de 32K tokens en el hardware listado. El autor publica metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que permite evaluar el coste de la cuantizacion antes de adoptarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia phi3, segun tags del repo) |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine, grupo 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint microsoft/Phi-4-mini-instruct (revision cfbefacb), un transformer decoder-only de la familia phi3 con aproximadamente 3,8 mil millones de parametros. La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion no esta disponible en la documentacion proporcionada y corresponde al modelo original de Microsoft.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor reporta metricas de fidelidad frente a la referencia BF16 sobre WikiText-2 y prosa reservada, con divergencia KL media de 0,077579 en WikiText-2 y 0,112911 en el conjunto reservado, y acuerdo top-1 del 86,05% y 83,14% respectivamente. La variante 4-bit del mismo autor usa calibracion Hessian OBS y presenta mayor degradacion (KL 0,106 y 0,139).

## Capacidades

- Generacion de texto y conversacion multi-turno en el estilo de instrucciones del modelo base Phi-4-mini.
- Razonamiento y respuesta a instrucciones, heredados del modelo original.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling / function calling: no documentado en la model card de esta cuantizacion; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para esta version.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon con 16 GB o mas de memoria unificada, gestionando conversaciones multi-turno con hasta 32K tokens de contexto segun la tabla del autor.
- Prototipado rapido en portatiles: gracias al tamano de 4,1 GB y a la integracion con la libreria MLX, permite iterar sobre prompts y flujos conversacionales sin infraestructura GPU dedicada.
- Generacion de codigo en entornos de desarrollo locales: al derivar de Phi-4-mini-instruct, es adecuado para autocompletado y explicacion de codigo en editores, siempre que se valide la calidad tras la cuantizacion.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos en una sola pasada en hardware de 24 GB o superior.
- Educacion y tutoria automatizada: el modelo puede mantener dialogos explicativos paso a paso, con la ventaja de ejecutarse en local y no enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de 8 bits frente a 4 bits o BF16 usando las metricas KL y top-1 publicadas por el autor.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo publica metricas de fidelidad de cuantizacion frente a BF16:

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 4,08 GB | 2,55 GB |
| WikiText-2 KL | 0,077579 | 0,106258 |
| WikiText-2 top-1 | 86,05% | 83,59% |
| Held-out KL | 0,112911 | 0,139254 |
| Held-out top-1 | 83,14% | 81,32% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para ejecutar la version 8-bit con contexto de 32K, segun la tabla del autor (MacBook Air, Mac mini).
- Equipos recomendados: MacBook Pro o Mac mini con 24 GB, 36 GB o 48 GB; Mac Studio con 64 GB, 128 GB o 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon, no para CUDA.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere hardware Apple Silicon con memoria unificada.
- Despliegue: libreria MLX (`mlx_lm.generate`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-MLX-8bit | 3,84B | 32K | MLX safetensors | MIT | Hugging Face |
| Xylolabs/Phi-4-mini-instruct-MLX-4bit | 3,84B (4-bit) | 32K | MLX safetensors | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct (BF16) | ~3,8B | no disponible en esta ficha | safetensors | MIT | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de otros autores; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto a BF16: acuerdo top-1 del 86,05% en WikiText-2 y 83,14% en el conjunto reservado, lo que implica errores de token en aproximadamente 1 de cada 7 generaciones.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta publicacion.
- Sesgos del modelo original no documentados en esta model card; se recomienda consultar la ficha de microsoft/Phi-4-mini-instruct.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue uniforme.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversion.
- No se documentan capacidades de tool calling ni de agentes para esta version cuantizada.
- El repositorio tiene pocas descargas (67) y cero likes, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
