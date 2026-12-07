# shambhuraje/Llama-3.2-1B-no-robots-GGUF

## Resumen

Llama-3.2-1B-no-robots es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario independiente shambhuraje. Su objetivo es producir conversaciones con un tono mas natural y humano, alejado del estilo "asistente corporativo" tipico de los modelos alineados de forma estandar. Para ello se entrena sobre el dataset HuggingFaceH4/no_robots, compuesto por conversaciones escritas por personas y no generadas por modelos.

El modelo conserva la arquitectura transformer densa del Llama 3.2 original, con 1.235.814.432 parametros totales (aproximadamente 1,2 mil millones) y una ventana de contexto nativa de 128.000 tokens en el modelo base, aunque el entrenamiento del ajuste se realizo con una longitud de contexto de 1024 tokens. Se distribuye unicamente en formato GGUF, con una unica cuantizacion Q4_K_M de aproximadamente 808 MB, lo que lo hace ejecutable en CPU, portatiles y dispositivos de gama baja.

Su relevancia actual radica en dos factores: el coste de entrenamiento extremadamente bajo (500 pasos de QLoRA sobre una unica GPU RTX 2050 con 4 GB de VRAM) y su orientacion a un registro conversacional mas espontaneo. Es un ejemplo representativo de la corriente de micro-ajustes accesibles que buscan modificar el estilo de respuesta mas que ampliar capacidades. No obstante, su licencia efectiva es no comercial debido a la licencia del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2), decoder-only |
| Parametros totales | 1.235.814.432 (~1,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 1.024 tokens durante el entrenamiento del ajuste |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License; uso efectivo no comercial por la licencia CC BY-NC 4.0 del dataset no_robots |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only denso de la familia Llama 3.2, con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste se realizo mediante QLoRA en 4 bits usando las herramientas de Unsloth, partiendo de la copia cuantizada del modelo base que distribuye Unsloth. La configuracion de LoRA emplea rango 16, alpha 16, dropout 0 y se aplica a todas las capas lineales.

El entrenamiento consistio en 500 pasos con tasa de aprendizaje 2e-4 y scheduler coseno, tamano de lote 1 con acumulacion de gradiente de 8, y longitud de contexto de 1024 tokens. Todo el proceso se ejecuto en una unica GPU RTX 2050 con 4 GB de VRAM. El dataset HuggingFaceH4/no_robots contiene conversaciones multi-turno escritas por anotadores humanos, sin respuestas generadas por modelos, lo que explica el objetivo de estilo. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO; el ajuste es exclusivamente supervisado (SFT) sobre pares instruccion-respuesta.

## Capacidades

- Generacion de texto conversacional en ingles con un registro mas coloquial y menos formulario que el modelo base.
- Dialogo multi-turno de caracter general: preguntas cotidianas, explicaciones breves, recomendaciones y conversacion abierta.
- Respuestas con tono humano y menor uso de estructuras de "asistente" (listas de advertencias, disclaimers, formulas de cortesia repetitivas).
- Capacidades basicas de razonamiento y matematicas heredadas del modelo base, limitadas por el tamano de 1,2 B de parametros.
- Soporte de instrucciones y formato de chat de Llama 3.2 (etiquetas de rol del template oficial).
- Capacidad multilingue muy limitada: el modelo esta declarado solo para ingles y el ajuste se realizo sobre datos en ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Chatbot de compania o entretenimiento: el ajuste prioriza un tono natural, por lo que encaja en asistentes conversacionales informales, personajes o demos de dialogo donde importa mas la fluidez que la precision factual.
- Prototipado rapido en local: al ocupar unos 808 MB en Q4_K_M, permite iterar sobre prompts y plantillas de dialogo en un portatil sin GPU dedicada, usando Ollama o llama.cpp.
- Educacion y practica de idiomas (ingles): puede mantener conversaciones sencillas y corregir o reformular frases en un registro coloquial, adecuado para ejercicios de conversacion de nivel basico.
- Generacion de respuestas de estilo humano para investigacion: util como linea base en estudios sobre naturalidad, deteccion de texto generado o evaluacion de sesgos de estilo en modelos pequenos.
- Asistente embebido en aplicaciones de escritorio: su tamano permite integrarlo en herramientas tipo LM Studio o Jan para tareas de redaccion breve, resumenes cortos y reformulacion de texto.
- Filtrado y generacion de datos sinteticos de bajo coste: puede emplearse para producir borradores de respuestas conversacionales que luego se revisan o se usan como semilla en pipelines de anotacion, dado su bajo coste de inferencia.
- Experimentacion docente: sirve como ejemplo reproducible de un pipeline completo de QLoRA con Unsloth sobre hardware de consumo, util en cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no fue evaluado en benchmarks formales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el archivo Q4_K_M (~808 MB) mas el overhead de contexto y del runtime; en la practica, entre 1 y 2 GB segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; el propio autor lo entreno en una RTX 2050 de 4 GB. Funciona tambien en GTX 1650, RTX 3050, RTX 4060 y superiores sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas y en iGPU con memoria compartida suficiente.
- Ejecucion en CPU: viable con llama.cpp u Ollama; el modelo es lo bastante pequeno para obtener velocidades interactivas en CPU de escritorio.
- Opciones de despliegue: Ollama (`ollama run hf.co/shambhuraje/Llama-3.2-1B-no-robots-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf shambhuraje/Llama-3.2-1B-no-robots-GGUF --jinja`), LM Studio y Jan. vLLM y TGI no estan documentados para este repositorio, aunque podrian servir el modelo si se convierte a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Llama-3.2-1B-no-robots (este) | ~1,2 B | 128k (base); 1.024 en ajuste | GGUF Q4_K_M | Llama 3.2 + no comercial por dataset | Conversacion con tono humano |
| meta-llama/Llama-3.2-1B-Instruct | ~1,2 B | 128k | safetensors, GGUF | Llama 3.2 Community License | Asistente general alineado |
| Qwen2.5-1.5B-Instruct | ~1,5 B | 32k | safetensors, GGUF | Apache 2.0 | Asistente general multilingue |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8k | safetensors, GGUF | Apache 2.0 | Asistente compacto para dispositivo |

Frente al modelo base, este ajuste no amplia capacidades sino que modifica el estilo de respuesta; frente a alternativas como Qwen2.5-1.5B-Instruct o SmolLM2-1.7B-Instruct, ofrece una licencia mas restrictiva (no comercial por herencia del dataset) y menor cobertura de idiomas, a cambio de un registro conversacional especifico. No se dispone de datos de rendimiento comparativo porque no se publicaron benchmarks.

## Limitaciones y advertencias

- Razonamiento, matematicas y recuperacion de hechos claramente inferiores a modelos de mayor tamano; es un modelo de 1,2 B de parametros.
- Entrenado sobre un dataset pequeno y solo en ingles; puede producir respuestas incoherentes o inventar datos con facilidad (riesgo de alucinacion elevado).
- El ajuste uso una longitud de contexto de 1024 tokens, por lo que el rendimiento mas alla de esa ventana no esta garantizado aunque el modelo base soporte 128k.
- Licencia efectivamente no comercial: aunque el modelo base usa la Llama 3.2 Community License, el dataset no_robots es CC BY-NC 4.0 y el autor declara el modelo para uso no comercial. Verificar antes de cualquier despliegue productivo.
- No hay evaluacion formal de sesgos ni de seguridad; al entrenarse para un tono mas coloquial puede reducir las salvaguardas de estilo del modelo alineado original.
- Unica cuantizacion disponible (Q4_K_M); no se ofrecen versiones en safetensors ni otras precisiones en el repositorio.
- Solo 2 likes y unas 1.485 descargas en el momento de la consulta: proyecto individual sin mantenimiento ni soporte documentado.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shambhuraje/Llama-3.2-1B-no-robots-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/shambhuraje-jagadale-939410244/
- GitHub del autor: https://github.com/Shambhuraje1919
- Kaggle del autor: https://www.kaggle.com/shambhurajejagadale
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
