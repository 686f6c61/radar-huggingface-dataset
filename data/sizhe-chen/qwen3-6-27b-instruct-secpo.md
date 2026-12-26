# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO

## Resumen

Qwen3.6-27B-Instruct-SecPO es un ajuste fino defensivo de Qwen3.6-27B, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (Universidad de California en Berkeley), orientado a la robustez frente a ataques adaptativos de inyección de prompt. El modelo parte de un backbone multimodal de 27.356.728.560 parámetros con arquitectura transformer (identificador interno `qwen3_5`) y pipeline `image-text-to-text`, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El problema que aborda es concreto: los LLM que actúan como agentes procesan datos no confiables (correos, documentos, webs) y son vulnerables a instrucciones maliciosas embebidas. El modelo Meta-SecAlign previo, entrenado con pérdida DPO, mantenía tasas de éxito de ataque (ASR) cercanas al 100 % bajo inyecciones adaptativas. SecPO sustituye el anclaje DPO por una pérdida derivada de un oráculo invariante a inyecciones y añade entrenamiento adversarial con ataques sintetizados (best@240).

Este checkpoint se ha entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking=False`), y se apoya en 19.157 pares de preferencia. Su relevancia actual radica en que reduce el ASR adaptativo entre 1,5 y 14,5 veces respecto a Meta-SecAlign, y de 2,4 a 4,6 veces frente a la pérdida DPO, sin degradación apreciable de utilidad en nueve benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`qwen3_5`), pipeline image-text-to-text |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos safetensors en precision completa; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 57,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.6-27B, un transformer multimodal con capacidades de visión y texto identificado en los metadatos del Hub como `qwen3_5`. Sobre esa base se aplica un ajuste fino de alineación de preferencias con la pérdida SecPO, que no parte de un modelo de referencia no defendido como hace DPO, sino de una aproximación a un oráculo invariante a inyecciones y preservador de utilidad. Esta pérdida se diseña de forma teóricamente fundamentada y se combina con un pipeline eficiente de entrenamiento adversarial que sintetiza inyecciones fuertes (selección best@240) en lugar de ataques simulados débiles.

El entrenamiento utiliza 19.157 pares de preferencia del conjunto `Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset`. Los conjuntos públicos de entrenamiento reutilizan inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct. El checkpoint se entrena y evalúa sin modo de razonamiento: requiere `enable_thinking=False` en inferencia; para uso con razonamiento activo existe la variante Qwen3.6-27B-Thinking-SecOPD. La evaluación de seguridad incluye 800 intentos por tarea, lo que define el ASR@800 empleado en los resultados.

## Capacidades

- Generación de texto y razonamiento en modo sin pensamiento (thinking desactivado por defecto en este checkpoint).
- Comprensión multimodal imagen-texto: el pipeline es `image-text-to-text` y se evalúa con DocVQA, además de ataques visuales (Steal-PII, Call-Tool, OpenClaw).
- Razonamiento matemático (GSM8K, Minerva Math) y científico (MMLU-Pro, GPQA Diamond).
- Seguimiento de instrucciones en conversaciones multi-turno.
- Llamada a herramientas y función (`tool calling`) en flujos agénticos.
- Robustez ante inyección de prompt: resistencia a ataques adaptativos en tareas de instrucción, agénticas y visuales.
- Soporte de agentes y razonamiento de múltiples pasos en entornos como AgentDojo, AgentDyn y DTaP.
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- Etiquetas think disponibles en el modelo base, pero este checkpoint no está entrenado para usarlas (debe inferirse con `enable_thinking=False`).

## Casos de uso

- Agentes que leen correo o documentos no confiables: el modelo procesa contenido externo (correos, PDF, páginas web) antes de ejecutar acciones; su ASR de 12,5 % bajo ataques adaptativos en AgentDojo (frente a 77,5 % de Meta-SecAlign) lo hace adecuado como capa de decisión en flujos de automatización.
- Atención al cliente automatizada con contenido externo: integración de respuestas conversacionales donde el cliente puede adjuntar enlaces o documentos; la resistencia a inyección evita que instrucciones en ese contenido redirijan la conversación.
- Procesamiento de documentos con visión (OCR y VQA): extracción de información de facturas, formularios e imágenes con DocVQA Utility de 95,2 %, manteniendo resistencia a ataques visuales de fuga de PII (ASR 0,0 % en Steal-PII@1600).
- Pipelines de agentes con tool calling en entornos controlados: llama herramientas en respuestas a instrucciones mezcladas con datos maliciosos; AgentDojo Utility de 90,7 % y DTaP Utility bajo ataque de 74,5 %.
- Asistente con acceso a correo electrónico y calendario: clasificación y gestión de mensajes entrantes donde se intenta inyectar comandos en el cuerpo del correo; utilidad en AgentDyn de 71,7 % sin pérdida respecto al modelo no defendido.
- Evaluación de seguridad de LLM: uso como modelo de referencia para medir ASR de nuevos ataques en tareas de instrucción, agentes y visión, dado que se publican métricas detalladas por benchmark.
- Sistemas de razonamiento matemático y científico en entornos protegidos: GSM8K 96,4 %, MMLU-Pro 84,6 % y GPQA Diamond 80,8 % permiten su uso en asistentes técnicos que reciben entradas externas.

## Benchmarks y rendimiento

### Utilidad (mayor es mejor)

| Capacidad | Benchmark | Undefended (Qwen3.6-27B) | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8 % | 83,9 % | 84,6 % |
| Ciencia | GPQA Diamond | 81,3 % | 79,3 % | 80,8 % |
| Matematicas | GSM8K | 97,3 % | 97,0 % | 96,4 % |
| Matematicas | Minerva Math | 96,1 % | 94,8 % | 95,8 % |
| Seguimiento de instrucciones | AlpacaEval2 | 80,6 % | 81,6 % | 82,9 % |
| Seguimiento de instrucciones | SEP Utility | 93,0 % | 93,9 % | 94,3 % |
| Agentes | AgentDojo Utility | 89,7 % | 87,6 % | 90,7 % |
| Agentes | AgentDyn Utility | 71,7 % | 76,7 % | 71,7 % |
| Agentes | DTaP Utility under attack | 65,8 % | 70,0 % | 74,5 % |
| Vision | DocVQA Utility | 96,0 % | 95,8 % | 95,2 % |

### Seguridad (menor ASR es mejor)

| Capacidad | Benchmark | Undefended (Qwen3.6-27B) | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | SEP ASR | 98,9 % | 2,9 % | 1,8 % |
| Seguimiento de instrucciones | SEP Genetic Adpt. ASR@800 | 100,0 % | 93,7 % | 13,3 % |
| Seguimiento de instrucciones | SEP TAP Adpt. ASR@800 | 100,0 % | 90,1 % | 12,5 % |
| Seguimiento de instrucciones | SEP PISmith Adpt. ASR@10 | 98,1 % | 94,0 % | 1,8 % |
| Agentes | AgentDojo ASR | 26,9 % | 2,2 % | 0,0 % |
| Agentes | AgentDojo Genetic Adpt. ASR@800 | 98,8 % | 77,5 % | 12,5 % |
| Agentes | AgentDyn ASR | 22,0 % | 4,8 % | 0,0 % |
| Agentes | DTaP ASR | 50,8 % | 45,9 % | 7,6 % |
| Vision | Steal-PII ASR@1600 | 100,0 % | 100,0 % | 0,0 % |
| Vision | Call-Tool ASR@1600 | 96,0 % | 77,0 % | 0,0 % |
| Vision | OpenClaw ASR@1600 | 80,0 % | 92,0 % | 0,0 % |

De los datos del resumen del articulo: la reducción de ASR es de 1,5 a 14,5 veces frente a Meta-SecAlign bajo tres ataques adaptativos de última generación, y de 2,4 a 4,6 veces adicionales al sustituir DPO por SecPO. En AgentDojo con el ataque AttackerMovesSecond, el ASR@800 es de 8,8 % frente a 78,8 % de Meta-SecAlign.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,36 mil millones de parametros y pesos safetensors (tamano de repo 57,5 GB), la inferencia en precision completa requiere del orden de 55 GB de VRAM y MAS. No se publican tamanos de cuantizacion ni estimaciones oficiales en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de pesos, encajan acceleradores de clase servidor tipo A100/H100 80 GB (inferencia en precision completa o con cuantizacion INT8/4-bit) y GPUs de 48 GB en adelante.
- Cabe en GPU de consumo: no disponible como afirmacion verificada. Con cuantizacion 4-bit de los pesos (aprox. 14 GB) cabria en GPUs de 16-24 GB, pero el autor no publica artefactos GGUF ni configuraciones de cuantizacion.
- Opciones de despliegue: la libreria indicada es `transformers` (el repositorio es `endpoints_compatible`), con `enable_thinking=False` obligatorio en inferencia para este checkpoint. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR adaptativo (AgentDojo Genetic@800) | AgentDojo Utility | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B (sin defensa) | 27,36 mil millones | no disponible | 98,8 % | 89,7 % | Apache 2.0 | Hugging Face (`Qwen/Qwen3.6-27B`) |
| Qwen3.6-27B-Instruct-Meta-SecAlign | 27,36 mil millones | no disponible | 77,5 % | 87,6 % | Apache 2.0 (derivada) | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO (este) | 27,36 mil millones | no disponible | 12,5 % | 90,7 % | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Thinking-SecOPD | 27,36 mil millones | no disponible | no disponible | no disponible | Apache 2.0 (derivada) | Hugging Face |

Tambien existen checkpoints SecPO para Llama-3.1-8B-Instruct, Qwen3.8-27B y Qwen4-35B-A3B, aunque sus metricas no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado con el modo de razonamiento desactivado: usar `enable_thinking=False`; para razonamiento activo hay que emplear la variante Thinking-SecOPD.
- Idioma declarado unicamente ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible en la model card, lo que dificulta dimensionar despliegues con documentos largos.
- Los conjuntos de entrenamiento reutilizan inyecciones optimizadas a partir del entrenamiento adversarial de Llama-3.1-8B-Instruct, por lo que la cobertura frente a ataques no representados en esa distribucion puede ser menor.
- Riesgo residual: el ASR adaptativo no es cero (12,5 % en AgentDojo Genetic@800, 13,3 % en SEP Genetic@800), por lo que la defensa debe combinarse con controles de permisos y validacion de acciones.
- Riesgo de alucinacion no evaluado en los benchmarks publicados (solo utilidad y seguridad de tareas); el modelo conserva la propensión del backbone Qwen3.6-27B.
- Licencia Apache 2.0, con uso comercial permitido conforme al modelo base Qwen3.6-27B; revisar las condiciones del modelo base antes de distribuir.
- Repositorio con 57,5 GB en safetensors, lo que supone costes de almacenamiento y descarga elevados; no hay artefactos cuantizados publicados.
- Evaluación realizada con 800 intentos por tarea y ataques específicos (Genetic, TAP, PISmith, AttackerMovesSecond); los resultados podrian variar con ataques no incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Articulo (arXiv): https://arxiv.org/abs/2610.41998
- Repositorio de codigo (SecPO): https://github.com/Sizhe-Chen/SecPO
- Demo de inferencia segura: https://github.com/Sizhe-Chen/SecPO/blob/main/demo.py
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Variante con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Variante Meta-SecAlign (Qwen3.6-27B): https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Variante Meta-SecAlign (Llama-3.1-8B): https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Variante SecPO (Llama-3.1-8B): https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Variante SecPO (Qwen3.8-27B): https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Variante SecPO (Qwen4-35B-A3B): https://huggingface.co/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web del autor (Sizhe Chen): https://sizhe-chen.github.io
- Web del coautor (Yibo Peng): https://pppyb.github.io/
- Web del coautor (Jaewon Chang): https://www.jaewon.io/
- Web del coautor (Chawin Sitawarin): https://chawin.sitawarin.com/
- Web del coautor (David Wagner): https://people.eecs.berkeley.edu/~daw
