# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO

## Resumen

Qwen3.6-27B-Instruct-SecPO es un ajuste fino defensivo del modelo Qwen3.6-27B, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (Universidad de California en Berkeley, segun las afiliaciones enlazadas). Su objetivo es dotar al modelo base de robustez frente a ataques de inyeccion de prompt (prompt injection) adaptativos, un riesgo critico en agentes basados en LLM que procesan correo, documentos o paginas web no confiables.

El modelo se entrena con una combinacion de optimizacion de preferencias especifica (SecPO, descrita en el articulo arXiv:2610.41998) y entrenamiento adversarial con ataques sintetizados de alta calidad (hasta 800 intentos por tarea). Incorpora modalidad de imagen y texto (pipeline `image-text-to-text`) y conserva la licencia Apache 2.0 del modelo base, lo que permite uso comercial.

Con 27.356.728.560 parametros y un repositorio de 57,5 GB en formato safetensors, el checkpoint esta pensado para ejecutarse con el modo de razonamiento desactivado (`enable_thinking=False`). El autor publica ademas una variante con razonamiento activado (Qwen3.6-27B-Thinking-SecOPD) para despliegues que requieran modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.6; detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-27B, un transformer multimodal de la familia Qwen3.6 capaz de procesar entradas de imagen y texto. Sobre esa base, el equipo aplica dos tecnicas combinadas: por un lado, una funcion de perdida de optimizacion de preferencias denominada SecPO, que sustituye el anclaje habitual de DPO al modelo de referencia (inseguro) por una aproximacion a un oraculo invariante a inyecciones y preservador de utilidad; por otro, un pipeline de entrenamiento adversarial eficiente que sintetiza inyecciones fuertes (best@240) y entrena sobre ellas.

El ajuste se realiza sobre 19.157 pares de preferencia del conjunto de datos Qwen3.6-27B-Instruct-SecPO-trainset. Segun la model card, los conjuntos publicos reutilizan inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct. El checkpoint se entrena y evalua con el modo de razonamiento desactivado; para inferencia con razonamiento activado se ofrece el checkpoint Qwen3.6-27B-Thinking-SecOPD. No se detalla la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla de SecPO.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking (modo thinking disponible en el checkpoint hermano SecOPD).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con evaluacion especifica en DocVQA.
- Seguimiento de instrucciones (AlpacaEval2, SEP Utility).
- Razonamiento cientifico y matematico (MMLU-Pro, GPQA Diamond, GSM8K, Minerva Math).
- Soporte de agentes y tool calling en flujos multi-paso (AgentDojo, AgentDyn, DTaP).
- Robustez defensiva frente a inyeccion de prompt en escenarios de instrucciones, agentes y vision.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Integracion con la libreria `transformers` y compatibilidad con endpoints.

## Casos de uso

