# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la version cuantizada en formato GGUF del modelo DualMind, un modelo de lenguaje de 1,7B parametros (2.031.739.904 parametros segun metadatos del Hub) desarrollado por Convergent Intelligence LLC: Research Division y publicado bajo el identificador `reaperdoesntknow/DualMind-GGUF`. Su proposito principal es ofrecer inferencia local en CPU y GPU de gama media mediante llama.cpp, Ollama o LM Studio, con cuantizaciones que van desde F16 (~3,4 GB) hasta Q4_K_M (~1,1 GB).

El modelo implementa una arquitectura de "doble cognicion" que estructura la generacion en tres fases explicitas: `<explore>` (razonamiento libre), `<examine>` (autocritica adversarial) y `<response>` (sintesis final). Esta construido sobre la cadena de destilacion Qwen3-1.7B → DistilQwen3 → Disctil → TKD desde Qwen3-30B-A3B-Thinking, seguida de un ajuste supervisado con el dataset LogicInference_OA.

Su relevancia actual reside en que propone un enfoque alternativo a la escalada de parametros: mejorar el razonamiento mediante estructura de deliberacion interna y destilacion de conocimiento, manteniendo un tamano que cabe en GPUs de consumo de 6 GB o incluso en CPU. La ficha se centra en la variante GGUF, aunque se referencian datos del modelo base cuando estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B), con esquema de razonamiento dual explore/examine/response |
| Parametros totales | 2.031.739.904 (1,7B segun la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en SafeTensors/BF16) |

## Arquitectura y entrenamiento

DualMind es un transformer denso derivado de Qwen3-1.7B que incorpora un esquema de razonamiento en dos fases cognitivas: primero genera un bloque `<explore>` con derivacion y especulacion sin restricciones, despues un bloque `<examine>` de autocritica adversarial orientado a detectar errores, y finalmente un bloque `<response>` con la sintesis limpia del dialogo interno. El autor describe el enfoque como "dialectica multi-modelo colapsada en pesos compartidos".

La cadena de entrenamiento documentada es: Qwen3-1.7B → DistilQwen3 (sin censura) → Disctil (refinado con DISC) → TKD desde Qwen3-30B-A3B-Thinking → SFT de DualMind sobre el dataset LogicInference_OA. La model card menciona fundamentos matematicos como "Discrepancy Calculus" y "Topological Knowledge Distillation", con un operador de discrepancia Df(x) y descomposicion BV que supuestamente guian el pipeline de entrenamiento. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. La cuantizacion GGUF preserva, segun el autor, las fronteras estructurales detectadas durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con esquema de razonamiento explicito explore/examine/response.
- Razonamiento logico y matematico, con enfasis en tareas de inferencia logica (entrenado sobre LogicInference_OA).
- Autocritica y deteccion de errores mediante la fase examine.
- Razonamiento multi-paso estructurado dentro de un unico turno.
- Capacidades de destilacion: hereda trazas de razonamiento de Qwen3-30B-A3B-Thinking.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no documentadas explicitamente; el esquema explore/examine/response es compatible con razonamiento multi-paso, pero no se describe integracion con frameworks de agentes.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: modo de deliberacion interna con etiquetas explore, examine y response; no se documentan vision ni audio.

## Casos de uso

