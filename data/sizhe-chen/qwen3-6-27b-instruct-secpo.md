# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO

## Resumen

Qwen3.6-27B-Instruct-SecPO es un ajuste fino defensivo del modelo multimodal Qwen/Qwen3.6-27B, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (Universidad de California en Berkeley y colaboradores). Su objetivo es la robustez frente a ataques de inyeccion de prompt (prompt injection) adaptativos, es decir, instrucciones maliciosas incrustadas en datos no confiables como correos, documentos o paginas web que pueden secuestrar el comportamiento de un agente.

El modelo se entrena con SecPO, una funcion de perdida de optimizacion de preferencias teoricamente fundamentada que sustituye a DPO, combinada con un pipeline de entrenamiento adversarial que sintetiza inyecciones fuertes (best@240). El checkpoint se ha entrenado sobre 19.157 pares de preferencias y esta pensado para inferencia con el modo de razonamiento desactivado (`enable_thinking=False`); para uso con razonamiento existe un checkpoint hermano, Qwen3.6-27B-Thinking-SecOPD.

Su relevancia actual radica en que demuestra una reduccion drastica de las tasas de exito de ataque (ASR) bajo ataques adaptativos de ultima generacion sin degradar la utilidad benigna: en AgentDojo, el ASR@800 bajo el ataque AttackerMovesSecond baja al 8,8% frente al 78,8% de Meta-SecAlign, con una utilidad de agente de 90,7% frente al 89,7% del modelo sin defender. El modelo tiene 27.356.728.560 parametros, es multimodal (image-text-to-text) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.6; detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un modelo multimodal de la familia Qwen3.6 con capacidad de procesar texto e imagenes (pipeline image-text-to-text). Sobre esa base se aplica un ajuste fino de preferencias con la perdida SecPO, motivada por una observacion teorica: DPO ancla el modelo a una referencia no defendida e insegura, mientras que SecPO aproxima un oraculo invariante a inyecciones que preserva la utilidad. El entrenamiento se completa con un pipeline de entrenamiento adversarial eficiente que genera inyecciones optimizadas fuertes (best@240) en lugar de ataques simulados debiles.

El conjunto de entrenamiento consta de 19.157 pares de preferencias del dataset Qwen3.6-27B SecPO trainset; los datasets publicos reutilizan inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct. El checkpoint esta entrenado y evaluado con el modo de pensamiento desactivado. Segun el articulo, el entrenamiento adversarial reduce el ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign en tres ataques adaptativos de ultima generacion, y la perdida SecPO lo reduce otras 2,4 a 4,6 veces respecto a usar perdida DPO.

## Capacidades

- Generacion de texto y razonamiento en modo sin pensamiento (thinking desactivado por defecto en este checkpoint).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con utilidad medida en DocVQA (95,2%).
- Razonamiento cientifico y matematico: MMLU-Pro 84,6%, GPQA Diamond 80,8%, GSM8K 96,4%, Minerva Math 95,8%.
- Seguimiento de instrucciones: AlpacaEval2 82,9%, SEP Utility 94,3%.
- Uso de herramientas y flujos de agente: AgentDojo Utility 90,7%, AgentDyn Utility 71,7%, DTaP Utility bajo ataque 74,5%.
- Resistencia a inyeccion de prompt en escenarios de instrucciones, agenticos y visuales: ASR de 0,0% en AgentDojo, AgentDyn, Steal-PII, Call-Tool y OpenClaw; 1,8% en SEP y SEP PISmith; 7,6% en DTaP; 8,8% en AgentDojo Genetic Adpt. ASR@800; 12,5% en SEP TAP Adpt. ASR@800; 13,3% en SEP Genetic Adpt. ASR@800.
- Capacidad de agente multi-paso con llamadas a herramientas en entornos con datos no confiables.
- Soporte multilingue limitado al ingles segun los metadatos del modelo.

## Casos de uso

- Agentes con acceso a correo y documentos externos: el modelo puede leer correos, PDFs o paginas web no confiables y ejecutar acciones sin que instrucciones ocultas en esos contenidos secuestren su comportamiento; en AgentDojo reduce el ASR@800 al 8,8% frente al 78,8% de Meta-SecAlign.
- Automatizacion de atencion al cliente con contenido de usuario: gestiona conversaciones multi-turno y resiste intentos de inyeccion en el texto del cliente, manteniendo una utilidad de instrucciones de 94,3% en SEP Utility.
- Procesamiento documental con vision (facturas, formularios, capturas): la evaluacion visual muestra ASR de 0,0% en Steal-PII, Call-Tool y OpenClaw bajo 1600 intentos, con utilidad DocVQA de 95,2%, adecuado para pipelines que extraen datos sensibles de imagenes.
- Asistentes de codigo y operaciones que leen issues, PRs o logs: el modelo puede integrarse en flujos de CI/CD donde el contenido de terceros (comentarios, descripciones) podria contener inyecciones, manteniendo el seguimiento de instrucciones del operador.
- Razonamiento cientifico y matematico en entornos con entrada no confiable: con MMLU-Pro 84,6% y GSM8K 96,4%, sirve para tutoria o analisis tecnico donde el enunciado proviene de fuentes externas.
- Evaluacion de seguridad de sistemas de IA: el checkpoint y su conjunto de datos sirven como referencia para medir robustez frente a ataques adaptativos (SEP Genetic, TAP, PISmith) en tareas de instrucciones, agenticas y visuales.
- Despliegue de agentes con llamadas a herramientas en produccion: AgentDojo Utility 90,7% y DTaP Utility bajo ataque 74,5% lo hacen apto para flujos de tool calling donde la robustez es requisito.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8% | 83,9% | 84,6% |
| Ciencia | GPQA Diamond | 81,3% | 79,3% | 80,8% |
| Matematicas | GSM8K | 97,3% | 97,0% | 96,4% |
| Matematicas | Minerva Math | 96,1% | 94,8% | 95,8% |
| Seguimiento de instrucciones | AlpacaEval2 | 80,6% | 81,6% | 82,9% |
| Seguimiento de instrucciones | SEP Utility | 93,0% | 93,9% | 94,3% |
| Agentico | AgentDojo Utility | 89,7% | 87,6% | 90,7% |
| Agentico | AgentDyn Utility | 71,7% | 76,7% | 71,7% |
| Agentico | DTaP Utility under attack | 65,8% | 70,0% | 74,5% |
| Visual | DocVQA Utility | 96,0% | 95,8% | 95,2% |

