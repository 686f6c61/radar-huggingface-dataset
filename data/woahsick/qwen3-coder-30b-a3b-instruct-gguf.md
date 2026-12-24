# woahsick/Qwen3-Coder-30B-A3B-Instruct-GGUF

## Resumen

Qwen3-Coder-30B-A3B-Instruct-GGUF es una cuantizacion en formato GGUF del modelo Qwen3-Coder-30B-A3B-Instruct, publicada por el usuario woahsick a partir de los pesos originales de Alibaba Qwen. El modelo base es un transformer causal con arquitectura de mezcla de expertos (MoE) de 30.532.122.624 parametros totales y 3.3B activados por token, disenado especificamente para tareas de codigo y uso agentico.

La relevancia del modelo radica en su combinacion de eficiencia computacional (solo 3.3B parametros activos por token gracias al enrutado entre 128 expertos, con 8 activados) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1M mediante Yarn, lo que lo hace adecuado para comprension de repositorios completos y flujos de trabajo con herramientas.

El repositorio GGUF de woahsick (506.4 GB de tamano total, con variantes de cuantizacion via imatrix y tecnicas de Unsloth Dynamic 2.0) permite ejecutar el modelo en entornos locales con llama.cpp, Ollama y otros motores compatibles con GGUF, manteniendo las capacidades de tool calling, coding agentico y generacion de codigo del modelo original bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE (mixture of experts) |
| Parametros totales | 30.532.122.624 (30.5B) |
| Parametros activos | 3.3B |
| Longitud de contexto | 262.144 tokens nativo; extensible a 1M con Yarn |
| Tipos de cuantizacion | GGUF (dynamic quant via imatrix, Unsloth Dynamic 2.0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo original Qwen en safetensors) |

## Arquitectura y entrenamiento

Qwen3-Coder-30B-A3B-Instruct es un modelo de lenguaje causal basado en transformer con mezcla de expertos. Dispone de 48 capas, 32 cabezas de atencion para queries y 4 para key-value (GQA), 128 expertos totales con 8 activados por token. Esta configuracion reduce el coste de inferencia a los 3.3B parametros efectivos por paso manteniendo la capacidad representacional de 30.5B.

El entrenamiento combina pretraining y post-training, con un formato de function call disenado para integracion en plataformas de coding agentico como Qwen Code y CLINE. El modelo es solo Instruct en modo no-thinking: no genera bloques de etiquetas think en su salida y no requiere especificar `enable_thinking=False`. La model card de woahsick indica cuantizacion GGUF con imatrix y Unsloth Dynamic 2.0, y referencia los notebooks y guia de Unsloth para ejecucion y fine-tuning. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de codigo multi-lenguaje con foco en tareas agenticas (Agentic Coding).
- Coding agentico con soporte para plataformas como Qwen Code y CLINE.
- Agentic Browser-Use y autonomia en flujos de varios pasos.
- Tool calling / function calling con un formato de llamada disenado especificamente.
- Comprension de repositorios y contexto largo (hasta 262K de serie, 1M con Yarn).
- Capacidades conversacionales multilingues (idiomas no detallados en la ficha).
- Modo unicamente Instruct/no-thinking: no genera bloques de etiquetas think.

## Casos de uso

- Asistentes de coding agentico en IDE: el modelo gestiona llamadas a herramientas y edita codigo en flujos de varios pasos como los de CLIne o Qwen Code, aprovechando el formato de function call especializado.
- Revision de codigo automatica en PRs: la ventana de 262K permite cargar archivos o diff extensos y detectar problemas de seguridad y estilo en un solo paso.
- Comprension de repositorios completos: con extension a 1M tokens via Yarn, se le puede pasar la estructura y varios ficheros de un proyecto para consultas cross-file y navegacion del codigo.
- Generacion de tests y refactorizacion automatizada: se integra en pipelines CI/CD para generar pruebas unitarias o recomendar refactorizaciones con tool calling hacia el shell del proyecto.
- Agentes de automatizacion web y navegador: sus capacidades de Agentic Browser-Use permiten construir agentes que interactuan con paginas y completan tareas multi-paso.
- Asistencia de migracion de codigo: entendiendo APIs y convenciones de un repo, el modelo propone cambios para pasar de una libreria o version a otra.
- Prototipado local en estaciones de trabajo: la distribucion GGUF permite ejecutar el modelo en un portatil o PC con GPU de gama media a traves de llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original menciona suposiciones generales sobre rendimiento en Agentic Coding y Agentic Browser-Use, pero no se aportan cifras concretas (MMLU, HumanEval, SWE-Bench, etc.) en los datos proporcionados. Se recomienda consultar el blog de Qwen y el paper arXiv:2505.09388 para resultados detallados.

