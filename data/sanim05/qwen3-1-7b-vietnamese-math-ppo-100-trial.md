# sanim05/qwen3-1.7b-vietnamese-math-ppo-100-trial

## Resumen

El modelo `sanim05/qwen3-1.7b-vietnamese-math-ppo-100-trial` es un adaptador LoRA entrenado mediante PPO (Proximal Policy Optimization) sobre el modelo base Qwen3-1.7B de Alibaba. Lo desarrolla el usuario sanim05 como un experimento acotado para demostrar el flujo completo de alineamiento SFT → reward model → PPO aplicado a razonamiento matematico en vietnamita. No es un modelo completo: se distribuye unicamente el adaptador PEFT y el tokenizer, y requiere cargar Qwen/Qwen3-1.7B por debajo.

El adaptador parte de un SFT previo (tambien LoRA) entrenado sobre Vietnamese MetaMathQA 40K, y posteriormente se afina con PPO usando 100 prompts distintos del dataset vuongtsc/vi-gsm8k-agentic. El objetivo es que el modelo resuelva problemas aritmeticos en vietnamita y encapsule la respuesta final en etiquetas answer. Es relevante como ejemplo reproducible de un pipeline RLHF ligero sobre un modelo pequeno, no como modelo de produccion.

El alcance es deliberadamente limitado: el autor indica que el presupuesto de GPU solo permitio un trial corto, sin campana de entrenamiento extensa ni evaluacion con benchmarks. La licencia es Apache 2.0 y el repo ocupa 0.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el base |
| Parametros totales | 1.7B en el modelo base; el adaptador LoRA anade un numero reducido de parametros (no disponible el conteo exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + tokenizer |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1.7 mil millones de parametros. El entrenamiento sigue tres fases: primero un SFT LoRA sobre Vietnamese MetaMathQA 40K (traduccion del dataset MetaMathQA), despues un reward model de preferencias inicializado desde los pesos LoRA del SFT y entrenado sobre 2.070 pares elegido/rechazado en entrenamiento y 230 en validacion, y finalmente PPO sobre 100 prompts distintos de vuongtsc/vi-gsm8k-agentic. El PPO se ejecuto en una pasada sobre los prompts, con dos epocas PPO por batch, limite de generacion de 384 tokens y semilla 42.

La innovacion principal no es arquitectonica sino metodologica: el autor publica el flujo completo (SFT, reward model, PPO) con curvas de perdida y un repositorio de pipeline. El caracter acotado del trial (100 prompts) implica que el adaptador sirve como prueba de concepto del workflow, no como modelo alineado de forma robusta.

## Capacidades

- Generacion de texto y razonamiento matematico en vietnamita, con instruccion explicita de encapsular la respuesta en etiquetas answer.
- Resolucion de problemas aritmeticos de tipo GSM8K traducidos al vietnamita.
- Formato conversacional mediante chat template de Qwen3.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se documenta para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento se limita a un paso de resolucion con respuesta final.
- Capacidades multilingues: solo vietnamita segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado de pipelines RLHF: sirve como referencia reproducible para montar SFT → reward model → PPO sobre un modelo pequeno, con codigo de inferencia y repositorio de entrenamiento publicados.
- Investigacion en alineamiento para matematicas en vietnamita: permite comparar el comportamiento del base, el SFT y el PPO en el mismo prompt mediante la demo publica Base/SFT/PPO.
- Evaluacion de adaptadores LoRA sobre Qwen3-1.7B: util para medir como un adaptador de bajo rango modifica el formato de respuesta y la tasa de exito en problemas aritmeticos.
- Generacion de problemas resueltos en vietnamita para datasets sinteticos: el modelo puede producir razonamientos paso a paso con respuesta final etiquetada, utiles como semilla para curacion manual.
- Docencia y formacion: ejemplo didactico de entrenamiento con PPO y reward model en un entorno de recursos limitados.
- Pruebas de robustez de formato: permite estudiar la tasa de omision de la etiqueta answer y de errores aritmeticos bajo distintas temperaturas y prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el adaptador no se presenta como un modelo PPO completamente entrenado ni evaluado con benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-1.7B en fp16 ocupa aproximadamente 3.4 GB de pesos; con el adaptador LoRA el incremento es minimo. En fp32 serian unos 6.8 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares. En GPUs de 8 GB puede requerir cuantizacion del base.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM, llama.cpp u Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, no documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanim05/qwen3-1.7b-vietnamese-math-ppo-100-trial | 1.7B + LoRA | no disponible | PPO sobre matematicas en vietnamita (trial) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible en la informacion | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| sanim05/qwen3-1.7b-vietnamese-math-sft-20261207 | 1.7B + LoRA | no disponible | SFT sobre Vietnamese MetaMathQA 40K | no disponible | Hugging Face |

La comparativa se limita a los artefactos relacionados citados en la model card; no se dispone de datos de rendimiento para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Trial acotado: solo 100 prompts de entrenamiento PPO, una pasada y dos epocas por batch; no es un modelo alineado de forma robusta.
- El autor advierte de errores aritmeticos y de la posible omision de la etiqueta answer en la salida.
- Solo soporta vietnamita segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al SFT o al base.
- Riesgo de alucinacion en razonamientos matematicos: el PPO con pocos prompts puede reforzar formatos sin garantizar correccion.
- Es un adaptador, no un modelo completo: requiere Qwen/Qwen3-1.7B y la libreria peft para funcionar; no se puede cargar de forma autonoma.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion desaconseja su uso en produccion sin validacion propia.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sanim05/qwen3-1.7b-vietnamese-math-ppo-100-trial
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Adaptador SFT de inicializacion: https://huggingface.co/sanim05/qwen3-1.7b-vietnamese-math-sft-20261207
- Dataset de entrenamiento PPO: https://huggingface.co/datasets/vuongtsc/vi-gsm8k-agentic
- Dataset SFT: https://huggingface.co/datasets/5CD-AI/Vietnamese-meta-math-MetaMathQA-40K-gg-translated
- Repositorio del pipeline de entrenamiento: https://github.com/Tuancoolboy/Qwen1.7B-SFT-RLHF
- Demo comparativa Base/SFT/PPO: https://tuancoolboy--qwen3-vietnamese-math-demo-web.us-east.modal.run