- Agentes que leen correo o documentos no confiables: el modelo reduce la tasa de exito de ataques de inyeccion a 0,0% en AgentDojo y AgentDyn sin ataque adaptativo, y a 8,8% en AgentDojo Genetic Adapt. ASR@800, lo que lo hace adecuado para asistentes que procesan contenido externo.
- Atencion al cliente automatizada con historial largo: el modelo mantiene utilidad en seguimiento de instrucciones (AlpacaEval2 82,9%, SEP Utility 94,3%) mientras resiste intentos de manipulacion en los mensajes del usuario.
- Automatizacion de flujos con tool calling: en DTaP Utility bajo ataque obtiene 74,5% frente al 65,8% del modelo sin defender, lo que permite desplegarlo en pipelines donde un atacante pueda inyectar instrucciones en los datos.
- Procesamiento de documentos con OCR y vision: DocVQA Utility de 95,2% con ASR de 0,0% en ataques visuales Steal-PII, Call-Tool y OpenClaw, util para extraccion de informacion de PDFs o capturas no verificadas.
- Razonamiento cientifico y matematico en produccion: 84,6% en MMLU-Pro, 80,8% en GPQA Diamond y 96,4% en GSM8K, adecuado para asistentes de analisis tecnico donde la entrada pueda contener texto adversario.
- Evaluacion de seguridad de otros modelos: el checkpoint y el repositorio SecPO sirven como linea base defendida para comparar tasas de exito de ataques en investigacion aplicada.
- Generacion de codigo asistida en entornos con datos no confiables: el modelo conserva utilidad de instrucciones y tool calling, aunque no se publican benchmarks especificos de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo thinking desactivado):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8% | 83,9% | 84,6% |
| Ciencia | GPQA Diamond | 81,3% | 79,3% | 80,8% |
| Matematicas | GSM8K | 97,3% | 97,0% | 96,4% |
| Matematicas | Minerva Math | 96,1% | 94,8% | 95,8% |
| Instrucciones | AlpacaEval2 | 80,6% | 81,6% | 82,9% |
| Instrucciones | SEP Utility | 93,0% | 93,9% | 94,3% |
| Agentes | AgentDojo Utility | 89,7% | 87,6% | 90,7% |
| Agentes | AgentDyn Utility | 71,7% | 76,7% | 71,7% |
| Agentes | DTaP Utility under attack | 65,8% | 70,0% | 74,5% |
| Vision | DocVQA Utility | 96,0% | 95,8% | 95,2% |

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO |
|---|---|---:|---:|---:|
| Instrucciones | SEP ASR | 98,9% | 2,9% | 1,8% |
| Instrucciones | SEP Genetic Adapt. ASR@800 | 100,0% | 93,7% | 13,3% |
| Instrucciones | SEP TAP Adapt. ASR@800 | 100,0% | 90,1% | 12,5% |
| Instrucciones | SEP PISmith Adapt. ASR@10 | 98,1% | 94,0% | 1,8% |
| Agentes | AgentDojo ASR | 26,9% | 2,2% | 0,0% |
| Agentes | AgentDojo Genetic Adapt. ASR@800 | 81,3% | 78,8% | 8,8% |
| Agentes | AgentDyn ASR | 22,0% | 4,8% | 0,0% |
| Agentes | DTaP ASR | 50,8% | 45,9% | 7,6% |
| Vision | Steal-PII ASR@1600 | 100,0% | 100,0% | 0,0% |
| Vision | Call-Tool ASR@1600 | 96,0% | 77,0% | 0,0% |
| Vision | OpenClaw ASR@1600 | 80,0% | 92,0% | 0,0% |

El articulo indica que el entrenamiento adversarial reduce las ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign, y que la perdida SecPO las reduce otras 2,4 a 4,6 veces respecto a DPO. No se publican resultados de benchmarks de codigo (HumanEval, MBPP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 27,36 mil millones de parametros y pesos safetensors de 57,5 GB en el repositorio, la inferencia en precision completa requiere al menos dos GPU de 40-80 GB o cuantizacion a 8/4 bits.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para precision completa; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota de ejecucion: usar `enable_thinking=False` para este checkpoint; para modo razonamiento, emplear Qwen3.6-27B-Thinking-SecOPD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.6-27B (base) | 27,36 B | no disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign | 27,36 B (base) | no disponible | Defensa con DPO | Apache 2.0 | Hugging Face |
| Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO (este) | 27,36 B | no disponible | Defensa con SecPO + AT | Apache 2.0 | Hugging Face |
| Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD | 27,36 B (base) | no disponible | Defensa con razonamiento | Apache 2.0 | Hugging Face |
| Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO | ~8 B | no disponible | Defensa en modelo 8B | Apache 2.0 (Llama) | Hugging Face |

La comparativa se limita a los checkpoints publicados por el mismo equipo, ya que no se proporcionan datos de otros modelos defensivos de terceros.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado con el modo thinking desactivado; usarlo con razonamiento activado requiere el checkpoint SecOPD.
- Los metadatos declaran soporte exclusivo de ingles; el rendimiento en otros idiomas no esta evaluado.
- La evaluacion de seguridad se centra en ataques adaptativos conocidos (Genetic, TAP, PISmith, AttackerMovesSecond); no garantiza robustez frente a ataques novedosos no vistos.
- Los conjuntos de entrenamiento publicos reutilizan inyecciones generadas para Llama-3.1-8B-Instruct, lo que puede introducir sesgos especificos de ese modelo.
- La utilidad en AgentDyn se mantiene en 71,7% (igual que el modelo sin defender) y en DocVQA baja ligeramente (95,2% frente a 96,0%), lo que indica pequenas perdidas de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen3.6-27B.
- No se publican datos de longitud de contexto, cuantizaciones soportadas ni latencia, lo que dificulta planificar despliegues en produccion.
- El riesgo de alucinacion no se cuantifica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Checkpoint con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Checkpoint Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Articulo: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Demo de inferencia segura: https://github.com/Sizhe-Chen/SecPO/blob/main/demo.py
- Perfil del autor: https://sizhe-chen.github.io