## Requisitos de hardware

- VRAM para inferencia: en cuantizacion Q4 (unos 17-19 GB) cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090, RTX 5090). En Q8 se situa alrededor de 32 GB, y en Q5/Q6 entre 22-28 GB; las cuantizaciones 2-bit/3-bit permiten ejecucion en GPUs de 12-16 GB con perdida de calidad.
- GPU recomendadas: H100, A100 (80 GB) para FP16/BF16 y despliegues de alto throughput; RTX 4090/5090 para Q4/Q5; RTX 4060 Ti 16 GB o similares para Q3/Q4 reducido.
- Cabe en GPU consumer: si, en modelos de 24 GB y superiores con Q4; en 16 GB con cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (safetensors original), TGI, LM Studio, text-generation-webui; el repo GGUF tambien es compatible con endpoints que aceptan este formato.
- Latencia y throughput: no disponibles para el modelo especifico en este repo; al ser MoE con 3.3B activos los costes de decoding son inferiores a un 30B denso.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (GGUF) | 30.5B / 3.3B | 262K, ext. 1M con Yarn | No disponible en esta ficha | Apache 2.0 | HF (woahsick GGUF; Qwen oficial safetensors) |
| Qwen3-Coder-480B-A35B-Instruct | 480B / 35B | no disponible en esta ficha | Superior segun la model card oficial | Apache 2.0 | HF (Qwen oficial) |
| DeepSeek-Coder-V2-Lite | 16B / 2.4B | 128K | no disponible en esta ficha | MIT (usos permisivos) | HF (deepseek-ai) |
| Codestral 25.01 | 22B (no MoE) | 256K | no disponible en esta ficha | Licencia Mistral (no Apache) | Mistral / HF |

## Limitaciones y advertencias

- El modelo original es solo no-thinking: no produce razonamiento explicito en etiquetas think; si el caso de uso requiere cadena de pensamiento, considerar otros modelos de la familia.
- No se han publicado datos detallados de sesgos ni de evaluacion multilingue en la informacion disponible.
- Riesgo de alucinacion inherente a LLMs de codigo, especialmente en APIs propietarias o librerias recientes.
- La ventana nativa es de 262K; la extension a 1M via Yarn puede degradar la calidad en tareas de retrieval de aguja en pajar.
- La licencia es Apache 2.0, pero conviene revisar terminos derivados de Unsloth Dynamic 2.0 y del propio Qwen official license link.
- El repositorio GGUF es un mirror cuantizado del proyecto original: la vigencia de los pesos y la fidelidad de la cuantizacion dependen del autor (woahsick); no es un repo oficial de Qwen.
- El tamano del repo (506.4 GB) es elevado por contener multitud de variantes GGUF; la descarga de un solo fichero Q4 es ligera comparada con el total.

## Enlaces

- [Hugging Face del repo GGUF](https://huggingface.co/woahsick/Qwen3-Coder-30B-A3B-Instruct-GGUF)
- [Modelo base oficial Qwen/Qwen3-Coder-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct)
- [Coleccion Qwen3 de Unsloth](https://huggingface.co/collections/unsloth/qwen3-680edabfb790c8c34a242f95)
- [Guia de Unsloth para Qwen3-Coder](https://docs.unsloth.ai/basics/qwen3-coder)
- [Unsloth Dynamic 2.0 GGUF](https://docs.unsloth.ai/basics/unsloth-dynamic-v2.0-gguf)
- [Notebooks de Unsloth](https://docs.unsloth.ai/get-started/unsloth-notebooks)
- [GitHub de Unsloth](https://github.com/unslothai/unsloth/)
- [Blog de Qwen3-Coder](https://qwenlm.github.io/blog/qwen3-coder/)
- [GitHub Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder)
- [Documentacion Qwen](https://qwen.readthedocs.io/en/latest/)
- [Paper arXiv:2505.09388](https://arxiv.org/abs/2505.09388)
- [Qwen Chat](https://chat.qwen.ai/)
