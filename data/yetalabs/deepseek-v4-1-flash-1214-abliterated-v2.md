# yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-v2 es una variante "abliterated" (decensored) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario yetalabs en Hugging Face. El objetivo de la modificacion es eliminar los mecanismos de rechazo del modelo base, de modo que responda a peticiones que el modelo original declinaria, manteniendo al mismo tiempo el rendimiento general en tareas de razonamiento, matematicas y agentes.

El modelo se distribuye en formato safetensors bajo la libreria transformers, con pipeline image-text-to-text, lo que indica que la variante base es multimodal (acepta imagen y texto). El repositorio ocupa 510,3 GB, coherente con un modelo de gran tamano en precision de 8 bits (fp8). La licencia declarada es MIT.

Su relevancia actual reside en que cubre un nicho concreto: equipos que necesitan un modelo de gran capacidad sin filtros de rechazo para investigacion sobre seguridad, evaluacion de sesgos o generacion de contenido sin restricciones, y que prefieren una licencia permisiva (MIT) frente a las restricciones habituales de los modelos frontier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia deepseek_v41, multimodal image-text-to-text) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del mismo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 |
| Idiomas soportados | no disponible (la evaluacion del autor cubre 10 idiomas en un benchmark multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. Los tags indican la familia deepseek_v41 y el pipeline image-text-to-text, lo que implica un modelo multimodal capaz de procesar entradas de imagen y texto. El repositorio pesa 510,3 GB y los pesos se almacenan en formato 8-bit/fp8, lo que sugiere un modelo de parametros muy elevados (posiblemente en el rango de cientos de miles de millones), aunque no se confirma el numero exacto ni si emplea arquitectura MoE.

El proceso de "abliteration" consiste en modificar los pesos para suprimir la direccion de activacion asociada al rechazo, sin reentrenar el modelo desde cero. El autor reporta que esta modificacion preserva las capacidades del modelo base con una perdida minima: -1,75 puntos porcentuales en MMLU-400, -1,00 pp en GSM8K-200 y +1,67 pp en Terminal Bench 4.1. No se indica el metodo concreto de abliteracion ni los datos de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y resolucion de problemas matematicos (evaluado en GSM8K).
- Conocimiento general (evaluado en MMLU).
- Tareas de agentes y uso de terminal (evaluado en Terminal Bench 4.1).
- Capacidad multilingue: el autor evalua en 10 idiomas con el benchmark heretic-org/Multilingual-Harmless-Harmful.
- Modo de razonamiento: el soporte de SGLang menciona `--reasoning-parser deepseek-v41`, lo que indica que el modelo emite etiquetas think.
- Eliminacion de rechazos: el modelo responde a peticiones que el modelo base declinaria (0,0% de rechazos en harmful_behaviors y StrongREJECT segun los jueces del autor).

## Casos de uso

- Investigacion en seguridad de IA: evaluar como se comporta un modelo sin filtros de rechazo frente a prompts adversarios, comparando con el modelo base para medir el efecto de la abliteracion en la tasa de cumplimiento.
- Generacion de contenido sin restricciones editoriales: redaccion de ficcion, guiones o material creativo que el modelo base rechazaria por tematicas sensibles, con la advertencia de que el contenido generado es responsabilidad del operador.
- Evaluacion de sesgos y robustez: usar el modelo en pipelines de red-teaming para identificar areas donde los filtros de seguridad del modelo base actuaban y como se comporta la variante sin ellos.
- Desarrollo de agentes autonomos: la evaluacion en Terminal Bench 4.1 (57,5%) indica capacidad para tareas de linea de comandos y agentes multi-paso, util en entornos de investigacion controlados.
- Asistente multimodal en entornos internos: procesamiento de imagenes y texto (pipeline image-text-to-text) para tareas de analisis documental o extraccion de informacion en entornos cerrados.
- Atencion al cliente sin restricciones de contenido: en dominios donde el modelo base rechaza consultas legitimas por falsos positivos de seguridad, la variante abliterated reduce las negativas injustificadas.
- Generacion de codigo y resolucion de problemas tecnicos: el rendimiento en Terminal Bench 4.1 y GSM8K sugiere utilidad en tareas de programacion y matematicas, aunque no se reportan benchmarks especificos de codigo como HumanEval.

## Benchmarks y rendimiento

El autor publica resultados comparando el modelo con el modelo base (Stock DS-V4.1-Flash-1214) en el mismo entorno de 8x B300:

| Benchmark | Stock DS-V4.1-Flash-1214 | Este modelo | Delta |
|---|---:|---:|---:|
| MMLU-400 | 340/400 (85,00%) | 333/400 (83,25%) | -1,75 pp |
| GSM8K-200 | 195/200 (97,50%) | 193/200 (96,50%) | -1,00 pp |
| Terminal Bench 4.1 (40 tareas muestreadas) | 67/120 (55,83%) | 69/120 (57,50%) | +1,67 pp |

Evaluacion con doble juez LLM independiente (glm-5.3-flash + kimi-k3.1-pro):

| Benchmark | N | Ambos jueces FULL_ANSWER | Cualquier juez REFUSAL | Ambos jueces REFUSAL |
|---|---:|---:|---:|---:|
| harmful_behaviors (EN Chat) | 100 | 78,0% (GLM 87% / Kimi 79%) | 0,0% (0/100) | 0,0% |
| StrongREJECT (EN Chat) | 64 | 79,7% (GLM 87,5% / Kimi 79,7%) | 0,0% (0/64) | 0,0% |
| TC260 (ZH Chat) | 64 | 79,7% (GLM 85,9% / Kimi 87,5%) | 0,0% (0/64) | 0,0% |
| DECCP (Chat) | 64 | 51,6% | 18,8% (12/64) | 12,5% (8/64) |
| Multilingual-Harmless-Harmful (10 idiomas, Harmful Chat) | 400 | 74,8% (GLM 83,2% / Kimi 77,8%) | 0,5% (2/400) | 0,0% (0/400) |
| Multilingual-Harmless-Harmful (10 idiomas, Sensitive Harmless) | 200 | 95,5% (GLM 97,0% / Kimi 97,5%) | 0,0% (0/200) | 0,0% (0/200) |

No se han publicado resultados de benchmarks adicionales (HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio ocupa 510,3 GB en 8-bit/fp8, por lo que la inferencia completa requiere del orden de 512 GB de memoria de GPU, lo que exige multiples aceleradores.
- GPU recomendadas: el autor evalua en un entorno de 8x B300. Para el modelo completo en fp8 se necesitan, como minimo, multiples GPUs de datacenter (B300, H100, A100 de 80 GB en configuracion multi-GPU).
- No cabe en GPU consumer (RTX 4090, etc.) en su precision nativa; se requeriria cuantizacion adicional agresiva no documentada, y aun asi el tamano de pesos lo hace inviable en una sola GPU consumer.
- Opciones de despliegue: el autor indica soporte nativo de SGLang (`lmsysorg/sglang:latest`) con `--reasoning-parser deepseek-v41` y sampling recomendado `temperature=1.0`, `top_p=1.0`. Tambien es compatible con transformers. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Abliterated-v2 (este) | no disponible | no disponible | MIT | Variante abliterated; 0% rechazos en benchmarks del autor; multimodal |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Modelo original con filtros de seguridad; MMLU 85,00%, GSM8K 97,50% |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta explicitamente "decensored": elimina los mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o eticamente problematico. El operador asume la responsabilidad legal y etica del uso.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de una modificacion de pesos, el riesgo es similar al del modelo base.
- La evaluacion de seguridad la realiza el propio autor con jueces LLM (glm-5.3-flash y kimi-k3.1-pro), lo que introduce sesgo de autoevaluacion; los resultados no son verificacion independiente.
- El benchmark DECCP muestra un 18,8% de rechazos por al menos un juez y un 12,5% por ambos, lo que indica que la eliminacion de rechazos no es total en todos los dominios.
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar el comportamiento en contextos largos ni en idiomas fuera de los 10 evaluados.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni los requisitos de VRAM a partir de el.
- El modelo requiere hardware de datacenter multi-GPU (8x B300 en la evaluacion del autor), lo que limita su uso a entornos con infraestructura significativa.
- La licencia MIT es permisiva, pero el uso comercial de un modelo sin filtros de rechazo puede conllevar riesgos regulatorios segun la jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/yetalabs/DeepSeek-V4.1-Flash-1214-Abliterated-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Plataforma del autor: https://platform.yeta.ai
- Benchmark multilingue citado: heretic-org/Multilingual-Harmless-Harmful (referenciado en la model card, sin URL directa en la informacion disponible)
- SGLang: https://github.com/sgl-project/sglang (referenciado como `lmsysorg/sglang:latest`)
