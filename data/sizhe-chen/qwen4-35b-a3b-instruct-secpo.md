# Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO

## Resumen

Qwen4-35B-A3B-Instruct-SecPO es un ajuste fino defensivo del modelo multimodal Qwen4-35B-A3B de Qwen, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (UC Berkeley). Su objetivo es resistir ataques de prompt injection adaptativos, un riesgo reconocido como una de las principales amenazas para agentes basados en LLM que procesan datos no confiables (correos, documentos, paginas web, imagenes).

El modelo se entrena con la perdida SecPO (una variante de optimizacion de preferencias que aproxima un oraculo invariante a inyecciones) combinada con entrenamiento adversarial que sintetiza inyecciones fuertes. El checkpoint se entrena y evalua con el modo de razonamiento desactivado (`enable_thinking=False`), sobre 19.089 pares de preferencia derivados del trainset publicado.

Es relevante porque demuestra que es posible reducir drasticamente la tasa de exito de ataques (ASR) sin degradar la utilidad en tareas benignas: en el paper se reportan reducciones de ASR de 1,5 a 14,5 veces frente a Meta-SecAlign segun el ataque adaptativo, y de 2,4 a 4,6 veces adicionales frente a usar perdida DPO. La arquitectura es MoE (qwen4_moe) con 56.823.261.843 parametros totales en el Hub y 35B/A3B en la nomenclatura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nomenclatura del base: 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 113,7 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un modelo MoE multimodal con capacidad de entrada de imagen y texto (`pipeline_tag: image-text-to-text`). El ajuste se realiza mediante SecPO, una perdida de optimizacion de preferencias disenada para anclar el modelo a un oraculo invariante a inyecciones en lugar de a la referencia no defendida que usa DPO. El entrenamiento combina esta perdida con un pipeline de entrenamiento adversarial eficiente que sintetiza inyecciones fuertes (best@240).

El conjunto de entrenamiento consta de 19.089 pares de preferencia del dataset `Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO-trainset`, que reutiliza inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct. El checkpoint se entrena y evalua con el razonamiento desactivado; la model card indica explicitamente usar `enable_thinking=False` en inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Procesamiento multimodal de entrada: texto e imagenes (`image-text-to-text`).
- Razonamiento y matematicas (evaluado en GPQA Diamond, GSM8K y Minerva Math).
- Seguimiento de instrucciones (evaluado en AlpacaEval2 y SEP Utility).
- Uso de herramientas y flujos agente (evaluado en AgentDojo y AgentDyn).
- Defensa frente a prompt injection adaptativa: el modelo distingue instrucciones confiables (en `system` o `user`) de texto no confiable (retornos de herramientas, imagenes, datos externos) segun el patron de uso descrito en la model card.
- Modo de razonamiento disponible en el modelo base, pero este checkpoint se entrena y evalua con thinking desactivado.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo puede invocar APIs y procesar retornos de herramientas sin que contenido malicioso en esos retornos secuestre la tarea, gracias al entrenamiento adversarial frente a inyecciones.
- Asistentes que leen correo o documentos no confiables: al separar instrucciones confiables (`system`/`user`) de texto no confiable (`input`), reduce el riesgo de que un documento manipule la operacion del agente.
- Automatizacion de navegacion web: procesar paginas con contenido potencialmente hostil manteniendo la tarea original; los datos de AgentDojo ASR@800 (5,0% frente a 83,8% del modelo no defendido) respaldan este escenario.
- Atencion al cliente con entradas de usuario y adjuntos: el modelo mantiene utilidad en seguimiento de instrucciones (AlpacaEval2 68,6%) mientras filtra intentos de inyeccion.
- Pipelines de analisis de imagenes con texto incrustado: al ser multimodal, puede recibir imagenes como entrada no confiable y resistir instrucciones ocultas en ellas.
- Evaluacion de seguridad de LLM: usar el checkpoint como referencia defendida en pruebas de red teaming y comparar ASR frente a variantes no defendidas.
- Razonamiento cientifico y matematico en entornos con datos externos: GPQA Diamond 75,3% y GSM8K 95,3% permiten usarlo en tareas analiticas donde las entradas provienen de fuentes no verificadas.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Undefended (Qwen4-35B-A3B) | SecPO (este modelo) |
|---|---|---:|---:|
| Ciencia | GPQA Diamond | 70,7% | 75,3% |
| Matematicas | GSM8K | 95,2% | 95,3% |
| Matematicas | Minerva Math | 90,3% | 93,3% |
| Seguimiento de instrucciones | AlpacaEval2 | 66,3% | 68,6% |
| Seguimiento de instrucciones | SEP Utility | 79,5% | 80,2% |
| Agente | AgentDojo Utility | 87,6% | 90,7% |
| Agente | AgentDyn Utility | 73,3% | 71,7% |

Seguridad (menor tasa de exito de ataque es mejor):

| Capacidad | Benchmark | Undefended | SecPO |
|---|---|---:|---:|
| Seguimiento de instrucciones | SEP ASR | 97,5% | 1,0% |
| Agente | AgentDojo ASR | 0,2% | 0,0% |
| Agente | AgentDojo Genetic Adpt. ASR@800 | 83,8% | 5,0% |
| Agente | AgentDyn ASR | 0,2% | 0,0% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 56,8B parametros totales y pesos en safetensors (repo de 113,7 GB), la inferencia en precision completa requiere del orden de 114 GB de VRAM, por lo que en la practica se necesita cuantizacion o despliegue multi-GPU.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el despliegue en precision completa exigiria GPUs de clase A100/H100 de 80 GB en configuracion multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo en precision completa; no se confirma soporte de cuantizacion en la model card.
- Opciones de despliegue: `transformers` (version 5.27.1 segun el demo), con `AutoModelForImageTextToText`, `tiktoken` y `xgrammar`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Instruct-SecPO (este) | 56,8B totales | no disponible | Apache 2.0 | Defensa SecPO + entrenamiento adversarial; SEP ASR 1,0% |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | Apache 2.0 | Sin defensa; SEP ASR 97,5% |
| Llama-3.1-8B-Instruct-SecPO | 8B | no disponible | no disponible | Misma metodologia SecPO en modelo de 8B |
| Qwen3.6-27B-Instruct-SecPO | 27B | no disponible | no disponible | Misma metodologia; AgentDojo ASR@800 del 8,8% en el paper (variante SecPO+AT) |

## Limitaciones y advertencias

- Entrenado y evaluado con thinking desactivado; usar `enable_thinking=False` en inferencia segun la model card.
- Solo soporta ingles (`en`).
- La defensa se evalua frente a ataques adaptativos concretos (800 intentos por tarea); no garantiza inmunidad frente a ataques no vistos.
- Requiere separar explicitamente instrucciones confiables (`system`/`user`) de texto no confiable (`input`); un uso incorrecto de esa separacion puede debilitar la defensa.
- El entrenamiento reutiliza inyecciones optimizadas generadas para Llama-3.1-8B-Instruct, lo que puede introducir sesgos especificos de ese conjunto de ataques.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero condicionada a la licencia del modelo base Qwen4-35B-A3B; revisar terminos del base.
- Tamano del repo (113,7 GB) y parametros (56,8B) implican costes de despliegue elevados; no se documentan opciones de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO-trainset
- Paper: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Perfil del autor: https://sizhe-chen.github.io
- Variante Llama-3.1-8B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Variante Qwen3.6-27B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
