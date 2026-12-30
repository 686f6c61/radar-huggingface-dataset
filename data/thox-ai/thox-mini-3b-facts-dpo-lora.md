# Thox-ai/thox-mini-3b-facts-dpo-lora

## Resumen

`Thox-ai/thox-mini-3b-facts-dpo-lora` es un adaptador LoRA de PEFT (rango 64, alpha 128) entrenado por THOX mediante DPO (Direct Preference Optimization) sobre datos de preferencias de hechos corporativos de la empresa. Se monta sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.200 millones de parametros con 128.000 tokens de contexto, y su objetivo declarado es mejorar la fidelidad factual del modelo en dominios de producto y empresa.

El adaptador es relevante como caso de estudio tecnico por su estado: la propia model card lo marca como "not-for-release" y documenta que falla los dos gates de factualidad de THOX (suite de producto y suite de empresa), con respuestas fabricadas en 2 de 12 y 3 de 13 prompts respectivamente. Segun la nota de visibilidad del repositorio (2026-12-23), el repositorio es publico en Hugging Face Hub, aunque el texto original describia un estado interno no publicado.

El repositorio ocupa 0,8 GB y contiene solo pesos de adaptador en safetensors, no pesos completos, por lo que su uso requiere descargar el modelo base bajo la licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Llama-3.2-3B-Instruct, transformer decoder-only |
| Parametros totales | 3.200 millones en el modelo base; tamano del adaptador no disponible (rank 64, alpha 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | No disponible en la model card (el base admite las cuantizaciones compatibles con Llama 3.2) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (pesos del adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion por grupos (GQA), capas de normalizacion RMSNorm y embeddings rotatorios (RoPE). El adaptador LoRA tiene rango 64 y alpha 128, y se entrena con DPO sobre un conjunto de datos de preferencias de hechos de la empresa THOX, segun indica la model card.

No se publican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, la tasa de aprendizaje, el numero de pasos ni si hubo fases previas de SFT. La model card unicamente documenta el procedimiento (DPO) y la configuracion del adaptador (LoRA r64/alpha 128). No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del base Llama-3.2-3B-Instruct.
- Razonamiento y respuesta a preguntas de proposito general.
- Generacion de codigo basica, limitada por el tamano de 3.200 millones de parametros del base.
- Soporte de tool calling / function calling: no documentado en la model card; el base Llama-3.2-3B-Instruct lo soporta, pero no se verifica en el adaptador.
- Razonamiento multi-paso y uso como agente: no documentado para este adaptador.
- Capacidad multilingue: solo ingles declarado en los metadatos del repositorio.
- Capacidad especial: ajuste de preferencias orientado a factualidad corporativa (DPO), aunque los gates documentados indican que el objetivo no se cumple.
- Modo think: no aplica; el modelo base y el adaptador no exponen etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre DPO y factualidad: el adaptador sirve como ejemplo documentado de un ajuste DPO que no supera los umbrales de evaluacion, util para estudiar como fallan los adaptadores de hechos corporativos y disenar mejores datos de preferencias.
- Analisis de pipelines PEFT: permite reproducir el flujo estandar de carga con `PeftModel.from_pretrained` sobre Llama-3.2-3B-Instruct para validar integraciones de adaptadores en infraestructura de entrenamiento o evaluacion.
- Evaluacion de gates de factualidad: los ficheros `thox_factuality_gate.json` y `thox_gate_company.json` del repositorio pueden reutilizarse como plantilla para construir suites de evaluacion de alucinaciones en dominios corporativos.
- Prototipos conversacionales en ingles en entornos de baja VRAM: el base de 3B cabe en GPUs de consumo y permite experimentar con chat en ingles antes de escalar a modelos mayores.
- Comparativa de adaptadores LoRA: util como baseline negativo al comparar tecnicas de ajuste de preferencias sobre el mismo modelo base para tareas de QA factual.
- Docencia y formacion tecnica: ejemplo real de una model card que documenta un fallo de calidad y su estado "not-for-release", apropiado para ensenar gobernanza de modelos y control de calidad antes de publicar.

No obstante, la model card advierte explicitamente que el adaptador no debe desplegarse por ser "known-bad on company facts".

## Benchmarks y rendimiento

La model card publica resultados medidos en dos gates de factualidad de THOX. Cada fichero almacena respuestas y puntuaciones por prompt; la media, el umbral y el veredicto son los valores guardados en el fichero.

| Fichero del gate | Suite | Prompts | Puntuacion media | Umbral | Prompts con respuesta fabricada | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 2.296 | 3.0 | 2 | FAIL |
| `thox_gate_company.json` | company | 13 | 3.846 | 3.0 | 3 | FAIL |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base (3.200 millones de parametros): aproximadamente 6,5 GB en FP16 en GPU; unos 4 GB en cuantizacion 8 bits y alrededor de 2,5 GB en cuantizacion 4 bits, cifras tipicas para este tamano y no publicadas oficialmente en la model card.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; A100, H100, L40S o RTX 4090 sobran para este tamano. El adaptador anade una sobrecarga minima sobre el base.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) en FP16; en GPUs de 8 GB es necesaria cuantizacion.
- Opciones de despliegue: carga mediante `transformers` + `peft` (flujo documentado en la model card). Como adaptador sobre Llama-3.2-3B-Instruct, podria fusionarse y servirse con vLLM, TGI o llama.cpp/Ollama tras convertir a GGUF, aunque la model card no documenta estos flujos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El repositorio es de 0,8 GB y solo contiene el adaptador, por lo que la descarga del base es obligatoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Thox-ai/thox-mini-3b-facts-dpo-lora | 3,2B (base) + adaptador LoRA | 128.000 tokens | Ingles | Llama 3.2 Community | Publico en HF (estado original "not-for-release") | Falla los gates de factualidad THOX |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Multilingue (ingles como principal) | Llama 3.2 Community | Publico en HF | Modelo base sin ajuste DPO de hechos corporativos |
| Modelos de 3B con ajuste DPO publico | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de alternativas documentadas en la informacion proporcionada |

La comparativa se limita al modelo base por falta de referencias similares en la informacion disponible.

## Limitaciones y advertencias

- Estado explicito "not for release": la model card indica "internal only" y "known-bad on company facts: do not deploy".
- Fallo documentado en los dos gates de factualidad: puntuacion media 2.296 sobre 3.0 en la suite de producto y 3.846 sobre 3.0 en la suite de empresa, con 2 y 3 respuestas fabricadas respectivamente.
- Riesgo de alucinacion en hechos corporativos: los gates registran respuestas fabricadas, lo que desaconseja su uso en atencion al cliente o documentacion de producto sin verificacion humana.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado y se desaconseja su uso fuera del ingles.
- Licencia: Llama 3.2 Community License, con las restricciones de uso comercial y atribucion de "Built with Llama" que impone; requiere aceptar los terminos del modelo base.
- Dependencia del modelo base: no se pueden usar los pesos del adaptador sin descargar `meta-llama/Llama-3.2-3B-Instruct` y aceptar su licencia.
- Caveat de visibilidad: la nota del 23 de diciembre de 2026 indica que el repositorio es publico en Hugging Face Hub pese a que el texto original lo describia como interno; los limites de uso y terminos de licencia siguen aplicando.
- No hay datos sobre sesgos, evaluaciones de seguridad ni rendimiento en contextos largos para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-mini-3b-facts-dpo-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2 Community License: https://www.llama.com/llama3_2/license/
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
