# Thinking-Space/FullData-OPD-IF-R1-Distill-1.5B

## Resumen

FullData-OPD-IF-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros (aproximadamente 1,78 B) desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (On-Policy Distillation, OPD) a partir del profesor UltraData-IF-1.5B sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B. El objetivo es mejorar el seguimiento de instrucciones multi-turno y multilinguee en un modelo pequeno de la familia Qwen2, manteniendo la capacidad de razonamiento heredada de la destilacion original de DeepSeek-R1.

El modelo se entrena con el subconjunto completo de instrucciones multi-turno (multi-turn instruction-following) del dataset openbmb/UltraData-SFT-2605, exportado en el paso 300, y se asocia al articulo arXiv:2609.04172 ("Rethinking On-Policy Distillation of Large Language Models II: One Training Example"). Es relevante porque demuestra que la destilacion on-policy con datos de instrucciones puede superar al propio profesor en algunos benchmarks de seguimiento de instrucciones (Multi-IF) con un modelo de solo 1,5 B de parametros, lo que lo hace apto para despliegue en hardware de consumo.

La licencia es MIT, los idiomas declarados son ingles y chino, y el formato de pesos es safetensors dentro de la libreria transformers. El repositorio ocupa 3,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 1.777.088.000 (aproximadamente 1,78 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; el entrenamiento usa max prompt 4.096 y max response 7.680 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors; compatible con cuantizacion estandar de transformers/llama.cpp no confirmada) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Profesor | Thinking-Space/UltraData-IF-1.5B |
| Dataset de entrenamiento | openbmb/UltraData-SFT-2605 (subconjunto multi-turn IF, paso 300) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 1.777.088.000 parametros, inicializado desde DeepSeek-R1-Distill-Qwen-1.5B. Sobre esa base se aplica destilacion on-policy (metodo sampled-token) usando como profesor UltraData-IF-1.5B. El entrenamiento emplea el subconjunto completo de instrucciones multi-turno de openbmb/UltraData-SFT-2605 (exportado en el paso 300), con 300 pasos, 64 rollouts por paso, AdamW con tasa de aprendizaje 1e-6, y limites de 4.096 tokens de prompt y 7.680 tokens de respuesta.

La innovacion principal es el uso de destilacion on-policy con datos completos de instrucciones multi-turno sobre un modelo pequeno, lo que permite que el estudiante iguale o supere al profesor en algunos benchmarks de seguimiento de instrucciones (Multi-IF) pese a su tamano reducido. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases adicionales, ni la composicion exacta del dataset mas alla de su origen.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, con enfasis en escenarios multi-turno.
- Razonamiento: hereda la capacidad de razonamiento del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think.
- Seguimiento de instrucciones complejas y restricciones explicitas (evaluado en IFBench y Multi-IF).
- Capacidad multilingue limitada a ingles y chino (8 idiomas en la evaluacion Multi-IF, segun la tabla, pero los idiomas declarados son en y zh).
- Soporte de chat mediante `apply_chat_template` de transformers.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales multi-turno en ingles o chino: el modelo esta entrenado especificamente con datos multi-turno de instrucciones y obtiene 40,01 en Multi-IF (media de 3 turnos), lo que lo hace adecuado para dialogos con varias interacciones y restricciones acumuladas.
- Generacion de respuestas con formato estricto: su mejora en IFBench (prompt-level strict de 10,33 a 13,67) permite usarlo en tareas donde se exige cumplir restricciones de formato o contenido, como generacion de plantillas o respuestas estructuradas.
- Razonamiento ligero en entornos con recursos limitados: con 1,78 B de parametros y pesos safetensors de 3,6 GB, puede ejecutarse en GPU de consumo para tareas de razonamiento basico y explicaciones paso a paso.
- Prototipado rapido de pipelines de instrucciones: al ser un modelo pequeno con licencia MIT, es util para validar prompts y flujos de instrucciones antes de escalar a modelos mayores.
- Educacion y demostraciones de destilacion: sirve como ejemplo reproducible de destilacion on-policy con el articulo arXiv:2609.04172 y el repositorio One-Shot-OPD.
- Evaluacion de tecnicas de alineacion: su comparativa frente al profesor y al estudiante base lo convierte en una referencia para estudiar el efecto de la OPD en modelos pequenos.
- Despliegue en entornos con privacidad de datos: al poder ejecutarse localmente en hardware modesto, es apto para aplicaciones donde los datos no deben salir del entorno.

## Benchmarks y rendimiento

| Benchmark | Estudiante base | FullData-OPD-IF-R1-Distill-1.5B | Profesor (UltraData-IF-1.5B) |
|---|---:|---:|---:|
| Multi-IF (8 idiomas, ultimo turno) | 20,84 | 29,40 | 28,58 |
| Multi-IF (8 idiomas, media de 3 turnos) | 28,56 | 40,01 | 40,39 |
| IFBench (prompt-level strict) | 10,33 | 13,67 | 17,00 |
| IFBench (prompt-level loose) | 15,00 | 19,00 | 22,00 |
| IFBench (instruction-level strict) | 12,79 | 15,99 | 18,90 |
| IFBench (instruction-level loose) | 19,19 | 22,09 | 24,71 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 7,1 GB solo para pesos; en bf16/fp16: aproximadamente 3,6 GB; en cuantizacion de 8 bits: aproximadamente 1,8 GB; en 4 bits: aproximadamente 0,9 GB (estimaciones basadas en el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090) o GPU de datacenter como A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en bf16 y en tarjetas con 2 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FullData-OPD-IF-R1-Distill-1.5B | 1,78 B | No disponible (entrenamiento con prompt 4.096 / respuesta 7.680) | Multi-IF 3-turn mean 40,01; IFBench strict 13,67 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78 B | No disponible | Multi-IF 3-turn mean 28,56; IFBench strict 10,33 | MIT (segun el modelo base) | Hugging Face |
| UltraData-IF-1.5B (profesor) | 1,5 B (segun nombre) | No disponible | Multi-IF 3-turn mean 40,39; IFBench strict 17,00 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse con datos en ingles y chino, puede presentar sesgos culturales y linguisticos de esos corpus.
- Riesgo de alucinacion: como todo modelo de 1,78 B, la probabilidad de alucinacion es mayor que en modelos de mayor tamano; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto o idioma: el contexto maximo no se declara explicitamente; el entrenamiento usa 4.096 tokens de prompt y 7.680 de respuesta. Los idiomas declarados son solo en y zh, aunque la evaluacion Multi-IF cubre 8 idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, el modelo base y el profesor pueden tener condiciones adicionales que deben verificarse.
- Caveats para produccion: el modelo tiene solo 167 descargas y 0 likes en el momento de la informacion, por lo que su validacion en produccion es limitada; no se documenta soporte de tool calling ni de agentes; la cuantizacion y el despliegue en motores como vLLM o llama.cpp no estan confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-IF-R1-Distill-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/Thinking-Space/UltraData-IF-1.5B
- Dataset: https://huggingface.co/datasets/openbmb/UltraData-SFT-2605
- Articulo: https://arxiv.org/abs/2609.04172
- PDF del articulo: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- HF Paper: https://huggingface.co/papers/2609.04172
- Coleccion: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
