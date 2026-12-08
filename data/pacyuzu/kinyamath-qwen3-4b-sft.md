# pacyuzu/kinyamath-qwen3-4b-sft

## Resumen

Kinyamath-qwen3-4b-sft es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario pacyuzu para mejorar el razonamiento matematico en kinyarwanda. El modelo parte de la arquitectura transformer densa de Qwen3 con 4.022 millones de parametros y se entrena sobre una mezcla bilingue de problemas GSM8K en kinyarwanda (traducidos con NLLB-200) e ingles. Es la primera etapa de un pipeline que continua con GRPO online, segun indica el autor.

El modelo aborda un nicho poco cubierto: el razonamiento aritmetico de varios pasos en una lengua de bajos recursos como el kinyarwanda. Para ello se apoya en el conocimiento matematico ya presente en Qwen3-4B-Instruct-2507 y lo adapta mediante 3 epochs de SFT con un learning rate de 2e-5 sobre 10.718 filas (5.359 en kinyarwanda y 5.359 en ingles), ejecutado en una sola GPU H100.

Su relevancia actual es doble: por un lado, demuestra que un modelo de 4B puede alcanzar un 48,4% en el split de validacion bilingue y un 77,6% en 500 problemas GSM8K en ingles, manteniendo capacidad en el idioma original; por otro, publica el dataset y el codigo de entrenamiento (Halo), lo que facilita la reproducibilidad. La licencia del modelo es Apache 2.0, aunque los datos de entrenamiento derivan de NLLB-200 bajo CC-BY-NC-4.0, una restriccion que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning SFT sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | kinyarwanda (rw), ingles (en) |
| Licencia | Apache 2.0 (modelo); datos de entrenamiento NLLB-200 bajo CC-BY-NC-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, sin modificaciones estructurales. El entrenamiento consiste en un ajuste fino supervisado (SFT) realizado con la herramienta Halo sobre la configuracion `english_mix` del dataset pacyuzu/kinyamath-gsm8k-rw. Dicha mezcla contiene 5.359 filas de GSM8K en kinyarwanda (traducidas automaticamente con NLLB-200) y 5.359 filas de GSM8K en ingles, es decir, 10.718 ejemplos en total, durante 3 epochs con learning rate 2e-5 en una unica H100.

No se documenta en la informacion disponible el uso de RLHF ni DPO en esta etapa; el autor indica que el SFT es la fase previa a un GRPO online posterior. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La reproducibilidad esta cubierta mediante el comando `python scripts/training/sft.py examples/sft/qwen3/qwen3-4b-kinyamath-sft.yaml --report_to=none` sobre la rama `work` del repositorio pacyuzu16/halo.

## Capacidades

- Generacion de texto conversacional en kinyarwanda e ingles.
- Razonamiento matematico de varios pasos orientado a problemas tipo GSM8K.
- Resolucion de problemas aritmeticos con enunciado en kinyarwanda, capacidad poco frecuente en modelos abiertos.
- Mantenimiento del rendimiento matematico en ingles tras el ajuste bilingue.
- Soporte de conversacion multi-turno (pipeline text-generation, tag conversational).
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Modo thinking explicito: no disponible (el modelo base Qwen3-Instruct-2507 no emplea etiquetas think de forma nativa segun la informacion disponible).
- Vision y audio: no disponibles.

## Casos de uso

- Tutoria matematica en kinyarwanda: el modelo puede resolver problemas aritmeticos paso a paso con enunciados en kinyarwanda, cubriendo un hueco en herramientas educativas para hablantes de esta lengua.
- Evaluacion de modelos bilingues de bajos recursos: sirve como referencia para medir la transferencia de conocimiento matematico del ingles al kinyarwanda en tareas GSM8K.
- Generacion de datos sinteticos de razonamiento: al producir cadenas de razonamiento en kinyarwanda, puede emplearse para aumentar datasets de entrenamiento de modelos mayores.
- Asistencia en tareas escolares bilingues: util en entornos donde el alumnado alterna kinyarwanda e ingles y necesita explicaciones aritmeticas en ambos idiomas.
- Investigacion en ajuste fino eficiente: el pipeline Halo y la configuracion publicada permiten reproducir el SFT en una sola H100, sirviendo de plantilla para otros idiomas de bajos recursos.
- Base para RL posterior: al ser la etapa 1 de un pipeline con GRPO, puede utilizarse como punto de partida para experimentos de refuerzo en razonamiento matematico multilingue.
- Prototipos de chatbot educativo en entornos con recursos limitados: sus 4B parametros permiten desplegarlo en infraestructura modesta comparado con modelos de 70B o superiores.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Validacion del dataset (config `english_mix`) | 48,4% | Media de 3 semillas |
| GSM8K test en ingles (500 problemas) | 77,6% | Evaluacion sobre subconjunto de 500 problemas |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otras comparativas estandar frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos, viable en GPUs consumer con 8 GB.
- Cuantizacion a 4 bits: alrededor de 2,5-3 GB de pesos, viable en GPUs con 6-8 GB (aunque no se documentan pesos GGUF publicados).
- GPU recomendadas: H100 (usada en entrenamiento), A100 40/80 GB para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 y RTX 4080 para inferencia en consumer.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en cuantizacion, y en 16 GB o mas en bf16.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama estan soportados por la familia Qwen3, aunque no se confirma la disponibilidad de pesos GGUF para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pacyuzu/kinyamath-qwen3-4b-sft | 4,02B | no disponible | Matematicas kinyarwanda/ingles (SFT) | Apache 2.0 (datos CC-BY-NC-4.0) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | no disponible | Instruccion general multilingue | Apache 2.0 | Hugging Face |
| pacyuzu/kinyamath-qwen3-4b | no disponible | no disponible | Etapa posterior con GRPO | no disponible | Hugging Face |

La comparativa con otros modelos matematicos especializados en idiomas de bajos recursos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento provienen de traducciones automaticas con NLLB-200 (CC-BY-NC-4.0); el autor advierte explicitamente de revisar esa licencia antes de cualquier uso comercial, aunque el modelo se publique como Apache 2.0.
- Riesgo de alucinacion en pasos intermedios de razonamiento matematico, habitual en modelos de 4B.
- Rendimiento limitado en kinyarwanda (48,4% en validacion) frente al 77,6% en ingles, lo que refleja una brecha de calidad entre idiomas.
- Cobertura linguistica restringida a kinyarwanda e ingles; no se garantiza comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible.
- Entrenado sobre GSM8K, por lo que puede generalizar mal a problemas matematicos de mayor complejidad o de dominios distintos.
- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay validacion externa de la comunidad.
- No se documentan pesos cuantizados oficiales, lo que puede complicar el despliegue en entornos con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/pacyuzu/kinyamath-qwen3-4b-sft
- Dataset: https://huggingface.co/datasets/pacyuzu/kinyamath-gsm8k-rw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Etapa posterior (GRPO): https://huggingface.co/pacyuzu/kinyamath-qwen3-4b
- Repositorio Halo: https://github.com/whitecircle/halo
- Fork de entrenamiento: https://github.com/pacyuzu16/halo/tree/work
