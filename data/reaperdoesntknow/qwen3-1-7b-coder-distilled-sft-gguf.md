# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-1.7B-Coder-Distilled-SFT, desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un modelo de 1,7B parametros derivado de Qwen/Qwen3-1.7B mediante un proceso de destilacion en dos etapas: primero desde el profesor Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM de chain-of-thought, y despues mediante SFT sobre aproximadamente 54.607 pares de inferencia logica proposicional del dataset KonstantinDob/logic_inference_dataset.

El modelo esta orientado a razonamiento estructurado en dominios STEM (matematicas, fisica, logica) y despliegue en entornos locales o edge gracias a sus cuantizaciones que van desde F16 (~3,8 GB) hasta Q4_K_M (~1,2 GB). Su relevancia actual reside en ofrecer capacidades de razonamiento paso a paso en un modelo de menos de 2.000 millones de parametros, ejecutable en hardware de consumo y con licencia Apache 2.0.

La ficha se centra en la variante GGUF; el modelo fuente en precision completa esta disponible en otro repositorio del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan n_ctx=1024 |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se construye en dos etapas segun la model card. La primera etapa consiste en destilacion desde el profesor Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM de chain-of-thought, empleando cross-entropy ponderada por proof-weight (2,5x a 1,5x en tokens de derivacion) junto con divergencia KL a temperatura T=2.0. El objetivo declarado es transferir patrones de descomposicion estructurada (logica secuencial, seguimiento de estado, razonamiento composicional) a traves del paisaje softmax del profesor.

La segunda etapa aplica SFT sobre KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares de logica proposicional en formato LOGICINFERENCEe, basado en el paper LogicInference de Santiago Ontanon (Google Research). El modelo aprende a realizar la inferencia primero y concluir despues. La model card menciona fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation) documentados en el modelo fuente, si bien no se aportan detalles cuantitativos verificables en esta ficha. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto con razonamiento estructurado paso a paso (chain-of-thought).
- Razonamiento matematico, fisico y logico en dominios STEM.
- Inferencia logica proposicional: el modelo infiere primero y concluye despues, segun el formato LOGICINFERENCEe.
- Seguimiento de instrucciones mediante el formato `### Instruction:` / `### Response:`.
- Derivaciones STEM mediante el prompt de derivacion rigurosa de la etapa 1.
- Conversacion multi-turno (tag `conversational` en el Hub).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles segun los metadatos (`language: en`).

## Casos de uso

- Razonamiento logico en edge: el modelo puede resolver problemas de logica proposicional (silogismos, validez de argumentos) en dispositivos con poca memoria usando la cuantizacion Q4_K_M (~1,2 GB), adecuado para asistentes offline o aplicaciones moviles.
- Tutoria STEM local: con el prompt de derivacion de la etapa 1, puede generar explicaciones paso a paso de problemas de matematicas y fisica en un portatil sin GPU dedicada, usando llama.cpp u Ollama.
- Filtrado y verificacion preliminar de argumentos: en pipelines de procesamiento de texto, puede clasificar la validez de inferencias sencillas antes de pasar a un modelo mayor, reduciendo coste computacional.
- Prototipado de agentes de razonamiento: su formato de instrucciones y su capacidad de chain-of-thought permiten integrarlo como componente de razonamiento de bajo coste en prototipos, con verificacion posterior de las salidas.
- Educacion interactiva: generacion de ejercicios y explicaciones de logica en aplicaciones de aprendizaje, ejecutandose localmente via LM Studio sin conexion a la nube.
- Evaluacion de tecnicas de destilacion: como referencia reproducible para investigadores que quieran estudiar el efecto de la destilacion desde un profesor MoE de 30B a un modelo denso de 1,7B con cuantizacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: F16 ~3,8 GB, Q8_0 ~2,1 GB, Q5_K_M ~1,4 GB, Q4_K_M ~1,2 GB (tamanos de fichero indicados en la model card; la VRAM real depende del contexto y del runtime).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede ejecutar Q4_K_M; con 6-8 GB se puede usar Q5_K_M o Q8_0 con contexto amplio.
- GPU recomendadas: no se especifican en la documentacion; por tamano, es adecuado para RTX 3060, RTX 4060, RTX 4090 o inferiores, y tambien para CPU.
- Opciones de despliegue: llama.cpp (CLI y binding Python `llama_cpp`), Ollama (via Modelfile), LM Studio. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF (este) | ~2,03B | no disponible | Razonamiento STEM + logica, cuantizado GGUF | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3-1.7B (base) | ~2,03B | no disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3-Coder-30B-A3B-Instruct (profesor) | 30B (MoE, ~3B activos) | no disponible en esta ficha | Codigo y agentes | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT (fuente) | ~2,03B | no disponible | Igual que este, en precision completa | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Modelo de 1,7B con capacidad de razonamiento limitada: inferencias complejas con muchos cuantificadores pueden exceder su capacidad.
- No es un generador de codigo pese a provenir de un profesor Coder, segun advierte la propia model card.
- No es un verificador formal de pruebas; las salidas criticas deben verificarse siempre.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan evaluaciones de fidelidad.
- Solo soporta ingles; el uso en castellano no esta garantizado.
- La longitud de contexto no esta documentada en la model card; los ejemplos usan 1024 tokens.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales documentadas.
- Las afirmaciones sobre fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation) no van acompanadas de resultados verificables en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Modelo relacionado (etapa 1): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Modelo relacionado (instruct + legal): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
