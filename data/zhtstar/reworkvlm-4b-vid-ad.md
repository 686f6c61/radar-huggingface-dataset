# zhtstar/ReworkVLM-4B-VID-AD

## Resumen

ReworkVLM-4B-VID-AD es un modelo vision-lenguaje especializado en inspeccion industrial, desarrollado por Haitao Zhang (autor de Hugging Face `zhtstar`) y presentado en el Industry Track de EMNLP 2026. Su tarea no es detectar defectos, sino proponer una accion correctiva ("rework") fundamentada en reglas a partir de una imagen de inspeccion y una instruccion en lenguaje natural: identificar la regla violada y sugerir la reparacion minima. Se construye como un fine-tuning supervisado (SFT) mas aprendizaje por refuerzo (RACO-GRPO) sobre el checkpoint instructivo Qwen3-VL-4B-Instruct, con 4.437.815.808 parametros y pesos en BF16.

El modelo se entrena exclusivamente sobre el subconjunto VID-AD-Correct del dataset ReworkVLM-Correct (27.600 registros de SFT y 6.276 de RL) y se evalua sobre 7.380 registros VQA reservados del mismo dominio. Es relevante para el ambito de la inspeccion visual automatizada porque combina percepcion visual con razonamiento normativo: no solo describe la anomalia, sino que la vincula a una regla concreta y emite una accion estructurada. El checkpoint publicado ya incorpora el adaptador LoRA del epoch RL seleccionado (`rl_epoch_0.80`) fusionado en los pesos base, por lo que no requiere adaptadores en inferencia.

La licencia es Apache 2.0, heredada del modelo base Qwen, y el repo pesa 8,9 GB. Es un modelo de nicho: 30 descargas y 0 likes en el momento de la consulta, sin datos de benchmarks publicos independientes mas alla de los reportados por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (familia Qwen3-VL), con torre visual y LLM decoder |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Qwen3-VL es multilingue, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Instruct, un transformer vision-lenguaje con torre visual y decoder de lenguaje. Sobre esa base se aplica un pipeline de dos fases: primero SFT con 27.600 registros del dataset VID-AD-Correct, y despues un ajuste por refuerzo con RACO-GRPO (una variante de GRPO con recompensa anclada a reglas, segun la nomenclatura del paper) sobre 6.276 registros. El adaptador LoRA resultante del epoch 0.80 se fusiona directamente en los pesos originales, de modo que el checkpoint distribuido es autonomo y no necesita cargar un adaptador aparte.

La innovacion tecnica central no esta en la arquitectura sino en la formulacion del problema: el entrenamiento se orienta a generar acciones correctivas estructuradas y fundamentadas en reglas, no solo descripciones de defectos. El repo incluye un `checkpoint.json` con hashes de los pesos de salida y de los pesos base de Qwen en la revision `d51ae9202e9e3c9c6a0063a67620285a2bd50e5c`, lo que permite verificar la procedencia. No se documentan el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla del conteo de registros.

## Capacidades

- Razonamiento visual sobre imagenes de inspeccion industrial: identifica la regla violada y sugiere la reparacion minima.
- Generacion de acciones correctivas estructuradas (salida con campos normal rule y corrective action, segun la metrica "structured action accuracy").
- Respuesta a preguntas de opcion multiple sobre anomalias logicas (VQA).
- Generacion abierta de texto explicativo sobre la correccion propuesta (evaluada con calidad 4.93/5).
- Conversacion multi-turno: la model card etiqueta el modelo como `conversational`, aunque no detalla el soporte de historial largo.
- Capacidades del modelo base Qwen3-VL-4B-Instruct (tool calling, agentes, OCR, etc.): no estan documentadas para este checkpoint en la informacion disponible.

## Casos de uso

