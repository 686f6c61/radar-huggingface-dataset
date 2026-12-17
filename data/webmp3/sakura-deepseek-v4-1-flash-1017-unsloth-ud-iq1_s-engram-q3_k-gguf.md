# webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ1_S-Engram-Q3_K-GGUF

## Resumen

Sakura DeepSeek-V4.1-Flash-1017 Unsloth UD-IQ1_S Engram Q3_K es un repack GGUF derivado del checkpoint DeepSeek-V4.1-Flash-1017, publicado por el usuario webmp3. El modelo original pertenece a DeepSeek y se distribuye en formato safetensors; Unsloth publicó una conversión GGUF cuantizada con receta UD-IQ1_S que sirve como backbone directo de este paquete. La aportación de Sakura no es un reentrenamiento ni una nueva cuantización del backbone: sustituye únicamente las tablas de consulta (lookup tables) del componente Engram por datos Q3_K ya existentes, conservando íntegros todos los expertos enrutados y todas las filas de las tablas.

El resultado es un conjunto de 5 ficheros GGUF que ocupa 206,867 GB decimales (192,660 GiB), frente a los 232,980 GB del conjunto GGUF upstream equivalente, lo que supone un ahorro de 26,113 GB (11,21 %). Los metadatos del Hub indican 748.494.643.824 parámetros de pesos completos, lo que sitúa al modelo en la categoría de mixture-of-experts de gran escala. La licencia declarada es MIT y los idiomas soportados son inglés y chino.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión selectiva por componente (backbone intacto, tablas Engram recomprimidas) que reduce el peso del paquete sin tocar los expertos; por otro, advierte de que el autor no ha ejecutado una prueba de inferencia completa sobre este paquete exacto, por lo que las cifras de calidad, velocidad y ajuste a hardware no están verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con componente Engram de tablas de consulta; backbone DeepSeek-V4.1-Flash-1017 |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone UD-IQ1_S (receta upstream); tablas Engram en Q3_K (GGML type 11, 110 bytes por fila de 256 valores); el paquete upstream incluía además IQ4_NL, Q5_K, Q6_K y MXFP8 en otras tablas |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (5 shards numerados, 00001-of-00005 a 00005-of-00005) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mixture-of-experts de DeepSeek, en la línea V4.1-Flash-1017. Sobre ese backbone, la variante incorpora un componente Engram consistente en tablas de consulta (lookup tables) asociadas a dos capas concretas, la 1 y la 14. La geometría publicada de esas tablas es la siguiente: 384.006.168 filas en la capa 1 y 384.016.682 filas en la capa 14, para un total de 768.022.850 filas, con 256 valores por fila. El payload Q3_K combinado ocupa 84.482.513.500 bytes y se almacena como una única tabla concatenada, primero la capa 1 y después la capa 14, con índice de corte en la fila 384.006.168.

El proceso de construcción de este repack es deliberadamente conservador. Los 4 shards del backbone, incluidos el tokenizador y los metadatos del modelo, se copiaron del upstream de Unsloth conservando tamaños y hashes SHA-256 de LFS. Los expertos enrutados no se podaron, no se reentrenaron y no se recuantizaron. Las tablas Engram se sustituyeron por el payload Q3_K ya existente de otra variante Sakura (Maya-S Engram Q3_K), sin una nueva pasada de cuantización, ajustando únicamente la cabecera de la tabla GGUF donde fue necesario. El autor verificó la identidad del backbone, la integridad de los hashes del flujo de tabla, la geometría exacta de cabeceras, formas, tipos reales, offsets y metadatos de split, y comparó 192 filas Q3 reales de ambas capas contra fixtures congelados. No se realizó ninguna prueba de inferencia completa, ni de calidad de generación, ni de perplejidad, ni de velocidad, ni de ajuste a hardware para este paquete exacto.

## Capacidades

