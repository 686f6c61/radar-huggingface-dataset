# rrivera1849/invert-paraphrase-reddithuman

## Resumen

`rrivera1849/invert-paraphrase-reddithuman` es un checkpoint de ajuste fino de Mistral-7B-v0.3 (7.248 millones de parametros) especializado en inversión de paráfrasis: dado un texto parafraseado, reconstruye una versión plausible anterior del pasaje. Lo desarrolla Rafael Alberto Rivera Soto (usuario `rrivera1849`) como parte del trabajo "Mitigating Paraphrase Attacks on Machine-Text Detection via Paraphrase Inversion" (Findings of ACL 2025, arXiv:2410.21637), y esta variante concreta esta orientada a comentarios de Reddit escritos por humanos y posteriormente parafraseados.

El modelo resuelve un problema de seguridad en deteccion de texto generado por maquina: los atacantes pueden parafrasear texto sintetico para evadir detectores, y la inversion de paráfrasis busca recuperar una aproximacion del texto original para exponer la senal. Es relevante porque demuestra una aproximacion generativa (reconstruir) frente a la clasificacion directa, y porque el checkpoint es abierto (MIT en el Hub, con la licencia Apache-2.0 del modelo base aplicable).

Se distribuye como checkpoint completo de Mistral 7B en tres shards FP16 safetensors (~14,5 GB) con su tokenizer, y se consume mediante la libreria `paraphrase_inversion` del autor o con `transformers`/TGI estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 (~7,25 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral-7B-v0.3) |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors FP16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (metadatos del Hub); aplica tambien la licencia Apache-2.0 del modelo base y avisos upstream |
| Formato de pesos | safetensors (3 shards FP16) + tokenizer |
| Modelo base | mistralai/Mistral-7B-v0.3 |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 14,5 GB |
| Revision fijada por el loader | `a2c1b934a724b1eb0a1522688dacb11950735a8e` |

## Arquitectura y entrenamiento

El checkpoint es un Mistral-7B-v0.3 completo (transformer decoder-only con atencion por ventanas deslizantes y grouped-query attention, segun la arquitectura del modelo base) ajustado mediante fine-tuning supervisado sobre pares de pasajes: la paráfrasis como entrada y el texto anterior como objetivo. La configuracion almacenada y el trainer identifican Mistral-7B-v0.3 como base, aunque el paper nombra la variante Instruct; los ficheros de split originales no estan disponibles para verificacion, segun indica el propio autor.

La inferencia usa una plantilla de prompt fija con etiquetas de instruccion (`[INST] ... [/INST]`) y la frase "The following passage is a mix of human and machine text, recover the original human text", seguida de `###Output:` y una secuencia de parada `\n#####\n`. El loader aplica el prompt y devuelve una unica generacion greedy. El autor menciona un ranking opcional LUAR para muestrear varias inversiones y seleccionar la mas distant estilisticamente. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a una tarea concreta: reconstruir una version plausible anterior de un pasaje parafraseado.
- Inversion de paráfrasis sobre comentarios de estilo Reddit escritos por humanos.
- Generacion greedy determinista mediante la libreria `paraphrase_inversion` (`Inverter.from_pretrained(...).invert(text)`).
- Muestreo multiple con seleccion por distancia estilistica (ranking LUAR opcional).
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.
- No realiza clasificacion de autor ni deteccion directa de texto generado por IA: el autor lo indica explicitamente.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en deteccion de texto generado por maquina: generar reconstrucciones de pasajes parafraseados para alimentar o evaluar detectores y estudiar ataques de paráfrasis, que es el proposito del paper.
- Analisis de evasion de detectores: simular como un atacante parafrasea texto sintetico y medir si la inversion recupera senal suficiente para que un detector la identifique.
- Construccion de datasets de pares (paráfrasis, original) para entrenar o validar modelos de inversion y deteccion en dominios de foros.
- Estudio de estilo en comentarios de Reddit: obtener una version estilisticamente mas cercana al registro humano original para analisis linguistico comparado.
- Evaluacion de robustez de pipelines de moderacion o atribucion: comprobar como se comportan clasificadores ante texto parafraseado y su inversion.
- Prototipado academico de tecnicas de defensa: integrar el modelo en experimentos reproducibles con la libreria del autor y la guia de entrenamiento para adaptar el metodo a nuevos pares de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,5 GB en FP16 (pesos completos); en cuantizacion de 8 bits ~8 GB y en 4 bits ~4-5 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100, H100 o L40S para inferencia FP16 comoda; RTX 4090 (24 GB) cabe en FP16 con margen ajustado; RTX 3090 (24 GB) similar.
- Consumer GPU: cabe en GPUs de 24 GB en FP16; en GPUs de 8-12 GB requeriria cuantizacion a 8 o 4 bits mediante herramientas externas (llama.cpp, AWQ, GPTQ).
- Opciones de despliegue: `transformers` con la libreria `paraphrase_inversion` del autor (recomendado, fija revision y prompt), `text-generation-inference` (tag `text-generation-inference`), y conversion a GGUF para llama.cpp/Ollama no documentada oficialmente.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor recomienda CUDA y advierte que la decodificacion greedy puede repetir parrafos hasta el limite de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rrivera1849/invert-paraphrase-reddithuman | 7,25 B | no disponible | Inversion de paráfrasis (Reddit, ingles) | MIT (+ Apache-2.0 base) | Hugging Face, 0 descargas |
| mistralai/Mistral-7B-v0.3 | 7,25 B | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face, ampliamente usado |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | no disponible | Generacion de texto con instrucciones | Apache-2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y proposito.

## Limitaciones y advertencias

- La reconstruccion puede cambiar el significado, copiar la entrada, reproducir estereotipos o inventar detalles; no garantiza recuperar las palabras originales.
- La decodificacion greedy puede entrar en bucles de repeticion de parrafos hasta el limite de salida; la libreria colapsa bucles exactos de parrafo completos tras la decodificacion.
- No clasifica al autor ni determina si un pasaje es generado por IA; no debe usarse como evidencia de mala conducta.
- La variacion en el estilo humano hace que la tarea sea especialmente incierta.
- Entrenado solo en ingles y orientado a comentarios de Reddit; el rendimiento fuera de ese dominio no esta documentado.
- La licencia MIT del Hub convive con la licencia Apache-2.0 del modelo base y avisos upstream aplicables; conviene revisar ambos antes de uso comercial.
- El autor advierte que los ficheros de split originales no estan disponibles para verificacion y que la guia de entrenamiento debe tratarse como una forma de adaptar el metodo a nuevos pares.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rrivera1849/invert-paraphrase-reddithuman
- Repositorio de implementacion: https://github.com/rrivera1849/inversion
- Guia de entrenamiento: https://github.com/rrivera1849/inversion/blob/main/TRAINING.md
- Paper ACL Anthology: https://aclanthology.org/2025.findings-acl.227/
- Paper arXiv: https://arxiv.org/abs/2410.21637
- DOI: https://doi.org/10.18653/v1/2025.findings-acl.227
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
