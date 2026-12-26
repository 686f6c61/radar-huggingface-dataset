# Strumcat/high-strength-sushi-v2-4B

## Resumen

high-strength-sushi-v2-4B es un modelo de lenguaje conversacional de tipo instruct de 4.013.604.864 parametros (4,01B) publicado por el autor Strumcat en Hugging Face. Se ha obtenido a partir de una version anterior del mismo proyecto, `high-strength-sushi` (87,6M parametros), mediante *upcycling* de anchura y profundidad preservador de la funcion: se engorda y se profundiza la red manteniendo el comportamiento inicial, y despues se entrena en tareas de conversacion.

Resuelve el problema basico de generacion de texto y dialogo en ingles con un formato de turnos propio y etiquetas personalizadas. Su relevancia es limitada y muy experimental: no es un modelo de produccion, es una arquitectura propia (no compatible con transformers) de contexto muy corto (512 tokens) y con un entrenamiento minimo de 200 pasos (13,11M tokens) en una sola H100. Aun asi, es un ejemplo interesante de experimento reproducible de upcycling y de entrenamiento de bajo presupuesto.

El modelo tiene 30 capas, 24 cabezas de atencion, dimension de embedding de 3072 y MLP con SwiGLU y RMSNorm. Usa el tokenizador `o200k_base` de tiktoken. El autor advierte con humor de sus limitaciones: cierra sus turnos con las etiquetas aprendidas, pero "no sabe cual es la capital de Francia: dice Lyon". Licencia BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer propio (custom, no transformers) con SwiGLU MLP y RMSNorm |
| Parametros totales | 4.013.604.864 (4,01B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`model_4b_tagged.safetensors`) y PyTorch (`model_4b_tagged.pt`, checkpoint de entrenamiento completo), bf16 |

Otras especificaciones: 30 capas, 24 cabezas, dimension de embedding de 3072, tokenizador tiktoken `o200k_base`, pesos atados (`lm_head.weight` comparte tensor con `tok_emb.weight`). Requiere el archivo `llm_4b.py` incluido en el repositorio para definir `LLMConfig` y `TinyLLM4B`. Tamano del repositorio: 17,3 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura propia con 30 capas, 24 cabezas de atencion, dimension de embedding de 3072, FFN SwiGLU y normalizacion RMSNorm. No es un modelo compatible con la libreria `transformers`: para cargarlo hace falta el codigo `llm_4b.py` publicado en el propio repositorio, que define la configuracion y la clase del modelo. Los pesos estan en bf16 y la cabeza de salida (`lm_head`) esta atada a la matriz de embeddings de tokens, por lo que no se almacena por separado en el fichero safetensors.

Se crea por *upcycling* de anchura y profundidad preservador de la funcion desde `high-strength-sushi` (87,6M parametros), lo que permite partir de una red mas pequena y expandirla a 4,01B conservando la funcion inicial antes de seguir entrenando. El entrenamiento se hizo sobre una mezcla 1:1 de FineWeb (texto web) y conversaciones etiquetadas procedentes de SmolTalk (`everyday-conversations` y `smol-magpie-ultra`), OASST2 y UltraChat 200k. Se ejecuto en una Maquina Modal con GPU H100 durante 200 pasos (13,11M tokens) en aproximadamente 24 minutos, partiendo del checkpoint de 4,01B ya expandido. La perdida de validacion en FineWeb bajo de 4,7048 a 4,6620 y la de instrucciones etiquetadas de 3,5101 a 3,0057. No hay indicios de RLHF ni de DPO en la informacion disponible.

La innovacion tecnica destacable no es de inferencia, sino de metodo: demostrar que se puede hacer upcycling funcional de un modelo pequeno a 4B y entrenarlo en minutos en una sola GPU con un conjunto reducido de tokens, ademas de usar un formato de plantilla de chat con etiquetas propias con sangrado de cinco espacios.

## Capacidades

- Generacion de texto conversacional en ingles con formato de turnos propio (`<start>`, `<system_start>`, `<user_start>`, `<assistant_start>`, cierre con `<assistant_end>` y `<end>`).
- Modo instruct: sigue basicamente la estructura system/user/assistant, con bloque de sistema opcional.
- Capacidad limitada de conocimiento factual: el autor indica que el modelo responde incorrectamente a preguntas trivia (dice que la capital de Francia es Lyon).
- Aprendizaje del cierre de turnos con sus propias etiquetas.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni multi-step reasoning.
- Sin capacidades multilingues documentadas: solo ingles.
- El autor indica que el modelo podria actualizarse en el futuro con mas creditos de computo.

## Casos de uso

