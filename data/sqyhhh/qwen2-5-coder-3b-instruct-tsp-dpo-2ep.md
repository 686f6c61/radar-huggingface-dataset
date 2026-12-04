# sqyhhh/Qwen2.5-Coder-3B-Instruct-TSP-DPO-2ep

## Resumen

Qwen2.5-Coder-3B-Instruct-TSP-DPO-2ep es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct, desarrollado por el usuario sqyhhh y publicado en Hugging Face. Se trata de un modelo de generacion de texto orientado a codigo, de 3.085.938.688 parametros (aproximadamente 3,09 mil millones), obtenido mediante entrenamiento completo (full fine-tuning) y una fase posterior de optimizacion por preferencias con DPO (Direct Preference Optimization) durante 2 epocas sobre un dataset denominado tsp_dpo_4096.

El modelo parte de la familia Qwen2.5-Coder de Alibaba, conocida por su buen rendimiento en tareas de programacion y su ventana de contexto extendida. Este ajuste concreto busca alinear el comportamiento del modelo base mediante DPO, una tecnica que ajusta las respuestas hacia preferencias humanas sin necesidad de un modelo de recompensa separado. El resultado es un checkpoint de 12,4 GB en formato safetensors, compatible con transformers y text-generation-inference.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste comunitario con muy poca adopcion (28 descargas, 0 likes en el momento de la consulta) y una model card generada automaticamente que no documenta el dataset, la evaluacion ni los usos previstos. Por tanto, debe tratarse como un artefacto experimental mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-3B-Instruct soporta hasta 32.768 tokens, pero este ajuste no lo declara) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia no estandar; hereda las restricciones del modelo base Qwen, que requiere revision) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,4 GB |
| Framework de entrenamiento | LLaMA-Factory, TRL (DPO), Transformers 5.6.0, PyTorch 2.11.0+cu128 |
| Dataset de entrenamiento | tsp_dpo_4096 (no documentado) |
| Epocas | 2,0 |
| Learning rate | 1e-05 |
| Batch total efectivo | 16 (batch 1 x acumulacion 16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-3B-Instruct, con atencion causal estandar y sin componentes MoE ni SSM. El proceso de entrenamiento consta de dos fases segun los tags y la model card: un ajuste completo (full fine-tuning) seguido de una etapa de DPO con TRL, ejecutada con LLaMA-Factory. Los hiperparametros documentados incluyen learning rate 1e-05, scheduler coseno con warmup del 10 %, optimizador AdamW de bitsandbytes (betas 0,9 y 0,999, epsilon 1e-08), batch total efectivo de 16 y 2 epocas sobre el dataset tsp_dpo_4096.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset tsp_dpo_4096, ni si hubo etapas de SFT previas al DPO. Tampoco se especifican innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La model card es la plantilla automatica de Hugging Face Trainer y no aporta informacion sobre la motivacion del ajuste ni sobre los datos de preferencia utilizados.

## Capacidades

- Generacion de texto y codigo: al derivar de Qwen2.5-Coder-3B-Instruct, conserva la capacidad de completar, explicar y refactorizar codigo en multiples lenguajes de programacion.
- Razonamiento y matematicas: el modelo base esta entrenado para tareas de razonamiento logico y resolucion de problemas matematicos; el ajuste DPO puede alterar el estilo de respuesta pero no se documenta el efecto.
- Conversacion multi-turno: el tag "conversational" y el formato instruct del modelo base indican soporte para dialogos con roles system, user y assistant.
- Tool calling / function calling: el modelo base Qwen2.5-Coder-Instruct soporta function calling; este ajuste no lo documenta explicitamente.
- Capacidades de agente y razonamiento multi-paso: no documentadas en este checkpoint.
- Capacidades multilingues: no documentadas; el modelo base soporta varios idiomas, pero este ajuste no declara ninguno.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de codigo en IDE: el modelo puede integrarse como backend de autocompletado o chat de programacion en editores como VS Code, aprovechando su tamano de 3 B para inferencia local o en GPU de gama media.
- Generacion de tests unitarios: dado un fragmento de codigo, el modelo puede producir casos de prueba en lenguajes como Python o JavaScript, util en pipelines de CI.
- Explicacion y documentacion de codigo: puede generar docstrings y comentarios explicativos para bases de codigo existentes, tarea adecuada por su entrenamiento en codigo.
- Refactorizacion asistida: sugerir cambios de estructura o simplificaciones en funciones concretas, con supervision humana en el bucle.
- Prototipado rapido de scripts: generar scripts de automatizacion o utilidades de linea de comandos para tareas ad hoc.
- Chatbot tecnico de soporte: responder preguntas sobre APIs o errores de programacion en conversaciones multi-turno, siempre con validacion humana dado el riesgo de alucinacion.
- Experimentacion academica con DPO: servir como caso de estudio de ajuste por preferencias sobre un modelo de codigo pequeno, comparando el comportamiento antes y despues del DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara un `model-index` con la lista de resultados vacia, por lo que no existen datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomiendan 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB de pesos (requiere generar los pesos cuantizados, ya que el repo solo contiene safetensors).
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A10G, L4 o A100 para mayor throughput; tambien cabe en GPUs consumer de 8 GB en cuantizacion de 8 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas de 6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (el modelo tiene tag `text-generation-inference` y `endpoints_compatible`), vLLM, y llama.cpp/Ollama tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sqyhhh/Qwen2.5-Coder-3B-Instruct-TSP-DPO-2ep | 3,09 B | No disponible | other | Hugging Face, 28 descargas | Ajuste DPO comunitario sin benchmarks |
| Qwen/Qwen2.5-Coder-3B-Instruct | 3,09 B | 32.768 tokens (segun modelo base) | Apache 2.0 (segun modelo base) | Hugging Face, ampliamente adoptado | Modelo base oficial, con evaluaciones publicadas |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 tokens (segun modelo base) | Apache 2.0 (segun modelo base) | Hugging Face | Version mayor de la misma familia, mas capacidad a mayor coste de VRAM |
| deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct | 16 B (MoE, 2,4 B activos) | 128.000 tokens | Licencia propia de DeepSeek | Hugging Face | Alternativa MoE con mayor contexto y activacion reducida |

## Limitaciones y advertencias

- Model card incompleta: generada automaticamente por el Trainer, sin descripcion de usos previstos, datos de entrenamiento ni evaluacion.
- Sin benchmarks: no hay evidencia publicada de que el ajuste DPO mejore al modelo base en ninguna tarea; podria incluso degradar capacidades si el dataset de preferencias es sesgado o de baja calidad.
- Dataset no documentado: se desconoce la composicion de tsp_dpo_4096, lo que impide evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar APIs, funciones o librerias inexistentes con aparente seguridad.
- Licencia "other": no es una licencia estandar; hereda las condiciones del modelo base Qwen y requiere revision legal antes de uso comercial.
- Idiomas no declarados: no se garantiza un comportamiento multilingue correcto fuera del ingles y el chino habituales en la familia Qwen.
- Contexto no declarado: aunque el modelo base soporta 32.768 tokens, este checkpoint no documenta su ventana efectiva tras el ajuste.
- Baja adopcion: 28 descargas y 0 likes indican ausencia de validacion por parte de la comunidad; no se recomienda para produccion sin evaluacion propia.
- Riesgo de sobreajuste al dataset DPO: con 2 epocas y learning rate 1e-05 sobre un dataset no documentado, es posible un sesgo hacia el estilo de las respuestas preferidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sqyhhh/Qwen2.5-Coder-3B-Instruct-TSP-DPO-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio de LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- Repositorio de TRL (DPO): https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
