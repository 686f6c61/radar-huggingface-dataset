# soiyu/Qwen3.5-4B-Novel-DeAI-v7.3

## Resumen

Qwen3.5-4B-Novel-DeAI-v7.3 es un ajuste fino (fine-tuning) de Qwen/Qwen3.5-4B orientado a una tarea muy concreta: reescribir texto generado por modelos de lenguaje en chino para eliminar los rasgos estilisticos tipicos de la escritura artificial ("de-AI") en el contexto de la novela web china (网文). Lo desarrolla el usuario soiyu y se publica bajo licencia Apache-2.0.

El modelo parte de la arquitectura Qwen3.5 de 4B parametros y aplica un pipeline de SFT seguido de dos fases de ORPO (una orientada a evitar el copiado literal del original y otra de fidelidad y destilacion on-policy). El resultado se distribuye como pesos BF16 fusionados (~9,32 GB), un adaptador LoRA PEFT independiente (247,76 MB) y un LoRA en formato GGUF F16 (129,9 MB) que puede montarse sobre una cuantizacion comun Q4_K_M del modelo base.

Su relevancia es acotada pero clara: cubre un nicho de post-procesado editorial en chino donde los modelos generalistas tienden a producir prosa formulaica, y lo hace con un modelo de 4B que cabe en GPU de consumo (6 GB de VRAM con la variante GGUF + LoRA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con modulos de atencion, Gated DeltaNet y SwiGLU |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de despliegue usan 4096 tokens |
| Tipos de cuantizacion | BF16 (pesos fusionados), LoRA F16 en GGUF; compatible con Q4_K_M y Q8_0 del modelo base |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado), PEFT LoRA, GGUF (LoRA F16) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del base Qwen3.5-4B, que combina capas de atencion clasica con modulos Gated DeltaNet (una variante de atencion lineal/estado recurrente) y bloques SwiGLU. El ajuste se aplica sobre las 12 clases de modulos de proyeccion (Attention, Gated DeltaNet y SwiGLU) con LoRA de rango r=32 y alpha=64.

El entrenamiento sigue tres etapas: primero SFT sobre corpus de reescritura de novela web en chino; despues una fase ORPO orientada a penalizar el copiado literal del texto de entrada ("anti-copia"); y finalmente una fase v7.3 de ORPO con objetivos de fidelidad y destilacion on-policy. Los pesos se fusionan en Float32 de forma exacta y se exportan a BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Una innovacion operativa destacable es el diseno de inferencia: el modelo se entrena sin modo de razonamiento, por lo que exige desactivar el pensamiento (etiquetas think) en la plantilla de chat, y recomienda procesar el texto por bloques de 280-350 caracteres chinos para evitar que un modelo de 4B degrade la calidad en la segunda mitad de entradas largas.

## Capacidades

- Generacion de texto en chino orientada a reescritura estilistica de novela web.
- Eliminacion de marcadores de "AI-ismo": paralelismos negativos del tipo "no es A, sino B", guiones explicativos, narracion psicologica explicita, comparaciones "como si", cierres filosoficos de parrafo y dialogos demasiado pulidos.
- Reescritura con preservacion de entidades: nombres, cifras, relaciones causales y titulos entre comillas angulares (《》).
- Control de longitud relativa: mantiene entre el 85 % y el 105 % del original en escenas normales, con compresion permitida al 60-85 % solo en parrafos de relleno.
- Preservacion de estructura: numero de parrafos, saltos de linea, lineas en blanco y sangria inicial.
- Conversacional con plantilla de chat; compatible con endpoints tipo OpenAI.
- Soporte de adaptador LoRA independiente sobre el modelo base.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- No dispone de modo de razonamiento activo; el pensamiento debe desactivarse obligatoriamente.

## Casos de uso

- Post-edicion de novelas web generadas por IA: el modelo reescribe capitulos completos por bloques de 280-350 caracteres para reducir la deteccion de texto artificial, con una tasa media de humanidad del 86,52 % medida con la API Tencent Zhuque sobre 10 capitulos de 2.128-3.815 caracteres.
- Control de calidad editorial en plataformas de ficcion: integrado como paso previo a la publicacion para filtrar "AI-ismos" y reducir el porcentaje de fragmentos con marcadores duros de IA (2,16 % en la evaluacion del autor).
- Reescritura de dialogos: el prompt del sistema exige recomponer el orden de las clausulas y diferenciar el registro de cada personaje (muletillas, pausas, elisiones, interrupciones), lo que resulta util en escenas con varios interlocutores.
- Normalizacion de estilo en traduccion o adaptacion: al preservar entidades, cifras y estructura de parrafos, puede usarse para homogeneizar el tono de textos ya traducidos sin alterar el contenido factual.
- Despliegue en servidor modesto: con la variante GGUF + LoRA F16 (129,9 MB) sobre Qwen3.5-4B-Q4_K_M, el autor reporta 43-50 tokens por segundo en 6 GB de VRAM, adecuado para procesar lotes de capitulos en una estacion de trabajo.
- Servicio de API interno: con vLLM (dtype bfloat16, max-model-len 4096) se expone un endpoint compatible con OpenAI para que un pipeline editorial encole bloques de texto y reciba las reescrituras.
- Prototipado de herramientas de escritura asistida: el adaptador LoRA permite comparar el comportamiento del base frente al ajustado sin duplicar los 9,3 GB de pesos completos.

