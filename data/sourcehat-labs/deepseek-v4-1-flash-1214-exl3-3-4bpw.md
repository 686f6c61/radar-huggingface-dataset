# SourceHat-Labs/DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw es una cuantizacion mixta en formato EXL3 del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por SourceHat-Labs. El modelo base es un transformer de mezcla de expertos (MoE) de gran escala: los metadatos del Hub registran 123.169.093.202 parametros totales. La conversion solo modifica la precision de los pesos; no se aplico ningun ajuste fino ni edicion de comportamiento sobre el modelo original.

La relevancia de esta ficha radica en que comprime un modelo de mas de 123.000 millones de parametros a 229,52 GiB en 41 ficheros safetensors, con una tasa declarada de 3,375 bits por peso en los expertos enrutados y 3,41 bits por peso en el tronco cuantizado. Segun la verificacion del autor, el pack se sirvio con una ventana de contexto de 524.288 tokens sobre una GPU de 48 GiB y tres GPU de 64 GiB, lo que lo convierte en una opcion poco habitual para desplegar modelos MoE de esta escala en hardware de centro de datos moderado.

El modelo esta pensado para generacion de texto en conversaciones, con soporte de contexto muy largo. La model card advierte explicitamente de que se trata de una release de texto y que la verificacion realizada cubre una unica sesion, sin cualificar vision, tool calling ni sesiones largas multiples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun los tags del Hub (deepseek_v41, mixture-of-experts) |
| Parametros totales | 123.169.093.202 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (ventana servida y verificada por el autor) |
| Tipos de cuantizacion | EXL3 con precision mixta: 3,375 bits por peso en expertos enrutados (3 bits en la mayoria de bloques, 4 bits en 16 bloques); 6 bits en la mayoria de proyecciones de atencion y expertos compartidos; 8 bits en compresores KV compartidos y proyecciones Engram; BF16 en la cabeza de salida y en pequenas proyecciones de indice; 4 bits en el draft DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (41 ficheros, 246.443.306.208 bytes / 229,52 GiB), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 123.169.093.202 parametros totales, identificado en el Hub con la arquitectura deepseek_v41. La cuantizacion EXL3 aplica una receta de precision mixta por capas: los expertos enrutados se cuantizan a 3 bits en los bloques 0, 3, 4, 5, 7, 8, 11, 14 y del 23 al 39, y a 4 bits en los bloques 1, 2, 6, 9, 10, 12, 13 y del 15 al 22; la mayoria de las proyecciones de atencion y los expertos compartidos usan 6 bits; los compresores KV compartidos y las proyecciones Engram usan 8 bits; las proyecciones pequenas de indice de claves conservan el BF16 original; la cabeza de salida se mantiene integra en BF16 (16 bits); y el draft DSpark se cuantiza a 4 bits. La calibracion se realizo con 128 secuencias de 2.048 tokens.

Un detalle operativo relevante es que las tablas Engram en FP8 no se incluyen en el pack: deben descargarse por separado del release 1214 fijado al commit 8108c1f477ea, en dos shards que suman 203.073.077.576 bytes (189,13 GiB). Las tablas antiguas del release 1017 no son sustitutas validas. El autor indica que no hubo ajuste fino adicional ni edicion de comportamiento, y que la verificacion cubrio comprobaciones de layout de tensores y hashes de shards, incluida la verificacion byte a byte de la cabeza de salida BF16 original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional, segun el pipeline text-generation declarado.
- Contexto muy largo: ventana de 524.288 tokens con un pool KV del mismo tamano, verificado en una sesion de prueba.
- Recuperacion de informacion en posiciones profundas del contexto: en la prueba privada del autor se recupero un valor solicitado a 520.006 tokens de prompt, con transferencias a host.
- Razonamiento y codigo: no disponible en la informacion proporcionada; la model card no cualifica estas capacidades.
- Tool calling y function calling: no disponible; el autor advierte que la verificacion no cubre tool calls.
- Capacidades de agente y razonamiento multi-paso: no disponible; no se cualifican sesiones largas multiples.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub figura como no disponible.
- Vision: no disponible; la release es explicitamente de texto.
- Modo de pensamiento con etiquetas think: no disponible en la informacion proporcionada.
- Componente DSpark (draft) presente en el pack a 4 bits, aunque fue deshabilitado durante la prueba de servicio.

## Casos de uso

