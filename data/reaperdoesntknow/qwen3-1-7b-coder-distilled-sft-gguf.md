# reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF

## Resumen

Qwen3-1.7B-Coder-Distilled-SFT-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-1.7B-Coder-Distilled-SFT, desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se trata de un modelo de 1.700 millones de parametros derivado de Qwen/Qwen3-1.7B mediante un proceso de destilacion en dos etapas: primero destilacion de conocimiento desde el teacher Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM con cadena de pensamiento, y despues un ajuste supervisado (SFT) sobre aproximadamente 54.607 pares de inferencia logica.

El modelo esta orientado a razonamiento estructurado, matematicas, fisica, logica proposicional y generacion de codigo en entornos con recursos limitados (edge, movil, escritorio). Su relevancia actual radica en que ofrece capacidades de razonamiento por pasos en un paquete de aproximadamente 1,2 GB en cuantizacion Q4_K_M, lo que permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o LM Studio. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (~2,03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen/Qwen3-1.7B. El entrenamiento se realizo en dos etapas segun la model card del autor. La primera etapa consistio en destilacion desde el teacher Qwen3-Coder-30B-A3B-Instruct sobre 6.122 muestras STEM con cadena de pensamiento (CoT), empleando entropia cruzada ponderada por prueba (2,5x a 1,5x en tokens de derivacion) junto con divergencia KL a temperatura T=2.0. El objetivo de esta etapa es transferir patrones de descomposicion estructurada (logica secuencial, seguimiento de estado, razonamiento composicional) a traves del paisaje softmax del teacher.

La segunda etapa aplico un ajuste supervisado sobre el dataset KonstantinDob/logic_inference_dataset, con aproximadamente 54.607 pares de logica proposicional en formato LOGICINFERENCEe, basado en el paper LogicInference de Santiago Ontanon (Google Research). El modelo aprende a realizar la inferencia primero y despues extraer la conclusion. La model card menciona fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation) documentados en la ficha del modelo fuente, aunque no se aportan detalles cuantitativos verificables de los mismos.

## Capacidades

- Generacion de texto y razonamiento estructurado por pasos (chain-of-thought).
- Razonamiento matematico y fisico con derivaciones detalladas.
- Inferencia logica proposicional en formato LOGICINFERENCEe: el modelo infiere primero y concluye despues.
- Generacion y comprension de codigo, heredada de la destilacion desde el teacher Coder (aunque el autor advierte que no es un generador de codigo).
- Seguimiento de instrucciones mediante el formato `### Instruction:` / `### Response:`.
- Soporte conversacional y modo de razonamiento con etiquetas think, segun los tags del modelo (reasoning, chain-of-thought).
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- **Asistente de logica proposicional en local**: el modelo puede resolver silogismos y argumentos formales (por ejemplo, "Si llueve, el suelo se moja. Llueve. Que se concluye?") ejecutandose en un portatil con Q4_K_M (~1,2 GB). Es adecuado porque fue ajustado especificamente sobre pares de inferencia logica.
- **Tutoria STEM en dispositivos de bajos recursos**: para explicar derivaciones de fisica o matematicas paso a paso en un movil o Raspberry Pi mediante llama.cpp, gracias a que el paquete Q4_K_M cabe en memoria muy limitada.
- **Generacion asistida de codigo en IDE con restricciones de VRAM**: el modelo puede completar fragmentos y explicar logica de programacion en equipos sin GPU dedicada, usando el formato de prompt de la etapa 1 (derivacion STEM).
- **Filtrado y validacion de argumentos en pipelines de datos**: para clasificar o reescribir argumentos logicos en un corpus antes de pasarlos a un modelo mayor, reduciendo coste de inferencia.
- **Prototipado de agentes de razonamiento en edge**: como nucleo de un sistema que descompone problemas en pasos antes de invocar herramientas externas, aprovechando su cadena de pensamiento y su tamano reducido.
- **Educacion y evaluacion automatica de ejercicios de logica**: el modelo puede generar soluciones razonadas para comparar con respuestas de estudiantes en plataformas de ensenanza, con verificacion humana posterior.
- **Integracion en LM Studio u Ollama para pruebas rapidas**: permite a desarrolladores evaluar capacidades de razonamiento estructurado sin infraestructura GPU, descargando el GGUF y cargandolo directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en Q4_K_M, 1,4 GB en Q5_K_M, 2,1 GB en Q8_0 y 3,8 GB en F16 (tamanos de archivo indicados en la model card; la VRAM real depende del contexto y del runtime).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente, y en CPU se puede ejecutar en equipos de escritorio y moviles.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (CLI y Python via llama_cpp), Ollama (creando un Modelfile), LM Studio, y cualquier runtime compatible con GGUF. Los tags incluyen `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda Q5_K_M para escritorio y Q4_K_M para movil/edge por ser el mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Coder-Distilled-SFT-GGUF | ~2,03B | no disponible | Razonamiento STEM y logica (destilado) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | ~2,03B | no disponible | Modelo generalista | Apache 2.0 | Pesos completos y GGUF |
| Qwen3-1.7B-Coder-Distilled-SFT | ~2,03B | no disponible | Version sin cuantizar del mismo modelo | Apache 2.0 | Pesos completos |
| Qwen3-1.7B-Coder-Distilled | ~2,03B | no disponible | Solo etapa 1 (destilacion Coder) | Apache 2.0 | Pesos completos |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de benchmarks ni de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 1,7B parametros: el propio autor advierte de "limites duros de capacidad" para razonamiento estructurado; inferencias complejas con muchos cuantificadores pueden exceder su capacidad.
- No es un generador de codigo pese al teacher Coder, ni un verificador formal de pruebas; hay que verificar siempre las salidas criticas.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en derivaciones largas o contextos ambiguos.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se documenta longitud de contexto soportada; la model card usa `n_ctx=1024` en el ejemplo de Python, lo que sugiere contextos cortos en la practica.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base Qwen3-1.7B y del teacher Qwen3-Coder-30B-A3B-Instruct.
- La model card incluye afirmaciones sobre fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation) sin datos verificables en la informacion disponible; deben tratarse con cautela.
- El formato de prompt es sensible: usa `### Instruction:` / `### Response:` para la etapa 2 y un formato de derivacion distinto para la etapa 1.

## Enlaces

- Modelo GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT-GGUF
- Modelo fuente (full precision): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Modelo etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled
- Modelo relacionado (Instruct teacher + legal SFT GGUF): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Teacher: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset de inferencia logica: https://huggingface.co/datasets/KonstantinDob/logic_inference_dataset
- Paper LogicInference: https://openreview.net/pdf?id=HAGeIS_Lcg9
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
