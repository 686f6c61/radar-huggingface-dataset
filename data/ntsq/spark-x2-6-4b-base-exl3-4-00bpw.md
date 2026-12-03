# ntsq/Spark-X2.6-4B-Base-exl3-4.00bpw

## Resumen

Spark-X2.6-4B-Base (EXL3, 4.00 bpw) es una cuantizacion en formato EXL3 del modelo base XHToken/Spark-X2.6-4B-Base, publicada por el usuario ntsq. El objetivo es ofrecer una version comprimida a 4 bits por peso (4,00 bpw) que pueda ejecutarse con la libreria exllamav3 en GPUs de consumo, reduciendo el espacio en disco y la VRAM necesaria frente a los pesos originales en precision completa. El repositorio ocupa 2,8 GB y esta pensado para inferencia de generacion de texto en ingles y chino.

La arquitectura declarada en la model card es Spark2_5ForCausalLM, un transformer causal con atencion de ventana deslizante (sliding-window attention), segun se deduce de las notas de validacion del autor sobre prompts de mas de 512 tokens. El modelo base se presenta como un modelo de 4B, aunque el recuento real de parametros en los safetensors del repositorio cuantizado es de 1.409.006.592, dato que conviene contrastar con la model card del modelo original.

La relevancia de esta ficha es practica: permite desplegar un modelo bilingue en ingles y chino con licencia Apache 2.0 en hardware modesto mediante exllamav3, y documenta un detalle tecnico relevante para quien quiera hacer fine-tuning con exl3-qlora sobre esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal con sliding-window attention) |
| Parametros totales | 1.409.006.592 (segun safetensors del repo cuantizado); el nombre indica 4B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la model card menciona validacion con prompts de mas de 512 tokens, sin cifra oficial) |
| Tipos de cuantizacion | EXL3 a 4,00 bpw, con lm_head a 6 bits; codebook mul1; calibracion de 250 filas x 2048 columnas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3 1.6.7) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Spark2_5ForCausalLM. La model card no detalla el numero de capas, dimensiones ocultas ni cabezas de atencion, pero las notas de validacion confirman el uso de atencion de ventana deslizante, ya que se comprueba la paridad de forward en prompts cortos y en prompts de mas de 512 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

Esta publicacion concreta no es un modelo entrenado desde cero, sino una cuantizacion. Se genero con exllamav3 1.6.7 aplicando un codebook mul1, escalas de salida automaticas y un conjunto de calibracion de 250 filas por 2048 columnas, con el lm_head en 6 bits para preservar la calidad de la distribucion de salida. La model card incluye una nota tecnica relevante para fine-tuning: con UnstableLlama/exl3-qlora debe configurarse `dequant_mode: legacy`, porque la ruta `fast` aplica transformadas de Hadamard 128x128 y de signo sobre las activaciones en bf16 y provoca deriva suficiente para fallar las comprobaciones de paridad; la ruta `legacy` reconstruye pesos fp16 completos y alcanza un 100,0% de coincidencia de argmax (cos=1,000000) en prompts cortos y de mas de 512 tokens.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Modelo base, sin ajuste de instrucciones: no incorpora por si mismo un formato de chat ni un modo de razonamiento conversacional entrenado.
- Razonamiento y codigo: capacidad no documentada en la informacion disponible; al ser un modelo base, el rendimiento dependera del prompt y del fine-tuning posterior.
- Tool calling / function calling: no disponible de forma nativa en un modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria ajuste o prompting estructurado.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Capacidad especial: cuantizacion EXL3 optimizada para inferencia rapida con exllamav3, con soporte documentado para fine-tuning mediante exl3-qlora en modo legacy.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: al ocupar 2,8 GB en disco y estar cuantizado a 4,00 bpw, el modelo cabe en GPUs con 8 GB de VRAM o menos y permite prototipar generacion de texto bilingue sin infraestructura dedicada.
- Base para fine-tuning con QLoRA: la model card documenta explicitamente el flujo con exl3-qlora y `dequant_mode: legacy`, lo que lo hace adecuado para adaptar el modelo a dominios concretos en ingles o chino con recursos limitados.
- Generacion de texto en chino e ingles en aplicaciones de contenido: blogs, resumenes o borradores, aprovechando el soporte bilingue declarado.
- Servicio de generacion de texto de bajo coste: con exllamav3 se puede desplegar un endpoint de completion para tareas de relleno, parafraseo o continuacion de texto donde no se requiere un modelo instruido.
- Experimentacion academica con cuantizacion: sirve para comparar la calidad de EXL3 a 4,00 bpw frente a los pesos originales en tareas de perplejidad y generacion, dado que el autor documenta pruebas de paridad de forward.
- Pipeline de evaluacion de modelos base: util como checkpoint ligero para pruebas de infraestructura (throughput, latencia, integracion con exllamav3) antes de escalar a modelos mayores.
- Prototipos de asistentes conversacionales: aunque es un modelo base, puede usarse con prompting few-shot para experimentar con dialogos simples en ingles y chino antes de invertir en un modelo instruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de paridad de forward para fine-tuning (100,0% de argmax, cos=1,000000 en prompts cortos y de mas de 512 tokens con `dequant_mode: legacy`), no metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB o menos para los pesos a 4,00 bpw, mas la cache KV, que depende de la longitud de contexto y del numero de capas (no documentado).
- GPU recomendadas: cualquier GPU compatible con exllamav3; para un modelo de este tamano son suficientes tarjetas de gama media como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, asi como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 6-8 GB de VRAM o mas, dado el tamano de los pesos.
- Opciones de despliegue: exllamav3 es la libreria nativa del formato EXL3. No se garantiza compatibilidad con llama.cpp, Ollama o vLLM, ya que el formato EXL3 es especifico de exllamav3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Base-exl3-4.00bpw (este) | 1.409.006.592 segun safetensors; nombre indica 4B | no disponible | EXL3 4,00 bpw | apache-2.0 | Hugging Face, 260 descargas |
| XHToken/Spark-X2.6-4B-Base (original) | no disponible | no disponible | pesos completos | apache-2.0 (segun metadatos del derivado) | Hugging Face |
| Alternativas de 4B con licencia Apache 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo original ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no responde de forma fiable a instrucciones conversacionales sin prompting adecuado o fine-tuning.
- El recuento real de parametros (1.409.006.592) no coincide con el "4B" del nombre; conviene verificar la model card del modelo original antes de asumir capacidades.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin mitigaciones documentadas.
- Sesgos no documentados; no hay informacion sobre la composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; verificar la model card original.
- El formato EXL3 solo es compatible con exllamav3, lo que limita las opciones de despliegue y la portabilidad frente a GGUF o safetensors estandar.
- Para fine-tuning con exl3-qlora es obligatorio `dequant_mode: legacy`; la ruta `fast` falla las comprobaciones de paridad en esta arquitectura.
- No hay informacion sobre la longitud de contexto oficial, lo que dificulta planificar aplicaciones con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ntsq/Spark-X2.6-4B-Base-exl3-4.00bpw
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Libreria exllamav3: no disponible en la informacion proporcionada
- Repositorio exl3-qlora (UnstableLlama): no disponible como enlace directo en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
