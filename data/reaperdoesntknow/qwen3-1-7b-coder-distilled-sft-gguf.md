# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT, un modelo de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B y desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). El modelo se construye en dos etapas: destilacion de conocimiento desde el teacher Qwen/Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM de chain-of-thought, seguida de un ajuste fino supervisado (SFT) sobre aproximadamente 54.607 pares de inferencia logica proposicional del dataset KonstantinDob/logic_inference_dataset.

El objetivo es ofrecer razonamiento estructurado y capacidades de inferencia logica en un modelo pequeno apto para despliegue local y en el borde (edge), con un peso cuantizado Q4_K_M de aproximadamente 1,2 GB. El repositorio incluye cuatro cuantizaciones (F16, Q8_0, Q5_K_M y Q4_K_M) compatibles con llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en que demuestra un patron de destilacion desde un modelo MoE de 30B hacia un modelo denso de 1.7B para tareas de razonamiento estructurado, manteniendo una huella de memoria reducida que permite su ejecucion en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (ejemplo de uso con n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. El entrenamiento se estructura en dos fases. La primera fase consiste en destilacion de conocimiento desde el teacher Qwen/Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM de chain-of-thought, empleando cross-entropy ponderada por prueba (2,5x a 1,5x sobre tokens de derivacion) junto con divergencia KL a temperatura T=2.0. Segun la model card, esta fase transfiere patrones de descomposicion estructurada (logica secuencial, seguimiento de estado y razonamiento composicional) a traves del paisaje de softmax del teacher.

La segunda fase aplica un ajuste fino supervisado sobre KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares de logica proposicional en formato LOGICINFERENCEe, basado en el paper LogicInference de Santiago Ontanon (Google Research). El modelo aprende a realizar la inferencia primero y extraer la conclusion despues. La model card menciona fundamentos matematicos basados en "Discrepancy Calculus" y "Topological Knowledge Distillation" documentados en la model card del modelo fuente, aunque no se proporcionan detalles tecnicos verificables en la informacion disponible.

## Capacidades

- Generacion de texto con razonamiento estructurado mediante chain-of-thought.
- Razonamiento logico proposicional y extraccion de conclusiones a partir de premisas.
- Resolucion de problemas STEM (matematicas, fisica) con derivaciones paso a paso.
- Inferencia logica formal siguiendo el formato LOGICINFERENCEe.
- Seguimiento de instrucciones mediante plantillas de prompt de tipo `### Instruction:` / `### Response:`.
- Generacion de codigo limitada: el modelo incorpora patrones de un teacher Coder, pero la propia model card advierte que no es un generador de codigo.
- Capacidades conversacionales basicas (tag `conversational`).
- No se documenta soporte de tool calling, function calling ni modo de agentes multi-paso.
- No se documenta soporte de vision ni audio.
- Idioma: exclusivamente ingles.

## Casos de uso

- Razonamiento logico en el borde: el modelo puede resolver problemas de logica proposicional (silogismos, modus ponens, validez de argumentos) en dispositivos con 1-2 GB de RAM, usando la cuantizacion Q4_K_M y el formato de prompt `### Instruction:` / `### Response:`.
- Asistencia educativa en STEM: para explicar derivaciones paso a paso en matematicas y fisica, aprovechando el formato de prompt de derivacion de la etapa 1 ("Solve the following problem carefully and show a rigorous derivation").
- Filtrado y clasificacion de argumentos: validar la correccion de razonamientos en pipelines de datos, usando temperatura 0.0 para obtener salidas deterministas.
- Prototipado de asistentes de logica en aplicaciones moviles: su tamano de 1,2 GB (Q4_K_M) permite integrarlo en apps de escritorio o moviles via llama.cpp u Ollama sin depender de la nube.
- Generacion de explicaciones de inferencia para documentacion tecnica: producir cadenas de razonamiento que justifiquen conclusiones en manuales o articulos.
- Evaluacion comparativa de tecnicas de destilacion: servir como referencia reproducible para investigar la transferencia de capacidades de razonamiento desde modelos MoE grandes a modelos densos pequenos.
- Integracion en entornos con requisitos de privacidad: al ejecutarse localmente, permite procesar problemas de logica o STEM sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: F16 ~3,8 GB; Q8_0 ~2,1 GB; Q5_K_M ~1,4 GB; Q4_K_M ~1,2 GB.
- GPU recomendadas: no se especifican modelos concretos en la model card; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores en las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2-4 GB de VRAM libres, y tambien en CPU.
- Opciones de despliegue: llama.cpp (CLI y Python via `llama_cpp`), Ollama (mediante Modelfile), LM Studio. Compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible. La model card recomienda Q5_K_M para escritorio y Q4_K_M para movil/edge por ser la mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF | 2,03B | no disponible | Destilacion STEM + inferencia logica, GGUF | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Modelo generalista base | apache-2.0 (segun Qwen3) | Hugging Face |
| reaperdoesntknow/Qwen3-1.7B-Coder-Distilled | 1,7B | no disponible | Solo etapa 1 (destilacion Coder) | apache-2.0 | Hugging Face |
| reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT | 1,7B | no disponible | Modelo fuente en precision completa | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad limitada por el tamano: la model card advierte explicitamente que es un modelo de 1.7B con "limites duros de capacidad" para razonamiento estructurado.
- No es un generador de codigo pese al teacher Coder; no debe usarse como tal.
- No es un verificador formal de demostraciones.
- Las inferencias multi-paso complejas con muchos cuantificadores pueden exceder su capacidad.
- Riesgo de alucinacion: la model card recomienda verificar siempre las salidas criticas.
- Idioma: solo ingles; no se documenta soporte multilingue.
- La longitud de contexto no se especifica en la model card; los ejemplos usan n_ctx=1024.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion.
- Los fundamentos matematicos mencionados ("Discrepancy Calculus", "Topological Knowledge Distillation") no estan documentados con detalle verificable en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Teacher: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Web del desarrollador: https://convergentintel.com
- Modelo relacionado (Instruct teacher + legal SFT GGUF): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