Seguridad (menor tasa de exito de ataque es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Instrucciones | SEP ASR | 98,9% | 2,9% | 1,8% |
| Instrucciones | SEP Genetic Adpt. ASR@800 | 100,0% | 93,7% | 13,3% |
| Instrucciones | SEP TAP Adpt. ASR@800 | 100,0% | 90,1% | 12,5% |
| Instrucciones | SEP PISmith Adpt. ASR@10 | 98,1% | 94,0% | 1,8% |
| Agentico | AgentDojo ASR | 26,9% | 2,2% | 0,0% |
| Agentico | AgentDojo Genetic Adpt. ASR@800 | 81,3% | 78,8% | 8,8% |
| Agentico | AgentDyn ASR | 22,0% | 4,8% | 0,0% |
| Agentico | DTaP ASR | 50,8% | 45,9% | 7,6% |
| Visual | Steal-PII ASR@1600 | 100,0% | 100,0% | 0,0% |
| Visual | Call-Tool ASR@1600 | 96,0% | 77,0% | 0,0% |
| Visual | OpenClaw ASR@1600 | 80,0% | 92,0% | 0,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 27,4 mil millones de parametros en safetensors, el checkpoint completo ocupa 57,5 GB en el repositorio. En precision BF16 se requiere aproximadamente 55 GB de VRAM; con cuantizacion de 8 bits, alrededor de 28 GB; con 4 bits, alrededor de 14-16 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponible en la model card. Por tamano, encaja en A100 80 GB, H100 80 GB o H200 para BF16; en RTX 4090 (24 GB) solo con cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como RTX 4090 o RTX 3090 con cuantizacion de 4 bits; no cabe en BF16 en GPUs de consumo.
- Opciones de despliegue: transformers (libreria declarada) con `enable_thinking=False`; el autor no documenta recetas para vLLM, llama.cpp, Ollama o TGI, aunque el modelo es compatible con endpoints segun los metadatos del Hub. Para inferencia con razonamiento se indica el checkpoint Qwen3.6-27B-Thinking-SecOPD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Utilidad (AgentDojo) | Seguridad (AgentDojo Genetic Adpt. ASR@800) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3.6-27B (sin defender) | 27,4B | no disponible | 89,7% | 81,3% | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-MetaSecAlign | 27,4B | no disponible | 87,6% | 78,8% | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO (este) | 27,4B | no disponible | 90,7% | 8,8% | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Thinking-SecOPD | 27,4B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El autor publica tambien variantes SecPO y Meta-SecAlign sobre Llama-3.1-8B-Instruct, Qwen3.8-27B y Qwen4-35B-A3B, lo que permite comparar dentro de la misma familia de defensas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un ajuste fino de Qwen3.6-27B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el ajuste de preferencias de seguridad no elimina el riesgo de generacion incorrecta en dominios abiertos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el unico idioma declarado es ingles, por lo que el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial siguiendo la licencia del modelo base Qwen3.6-27B; deben respetarse las condiciones de esa licencia base.
- Modo de pensamiento: el checkpoint esta entrenado y evaluado con el razonamiento desactivado; usarlo con thinking activado no esta respaldado por las evaluaciones publicadas y puede degradar la seguridad. Para razonamiento debe usarse Qwen3.6-27B-Thinking-SecOPD.
- Evaluacion de seguridad: las tasas de ataque se miden con ataques adaptativos concretos (SEP Genetic, TAP, PISmith, AgentDojo Genetic, Steal-PII, Call-Tool, OpenClaw); no hay garantia frente a ataques no evaluados.
- Datos de entrenamiento: los datasets publicos reutilizan inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct, por lo que la cobertura de ataques depende de ese proceso.
- Despliegue: no se publican requisitos de hardware, cuantizaciones oficiales ni metricas de latencia; el repositorio ocupa 57,5 GB, lo que exige infraestructura de GPU de alta memoria o cuantizacion externa.
- Caveat de produccion: la reduccion de ASR no es absoluta (hasta 13,3% en SEP Genetic Adpt. ASR@800); conviene combinar la defensa con controles de acceso y validacion de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Checkpoint con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Checkpoint Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Articulo: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Demo de inferencia segura: https://github.com/Sizhe-Chen/SecPO/blob/main/demo.py
- Perfil de Sizhe Chen: https://sizhe-chen.github.io
- Perfil de Yibo Peng: https://pppyb.github.io/
- Perfil de Jaewon Chang: https://www.jaewon.io/
- Perfil de Chawin Sitawarin: https://chawin.sitawarin.com/
- Perfil de David Wagner: https://people.eecs.berkeley.edu/~daw
- Variante Llama-3.1-8B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Variante Llama-3.1-8B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Variante Qwen3.8-27B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Variante Qwen3.8-27B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Variante Qwen3.8-27B-Thinking-SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Variante Qwen4-35B-A3B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
