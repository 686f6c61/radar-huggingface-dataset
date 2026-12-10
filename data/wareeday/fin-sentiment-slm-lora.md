# Wareeday/fin-sentiment-slm-lora

## Resumen

Wareeday/fin-sentiment-slm-lora es un ajuste fino (fine-tuning) del modelo Llama-3.2-3B-Instruct, publicado por el usuario Wareeday en Hugging Face. El nombre del repositorio sugiere que el objetivo es el analisis de sentimiento en el dominio financiero (fin-sentiment), aunque la model card no documenta explicitamente la tarea, el dataset de entrenamiento ni los resultados obtenidos. El modelo se ha entrenado con la libreria Unsloth, que acelera el entrenamiento de modelos Llama en aproximadamente 2x segun el propio autor.

Tecnicamente, se trata de un derivado de Llama 3.2 3B Instruct, un transformer decoder-only de Meta con 3.210 millones de parametros y una ventana de contexto de 128.000 tokens. El ajuste se realizo sobre la version cuantizada en 4 bits de Unsloth (bnb-4bit), lo que indica que el entrenamiento se llevo a cabo con QLoRA o LoRA sobre una base ya cuantizada. El repositorio ocupa 0,1 GB, un tamano coherente con la publicacion de solo los adaptadores LoRA y no de los pesos completos.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, no incluye resultados de evaluacion, y la model card es practicamente una plantilla autogenerada por Unsloth. Se documenta aqui como ejemplo de fine-tuning ligero sobre Llama 3.2 3B para tareas de sentimiento financiero, pero cualquier uso en produccion requeriria una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptadores LoRA |
| Parametros totales | 3.210 millones (modelo base Llama 3.2 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | Base entrenada en bnb-4bit; el repo publica adaptadores LoRA (safetensors) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); compatible con transformers y TGI |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA), RoPE y una ventana de contexto de 128.000 tokens. Sobre esta base, Wareeday aplico un ajuste fino supervisado (SFT) utilizando Unsloth y TRL, segun las etiquetas del repositorio. El entrenamiento se realizo sobre la variante `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, es decir, una version del modelo ya cuantizada a 4 bits con bitsandbytes, lo que implica que el fine-tuning se hizo con QLoRA (adaptadores de bajo rango sobre pesos congelados en 4 bits).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni hiperparametros como rango LoRA, alpha o learning rate. La model card no documenta ninguna innovacion tecnica adicional mas alla del uso de Unsloth para acelerar el entrenamiento. El tamano del repositorio (0,1 GB) confirma que se publican unicamente los adaptadores, no los pesos fusionados.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, presumiblemente orientado a analisis de sentimiento financiero segun el nombre del repositorio, aunque no verificado.
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidad multilingue limitada: la model card declara solo ingles, aunque el modelo base soporta oficialmente ocho idiomas.
- No se documenta thinking mode, vision ni audio.
- No se documenta soporte de agentes ni multi-step reasoning especifico mas alla del heredado del base.

## Casos de uso

- Analisis de sentimiento de noticias financieras: clasificar titulares y articulos en positivo, negativo o neutro. El modelo, si el fine-tuning cumple lo que sugiere su nombre, estaria especializado en vocabulario financiero, aunque no hay evaluacion que lo confirme.
- Clasificacion de sentimiento en redes sociales financieras: procesar tweets o posts sobre acciones y criptomonedas para generar senales agregadas de mercado.
- Procesamiento de informes trimestrales: extraer el tono de secciones de resultados empresariales para alimentar dashboards de analistas.
- Filtrado de resenas de productos financieros: clasificar opiniones de usuarios sobre apps bancarias o servicios de inversion.
- Prototipado rapido de pipelines de NLP financiero: al ser un modelo de 3B parametros con adaptadores LoRA de 0,1 GB, es adecuado para experimentar en entornos con recursos limitados.
- Investigacion academica sobre fine-tuning eficiente: sirve como ejemplo de QLoRA con Unsloth sobre Llama 3.2 3B para comparar metodologias de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,5 GB para los pesos del modelo base (3.210 M parametros a 2 bytes).
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 2,0-2,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para FP16; cualquier GPU con 4 GB o mas para cuantizacion 4 bits.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 6 GB o mas en FP16 y con 4 GB en 4 bits.
- Opciones de despliegue: transformers (cargando base + adaptadores LoRA), llama.cpp (requiere fusionar y convertir a GGUF), Ollama, vLLM y TGI (etiqueta text-generation-inference presente en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wareeday/fin-sentiment-slm-lora | 3.210 M | 128.000 | Apache 2.0 | Hugging Face (0 descargas) | Adaptadores LoRA, sin evaluacion publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 128.000 | Llama 3.2 Community License | Hugging Face (ampliamente usado) | Modelo base oficial, con evaluacion publicada |
| Qwen/Qwen2.5-3B-Instruct | 3.090 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa Apache 2.0 con buen rendimiento en tareas multilingues |
| google/gemma-2-2b-it | 2.610 M | 8.192 | Gemma Terms of Use | Hugging Face | Menor contexto, licencia mas restrictiva |

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no especifica la tarea exacta, el dataset, los hiperparametros ni los resultados, lo que impide validar su calidad.
- Riesgo elevado de alucinacion: es un modelo de 3B parametros sin evaluacion publicada; en tareas financieras, donde la precision es critica, no deberia usarse sin validacion humana.
- Sesgos desconocidos: no se ha documentado ningun analisis de sesgos; el modelo base Llama 3.2 ya presenta sesgos conocidos que el fine-tuning puede amplificar.
- Limitacion idiomatica: la model card declara solo ingles, aunque el base soporta mas idiomas; el fine-tuning podria haber degradado el rendimiento en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.2 tiene su propia licencia (Llama 3.2 Community License) que impone restricciones adicionales; es necesario verificar la compatibilidad antes de un uso comercial.
- Modelo practicamente sin uso ni validacion por la comunidad (0 descargas, 0 likes): no hay evidencia externa de su funcionamiento.
- Publicado solo como adaptadores LoRA: requiere cargar el modelo base y aplicar los adaptadores, lo que anade complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Wareeday/fin-sentiment-slm-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Modelo original Llama 3.2 3B Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