## Benchmarks y rendimiento

Evaluacion del autor sobre 10 capitulos completos de novela web en chino (2.128-3.815 caracteres, generos variados: policial, xianxia, romance contemporaneo, intriga politica, ciencia ficcion, renacimiento, fantasia, epoca antigua, sobrenatural y post-apocaliptico), medida con la API Tencent Zhuque y pipeline Clean-Chunk:

| Version | Humanidad media por capitulo | Humanidad por segmento | Proporcion de IA dura | Capitulos sin IA dura | Capitulos 100 % humanos | Retencion de entidades clave |
|---|---:|---:|---:|---:|---:|---:|
| Borrador IA original (RAW) | 0,00 % | 0,00 % (0/120) | 50,34 % | 0/10 | 0/10 | no disponible |
| 4B-ORPO-v7.2 (Clean-Chunk) | 80,45 % | 83,18 % (89/107) | 4,31 % | 6/10 | 3/10 | 49/50 (98 %) |
| 4B-ORPO-v7.3 (este modelo) | 86,52 % | 87,50 % (91/104) | 2,16 % | 8/10 | 4/10 | 50/50 (100 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los datos anteriores proceden del propio autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM para pesos BF16 fusionados: aproximadamente 9,32 GB de pesos, por lo que se necesita una GPU de 16 GB o mas para inferencia comoda (por ejemplo RTX 4080/4090, A10, L4, A100, H100).
- VRAM con LoRA GGUF F16 sobre Qwen3.5-4B-Q4_K_M: el autor indica 6 GB de VRAM, lo que permite ejecucion en GPU de consumo como RTX 3060 6 GB, RTX 4060 Ti 8 GB o superiores.
- Cuantizaciones adicionales: el autor indica que los pesos fusionados pueden convertirse a Q4_K_M o Q8_0 en GGUF, aunque no publica mediciones propias de esas variantes.
- Despliegue: transformers (con `Qwen3_5ForConditionalGeneration` y `trust_remote_code=True`), vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 4096`) y llama.cpp (`llama-server -m ... --lora ... -ngl 99 -c 4096 --reasoning off --reasoning-budget 0`). Tambien se menciona SGLang como compatible en la descripcion del modelo.
- Rendimiento reportado: 43-50 tokens por segundo en la configuracion GGUF + LoRA con 6 GB de VRAM. No se reportan latencias para la variante BF16 en vLLM.
- Parametros de muestreo recomendados: temperature 0,62-0,72, top_p 0,90, min_p 0,0, repetition_penalty 1,08 y max_new_tokens de 640 en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Novel-DeAI-v7.3 | 4B | no disponible (ejemplos con 4096) | Reescritura de novela web en chino, eliminacion de estilo IA | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| 4B-ORPO-v7.2 (version anterior del autor) | 4B | no disponible | Misma tarea, iteracion previa | Apache-2.0 (segun modelo base) | No referenciada con ID propio en la informacion disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en chino y orientado a novela web; su uso en otros generos o idiomas no esta validado.
- Requiere desactivar el modo de razonamiento de forma obligatoria; si se deja activado, el comportamiento puede degradarse porque el entrenamiento se hizo sin trazas de pensamiento.
- La ventana de contexto util es limitada en la practica: el autor recomienda bloques de 280-350 caracteres chinos porque en entradas de 3.000 caracteres el modelo de 4B tiende a reutilizar el texto original en la segunda mitad.
- Riesgo de alucinacion y de invencion de contenido: el prompt del sistema prohibe explicitamente inventar tramas, pero no hay evaluacion independiente de la tasa de invencion.
- Los resultados de humanidad (86,52 %) proceden de una evaluacion del propio autor con la API Tencent Zhuque sobre 10 capitulos; no son una validacion externa ni garantizan el mismo resultado en otros generos o estilos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del base Qwen3.5-4B, no evaluados en esta ficha.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por terceros.
- Al cargar solo el LoRA hay que usar `Qwen3_5ForConditionalGeneration` y no `AutoModelForCausalLM`, segun advierte el autor, para no perder las claves del adaptador.
- El uso de `trust_remote_code=True` implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soiyu/Qwen3.5-4B-Novel-DeAI-v7.3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
