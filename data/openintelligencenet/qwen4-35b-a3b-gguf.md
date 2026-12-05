# OpenIntelligenceNet/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por el equipo Qwen (Alibaba). Se trata de un transformer con arquitectura de mezcla de expertos (MoE) que combina una tabla de embeddings por capa de aproximadamente 20.000 millones de parametros con un nucleo de expertos que activa solo una fraccion de sus pesos por token. El repositorio aqui descrito, OpenIntelligenceNet/Qwen4-35B-A3B-GGUF, es una cuantizacion en formato GGUF del modelo original, publicada por el usuario OpenIntelligenceNet para su uso con llama.cpp.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal MoE de gran tamano en hardware modesto mediante cuantizacion Q3_K_M y Q4_K_M, aunque con una particularidad importante: la tabla de embeddings por capa se distribuye como un fichero separado que debe cargarse junto al cuantizado mediante la opcion `--shard`. El repositorio incluye tambien un proyector de vision opcional en F16.

El modelo base declara licencia Apache-2.0 y pipeline image-text-to-text, lo que lo situa en la categoria de modelos multimodales abiertos con soporte de razonamiento. No obstante, la model card de esta cuantizacion no aporta datos sobre idiomas soportados, benchmarks ni composicion del dataset de entrenamiento, por lo que buena parte de las especificaciones tecnicas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y tabla de embeddings por capa (PLE) |
| Parametros totales | 20.480.458.752 (segun safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 8192`) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M (mas fichero PLE en Q8_0 y proyector de vision en F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos en la que, segun la nomenclatura del nombre, se activan aproximadamente 3.000 millones de parametros por token sobre un total nominal de 35.000 millones. Una innovacion destacable es la tabla de embeddings por capa (per-layer embedding, PLE) de unos 20.000 millones de parametros, que se almacena una sola vez y se comparte entre todas las cuantizaciones; por eso el repositorio GGUF la distribuye como fichero independiente en Q8_0 de 21,8 GB. La model card menciona ademas tensores de prediccion multi-token (MTP) que permiten decodificacion especulativa si se habilita en llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta cuantizacion remite a la del modelo original sin reproducir esos datos. Las cuantizaciones se generaron con llama.cpp a partir de un intermedio Q8_0 y sin matriz de importancia (importance matrix), lo que segun el autor puede hacer que Q3_K_M sea algo mas tosca que otras cuantizaciones equivalentes.

## Capacidades

- Generacion de texto y razonamiento: la plantilla de chat del modelo habilita un modo de razonamiento previo a la respuesta (etiquetas think), configurable mediante las opciones `--reasoning` de llama.cpp.
- Procesamiento de imagen y texto: el pipeline declarado es image-text-to-text y se incluye un proyector de vision `mmproj-Qwen4-35B-A3B-F16.gguf`, aunque el autor indica que la vision no ha sido probada.
- Prediccion multi-token (MTP): los tensores estan incluidos y permiten decodificacion especulativa si se activa en llama.cpp.
- Servidor compatible con la API de OpenAI mediante `llama-server`, lo que facilita la integracion en aplicaciones existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada, aunque el modo de razonamiento previo sugiere capacidad para tareas de varios pasos.

## Casos de uso

- Despliegue local en estaciones de trabajo sin GPU dedicada: con Q3_K_M (17,4 GB) mas el fichero PLE (21,8 GB) el modelo cabe en un equipo con 40-48 GB de RAM y puede ejecutarse en CPU; el autor reporta unos 5 tokens/s en 4 nucleos, suficiente para prototipado y pruebas.
- Servidor interno compatible con OpenAI: mediante `llama-server` se puede exponer el modelo en la red local y consumirlo desde aplicaciones que ya usan la API de OpenAI, sin cambiar el codigo cliente.
- Experimentacion con modelos MoE multimodales: investigadores que quieran estudiar el comportamiento de una arquitectura MoE con embeddings por capa pueden cargar el modelo en llama.cpp y comparar cuantizaciones Q3_K_M frente a Q4_K_M.
- Procesamiento de documentos con imagen y texto: si se valida el proyector de vision, el modelo podria emplearse para tareas de image-text-to-text como descripcion de figuras o extraccion de informacion de capturas, aunque el autor advierte que esta ruta no esta probada.
- Generacion de texto con razonamiento explicito: el modo de razonamiento previo permite obtener cadenas de pensamiento antes de la respuesta final, util para tareas de analisis o depuracion de prompts.
- Evaluacion de decodificacion especulativa: los tensores MTP incluidos permiten medir el impacto de la decodificacion especulativa en latencia y throughput dentro de llama.cpp.
- Educacion y demostraciones: al ser un modelo abierto con licencia Apache-2.0, puede usarse en cursos o talleres para ilustrar el funcionamiento de MoE y cuantizacion GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion remite a la del modelo original para benchmarks, pero no los reproduce. El unico dato de rendimiento aportado es empirico: Q3_K_M responde de forma coherente en CPU a unos 5 tokens/s en 4 nucleos.

## Requisitos de hardware

- VRAM/RAM estimada: Q3_K_M requiere 17,4 GB para los pesos cuantizados mas 21,8 GB del fichero PLE compartido, es decir, unos 39,2 GB en total; Q4_K_M requiere 22,0 GB mas 21,8 GB, unos 43,8 GB. A ello hay que sumar el espacio para el contexto KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por el volumen total, se necesitarian GPU con 48 GB o mas (A6000, A100 80 GB, H100) para mantener todo en VRAM, o bien repartir entre GPU y RAM.
- Cabe en GPU de consumo: no de forma completa; una RTX 4090 con 24 GB no puede alojar los pesos mas el PLE. Podria intentarse con offload parcial (`-ngl`) dejando el PLE en RAM, pero no esta documentado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con la opcion `--shard` para cargar el fichero PLE. Las aplicaciones de un solo clic y la autodescarga `-hf` de llama.cpp no funcionan por la separacion del fichero de embeddings.
- Latencia y throughput: aproximadamente 5 tokens/s en CPU con 4 nucleos para Q3_K_M; sin datos para GPU ni para Q4_K_M.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, podria compararse con otras cuantizaciones GGUF del mismo modelo base o con modelos MoE abiertos de tamano similar, pero no se aportan cifras que permitan establecer la comparacion.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M se genero sin matriz de importancia y el propio autor advierte que puede ser algo mas tosca que otras cuantizaciones equivalentes.
- Solo Q3_K_M ha sido probada por el autor; Q4_K_M y el proyector de vision pasaron por el mismo pipeline pero no se probaron individualmente.
- La vision esta marcada como no probada, por lo que no debe asumirse que funcione en produccion.
- El modelo requiere cargar dos ficheros (cuantizado y PLE) mediante `--shard`; las herramientas que esperan un unico GGUF no funcionaran.
- Es necesario usar una version reciente de llama.cpp (soporte de Qwen4 desde diciembre de 2026).
- Los tensores MTP generan avisos de "unused tensor" si no se activa la decodificacion especulativa; el autor indica que es inofensivo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma en la model card de esta cuantizacion.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar la model card original para condiciones adicionales.
- El rendimiento en CPU es bajo (unos 5 tokens/s), lo que limita su uso interactivo en produccion sin GPU.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/OpenIntelligenceNet/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo del modelo original: no disponible en la informacion proporcionada
