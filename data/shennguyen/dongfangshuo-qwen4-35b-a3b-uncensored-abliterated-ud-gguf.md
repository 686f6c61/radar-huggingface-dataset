# shennguyen/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-UD-GGUF

## Resumen

Este repositorio contiene repacks GGUF en dos shards de las cuantizaciones `Q4_K_M` y `Q8_0` del modelo `Qwen4-35B-A3B-Uncensored-Abliterated`, una variante del Qwen4-35B-A3B oficial de Qwen sometida a un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) para retirar los mecanismos de negativa del modelo base. El autor del repack es shennguyen, mientras que la abliteration y las cuantizaciones imatrix originales provienen de dongfangshuo.

La particularidad de este repositorio no es el modelo en si, sino el formato: los tensores se han dividido y renombrado para que el motor de inferencia Strata (`--family qwen4-35b-a3b`) los cargue correctamente, separando el tronco del transformer (911 tensores, `blk.0`-`blk.40`, incluyendo la cabeza MTP) en el primer shard y la tabla PLE (`per_layer_token_embd.weight`, aproximadamente 20.500 millones de parametros) en el segundo. Los pesos son identicos byte a byte a los originales; no se ha recuantizado nada.

El modelo es multimodal (image-text-to-text), con modo thinking, etiquetas think en la salida, y esta pensado para roleplay y generacion creativa sin restricciones de contenido. Su licencia Apache 2.0 facilita el uso comercial, aunque la ausencia de filtros de seguridad exige controles externos en cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con atencion multimodal y cabeza MTP; tabla PLE de n-gramas por capa |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | 35B nominales segun el nombre del modelo; el dato exacto de parametros activos por token no esta disponible en la informacion proporcionada |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 32768`) |
| Tipos de cuantizacion | GGUF: `Q4_K_M` (publicado como tier `UD-Q4_K_XL`) y `Q8_0` (tier `UD-Q8_K_XL`); el repositorio original ofrece ademas `Q3_K_M`, `Q5_K_M` y `Q6_K` |
| Idiomas soportados | Ingles, chino, japones, coreano, arabe, espanol, frances, ruso, italiano, hindi, tailandes y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`) mas `mmproj-BF16.gguf` para vision; pesos BF16 nativos en el repositorio base |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 56,38 mil millones de parametros totales y una cabeza de prediccion multi-token (MTP) empaquetada como `blk.40`. Una caracteristica estructural destacable es la tabla PLE (`per_layer_token_embd.weight`), una matriz de embeddings de n-gramas por capa de aproximadamente 20.500 millones de parametros que se mantiene en cuantizacion `Q5_0` dentro del shard `Q4_K_M` y en `Q8_0` dentro del `Q8_0`, y que en este repack se aisla en el segundo shard para que el cargador de Strata la trate de forma independiente. El componente de vision es un proyector de 334 tensores en BF16, copia bit a bit del original.

