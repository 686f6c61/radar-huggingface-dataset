# ziig/aetherweave-v1-safetensors

## Resumen

Aetherweave V1 es un modelo de lenguaje de aproximadamente 9.650 millones de parametros publicado por el usuario ziig en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato safetensors y en fp16 (el repositorio ocupa 19,3 GB), y la model card lo vincula explicitamente con la familia Qwen3.5, ademas de remitir a una version GGUF alojada en un repositorio aparte. Por el nombre y el contexto de la model card, se trata de un ajuste orientado a roleplay (RP), derivado de un modelo base Qwen3.5-9B.

El modelo tiene un perfil muy de nicho: apenas 2 descargas y 0 likes en el momento de redactar esta ficha, y una model card minima que no documenta datos de entrenamiento, composicion del dataset ni proceso de ajuste. La informacion tecnica disponible se limita a los metadatos del repositorio y a las etiquetas (safetensors, qwen3_5, apache-2.0). Cualquier dato sobre contexto, idiomas o cuantizaciones no aparece en la informacion proporcionada.

Su relevancia actual es limitada y de caracter experimental: sirve como ejemplo de ajuste comunitario sobre un modelo base reciente, pero carece de la documentacion y el respaldo necesarios para evaluaciones serias en produccion. Esta ficha recoge lo que se puede verificar y marca explicitamente como "no disponible" todo lo que la informacion no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, segun etiqueta qwen3_5); detalles no disponibles |
| Parametros totales | 9.653.104.368 (aprox. 9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en este repositorio; existe una version GGUF en repositorio aparte (niveles no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5`, que sugiere que el modelo parte de la familia Qwen3.5. El recuento real de parametros en safetensors (9.653.104.368) es coherente con un modelo denso de aproximadamente 9,65 mil millones de parametros, aunque no se confirma si la arquitectura es densa o de mezcla de expertos. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro tipo de ajuste por preferencias. La model card menciona un fichero `adapter_merge.json` que, segun el autor, "no es necesario pero da contexto sobre algunos problemas", lo que apunta a que el modelo se obtuvo fusionando un adaptador (probablemente LoRA) sobre el modelo base. No se especifican hiperparametros, datos de ajuste ni innovaciones tecnicas destacables.

## Capacidades

- Generacion de texto y conversacion multi-turno, orientada segun la model card a roleplay (RP).
- Razonamiento y codigo: no confirmados en la informacion disponible; al derivar de Qwen3.5 es plausible que herede capacidades generales, pero no hay documentacion que lo verifique.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Roleplay y narrativa interactiva: es el uso declarado implicitamente por el nombre del modelo y su vinculacion a la linea RP; adecuado para experimentar con personajes y dialogos largos, aunque sin garantias documentadas de contexto.
- Prototipado de chatbots conversacionales: al ser un modelo de ~9,65 mil millones de parametros en fp16, puede desplegarse en una GPU de 24 GB para pruebas de concepto de asistentes conversacionales.
- Experimentacion con fusion de adaptadores: el fichero `adapter_merge.json` y la naturaleza del repositorio lo hacen util como caso de estudio para quienes investigan tecnicas de merge de LoRA sobre modelos base.
- Evaluacion comparativa de ajustes comunitarios: sirve como punto de comparacion frente al modelo base Qwen3.5-9B en tareas de generacion creativa.
- Generacion de ficcion y guiones: para equipos que necesiten un modelo pequeno y con licencia permisiva (Apache 2.0) para generar texto creativo en local.
- Despliegue en local con llama.cpp u Ollama: la existencia de una version GGUF permite ejecutar el modelo en hardware de consumo, aunque los niveles de cuantizacion no estan documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 19-20 GB solo para los pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; para GPUs de menor VRAM, usar la version GGUF cuantizada.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16 con contexto moderado, o en GPUs de 8-16 GB usando GGUF cuantizado (niveles no documentados).
- Opciones de despliegue: llama.cpp u Ollama con la version GGUF; vLLM o TGI con los pesos safetensors en fp16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aetherweave V1 | ~9,65 mil millones | no disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-9B (base) | ~9 mil millones (segun denominacion) | no disponible en esta informacion | no disponible en esta informacion | Hugging Face |
| Alternativas de ~9B de la familia Qwen/Llama | ~8-9 mil millones | variable segun version | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo ni de comparativas verificadas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: sin datos de entrenamiento, contexto, idiomas ni evaluaciones, lo que impide validar su comportamiento en produccion.
- Riesgo elevado de alucinacion y de comportamientos no documentados, al tratarse de un ajuste comunitario sin evaluacion publicada.
- El autor advierte de posibles problemas con la carga del modelo y recomienda usar la version GGUF, lo que sugiere inestabilidad en el formato safetensors o en la fusion del adaptador.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset de ajuste ni sobre filtrado de datos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones de la licencia del modelo base antes de explotarlo comercialmente.
- Idiomas no declarados: no se puede asumir un rendimiento multilingue sin datos.
- Popularidad minima (2 descargas, 0 likes): no hay evidencia de uso en comunidad ni de validacion externa.

## Enlaces

- Repositorio safetensors: https://huggingface.co/ziig/aetherweave-v1-safetensors
- Repositorio GGUF: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1
