# posterior-learning/grpo-posterior-qwen3.5-4b

## Resumen

grpo-posterior-qwen3.5-4b es un modelo multimodal de tipo image-text-to-text obtenido al fusionar un adaptador LoRA sobre Qwen/Qwen3.5-4B. Lo publica el colectivo posterior-learning como artefacto de investigacion asociado al paper arXiv:2611.32884, titulado "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe", firmado por Richmond Sin Jing Xuan, Peilin Feng, Wenbin Wang y Soujanya Poria (Declare Lab). El objetivo del trabajo es que agentes que razonan sobre estados parcialmente observables aprendan a actuar segun sus creencias inferidas en lugar de responder de forma perezosa a partir de la observacion directa.

El modelo parte de la arquitectura Qwen3.5-4B, con 4.659.865.088 parametros totales segun los pesos en safetensors, y anade un entrenamiento con GRPO (Group Relative Policy Optimization) sobre historiales de creencias. La fusion se hizo en bf16 con escala 2.0 (lora_alpha 32, r 16) sobre 200 modulos, dejando el resto de tensores byte-identicos al modelo base.

Es relevante ahora porque ejemplifica una linea de investigacion sobre RL con recompensas verificables aplicada a razonamiento bajo incertidumbre, y porque el checkpoint es directamente cargable con transformers sin necesidad de gestionar el adaptador por separado. El uso previsto es experimental y de investigacion; no hay model card con datos de licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), adaptador LoRA fusionado |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento limita el "thinking cap" a 8.192 tokens, no la ventana del modelo base) |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors bf16 es cuantificable con herramientas estandar (GGUF, AWQ, GPTQ), sin receta oficial publicada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), compatible con transformers |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | LoRA r 16, alpha 32, escala 2.0, fusionada en fp32 y almacenada en bf16 |
| Modulos fusionados | 200 |
| Metodo de RL | GRPO (grpo_clip 20, grpo_eps 0.2, grpo_norm 1) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal que procesa imagen y texto (pipeline image-text-to-text) y que en el tag del repo aparece como qwen3_5. Sobre esa base se entreno un adaptador LoRA de rango 16 y alpha 32 con atencion flash_attention_3, que posteriormente se fusiono con la regla W <- W + (lora_alpha / r) * B @ A (escala 2.0), calculada en fp32 y almacenada en bf16. La verificacion de la fusion (MERGE-REPORT.json) confirma que 3 modulos aleatorios quedan dentro del redondeo bf16 de W + s*B@A y que los 538 tensores restantes son byte-identicos al base, con un total de 9.319.737.856 bytes igual al del modelo original.

El entrenamiento usa GRPO con recompensas verificables sobre historiales de creencias ("PL histories"), con una configuracion de suite_train de 8 juegos, 50 actualizaciones, learning rate 1e-5, temperatura 1.0 y penalizacion de presencia 1.5. El run se detuvo por una guarda de KL de 0.015 nats por token (W&B run ec4gyloc): se entrenaron las actualizaciones 1-12 y 26-33, saltandose 13-25 y 34-50. El checkpoint publicado corresponde al estado tras la actualizacion 33. Los terminos line_wide, line_target 0.1 y score_presence 1 forman parte de la funcion de recompensa del paper. El "thinking cap" de 8.192 tokens limita la longitud de la traza de razonamiento durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal: al heredar Qwen3.5-4B acepta entradas de imagen y texto y produce respuestas conversacionales.
- Razonamiento bajo incertidumbre con creencias: el ajuste GRPO busca que el agente razone sobre estados parcialmente observables y actue segun su creencia inferida, no solo segun la observacion inmediata.
- Trazas de razonamiento acotadas: el entrenamiento usa un limite de 8.192 tokens para el razonamiento interno (etiquetas think del modelo base).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende del modelo base y no se documenta en esta ficha.
- Capacidades de agente multi-paso: el entrenamiento se hizo sobre juegos y historiales de creencias, lo que apunta a entornos de decision secuencial, aunque no hay evaluacion publicada.
- Capacidades multilingues: no disponibles.
- Capacidad especial: modo de razonamiento con control de longitud (thinking cap) durante el entrenamiento; no se documenta un modo de vision adicional mas alla del pipeline image-text-to-text.

## Casos de uso

- Investigacion en RL con recompensas verificables: usar el checkpoint como referencia reproducible del paper arXiv:2611.32884 para comparar politicas GRPO frente al modelo base en tareas de creencias.
- Agentes en entornos parcialmente observables: desplegar el modelo en simuladores de juegos o tareas de decision donde el agente debe mantener un estado de creencia y actuar en consecuencia.
- Experimentos de razonamiento multimodal: aprovechar la entrada image-text-to-text para tareas que combinen observaciones visuales y texto, evaluando si el ajuste GRPO altera el comportamiento respecto al base.
- Evaluacion de fusion de LoRA: servir como caso de estudio de merge en bf16 con verificacion byte a byte, util para validar pipelines de publicacion de adaptadores.
- Generacion de dialogos con trazas de razonamiento acotadas: el limite de 8.192 tokens de pensamiento permite controlar coste y latencia en tareas conversacionales.
- Baseline para ablaciones: comparar el modelo fusionado con Qwen3.5-4B original para medir el efecto del entrenamiento GRPO en tareas de razonamiento y decision.
- Prototipado de asistentes con vision: usar el pipeline image-text-to-text para demos de preguntas y respuestas sobre imagenes, con la advertencia de que no hay evaluacion publicada de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5 GB de pesos, con margen adicional para contexto.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5-3 GB de pesos, viable en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio en produccion; RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en tarjetas de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servicio; llama.cpp/Ollama solo si se generan pesos GGUF, no publicados.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| grpo-posterior-qwen3.5-4b | 4.659.865.088 | no disponible | no disponible | Checkpoint de investigacion con LoRA GRPO fusionado |
| Qwen/Qwen3.5-4B | ~4,6 B (no confirmado en esta ficha) | no disponible | no disponible | Modelo base sin ajuste; referencia directa para ablaciones |
| Otros checkpoints del paper RLVB | no disponible | no disponible | no disponible | Variantes del mismo estudio, no detalladas en la informacion |

La comparacion con alternativas de la misma categoria (modelos multimodales de ~4 B) no puede completarse con datos verificados en la informacion proporcionada; se indica "no disponible" para esos modelos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el modelo base antes de desplegar en produccion.
- Idiomas no documentados: no hay garantia de calidad fuera de los idiomas cubiertos por Qwen3.5-4B.
- Entrenamiento truncado por la guarda de KL: solo se completaron 20 de 50 actualizaciones (1-12 y 26-33); el checkpoint refleja un entrenamiento parcial, lo que puede limitar la mejora esperada.
- Datos de entrenamiento acotados: 8 juegos y 50 actualizaciones, un regimen pequeno orientado a investigacion, no a un ajuste generalista.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion de fidelidad publicada para este checkpoint.
- Sesgos: no documentados; hereda los del modelo base.
- Diferencias por redondeo bf16: la fusion en bf16 puede producir salidas ligeramente distintas de base + adaptador en tiempo de ejecucion.
- Sin benchmarks: no se puede afirmar mejora sobre el base sin evaluacion propia.
- Uso previsto experimental: no hay model card completa con limitaciones, casos de mal uso ni recomendaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/grpo-posterior-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
