# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 es una cuantizacion de 3 bits (3 bpw en los expertos) del modelo multimodal DeepSeek V4.1 Flash 1214, publicada por el usuario xiaobaiyuan666 (XBY) sobre la cuantizacion comunitaria de diffbot. El modelo base es una variante "uncensored" (sin las capas de rechazo habituales) del DeepSeek V4.1 Flash 1214 oficial de deepseek-ai, con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto.

El repositorio ocupa 331,8 GB e incluye los pesos completos en formato safetensors con cuantizacion EXL3 y empaquetado de expertos a 3 bits. Los metadatos del Hub declaran 218.691.507.682 parametros, aunque la model card no detalla la arquitectura interna ni el numero de parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) típica de la familia DeepSeek. Las 54 proyecciones XBY se almacenan en FP8 tras verificar las escalas UE8M0 originales.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de gran tamano en dos GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB en paralelo de tensores (TP2), con una receta de ejecucion fijada por diffbot que requiere una compilacion personalizada de vLLM. No es un modelo para consumo general ni para despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia DeepSeek V4.1 Flash; empaquetado de expertos EXL3 a 3 bits) |
| Parametros totales | 218.691.507.682 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens configurados en las pruebas del autor (contexto maximo del modelo base: no disponible) |
| Tipos de cuantizacion | EXL3 a 3 bpw en expertos; 54 proyecciones XBY en FP8; escalas UE8M0 verificadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion EXL3) |
| Tamano del repositorio | 331,8 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored y diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento. Por los metadatos y la nomenclatura (deepseek_v41, empaquetado de expertos a 3 bpw, 54 proyecciones XBY, decodificacion especulativa DSpark), se trata de un transformer de tipo mezcla de expertos (MoE) multimodal de la familia DeepSeek V4.1 Flash 1214. El proceso de cuantizacion parte de la variante "uncensored" de XBY y de la cuantizacion comunitaria de diffbot, que aplica empaquetado de expertos a 3 bits y un plan de memoria de host; XBY anade 54 proyecciones en FP8 tras verificar las escalas UE8M0 originales.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base uso RLHF, DPO u otra tecnica de alineacion. La etiqueta "uncensored" indica que la variante de XBY elimina o reduce las capas de rechazo, pero el propio autor advierte que el modelo aun puede negarse a responder. La decodificacion especulativa DSpark se usa en las pruebas de rendimiento del autor.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto (image-text-to-text) y produce texto.
- Razonamiento aritmetico y de conteo: el autor verifico el paso de una prueba de aritmetica en sus tests.
- Extraccion de texto en chino: verificada en los tests del autor.
- Recuperacion (retrieval): verificada en los tests del autor.
- Analisis de parametros de herramientas (tool parameter parsing): verificado en los tests del autor.
- Reconocimiento de imagenes: verificado en los tests del autor.
- Generacion de codigo: mencionada como caso de uso por el autor, con velocidades potencialmente inferiores a las de conteo.
- Modo sin censura (uncensored): reduce los rechazos, aunque no los elimina por completo.
- No se especifican capacidades de agentes, multi-step reasoning ni soporte multilingue detallado.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede extraer texto y estructura de capturas, escaneos o diagramas gracias a su pipeline image-text-to-text, y combinarlo con texto de contexto en la misma ventana de 16.384 tokens configurada.
- Extraccion de texto en chino: el autor verifico explicitamente la extraccion de texto en chino, lo que lo hace adecuado para tareas de OCR y normalizacion de documentos en ese idioma.
- Analisis de imagenes en flujos de trabajo internos: reconocimiento de imagenes verificado en pruebas, util para clasificacion o descripcion de contenido visual en entornos controlados.
- Generacion de codigo en entornos con GPU de datacenter: el autor menciona la generacion de codigo como caso de uso, con rendimiento inferior al de tareas de conteo; encaja en pipelines internos que ya dispongan de dos RTX PRO 6000.
- Tareas de recuperacion y QA sobre corpus: la capacidad de recuperacion verificada permite usarlo en sistemas de pregunta-respuesta sobre documentos, siempre que el contexto quepa en la ventana configurada.
- Automatizacion con llamadas a herramientas: el analisis de parametros de herramientas verificado permite integrarlo en flujos que generan argumentos JSON para APIs internas.
- Investigacion sobre modelos sin censura: util para estudiar el comportamiento de modelos con capas de rechazo reducidas, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de velocidad en dos RTX PRO 6000 Blackwell de 96 GB con TP2, modo GPU, contexto configurado de 16.384 tokens y decodificacion especulativa DSpark, con prompts cortos de conteo y 64 tokens generados por ronda:

