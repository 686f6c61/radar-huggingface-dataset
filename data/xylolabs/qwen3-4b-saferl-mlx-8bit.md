# Xylolabs/Qwen3-4B-SafeRL-MLX-8bit

## Resumen

Qwen3-4B-SafeRL-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs. Se distribuye en formato MLX (safetensors con metadatos de cuantizacion) y esta pensada para ejecutarse de forma nativa en el framework MLX de Apple, aprovechando la memoria unificada de los chips de la serie M. El modelo base es un Qwen3 de 4.022 millones de parametros (~4B) afinado con RL para alineamiento de seguridad por el equipo de Qwen, sobre el que Xylolabs aplica una cuantizacion afin de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que combina un modelo pequeno y moderno con una cuantizacion de alta fidelidad: segun la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,001678 con un 97,84% de acuerdo top-1, lo que la situa muy cerca del modelo original en calidad de prediccion. El tamano del repo es de 4,3 GB, lo que permite ejecutarlo en equipos con 16 GB de memoria unificada con una ventana de contexto de 32K tokens.

Al estar basado en Qwen3, hereda las capacidades de la familia: generacion de texto, razonamiento, codigo, matematicas y soporte multilingue, ademas del modo de razonamiento con etiquetas think. La licencia Apache 2.0 facilita su uso comercial siempre que se respeten las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado con MLX affine 8-bit |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer decoder-only de la familia Qwen3, con atencion causal estandar y 4.022 millones de parametros. El sufijo "SafeRL" indica que el modelo ha pasado por un proceso de aprendizaje por refuerzo orientado a seguridad y alineamiento sobre el checkpoint base de Qwen3-4B; la model card de esta cuantizacion no detalla la composicion del dataset ni el numero de tokens de entrenamiento, por lo que esos datos no estan disponibles en la informacion proporcionada.

La aportacion de Xylolabs es la cuantizacion: aplica cuantizacion afin de 8 bits con grupo de 64 sobre los pesos, manteniendo normas, escalas y sesgos en BF16 para preservar la fidelidad numerica. Ademas, la model card menciona que el modelo hermano de 4 bits se calibro con OBS basado en Hessiano, y que la evaluacion de ambos se hizo midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. No se documentan innovaciones de decodificacion especulativa ni atencion lineal en esta publicacion.

## Capacidades

- Generacion de texto conversacional y continuacion de prosa, con calidad cercana a la referencia BF16 (97,8% de acuerdo top-1).
- Razonamiento en modo thinking mediante etiquetas think, heredado de Qwen3.
- Generacion de codigo y resolucion de problemas matematicos, capacidades propias de la familia Qwen3.
- Soporte multilingue heredado del modelo base; la lista concreta de idiomas no esta disponible en esta ficha.
- Integracion con el ecosistema MLX: ejecucion nativa en Apple Silicon mediante `mlx_lm`.
- Capacidad de ejecutarse con contexto largo de hasta 32K tokens en equipos con memoria unificada suficiente.
- No se documenta soporte explicito de tool calling, function calling ni vision en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en un MacBook Air o Mac mini de 16 GB de memoria unificada, con una ventana de 32K tokens, sin necesidad de GPU dedicada ni conexion a la nube.
- Prototipado rapido de aplicaciones LLM en Apple Silicon: al usar la libreria MLX, un desarrollador puede iterar sobre prompts y flujos con `mlx_lm.generate` en su propio portatil, reduciendo costes de API durante el desarrollo.
- Generacion de codigo en entornos de desarrollo locales: el modelo puede completar funciones y explicar fragmentos de codigo dentro de editores o scripts que invoquen MLX, aprovechando el 97,8% de acuerdo top-1 para mantener coherencia con el modelo original.
- Procesamiento de documentos largos: con 32K tokens de contexto puede resumir informes, articulos o transcripciones de varias decenas de paginas en un solo paso, adecuado para flujos de trabajo personales o de investigación.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparan 8 bits frente a 4 bits pueden usar este checkpoint junto al de 4 bits de Xylolabs para medir el impacto de la cuantizacion en tareas reales, ya que la model card publica metricas KL y top-1 comparables.
- Educacion y experimentacion con RLHF/RL: al ser un modelo afinado por RL de seguridad, sirve como caso de estudio para analizar como se comporta un modelo alineado cuando se cuantiza, comparando respuestas frente al BF16.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en hardware Apple, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles donde no se permite enviar informacion a servicios externos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 4,27 GB | 2,32 GB |
| WikiText-2 KL | 0,001678 | 0,05975467 |
| WikiText-2 top-1 | 97,84% | 89,38% |
| Held-out KL | 0,001728 | 0,06635406 |
| Held-out top-1 | 97,82% | 88,84% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 4,3 GB; la model card indica que cabe en equipos con 16 GB de memoria unificada.
- Hardware recomendado segun la model card: MacBook Air o Mac mini con 16 GB, MacBook Pro o Mac mini con 24-64 GB, Mac Studio con 64-256 GB.
- Cabe en GPU de consumo Apple Silicon (serie M1/M2/M3/M4); no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Contexto maximo soportado en la tabla de hardware: 32K tokens en todos los equipos listados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4,02B | 32K | MLX safetensors 8-bit | Apache 2.0 | 97,84% top-1 vs BF16 |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4,02B | 32K | MLX safetensors 4-bit | Apache 2.0 | 89,38% top-1 vs BF16, 2,32 GB |
| Qwen/Qwen3-4B-SafeRL (base) | 4,02B | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad completa |

No se dispone de comparacion con otras familias de modelos (Llama, Gemma, Phi) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion pequena pero medible: la divergencia KL de 0,001678 y el 97,84% de top-1 implican que aproximadamente 2 de cada 100 predicciones de token difieren del modelo BF16.
- No se documentan sesgos conocidos especificos del checkpoint SafeRL en la informacion disponible; al ser un modelo afinado por RL de seguridad, puede presentar comportamientos de rechazo o cautela excesiva en ciertos prompts.
- Riesgo de alucinacion inherente a los modelos de 4B: la capacidad de razonamiento y el conocimiento factual son limitados en comparacion con modelos mayores.
- La lista de idiomas soportados no esta disponible en esta ficha; la cobertura multilingue depende del modelo base Qwen3-4B-SafeRL.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-4B-SafeRL y las politicas de Qwen para uso en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en servidores x86 convencionales sin conversion.
- No se documenta soporte de tool calling ni de agentes multi-paso en esta publicacion, por lo que no debe asumirse su disponibilidad en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Version 4-bit emparejada: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit/blob/main/BENCHMARKS.md
