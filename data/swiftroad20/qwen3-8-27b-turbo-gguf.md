# swiftroad20/qwen3.8-27b-turbo-gguf

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU es un fine-tune de la familia Qwen 3.8 orientado a razonamiento, escritura creativa y uso general, publicado por el usuario swiftroad20 como quantizacion GGUF del modelo base de DavidAU. El modelo base se presenta como un "multi-stage tune" construido sobre Qwen 3.8 27B mediante las metodologias que el autor denomina Cold Fusion y Fable Fusion, con el objetivo declarado de reducir el consumo de tokens de razonamiento (hasta la mitad o una decima parte) manteniendo la calidad de salida. El repositorio contiene quantizaciones GGUF tanto "regulares" como "MTP" y la variante "Turbo Brilliance 50x V2 AGI".

El modelo tiene 26.895.998.464 parametros (aproximadamente 27B) y se distribuye bajo licencia Apache 2.0. La model card declara soporte para 16 idiomas, incluido el castellano, y capacidades multimodales de imagen-texto a texto segun el pipeline declarado. El autor afirma que el modelo supera al Qwen 3.8 27B base en siete benchmarks criticos, aunque no se aportan en la informacion disponible las tablas numericas completas ni la metodologia de evaluacion.

La relevancia de esta ficha radica en que se trata de un modelo derivado, no oficial, con afirmaciones de rendimiento muy agresivas y sin verificacion independiente en los datos proporcionados. Para un evaluador tecnico es importante distinguir entre las declaraciones del autor y los datos verificables: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el tamano del repo (492,8 GB) sugiere que contiene multiples variantes de quantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen 3.8 27B; detalles de atencion no disponibles) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en varias precisiones (se mencionan 4 bit y 8 bit; Q4KS citado; variantes "regular" y "MTP") |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 492,8 GB con multiples quants) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen 3.8 con aproximadamente 27B parametros, segun el recuento de safetensors del modelo base. El autor describe el proceso de entrenamiento como un "multi-stage tune" y "multi-state merge" sobre el modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, aplicando las metodologias Cold Fusion y Fable Fusion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Los datasets referenciados son DavidAU/Polar-STRICT-Datasets y DavidAU/F451-STRICT-Datasets.

El rasgo tecnico mas destacado que declara el autor es la reduccion del consumo de tokens de razonamiento: afirma que el modelo emplea entre la mitad y una decima parte de los tokens de "thinking" respecto al Qwen 3.8 27B estandar, manteniendo el detalle de salida. Tambien menciona el uso de etiquetas think para el modo de razonamiento. El modelo se presenta como "abliterated" y "uncensored", lo que implica que se han aplicado tecnicas de ablacion de direcciones de rechazo en el espacio de activaciones; este proceso no se documenta con detalle tecnico en la informacion proporcionada. No se aportan datos sobre innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto general y conversacional multi-turno.
- Razonamiento con modo de "thinking" (etiquetas think) y reduccion declarada de tokens de razonamiento.
- Escritura creativa, ficcion, narrativa y roleplaying, segun los tags del repositorio.
- Generacion de codigo (tag "coder" y "NEO-CODER" en el nombre del quant).
- Capacidades multimodales imagen-texto a texto segun el pipeline declarado (image-text-to-text).
- Soporte multilingue en 16 idiomas, incluido el castellano.
- El autor menciona en la model card un rendimiento destacado en tool calling, citando la pestana "community", aunque no se aportan datos numericos en la informacion disponible.
- Modelo "uncensored" y "abliterated": no aplica rechazos por contenido sensible en la misma medida que el modelo base.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta afinado especificamente para ficcion y roleplaying, con un estilo de salida detallado y sin las restricciones de contenido del modelo base, lo que lo hace adecuado para generar borradores de relatos, dialogos y tramas.
- Generacion de codigo en local: la variante NEO-CODER y el tag "coder" indican ajuste para tareas de programacion; al ser GGUF, puede desplegarse en estaciones de trabajo sin GPU de datacenter para asistencia de codigo offline.
- Razonamiento con presupuesto de tokens ajustado: la reduccion declarada de tokens de thinking permite usar el modelo en pipelines donde la latencia y el coste por token importan, como clasificacion compleja o extraccion estructurada.
- Despliegue en hardware de consumo: las quantizaciones de 4 bit permiten ejecutar un modelo de 27B en GPUs consumer de gama alta, habilitando prototipado local de asistentes conversacionales.
- Traduccion y procesamiento multilingue: con 16 idiomas declarados, puede emplearse en tareas de traduccion o atencion al cliente en varios idiomas, aunque la calidad por idioma no esta verificada en la informacion disponible.
- Investigacion sobre alineacion y censura: al ser un modelo "abliterated", resulta util para estudiar el efecto de la ablacion de rechazos en el comportamiento del modelo y en sus sesgos.
- Roleplaying y generacion de personajes: el ajuste especifico para ficcion y el modo uncensored lo orientan a aplicaciones de entretenimiento conversacional con personajes.