- Analisis de documentos extensos: con 524.288 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas y responder preguntas sobre cualquier punto del material, incluido el final del prompt, como demuestra la recuperacion a 520.006 tokens.
- Resumen y extraccion sobre corpus largos: en pipelines de procesamiento documental donde un unico prompt contiene decenas de articulos o contratos, se evita el chunking y la perdida de contexto entre fragmentos.
- Revision de codigo en repositorios grandes: el contexto permite cargar varios ficheros y sus dependencias en una sola pasada para detectar inconsistencias entre modulos, siempre que se valide el comportamiento en codigo, ya que la model card no lo cualifica.
- Asistencia conversacional de dominio con historial largo: en atencion tecnica especializada donde la conversacion acumula cientos de miles de tokens de historial y documentacion de referencia, el pool KV de 524.288 tokens evita truncar la sesion.
- Despliegue en hardware de centro de datos moderado: la combinacion de cuantizacion EXL3 a 3,4 bpw y el particionado en una GPU de 48 GiB mas tres de 64 GiB permite servir un MoE de 123.000 millones de parametros sin un cluster de GPU de 80 GiB o superior.
- Evaluacion e investigacion de cuantizacion: el pack incluye quant-recipe.json con el mapa exacto de capas y RELEASE-VERIFICATION.json con el alcance medido, lo que lo hace util como referencia reproducible para estudiar el impacto de la precision mixta en MoE.
- Generacion de texto por lotes en entornos con licencia permisiva: la licencia MIT del downstream facilita su integracion en productos comerciales, sujeto a la atribucion del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de integridad (layout de tensores, hashes de shards y verificacion byte a byte de la cabeza de salida) y una prueba de servicio de una sesion con 524.288 tokens de contexto; no incluye metricas de calidad como MMLU, HumanEval o GSM8K, ni compara el rendimiento de la cuantizacion frente al modelo base en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack de pesos ocupa 229,52 GiB en disco; la prueba del autor sirvio el modelo con una GPU de 48 GiB y tres GPU de 64 GiB (304 GiB agregados) con un pool KV de 524.288 tokens. No se detalla el reparto exacto de VRAM por GPU.
- GPU recomendadas: configuracion verificada de una GPU de 48 GiB (por ejemplo, A6000 o L40S) mas tres GPU de 64 GiB (por ejemplo, H100 NVL o MI250X); no se han probado otras combinaciones en la informacion disponible.
- Cabe en GPU consumer: no disponible; con 229,52 GiB de pesos mas las tablas Engram en FP8 (189,13 GiB adicionales en disco) no es viable en GPU consumer de 24 o 48 GiB.
- Opciones de despliegue: ExLlamaV3 mediante una build de AmpWeave con formato de prompt 1214, invocando `--model-dir ./DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw --engram-dir ./engram-1214 --prompt-1214`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card indica que la prueba no cualifica rendimiento comparativo de servicio.
- Almacenamiento: se requieren 229,52 GiB para el pack mas 189,13 GiB para los dos shards Engram del release 1214, con su indice original en una carpeta separada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw (esta ficha) | 123.169.093.202 totales | 524.288 tokens | EXL3 mixta, 3,375 bpw en expertos enrutados | MIT | Hugging Face, libreria exllamav3 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 123.169.093.202 totales | no disponible en esta ficha | BF16/FP8 original | MIT (segun la licencia del downstream) | Hugging Face, commit 8108c1f477ea |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- La model card declara que se trata de una release de texto: no cualifica vision, tool calling ni sesiones largas multiples.
- La verificacion de contexto cubre una unica sesion; no hay datos sobre estabilidad o rendimiento con varias sesiones concurrentes.
- La cuantizacion a 3,375 bits por peso en los expertos enrutados puede degradar la calidad frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Las tablas Engram en FP8 no estan incluidas en el pack y deben descargarse del release 1214 fijado; usar las tablas del release 1017 no es valido y provoca un fallo de compatibilidad.
- Se requiere una build especifica de AmpWeave con el formato de prompt 1214; otras herramientas de inferencia no estan soportadas segun la informacion disponible.
- El pack ocupa 229,52 GiB y las tablas Engram otros 189,13 GiB en disco, lo que exige almacenamiento y ancho de banda de carga considerables.
- No se incluyen textos de calibracion, prompts ni generaciones en el repositorio, lo que limita la reproducibilidad de la calibracion.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada; al ser una cuantizacion sin ajuste fino, hereda el comportamiento del modelo base, del que no se detallan sesgos.
- Restricciones de licencia: la licencia MIT del downstream es permisiva para uso comercial, pero se debe consultar la model card del modelo base fijado para la atribucion.
- El numero de descargas (83) y de likes (0) indica un uso muy incipiente; no hay validacion comunitaria independiente del pack.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/DeepSeek-V4.1-Flash-1214-EXL3-3.4bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit fijado del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Model card del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/8108c1f477ea07125394e8be834696f6f9b13cfe/README.md
- Receta de cuantizacion: quant-recipe.json (en el repositorio del pack)
- Verificacion de release: RELEASE-VERIFICATION.json (en el repositorio del pack)
- Licencia: LICENSE (en el repositorio del pack)
