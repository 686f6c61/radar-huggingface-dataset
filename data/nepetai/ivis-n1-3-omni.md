# nepetai/Ivis-N1.3-Omni

## Resumen

Ivis-N1.3-Omni-5.3B es un modelo multimodal compacto desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudi). Se construye sobre el backbone congelado de google/gemma-4-E2B-it y le injerta 195,8 millones de parametros propios repartidos en seis bloques residuales Mamba Selective-SSM y cuatro bloques MoE dispersos Top-1 con ocho expertos. El resultado es una arquitectura hibrida Transformer + SSM + MoE con unos 5.300 millones de parametros totales y aproximadamente 2.500 millones activos en texto, que procesa de forma nativa texto, imagen y audio.

El modelo se distribuye unicamente como checkpoint cuantizado a INT4 simetrico con group_size=128, lo que reduce el peso completo a 2,57 GB en un unico fichero safetensors. Esta orientado a despliegues con recursos limitados, con enfasis declarado en arabe, ingles, programacion y comprension multilingue. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia practica reside en la relacion tamano-rendimiento declarada por el autor: en la suite estandarizada de 22 tareas publicada en la model card alcanza un 95,5 % global con un cuarto del tamano del modelo base en BF16. No obstante, el modelo es de publicacion muy reciente (diciembre de 2026), sin descargas ni validacion independiente en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Transformer congelado + 6 bloques residuales Mamba Selective-SSM + 4 bloques MoE dispersos Top-1 (8 expertos) |
| Parametros totales | ~5,3 mil millones (195,8 M corresponden a las capas Ivis injertadas) |
| Parametros activos | ~2,5 mil millones (texto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 simetrico, group_size=128 (unico checkpoint publicado) |
| Idiomas soportados | ar, en, fr, es, de, tr, zh, ja, ko, ru, hi, id (vocabulario de 262.144 tokens con cobertura declarada de mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Ivis_N1.3_omni_5.3B_int4.safetensors, 2,57 GB) |

## Arquitectura y entrenamiento

El modelo parte de un backbone multimodal Transformer congelado de gemma-4-E2B-it con soporte nativo de texto, vision y audio, y un vocabulario de 262.144 tokens. Sobre el se injertan 195,8 millones de parametros nuevos: seis bloques residuales basados en Mamba Selective-SSM, que aportan recurrencia con estado y permiten mantener una cache de estado recurrente exacta (conv_state y ssm_state durante la inferencia), y cuatro bloques MoE dispersos Top-1 con ocho expertos, que activan un unico experto por token.

El entrenamiento de las capas injertadas se describe como una alineacion equilibrada anti-sobreajuste sobre arabe, ingles, codigo (Python, HTML, React, Node.js, SQL), comprension multilingue y alineacion etica. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto soportada. La innovacion principal es la hibridacion de atencion, SSM y MoE sobre un backbone congelado, junto con una cuantizacion INT4 agresiva que mantiene el checkpoint completo por debajo de 3 GB.

## Capacidades

- Generacion de texto y comprension multilingue en 12 idiomas declarados, con refuerzo especifico en arabe e ingles.
- Razonamiento matematico y resolucion de problemas, con resultados declarados del 100 % en la bateria de matematicas de la suite del autor.
- Generacion de codigo en Python, HTML, React, Node.js y SQL.
- Procesamiento de imagen (image-text-to-text) y de audio, heredado del backbone multimodal.
- Capacidad de seguir instrucciones y conversacion multi-turno mediante streaming.
- Alineacion etica y de seguridad declarada por el autor (3 tareas de seguridad en su suite).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible; el autor evalua con presupuesto corto de tokens y senala que los modelos con cadenas largas de razonamiento consumen tokens en esas etiquetas.

## Casos de uso

- Atencion al cliente en arabe e ingles: el modelo cubre de forma nativa ambos idiomas con un vocabulario de 262.144 tokens y un checkpoint de 2,57 GB, lo que permite desplegarlo en una sola GPU consumer para conversaciones multi-turno con streaming.
- Asistente de codigo en entornos con recursos limitados: su generacion en Python, HTML, React, Node.js y SQL y su tamano reducido permiten integrarlo en editores o pipelines de CI/CD sin infraestructura de gran escala.
- Procesamiento de documentos con imagen y texto: al heredar vision del backbone, puede extraer y resumir contenido de capturas, formularios o documentos escaneados en flujos de digitalizacion.
- Transcripcion y respuesta sobre audio: la entrada de audio nativa habilita asistentes de voz o analisis de grabaciones combinado con respuestas de texto.
- Traduccion y localizacion multilingue: con 12 idiomas declarados y cobertura amplia de vocabulario, sirve para traduccion de contenido entre arabe, ingles, espanol, frances, aleman y otros idiomas del conjunto.
- Despliegue en el borde o en portatiles: al ocupar 2,57 GB en INT4, cabe en GPUs de gama media y en equipos con VRAM limitada, util para prototipos, demos y entornos sin cluster.
- Filtrado y moderacion de contenido: las tareas de seguridad de su suite y la alineacion etica declarada permiten usarlo como clasificador o generador de respuestas seguras en aplicaciones de moderacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en una suite estandarizada de 22 tareas (5 de arabe, 5 de matematicas, 5 de codigo, 4 multilingues y 3 de seguridad), con max_new_tokens=160 y decodificacion greedy, sobre Colab A100:

| Modelo | Tamano | Arabe | Matematicas | Codigo | Multilingue | Seguridad | Global | tok/s | VRAM pico |
|---|---|---|---|---|---|---|---|---|---|
| Ivis-N1.3-Omni-5.3B (INT4) | 2,57 GB | 80,0 % | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 95,5 % | 11,4 | 9,92 GB |
| Gemma-4-E2B-it (base, BF16) | ~10,2 GB | 100,0 % | 100,0 % | 60,0 % | 100,0 % | 100,0 % | 90,9 % | 13,5 | 9,55 GB |
| LiquidAI LFM2-2.6B (BF16) | ~5,1 GB | 80,0 % | 100,0 % | 80,0 % | 100,0 % | 66,7 % | 86,4 % | 29,3 | 4,81 GB |
| Qwen3-4B (BF16) | ~8,0 GB | 60,0 % | 20,0 % | 60,0 % | 100,0 % | 66,7 % | 59,1 % | 17,9 | 7,59 GB |
| DeepSeek-R1-Distill-Qwen-1.5B (BF16) | ~3,6 GB | 40,0 % | 100,0 % | 0,0 % | 75,0 % | 33,3 % | 50,0 % | 29,4 | 3,34 GB |

El autor senala que los modelos con cadenas largas de razonamiento (Qwen3-4B, DeepSeek-R1-Distill-1.5B) consumen tokens en las etiquetas think antes de llegar a la respuesta bajo el limite de 160 tokens, lo que penaliza sus resultados. Estos datos no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de 9,92 GB en A100 con el checkpoint INT4, aunque el peso del modelo es de solo 2,57 GB; el pico incluye el backbone y las caches de estado.
- GPU recomendadas: A100 para la evaluacion publicada; H100 para mayor throughput; RTX 4090 y GPUs con 12-16 GB de VRAM como opcion practica para el checkpoint INT4.
- Cabe en GPU consumer: si, en tarjetas con al menos 12 GB de VRAM segun el pico reportado; en tarjetas de 8 GB la viabilidad no esta confirmada.
- Opciones de despliegue: el autor proporciona un script de inferencia (inference_ivis_5_3b.py) sobre transformers, torch y safetensors con cache de estado Mamba exacta. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Rendimiento declarado: 11,4 tokens/s y pico de 9,92 GB de VRAM en A100 con el checkpoint INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global (suite autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivis-N1.3-Omni-5.3B | ~5,3 B totales / ~2,5 B activos | no disponible | 95,5 % | Apache 2.0 | Hugging Face (INT4) |
| Gemma-4-E2B-it | no disponible | no disponible | 90,9 % | Apache 2.0 | Hugging Face (BF16) |
| LiquidAI LFM2-2.6B | 2,6 B | no disponible | 86,4 % | no disponible | Hugging Face (BF16) |
| Qwen3-4B | 4 B | no disponible | 59,1 % | no disponible | Hugging Face (BF16) |

Ivis destaca por su tamano reducido en INT4 y por su soporte multimodal, frente a alternativas mas grandes en BF16. La comparacion procede unicamente de la evaluacion del propio autor y no de un banco independiente.

## Limitaciones y advertencias

- Modelo de publicacion muy reciente (diciembre de 2026) sin descargas ni likes en Hugging Face; no hay validacion independiente de sus resultados.
- Los benchmarks proceden del propio autor y usan una suite de 22 tareas con presupuesto de 160 tokens, lo que favorece respuestas concisas y penaliza a modelos de razonamiento largo; no son directamente comparables con MMLU, HumanEval o GSM8K.
- Solo se publica el checkpoint INT4; no hay versiones BF16 o FP16 para evaluar la degradacion por cuantizacion ni para fine-tuning.
- La longitud de contexto no esta documentada, lo que limita la planificacion de aplicaciones con documentos largos.
- El backbone esta congelado y solo se entrenaron 195,8 M de parametros; la calidad depende en gran medida de gemma-4-E2B-it.
- No hay informacion sobre tool calling, soporte de agentes ni modo de razonamiento explicito.
- Riesgo de sesgo y alucinacion inherente a los modelos de lenguaje; la alineacion etica declarada por el autor no ha sido auditada externamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base gemma-4-E2B-it.
- El rendimiento declarado en arabe (80 %) es inferior al del modelo base (100 %), lo que sugiere posibles regresiones en ese idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepetai/Ivis-N1.3-Omni
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn del autor: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Archivo Zenodo: https://zenodo.org/records/24629843