- Generación de texto conversacional en inglés y chino, según la etiqueta `conversational` del repositorio.
- Razonamiento y generación de código: capacidades heredadas del backbone DeepSeek-V4.1-Flash-1017, aunque no verificadas en este paquete concreto.
- Soporte de mixture-of-experts con enrutamiento de expertos, íntegro y sin poda.
- Componente Engram de tablas de consulta en las capas 1 y 14, con 768.022.850 filas de 256 valores.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de visión: el autor menciona ficheros opcionales de visión fuera del total del modelo principal, pero no se detalla su contenido ni su funcionamiento.
- Tool calling, function calling, agentes y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de gran escala en infraestructura con memoria limitada: el repack reduce el paquete principal en 26,113 GB (11,21 %) respecto al conjunto GGUF upstream equivalente, lo que puede hacer viable cargar el modelo en nodos donde la versión completa no entra por margen de disco o de memoria.
- Servicio de generación de texto conversacional en inglés y chino: el modelo está etiquetado como conversacional y soporta ambos idiomas, por lo que encaja en asistentes multi-turno para usuarios de esas dos lenguas.
- Investigación sobre cuantización selectiva por componente: este paquete es un caso de estudio reproducible de cómo recomprimir un subsistema (las tablas Engram) sin tocar el backbone ni los expertos, con manifiesto de construcción y hashes verificables.
- Evaluación comparativa de variantes Sakura: el autor publica una familia de releases con distintas combinaciones de backbone y tablas Engram, lo que permite comparar el efecto de cada receta de cuantización sobre el mismo modelo base.
- Integración en pipelines de inferencia local con llama.cpp: el paquete está pensado para cargarse con el runtime que soporta el layout Unsloth DeepSeek-4.1, en concreto la fuente inspeccionada de danielhanchen/llama.cpp en el commit b72050d03ae14bb3cb5138ecefab3f3f65157d31 (PR #30817 de ggml-org/llama.cpp).
- Reproducción de builds y auditoría de procedencia: los ficheros build-manifest.json y compatibility-check.json permiten verificar identidades de fichero y comprobar el direccionamiento de las tablas sin necesidad de ejecutar el modelo.
- Base para experimentos de cuantización de tablas de consulta: la geometría publicada (filas por capa, valores por fila, offsets, índice de split) sirve como referencia para construir otras variantes Q3_K o Q4_K sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha realizado ninguna prueba de inferencia completa sobre este paquete exacto y que no reclama ninguna puntuación de calidad de generación, perplejidad, velocidad ni ajuste a hardware. Los benchmarks del upstream y de otras variantes Sakura no son mediciones de este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte que el tamaño de fichero no equivale a consumo de RAM ni de VRAM, ni prueba que el paquete quepa en una máquina concreta.
- Tamaño en disco del conjunto principal: 206,867 GB decimales (192,660 GiB) repartidos en 5 shards GGUF. Los ficheros opcionales (DSpark/drafter, visión, imatrix, runtime y documentación) quedan fuera de ese total.
- GPU recomendadas: no disponible. No se ha realizado cualificación de ejecución en GPU.
- Cabe en GPU consumer: no disponible. No se ha verificado.
- Opciones de despliegue: llama.cpp en la fuente de danielhanchen en el commit b72050d03ae14bb3cb5138ecefab3f3f65157d31, que incluye la ruta nativa host-gather Q3_K; el autor indica que esto no cualifica a versiones arbitrarias de llama.cpp stock, LM Studio ni Maya. vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponible. No se han medido.
- Cualificación en Windows y AMD: no realizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura DeepSeek-V4.1-Flash-1017 UD-IQ1_S Engram Q3_K (este) | 748.494.643.824 | no disponible | GGUF, 206,867 GB | MIT | Backbone UD-IQ1_S intacto, tablas Engram Q3_K |
| Conjunto GGUF upstream de Unsloth (DeepSeek-V4.1-Flash-1017-GGUF) | no disponible en la información | no disponible | GGUF, 232,980 GB | no disponible | Base directa de este repack; 26,113 GB más pesado |
| Checkpoint oficial safetensors (deepseek-ai/DeepSeek-V4.1-Flash-1017) | no disponible en la información | no disponible | safetensors, ~510,297 GB | no disponible | Paquete más amplio, no comparable en alcance |
| Maya-S original | no disponible en la información | no disponible | 339,478 GB | no disponible | Referencia de contexto, no baseline de calidad |

## Limitaciones y advertencias

- No se ha ejecutado una prueba de inferencia completa sobre este paquete exacto. Las comprobaciones cubren integridad, formato, direccionamiento y rutas aisladas del decodificador, pero no la generación real.
- No hay mediciones de calidad de generación, perplejidad, velocidad ni ajuste a hardware para esta variante; cualquier cifra de rendimiento atribuida a este paquete sería no verificada.
- El error de reconstrucción de filas no equivale a calidad del modelo. Las muestras de 192 filas Q3 no prueban la identidad completa del payload Q6 original.
- La etiqueta UD-IQ1_S describe la receta del backbone upstream, no el modelo entero; Q3_K describe las tablas Engram, no todo el modelo. Confundir ambas puede llevar a estimaciones erróneas de memoria.
- Requiere un runtime que soporte el layout Unsloth DeepSeek-4.1. El autor no cualifica versiones arbitrarias de llama.cpp stock, LM Studio ni Maya.
- No se ha realizado cualificación en GPU, Windows ni AMD.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- La licencia MIT del repositorio no necesariamente cubre los derechos del checkpoint original de DeepSeek; conviene revisar la licencia del modelo base antes de uso comercial.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- La longitud de contexto no está documentada, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Unsloth-UD-IQ1_S-Engram-Q3_K-GGUF
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Backbone GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Variante Sakura Maya-S Engram Q3_K: https://huggingface.co/webmp3/Sakura-DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-Engram-Q3_K-GGUF
- Fuente de llama.cpp inspeccionada: https://github.com/danielhanchen/llama.cpp/tree/b72050d03ae14bb3cb5138ecefab3f3f65157d31
- Pull request relacionado: https://github.com/ggml-org/llama.cpp/pull/30817
- Guía de Unsloth para DeepSeek-V4.1-Flash: https://unsloth.ai/docs/models/deepseek-v4.1-flash
- Manifiesto de construcción: build-manifest.json (en el repositorio)
- Registro de compatibilidad: compatibility-check.json (en el repositorio)