| Metrica (mediana de 3 rondas) | Valor |
|---|---|
| Primera respuesta | 192,57 ms |
| Tasa estimada tras la primera respuesta | 159,99 tokens/s |
| Generacion extremo a extremo | 109,01 tokens/s |

Las tres rondas extremo a extremo dieron 19,80, 109,01 y 112,65 tokens/s. El autor advierte que la velocidad en preguntas generales y generacion de codigo puede ser inferior, y que la primera ronda fue mas lenta.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 331,8 GB, por lo que la inferencia requiere al menos dos GPU de 96 GB (192 GB en total) en modo TP2, segun la configuracion probada por el autor.
- GPU recomendadas: dos NVIDIA RTX PRO 6000 Blackwell de 96 GB (configuracion verificada). No hay datos sobre A100, H100 ni otras GPU.
- GPU de consumo: no cabe en GPU de consumo; el propio autor indica que la receta esta pensada para dos tarjetas de 96 GB.
- Despliegue: requiere la receta de ejecucion fijada de diffbot, con una compilacion personalizada de vLLM, kernels y dependencias con licencia. La variable PACK debe apuntar a la carpeta descargada de XBY.
- Latencia y throughput: primera respuesta de 192,57 ms y 109,01 tokens/s extremo a extremo en la configuracion indicada, con prompts de conteo y decodificacion especulativa DSpark.
- Descarga: `hf download xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 --local-dir DeepSeek-V4.1-Flash-1214-Uncensored-EXL3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-EXL3 (este) | 218.691.507.682 (metadatos) | 16.384 configurados en pruebas | EXL3 3 bpw + FP8 | MIT | Hugging Face, 331,8 GB |
| xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 | No disponible | No disponible | EXL3 3 bpw | No disponible | Hugging Face (cuantizacion base) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo oficial) |

No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- El modelo puede seguir negandose a responder pese a la etiqueta "uncensored"; el autor lo advierte explicitamente.
- Riesgo de respuestas incorrectas y de salida insegura: el autor indica que las pruebas solo cubren funcionalidad y generacion corta en el sistema listado.
- La cuantizacion a 3 bits en expertos y FP8 en 54 proyecciones puede degradar la calidad respecto al modelo original; no se publican evaluaciones de calidad.
- La ventana de contexto configurada en las pruebas es de 16.384 tokens; no se especifica el contexto maximo del modelo base.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- El despliegue requiere una receta de ejecucion fijada con compilacion personalizada de vLLM, kernels y dependencias con licencia, lo que limita la portabilidad.
- El rendimiento medido corresponde a prompts de conteo con decodificacion especulativa; la generacion de codigo y las preguntas generales pueden ser mas lentas.
- La licencia MIT cubre el repositorio, pero las dependencias de la receta de diffbot tienen sus propias licencias que deben revisarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- Modelo base uncensored: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/235ae66309a0371858760a95bf97a6f946a053df
- Cuantizacion comunitaria de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000/tree/f39eeeba84861e62350d19ed7f9152e7db93fd4a
- Receta de ejecucion de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000/tree/f39eeeba84861e62350d19ed7f9152e7db93fd4a/recipe
- Modelo oficial DeepSeek V4.1 Flash 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Informe de rendimiento (relativo al repo): benchmarks/report.md
- Muestras de resultados (relativo al repo): benchmarks/results.json
- Sumas de verificacion (relativo al repo): SHA256SUMS
