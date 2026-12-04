# Xylolabs/Qwen3.5-2B-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-8bit es una conversion cuantizada a 8 bits del modelo Qwen3.5-2B de Alibaba Qwen, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon (chips M1/M2/M3/M4). La conversion la firma el usuario Xylolabs y conserva unicamente los pesos de texto del modelo original: la model card indica explicitamente que se omite la torre de vision y el bloque MTP (multi-token prediction). El resultado es un checkpoint de 1.881.825.088 parametros reales y 2,0 GB en disco, frente a los 3,78 GB del original en BF16.

El interes de esta ficha no esta en el modelo base, sino en la metodologia de cuantizacion y en los datos de fidelidad publicados. El autor reporta una divergencia KL de 0,000400 sobre WikiText-2 y una coincidencia top-1 del 98,76% frente al BF16 de referencia, cifras significativamente mejores que las de las conversiones 8-bit de lmstudio-community (KL 0,001259, top-1 97,24%) y mlx-community (KL 0,001236, top-1 97,13%) al mismo tamano de 2,00 GB. Para quien despliegue modelos pequenos en Mac, esa diferencia de fidelidad es el argumento principal.

Se trata de un modelo de 2B parametros, categoria en la que la ventana de contexto y el soporte multilingue dependen enteramente del modelo base. La model card de esta conversion no documenta ni la longitud de contexto ni los idiomas soportados, por lo que en esta ficha se marcan como no disponibles. La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5); pesos de texto, sin torre de vision ni bloque MTP |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card de esta conversion |
| Tipos de cuantizacion | 8-bit (esta publicacion); el autor publica tambien una variante MLX 4-bit de 1,08 GB |
| Idiomas soportados | no disponible en la model card de esta conversion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm==0.32.2`) |
| Tamano del repositorio | 2,0 GB |
| Modelo base | Qwen/Qwen3.5-2B (BF16, 3,78 GB) |
| Pipeline | text-generation |
| Descargas / likes | 411 / 1 (a fecha de la ultima actualizacion del repositorio) |

## Arquitectura y entrenamiento

La model card de esta conversion no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, fases de RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal. Lo unico documentado es que el checkpoint contiene exclusivamente los pesos de texto de Qwen3.5-2B y que se han eliminado la torre de vision y el bloque MTP, lo que confirma que el modelo base es multimodal y dispone de prediccion multi-token, pero que esta conversion no ofrece ninguna de las dos capacidades.

El trabajo tecnico propio de Xylolabs es la cuantizacion. Segun el registro de actualizaciones, la variante 4-bit se reconstruyo con un procedimiento de dos pasadas basado en OBS (Optimal Brain Surgeon) con Hessiano completo y reajuste posterior de escalas y sesgos, lo que redujo la KL entre un 54,2% y un 65,6% respecto a la version RTN anterior. La variante 8-bit aqui descrita mantiene el mismo tamano de 2,00 GB que las conversiones de terceros, pero con una fidelidad al BF16 notablemente superior, lo que sugiere que el pipeline de cuantizacion (el repositorio del autor referencia `tensix-bfp-gptq`) se aplico tambien en 8 bits en lugar de un redondeo simple.

## Capacidades

- Generacion de texto y conversacion multi-turno, con el pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-2B, aunque no cuantificadas en la model card de esta conversion.
- Capacidades multilingues: presumiblemente heredadas del modelo base, pero no documentadas en esta ficha.
- Sin soporte de vision: la torre de vision se omite explicitamente en la conversion.
- Sin prediccion multi-token: el bloque MTP tambien se omite.
- Soporte de tool calling y function calling: no documentado en la model card de esta conversion.
- Modo thinking: no documentado en la model card de esta conversion.
- Ejecucion nativa en Apple Silicon mediante MLX, con integracion en `mlx-lm`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` sobre el framework MLX y ocupa 2,0 GB, por lo que cabe holgadamente en la memoria unificada de cualquier Mac con 8 GB o mas, sin depender de la nube ni de GPU dedicada.
- Prototipado rapido de aplicaciones de texto en equipos de desarrollo Apple: al ser una conversion 8-bit con top-1 del 98,76% frente al BF16, sirve como sustituto casi exacto del modelo base para pruebas de integracion sin descargar los 3,78 GB del checkpoint original.
- Generacion de texto por lotes en portatiles: el bajo consumo de memoria permite mantener el modelo cargado junto a otras herramientas de desarrollo, algo inviable con el BF16 en equipos de 8-16 GB.
- Evaluacion comparativa de tecnicas de cuantizacion: los datos de KL y top-1 publicados por el autor convierten este checkpoint en una referencia util para medir el impacto de distintas estrategias de cuantizacion sobre un mismo modelo base.
- Filtrado y clasificacion de texto en local: tareas de etiquetado, resumen o reescritura que no requieren contexto largo ni vision y que se benefician de ejecutar en el propio dispositivo por privacidad.
- Educacion e investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, es adecuado para cursos y experimentos academicos sobre modelos de lenguaje sin infraestructura de GPU.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Lo que si publica es una evaluacion de fidelidad de la cuantizacion frente al BF16 de referencia, medida como divergencia KL y coincidencia top-1 sobre WikiText-2, datos de chat y texto reservado (chunks de 512 tokens en proporcion 40/20/20):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (Xylolabs) | 1,08 GB | 0,044418 | 87,91% | 0,044917 | 88,22% | 0,056776 | 86,12% |
| MLX 8-bit (Xylolabs) | 2,00 GB | 0,000400 | 98,76% | 0,000457 | 98,88% | 0,000563 | 98,22% |
| lmstudio-community 8-bit | 2,00 GB | 0,001259 | 97,24% | 0,001297 | 97,69% | 0,001457 | 97,06% |
| mlx-community 8-bit | 2,00 GB | 0,001236 | 97,13% | 0,001294 | 97,82% | 0,001455 | 97,33% |
| lmstudio-community 4-bit | 1,06 GB | 0,103918 | 82,89% | 0,141331 | 82,29% | 0,150942 | 76,37% |
| mlx-community 4-bit | 1,06 GB | 0,103452 | 83,21% | 0,140350 | 81,92% | 0,151857 | 76,22% |
| BF16 (referencia) | 3,78 GB | — | — | — | — | — | — |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 2,0 GB para los pesos en 8-bit; el BF16 de referencia requiere 3,78 GB. La variante 4-bit del mismo autor ocupa 1,08 GB.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y sus variantes Pro/Max/Ultra) mediante el framework MLX. No esta pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; en un Mac de 16 GB queda amplio margen para el contexto y el resto del sistema.
- Despliegue: `mlx-lm` version 0.32.2 (requisito fijado por el autor) mediante `mlx_lm.generate`, y por extension las herramientas que consumen checkpoints MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Fidelidad 8-bit (KL WikiText-2) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Xylolabs/Qwen3.5-2B-MLX-8bit | 1,88B | MLX safetensors | 2,00 GB | 0,000400 | Apache 2.0 | Hugging Face |
| lmstudio-community (Qwen3.5-2B) 8-bit | 1,88B | MLX | 2,00 GB | 0,001259 | Apache 2.0 | Hugging Face |
| mlx-community (Qwen3.5-2B) 8-bit | 1,88B | MLX | 2,00 GB | 0,001236 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (BF16) | 1,88B | safetensors | 3,78 GB | referencia | Apache 2.0 | Hugging Face |