## Benchmarks y rendimiento

La model card cita cifras de ARC-C y ARC-E, pero no presenta una tabla completa de resultados por benchmark con la metodologia detallada. Los datos mencionados son:

| Benchmark | Valor declarado | Notas |
|---|---|---|
| ARC-C (8 bit) | 735 | Afirmado por el autor; 144 puntos por encima del Qwen 3.8 27B segun la card |
| ARC-C (4 bit) | 719 | Afirmado por el autor |
| ARC-E (8 bit) | superior a 880 | Afirmado por el autor |

No se han publicado en la informacion disponible tablas con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ni la comparacion numerica completa con Qwen 3.8 27B, Qwen 3.6-35B-A3B, Qwen 3.6 27B y Qwen 3.5 27B que el autor afirma superar. Estas cifras deben considerarse declaraciones del autor no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: para 27B en 4 bit, en torno a 16-18 GB; en 8 bit, en torno a 28-30 GB; en precision completa (bfloat16), aproximadamente 54 GB. Estimaciones orientativas basadas en el tamano; no confirmadas en la informacion disponible.
- GPU recomendadas: A100 40/80 GB o H100 para 8 bit y precision completa; RTX 4090 (24 GB) o RTX 3090 para las quantizaciones de 4 bit.
- Cabe en GPU consumer: si, en las variantes de 4 bit en GPUs con 24 GB o mas; las variantes de 8 bit requieren GPUs profesionales.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI si se dispone de los pesos en safetensors del modelo base; el repo incluye variantes MTP que pueden requerir soporte especifico del runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B TURBO Heretic GGUF) | ~27B | no disponible | Apache 2.0 | GGUF en HF | Fine-tune derivado, sin verificacion independiente |
| Qwen 3.8 27B (base oficial) | ~27B | no disponible | segun modelo oficial | safetensors y GGUF oficiales | Referencia declarada por el autor; el fine-tune afirma superarlo en 7 benchmarks |
| Qwen 3.6 27B | ~27B | no disponible | segun modelo oficial | HF | Citado por el autor como superado en benchmarks |
| Qwen 3.6-35B-A3B | ~35B totales (MoE) | no disponible | segun modelo oficial | HF | Citado por el autor como superado en benchmarks |

No se dispone de datos numericos comparativos verificables en la informacion proporcionada; la comparativa se limita a lo que el autor declara.

## Limitaciones y advertencias

- Las cifras de benchmarks (ARC-C 735, ARC-E superior a 880) son declaraciones del autor sin verificacion independiente ni metodologia publicada en la informacion disponible.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que limita la evidencia de uso real.
- Modelo "abliterated" y "uncensored": puede generar contenido sensible, ofensivo o inapropiado sin los filtros del modelo base; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado por el ajuste orientado a creatividad y por la ausencia de evaluaciones de factualidad.
- La licencia Apache 2.0 del repositorio no garantiza que los pesos derivados del modelo base Qwen no esten sujetos a las condiciones de la licencia original de Qwen; conviene verificar la licencia del modelo base antes de uso comercial.
- No se documenta la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- El proceso de cuantizacion GGUF puede degradar la calidad respecto a bfloat16; el autor afirma que la variante de 4 bit mantiene 719 en ARC-C, pero no hay verificacion externa.
- La reduccion de tokens de razonamiento puede implicar menor profundidad en tareas que requieren cadenas de pensamiento largas; no hay evaluaciones que lo confirmen.
- El modelo es un derivado de terceros (swiftroad20 sobre DavidAU), no un lanzamiento oficial de Qwen; el soporte y la trazabilidad son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/swiftroad20/qwen3.8-27b-turbo-gguf
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor del modelo base: https://huggingface.co/DavidAU
- Coleccion Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Variante 27B Heretic v2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante 27B no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Dataset Polar-STRICT: https://huggingface.co/datasets/DavidAU/Polar-STRICT-Datasets
- Dataset F451-STRICT: https://huggingface.co/datasets/DavidAU/F451-STRICT-Datasets