Sobre el entrenamiento original de Qwen4-35B-A3B (numero de tokens, composicion del dataset, fases de RLHF o DPO) no hay informacion en los materiales proporcionados. Lo que si se documenta es el post-procesado: una abliteration aplicada por dongfangshuo sobre los pesos BF16 nativos, seguida de cuantizacion con imatrix. La metodologia completa, los benchmarks de red-team y los resultados de evaluacion se remiten a los repositorios upstream de dongfangshuo, no incluidos aqui.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable, con etiquetas think en la salida cuando se usa el modo de razonamiento.
- Comprension de imagenes: pipeline image-text-to-text con proyector de vision BF16; permite entrada conjunta de imagen y texto.
- Generacion de codigo y matematicas en el modo thinking, con parametros de muestreo recomendados especificos (temperatura 1.0, top_p 0.95, top_k 20).
- Roleplay y escritura creativa, con ajustes de muestreo propios (temperatura 0.75-0.85, top_p 0.90, top_k 40) y comportamiento sin censura por la abliteration.
- Multilinguismo en doce idiomas: en, zh, ja, ko, ar, es, fr, ru, it, hi, th, vi.
- Compatibilidad con llama.cpp via `llama-server` con `--jinja`, lo que habilita plantillas de chat y, por extension, tool calling si la plantilla del modelo lo define (no confirmado en la informacion disponible).
- Compatibilidad con el motor Strata mediante `--family qwen4-35b-a3b` y los tiers `UD-Q4_K_XL` / `UD-Q8_K_XL`.
- No se documenta soporte explicito de audio ni de agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva sin filtros: el modelo esta abliterated y ajustado para escritura creativa con temperatura 0.75-0.85; encaja en plataformas de ficcion conversacional donde el modelo base rechazaria ciertos temas. Requiere moderacion externa por parte del operador.
- Asistente multimodal de documentacion tecnica: con `mmproj-BF16.gguf` puede recibir capturas de pantalla o diagramas junto a texto y generar explicaciones; util en herramientas internas de soporte a desarrolladores.
- Generacion de codigo en pipelines locales: el modo thinking con temperatura 1.0 y top_p 0.95 esta pensado para tareas de razonamiento y coding; se puede servir con `llama-server` y `--jinja` detras de un proxy interno.
- Despliegue en hardware de gama alta de consumo: la cuantizacion `Q4_K_M` ocupa 36,33 GB en total (22,25 GB de tronco mas 14,08 GB de tabla PLE), lo que permite ejecucion en una sola GPU de 48 GB o en configuraciones multi-GPU de 24 GB con offload parcial.
- Investigacion sobre alineacion y abliteration: util para estudiar como cambia el comportamiento de rechazo tras eliminar la direccion de negativa, comparando el modelo abliterated con el Qwen4-35B-A3B oficial en tareas de red-team.
- Procesamiento multilingue de imagenes y texto: con doce idiomas soportados, sirve para extraer y resumir informacion de capturas o fotos en entornos con usuarios en espanol, arabe, hindi o vietnamita, entre otros.
- Base para fine-tuning o experimentacion con MoE: al estar disponible en GGUF y en BF16 en el repositorio upstream, permite estudiar el comportamiento de la tabla PLE y de la cabeza MTP en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente a los repositorios upstream de dongfangshuo para los resultados de evaluacion, los benchmarks de red-team y la metodologia de abliteration, pero esos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para `Q4_K_M`: 36,33 GB de pesos en total (20,72 GiB de tronco mas 13,11 GiB de tabla PLE), mas overhead de contexto KV; en la practica requiere del orden de 40-44 GB de VRAM para contexto moderado.
- VRAM estimada para `Q8_0`: 59,99 GB de pesos (35,61 GiB de tronco mas 20,27 GiB de tabla PLE), mas overhead; requiere 64 GB o mas de VRAM.
- Proyector de vision: 0,90 GB adicionales en BF16.
- GPU recomendadas: A100 80 GB o H100 para `Q8_0`; A6000 48 GB o L40S 48 GB para `Q4_K_M` en una sola tarjeta. En consumer, dos RTX 4090 de 24 GB pueden alojar `Q4_K_M` con reparto por capas, aunque el rendimiento dependera del ancho de banda PCIe.
- No cabe en una unica GPU consumer de 24 GB ni en 16 GB; el shard de la tabla PLE por si solo ocupa 14,08 GB en `Q4_K_M`.
- Opciones de despliegue: Strata (`strata launch --family qwen4-35b-a3b`), llama.cpp (`llama-server` con `--mmproj`, `-ngl 999`, `--jinja`), y presumiblemente Ollama y LM Studio a traves de los GGUFs originales de dongfangshuo, que no estan divididos para Strata.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (repack Strata de Qwen4-35B-A3B-Uncensored-Abliterated) | 56,38B totales, 35B nominales activos | No disponible | Apache 2.0 | GGUF 2 shards + mmproj BF16 | Abliterated, multimodal, modo thinking, sin benchmarks publicados aqui |
| Qwen4-35B-A3B oficial (Qwen/Qwen4-35B-A3B) | 56,38B totales (mismo esqueleto) | No disponible | No disponible en la informacion | BF16 y GGUFs comunitarios | Modelo base alineado, con filtros de rechazo; referencia para comparar el efecto de la abliteration |
| dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF | 56,38B totales | No disponible | Apache 2.0 | GGUF de un solo archivo (`Q3_K_M`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`) | Mismos pesos, formato compatible con llama.cpp, Ollama y LM Studio en lugar de Strata |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo: puede generar contenido ofensivo, ilegal o danino. Cualquier despliegue publico necesita moderacion externa y filtros de entrada y salida.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en esta ficha que permitan estimar la tasa de errores facticos.
- El proceso de abliteration puede degradar capacidades generales del modelo base; no se aportan datos de evaluacion que lo confirmen o descarten.
- Los nombres de archivo `UD-Q4_K_XL` y `UD-Q8_K_XL` son un truco de compatibilidad con el matcher de tiers de Strata; no son cuantizaciones Unsloth Dynamic. Quien los use fuera de Strata debe saber que los pesos corresponden a `Q4_K_M` y `Q8_0` imatrix de dongfangshuo.
- Los GGUFs estan divididos en dos shards con un layout especifico para Strata; aunque `llama-server` los carga apuntando a Shard 1, otras herramientas pueden requerir los GGUFs originales sin dividir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- La longitud de contexto no se especifica en la informacion disponible; el ejemplo de arranque usa 32768 tokens, que no debe interpretarse como el maximo del modelo.
- Aunque la licencia es Apache 2.0, la cadena de modelos upstream (Qwen4) puede imponer condiciones adicionales; conviene revisar la licencia del modelo base oficial antes de un uso comercial.
- El soporte de tool calling y de agentes multi-paso no esta confirmado en la documentacion proporcionada; depende de la plantilla de chat incluida con `--jinja`.

## Enlaces

- Repositorio de este repack: https://huggingface.co/shennguyen/dongfangshuo-Qwen4-35B-A3B-Uncensored-Abliterated-UD-GGUF
- GGUFs originales de dongfangshuo: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Pesos BF16 abliterated y metodologia: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
