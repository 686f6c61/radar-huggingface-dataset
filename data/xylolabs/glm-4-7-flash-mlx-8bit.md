# Xylolabs/GLM-4.7-Flash-MLX-8bit

## Resumen

GLM-4.7-Flash-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs. El modelo base pertenece a la familia GLM-4.7 de Zhipu AI (Z.ai), una arquitectura Mixture-of-Experts (MoE) ligera identificada en el repositorio como `glm4_moe_lite`. La cuantizacion emplea MLX, el framework de Apple para inferencia en chips de la serie M, y preserva las normas, escalas y sesgos en BF16 mientras cuantiza los pesos lineales con precision afin de 8 bits y grupo de 64.

El modelo resuelve el problema de ejecutar un LLM de aproximadamente 30.000 millones de parametros en hardware de consumo Apple, algo inviable en BF16 (que requeriria del orden de 60 GB de memoria unificada). Con la cuantizacion de 8 bits el peso en disco baja a 31,82 GB, lo que permite cargarlo en equipos con 48 GB o mas de memoria unificada. La model card reporta una divergencia KL media de 0,030652 frente a la referencia BF16 en WikiText-2 y una tasa de coincidencia top-1 del 93,69 %, lo que indica una degradacion muy contenida respecto al modelo original.

Es relevante ahora porque la inferencia local en Mac es un escenario en crecimiento para desarrollo y prototipado, y este checkpoint ofrece una alternativa de 8 bits con calibracion cuidadosa, publicada junto a una variante de 4 bits para equipos con menos memoria. La licencia MIT del checkpoint facilita su integracion en productos y flujos de trabajo comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia glm4_moe_lite, segun tags del repo) |
| Parametros totales | 29.943.393.920 (aprox. 30 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin (grupo de 64), normas/escalas/sesgos en BF16; existe variante de 4 bits (OBS) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 31,8 GB |
| Modelo base | zai-org/GLM-4.7-Flash (revision 7dd20894) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, etiquetado en el repositorio como `glm4_moe_lite`, lo que sugiere una variante aligerada de la familia MoE de GLM-4.7 orientada a eficiencia en inferencia. El checkpoint cuantizado conserva la topologia completa del modelo original: no se ha realizado poda ni destilacion, solo reduccion de precision de los pesos lineales. Los parametros de normalizacion, escalas y sesgos se mantienen en BF16 para limitar la perdida de calidad.

La cuantizacion se realizo con MLX en 8 bits con granularidad de grupo de 64, y la model card menciona ademas una calibracion Hessian OBS para la variante de 4 bits. La evaluacion de fidelidad se hizo comparando la distribucion de salida contra la referencia BF16 en WikiText-2 y en prosa reservada, midiendo divergencia KL y coincidencia top-1. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun el pipeline declarado (`text-generation`).
- Razonamiento multi-turno con ventana de contexto de 32K tokens.
- Capacidades de codigo y matematicas: no confirmadas de forma explicita en la informacion disponible, aunque son habituales en la familia GLM-4.7.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Desarrollo local en Mac: cargar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac Studio con 48 GB o mas de memoria unificada para prototipar asistentes conversacionales sin depender de la nube.
- Evaluacion de prompts y flujos conversacionales: gracias a los 32K tokens de contexto se pueden probar conversaciones multi-turno largas y comparar respuestas contra el modelo BF16 usando la metrica KL reportada.
- Generacion de texto en pipelines de investigacion: el checkpoint de 8 bits sirve como aproximacion fiel al BF16 (93,69 % de coincidencia top-1 en WikiText-2) para experimentos que no requieran la precision completa.
- Despliegue en estaciones de trabajo Apple dentro de una oficina: con 64 GB o 128 GB de memoria unificada se puede mantener el modelo cargado de forma persistente para tareas internas de redaccion y resumen.
- Baseline para comparativas de cuantizacion: el autor publica la variante de 4 bits y las metricas de ambas, lo que permite usar este checkpoint como referencia de 8 bits en estudios de degradacion por cuantizacion.
- Inferencia privada y offline: al ejecutarse localmente en Apple Silicon, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Educacion y experimentacion: la licencia MIT y la disponibilidad en MLX facilitan su uso en cursos y talleres sobre LLM en hardware de consumo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente al BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se recogen a continuacion los datos disponibles.

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 31,82 GB | 18,38 GB |
| WikiText-2 KL | 0,030652 | 0,058462 |
| WikiText-2 top-1 | 93,69 % | 91,48 % |
| Held-out KL | 0,051276 | 0,062533 |
| Held-out top-1 | 94,25 % | 92,36 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 31,82 GB en disco; en ejecucion necesita margen adicional para KV cache y buffers, por lo que la model card recomienda 48 GB o mas de memoria unificada.
- Equipos validados por el autor: MacBook Pro / Mac mini con 48 GB, MacBook Pro / Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. Para CUDA habria que recurrir al modelo base o a otras cuantizaciones.
- Cabe en GPU de consumo: si, en chips Apple M-series con 48 GB o mas de memoria unificada.
- Opciones de despliegue: MLX (`mlx_lm`) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| GLM-4.7-Flash-MLX-8bit (este) | ~30 B | 32K | MLX safetensors 8-bit | MIT | 31,82 GB, KL 0,0307 en WikiText-2 |
| GLM-4.7-Flash-MLX-4bit (mismo autor) | ~30 B | 32K | MLX safetensors 4-bit | MIT | 18,38 GB, KL 0,0585 en WikiText-2 |
| zai-org/GLM-4.7-Flash (base) | ~30 B | no disponible | safetensors BF16 | no disponible | Referencia de fidelidad; requiere del orden de 60 GB |

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de la misma categoria; la comparativa se limita a tamano, formato y fidelidad de cuantizacion.

## Limitaciones y advertencias

- Es una cuantizacion: la salida no es identica al BF16. La coincidencia top-1 del 93,69 % en WikiText-2 implica que aproximadamente 6 de cada 100 tokens predichos difieren del modelo original en ese corpus.
- La evaluacion de fidelidad se limita a WikiText-2 y prosa reservada; no hay evidencia publicada sobre tareas de razonamiento, codigo o matematicas.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la model card.
- Idiomas soportados: no declarados; no se puede garantizar calidad multilingue sin evaluacion propia.
- Restricciones de licencia: el checkpoint se publica bajo MIT, pero conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash antes de un uso comercial, ya que la informacion disponible no la detalla.
- Dependencia de plataforma: MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversion.
- Contexto de 32K: suficiente para muchas aplicaciones, pero inferior a los 128K o mas que ofrecen algunos modelos contemporaneos.
- Repositorio con pocas descargas (103) y cero likes en el momento de la consulta: no hay validacion comunitaria amplia.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