- Experimentos academicos de upcycling de arquitecturas: el modelo sirve como caso reproducible para estudiar la expansion de anchura/profundidad y el comportamiento de un transformer propio hardcodeado en un script (`llm_4b.py`).
- Pruebas de investigacion sobre plantillas de chat y etiquetas de turno: permite validar si una plantilla con etiquetas personalizadas y sangrado de cinco espacios induce cierres de turno correctos con un entrenamiento corto.
- Base para ablaciones de datasets de instrucciones: al ser un modelo pequeno y de entrenamiento rapido (200 pasos en H100), se puede usar como banco de pruebas para comparar mezclas de SmolTalk, OASST2 y UltraChat 200k.
- Demo didactica de carga de pesos con safetensors atados a la matriz de embeddings: util para explicar el tratamiento de `lm_head.weight` cuando comparte tensor con `tok_emb.weight`.
- Generacion de texto de dominio general en ingles con ventana de 512 tokens para pruebas de latencia y throughput en despliegues simples, siempre que no se requiera exactitud factual.
- Prototipo de chatbot experimental en ingles para entornos de investigacion donde se tolere el riesgo de alucinacion y se acepte la licencia BSD-3-Clause.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de evaluacion publicados por el autor son las perdidas de validacion: FineWeb val loss de 4,7048 a 4,6620 y tagged-instruct val loss de 3,5101 a 3,0057 tras 200 pasos y 13,11M tokens. No hay MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para los pesos (4,01B parametros x 2 bytes), mas overhead de activaciones y cache KV (contexto maximo de 512 tokens, 30 capas, 24 cabezas).
- Entrenamiento documentado: una sola GPU H100. El checkpoint se entreno en 200 pasos en unos 24 minutos.
- GPU recomendadas: H100 para entrenamiento; para inferencia, una GPU consumer con 16 GB o mas (por ejemplo RTX 4090) es suficiente en bf16, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 16 GB o mas en bf16; no hay datos publicados para cuantizaciones de 8 o 4 bits ni ficheros GGUF.
- Opciones de despliegue: no hay soporte nativo en vLLM, TGI, Ollama ni llama.cpp. La unica via documentada es cargar manualmente el modelo con `llm_4b.py` y `tiktoken.get_encoding("o200k_base")` en un script Python con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| high-strength-sushi-v2-4B | 4,01B | 512 | BSD-3-Clause | custom (`llm_4b.py`) | entrenado 200 pasos, solo en |
| high-strength-sushi (v1) | 87,6M | no disponible | no disponible | custom | version original antes del upcycling |
| Modelos de 4B en transformers (familia generica) | ~3–4B | no disponible | variable | transformers | no hay comparativa numerica disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicados para este modelo frente a alternativas de su misma categoria. La comparacion mas directa es con su predecesor, `high-strength-sushi` (87,6M parametros), del que deriva por upcycling; el resto de alternativas de ~4B en formato transformers no tienen datos comparables en la informacion disponible.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion: el propio autor admite que el modelo responde que la capital de Francia es Lyon.
- Conocimiento factual muy limitado: entrenamiento de solo 200 pasos y 13,11M tokens sobre una mezcla de texto web y conversaciones.
- Ventana de contexto muy corta: 512 tokens, restrictiva para dialogos multi-turno y agentes.
- Solo ingles; no hay capacidades multilingues documentadas.
- Arquitectura custom: no es compatible con `transformers`, vLLM, TGI, Ollama ni llama.cpp; requiere el codigo del repositorio para cargarlo.
- Formato de chat no estandar: etiquetas de cinco espacios y cierre con `<assistant_end>` y `<end>`, lo que complica su integracion con herramientas estandar.
- Pesos atados: si se omite la reasignacion manual de `lm_head.weight = tok_emb.weight`, la carga con `strict=False` puede producir resultados incorrectos.
- Licencia BSD-3-Clause: uso comercial permitido con atribucion y sin uso del nombre del autor para promocionar derivados; debe revisarse la clausula de no respaldo.
- Reputacion y adopcion nulas: 0 descargas y 1 like en el momento de la consulta; no es un modelo validado para produccion.
- Antiguedad y mantenimiento: creado el 23 de diciembre de 2026; el autor indica que puede actualizarlo, pero no hay compromiso ni hoja de ruta.

## Enlaces

- Hugging Face: https://huggingface.co/Strumcat/high-strength-sushi-v2-4B
- Repositorio de la version anterior: https://huggingface.co/Strumcat/high-strength-sushi
- FineWeb (dataset): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- SmolTalk (dataset): https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- OASST2 (dataset): https://huggingface.co/datasets/OpenAssistant/oasst2
- UltraChat 200k (dataset): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