- Inferencia local en portatiles y equipos de sobremesa sin GPU dedicada: la cuantizacion Q4_K_M (~1,1 GB) permite ejecutar el modelo en CPU con llama.cpp, adecuado para prototipado y pruebas de razonamiento logico en entornos sin acelerador.
- Despliegue en GPUs de consumo de 6 GB: la Q8_0 (~1,8 GB) y la Q5_K_M (~1,3 GB) caben holgadamente en tarjetas como RTX 3060 o RTX 2060, permitiendo generar respuestas con calidad cercana a la perdida de cuantizacion.
- Asistencia en demostraciones matematicas y logica formal: el entrenamiento sobre LogicInference_OA y el esquema explore/examine lo hacen util para tareas donde se requiere derivar y luego verificar pasos, como probar propiedades de sucesiones o validar argumentos.
- Educacion y tutoria automatica: la fase examine permite mostrar al usuario no solo la respuesta, sino la critica interna del razonamiento, lo que resulta util en contextos de ensenanza donde interesa exponer el proceso de correccion.
- Integracion en Ollama o LM Studio para flujos de chat locales: el modelo esta publicado como `reaperdoesntrun/DualMinded-1.7B` en Ollama y es compatible con endpoints, lo que facilita su uso en asistentes personales o herramientas de escritorio.
- Evaluacion de tecnicas de destilacion y razonamiento estructurado: investigadores interesados en comparar enfoques de deliberacion interna frente a modelos de mayor tamano pueden usar las distintas cuantizaciones como linea base reproducible en hardware modesto.
- Generacion de codigo y scripts en entornos con restricciones de red: al ejecutarse completamente en local, es adecuado para tareas de generacion de codigo en maquinas aisladas, aunque su tamano limita la complejidad de los programas que puede producir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M), 1,3 GB (Q5_K_M), 1,8 GB (Q8_0) y 3,4 GB (F16), segun los tamanos de fichero indicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q8_0; el autor indica que la version GGUF esta pensada para CPU y GPU de 6 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 2060, RTX 3060, GTX 1660 o superiores; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (ya publicado como `reaperdoesntrun/DualMinded-1.7B`), LM Studio y otros runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de generacion recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeracion), num_predict entre 512 y 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| DualMind-GGUF | 1,7B (2.031.739.904) | No disponible | Ingles | Apache 2.0 | GGUF | Hugging Face, Ollama |
| Qwen3-1.7B (modelo base de la cadena) | 1,7B | No disponible | Multilingue | Apache 2.0 (segun Qwen3) | SafeTensors, GGUF | Hugging Face |
| DualMinded-Qwen3-1.7B | 1,7B | No disponible | Ingles | Apache 2.0 | BF16 | Hugging Face |
| DualMind (modelo fuente) | 1,7B | No disponible | Ingles | Apache 2.0 | BF16/SafeTensors | Hugging Face |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de benchmarks ni de contexto que permitan comparar con modelos de otros autores de forma rigurosa. Frente a Qwen3-1.7B, DualMind anade el esquema de razonamiento explore/examine/response y el ajuste sobre LogicInference_OA; frente a DualMinded-Qwen3-1.7B (variante entrenada con trazas de Opus 4.6), DualMind-GGUF se centra en la variante LogicInference y en el formato cuantizado para inferencia local.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3 y entrenarse sobre un dataset de inferencia logica, es previsible que herede sesgos del modelo base, pero no hay evidencia publicada en la ficha.
- Riesgo de alucinacion: el esquema explore/examine busca mitigarlo mediante autocritica, pero no se aportan metricas que cuantifiquen la tasa de alucinacion. El propio autor advierte de bucles de enumeracion si no se aplica repeat_penalty 1.3.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la model card.
- Caveats para produccion: el modelo tiene 1,7B parametros, por lo que su capacidad de razonamiento complejo es limitada en comparacion con modelos de mayor tamano; la ausencia de benchmarks publicados impide validar afirmaciones de calidad; la documentacion procede de un unico autor y no se ha contrastado de forma independiente; el esquema explore/examine/response exige prompts y parametros de generacion especificos para funcionar correctamente.
- La model card incluye referencias a fundamentos matematicos (Discrepancy Calculus, Topological Knowledge Distillation) sin enlaces a evaluaciones independientes; conviene tratar estas afirmaciones con cautela hasta disponer de replicaciones.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante GGUF de la Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Metodologia (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy — DOI: https://doi.org/10.57967/hf/8184
- Paper Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale — DOI: 10.57967/hf/8165
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus — DOI: 10.57967/hf/8194
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