La comparativa se limita a las conversiones del mismo modelo base citadas por el autor, porque la model card no incluye comparaciones con otros modelos de 2B parametros. Frente a las alternativas de terceros, la ventaja medible es una reduccion de la KL de aproximadamente 3,1x (0,001236-0,001259 frente a 0,000400) y una mejora de 1,4-1,6 puntos porcentuales en top-1, sin coste adicional de espacio en disco.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad del modelo base; deben asumirse los del Qwen3.5-2B original.
- Riesgo de alucinacion inherente a un modelo de 2B parametros: la capacidad de razonamiento y el conocimiento factual son limitados en comparacion con modelos de mayor tamano.
- No soporta vision ni prediccion multi-token: la conversion elimina explicitamente la torre de vision y el bloque MTP, por lo que no debe usarse en tareas multimodales.
- Longitud de contexto e idiomas no documentados en esta conversion; conviene consultar la model card de Qwen/Qwen3.5-2B antes de desplegar en produccion.
- Dependencia de hardware: solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU generica en su formato actual.
- Requiere `mlx-lm==0.32.2` de forma explicita; versiones distintas pueden no cargar los pesos correctamente.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los ficheros LICENSE y NOTICE del repositorio.
- Repositorio con muy poca traccion (411 descargas, 1 like) y actualizado por ultima vez en diciembre de 2026; no hay garantia de mantenimiento futuro.
- La fidelidad medida (KL, top-1) es una metrica de aproximacion al BF16, no un benchmark de calidad de tarea; un top-1 del 98,76% no implica un rendimiento equivalente en razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit/blob/main/accuracy-by-size.csv
