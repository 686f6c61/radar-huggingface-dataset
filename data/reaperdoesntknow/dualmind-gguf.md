# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la version cuantizada en formato GGUF de DualMind, un modelo de lenguaje de 1,7B parametros desarrollado por Convergent Intelligence LLC (Research Division) que implementa una arquitectura de "cognicion dual" para razonamiento. El modelo estructura su generacion en tres fases mediante etiquetas internas: una fase de exploracion sin restricciones, una fase de autocritica adversarial y una fase de respuesta final sintetizada a partir del dialogo interno. Esta aproximacion busca trasladar la dialectica multi-modelo a un unico conjunto de pesos compartidos.

La relevancia de esta publicacion radica en que facilita la inferencia local en hardware modesto: al estar cuantizado en GGUF, el modelo puede ejecutarse en CPU o en GPUs consumer de 6 GB mediante llama.cpp, Ollama o LM Studio. El modelo base deriva de Qwen3-1.7B y ha sido entrenado mediante destilacion de conocimiento desde Qwen3-30B-A3B-Thinking, seguida de un ajuste supervisado (SFT) sobre el dataset LogicInference_OA. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) con esquema de razonamiento en tres fases (explore, examine, response) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03B segun metadatos del Hub; la model card indica 1,7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

DualMind se construye sobre la arquitectura transformer de Qwen3-1.7B. Su innovacion principal es un esquema de razonamiento en tres fases implementado mediante etiquetas internas: la etiqueta explore para razonamiento libre y derivacion, la etiqueta examine para autocritica adversarial y deteccion de errores, y la etiqueta response para la sintesis final. El modelo aprende a razonar, criticar su propio razonamiento y producir una respuesta limpia a partir de ese dialogo interno, consolidando lo que el autor denomina "dialectica multi-modelo" en pesos compartidos.

La cadena de entrenamiento documentada es: Qwen3-1.7B, seguido de DistilQwen3 (version sin censura), despues Disctil (refinado con DISC) y finalmente destilacion de conocimiento (TKD) desde Qwen3-30B-A3B-Thinking. El ajuste final es un SFT sobre el dataset LogicInference_OA. La model card menciona fundamentos matematicos como "Discrepancy Calculus" y "Topological Knowledge Distillation", con un operador de discrepancia Df(x) y una descomposicion BV que, segun el autor, quedan fijados en los pesos y se preservan tras la cuantizacion. No se especifican el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento en tres fases explicitas (exploracion, autocritica, respuesta).
- Razonamiento matematico y demostraciones, con ejemplo de uso en la model card para demostrar que toda sucesion convergente es de Cauchy.
- Autocritica adversarial: el modelo detecta y corrige errores en su propio razonamiento antes de responder.
- Razonamiento de multiples pasos mediante el bucle explore-examine-response.
- Capacidad conversacional (tag conversational en el Hub).
- Destilacion de conocimiento desde un modelo mayor (Qwen3-30B-A3B-Thinking) para intentar emular razonamiento de mayor escala.
- No consta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidad multilingue no disponible: solo se declara ingles.

## Casos de uso

- Razonamiento matematico y demostraciones: el formato explore-examine-response permite emitir una derivacion, revisarla criticamente y corregir errores antes de la respuesta final, adecuado para tareas de logica y pruebas formales en local.
- Asistente de razonamiento desplegable en CPU o GPU consumer: al ocupar entre 1,1 y 3,4 GB segun cuantizacion, se puede ejecutar en equipos sin GPU dedicada con llama.cpp u Ollama.
- Analisis de errores en pipelines de datos: la fase de autocritica puede utilizarse para revisar y marcar inconsistencias en razonamientos generados, actuando como filtro previo a revision humana.
- Prototipado de agentes de razonamiento local: con temp 0.6, top_p 0.9 y repeat_penalty 1.3, el modelo sirve para experimentar con bucles de autoverificacion en entornos aislados sin conexion.
- Educacion y tutoria en logica: la estructura interna explora, autocritica y responde, lo que produce trazas utiles para ensenar metodologia de resolucion de problemas.
- Inferencia embebida en aplicaciones de escritorio: gracias a la integracion con LM Studio y Ollama, se puede distribuir dentro de herramientas locales de asistencia textual en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M), 1,3 GB (Q5_K_M), 1,8 GB (Q8_0) y 3,4 GB (F16) para los pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M/Q5_K_M; la model card indica explicitamente compatibilidad con "CPU/6GB GPU".
- Cabe en GPUs consumer: si, en tarjetas de 6 GB o superiores con cuantizacion Q4_K_M o Q5_K_M; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. La model card referencia `ollama run reaperdoesntrun/DualMinded-1.7B`.
- Parametros de inferencia recomendados: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeracion), num_predict 512-1024.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-GGUF | ~2,03B (declarado 1,7B) | no disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en HF, Ollama |
| Qwen3-1.7B (modelo base) | 1,7B | no disponible | no disponible | no disponible | disponible en HF |
| Qwen3-30B-A3B-Thinking (maestro de destilacion) | ~30B totales (A3B activos) | no disponible | no disponible | no disponible | disponible en HF |

No hay datos comparativos de rendimiento publicados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado solo en ingles, el sesgo linguistico y cultural se limita a datos en esa lengua.
- Riesgo de alucinacion: como cualquier modelo de 1,7-2B, el riesgo es significativo; la fase examine mitiga parcialmente errores pero no garantiza correccion.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin marca registrada; no hay restricciones adicionales conocidas.
- Para produccion: la model card advierte que repeat_penalty 1.3 es importante para evitar bucles de enumeracion; conviene validar la calidad en el dominio objetivo antes de integrarlo.
- Discrepancia entre parametros declarados (1,7B en la model card) y metadatos del Hub (2.031.739.904), a tener en cuenta al planificar presupuesto de memoria.
- Algunas afirmaciones sobre "Discrepancy Calculus" y "Topological Knowledge Distillation" provienen del autor y carecen de validacion independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (SafeTensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Metodologia (DOI): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy y https://doi.org/10.57967/hf/8184
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DualMind (alternativa): https://huggingface.co/collections/reaperdoesntknow/dualmind-69c93f888c6e79ecc69cf41e
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Variante GGUF Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante Thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