- Inspeccion de linea de produccion: dado un frame de camara industrial, el modelo devuelve la regla incumplida y la accion de retrabajo, lo que permite al operario actuar sin consultar el manual de calidad.
- Asistencia al operario en planta: se integra en una interfaz donde el trabajador sube una foto del defecto y recibe una recomendacion de reparacion en lenguaje natural.
- Generacion de ordenes de retrabajo: la salida estructurada (accion + regla) puede mapearse a un ticket en el MES/ERP, reduciendo la transcripcion manual.
- Auditoria de calidad asistida: el modelo propone la correccion y el inspector la valida, lo que sirve como segunda opinion en lotes con alta tasa de anomalias logicas.
- Formacion de personal: se usa como tutor que explica, a partir de imagenes reales, que regla se ha violado y por que la reparacion propuesta es la minima necesaria.
- Control de calidad en fabricacion electronica o textil: cualquier dominio donde las anomalias sean "logicas" (piezas mal ensambladas, etiquetas incorrectas) y exista un reglamento formalizable.
- Preprocesado en pipelines de vision: el modelo puede enriquecer un detector clasico de defectos con la capa de razonamiento normativo que este no cubre.

## Benchmarks y rendimiento

Resultados reportados por los autores (paper Table 3) sobre el benchmark reservado VID-AD-Correct VQA (7.380 registros). No se dispone de comparaciones con otros modelos en la informacion proporcionada.

| Metrica | Resultado |
|---|---|
| Precision global en opcion multiple | 95,27 % |
| Precision en accion estructurada | 80,67 % |
| Tasa de exito de correccion | 80,38 % |
| Calidad global en respuesta abierta | 4,93 / 5 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: en torno a 5-6 GB de pesos; en 4 bits, 3-4 GB (aunque no se publican variantes cuantizadas oficiales).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia; L40S o RTX 6000 Ada para servidores de inferencia; RTX 4090 (24 GB) para desarrollo y prototipado.
- Cabe en GPU de consumo: si, en RTX 4090 y potencialmente en RTX 3090/4080 (16 GB) con cuantizacion.
- Opciones de despliegue: transformers 4.57.6 (requisito explicito de la model card), accelerate y el script `ReworkVLM/scripts/infer.py` del repo oficial; vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReworkVLM-4B-VID-AD | 4,44 B | no disponible | Inspeccion industrial (acciones correctivas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | ~4 B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en inspeccion visual | no disponible | no disponible | Deteccion de defectos | no disponible | no disponible |

La comparacion directa con otros modelos de inspeccion industrial no esta disponible en la informacion proporcionada. Frente a su modelo base, ReworkVLM anade la capa de razonamiento normativo y salida estructurada, a costa de perder generalidad fuera del dominio VID-AD.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenado solo sobre VID-AD-Correct; el rendimiento fuera de ese dataset no esta evaluado.
- La propia model card advierte de que las decisiones reales de inspeccion requieren validacion humana de la accion y de la regla normal predichas, especialmente cuando la imagen no aporta evidencia suficiente.
- Precision en accion estructurada del 80,67 %: aproximadamente una de cada cinco acciones estructuradas es incorrecta en el benchmark reservado, lo que exige supervision en produccion.
- Riesgo de alucinacion de reglas o acciones no contempladas en el reglamento real de la planta.
- Sesgos conocidos: no documentados; al derivar de Qwen3-VL, puede heredar sesgos del modelo base.
- Idiomas: no declarados; la model card y el dataset estan en ingles, por lo que el uso en castellano no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las imagenes de origen se rigen por los terminos del dataset card, que no se detallan aqui.
- El archivo de entrenamiento original no registro el commit base de Qwen; la procedencia se verifica mediante hashes en `checkpoint.json`.
- Requiere `transformers==4.57.6` segun la model card; versiones distintas pueden fallar al cargar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhtstar/ReworkVLM-4B-VID-AD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Revision de pesos base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/d51ae9202e9e3c9c6a0063a67620285a2bd50e5c
- Dataset: https://huggingface.co/datasets/zhtstar/ReworkVLM-Correct
- Codigo y citacion: https://github.com/zhtstar/ReworkVLM
- Paper (EMNLP 2026 Industry Track): https://aclanthology.org/2026.emnlp-industry.258/
