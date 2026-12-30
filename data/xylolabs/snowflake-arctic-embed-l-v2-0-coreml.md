# Xylolabs/snowflake-arctic-embed-l-v2.0-CoreML

## Resumen
`Xylolabs/snowflake-arctic-embed-l-v2.0-CoreML` es un paquete de Core ML en int8 del modelo de embeddings `Snowflake/snowflake-arctic-embed-l-v2.0`, preparado para ejecutarse en el Apple Neural Engine de equipos con Apple silicon (macOS 15 o posterior). Lo publica Xylolabs como conversión cuantizada (relación `quantized` respecto al modelo base) y mantiene la licencia Apache-2.0 del original.

El modelo resuelve tareas de búsqueda multilingüe y similitud semántica: acepta textos de hasta 512 tokens y devuelve embeddings densos de 1.024 dimensiones. Su relevancia está en que permite hacer búsqueda semántica local en Mac sin GPU dedicada, con una penalización de precisión muy pequeña en int8 frente al FP32 original y latencias de milisegundos.

No es un modelo generativo: es un codificador basado en arquitectura XLM-RoBERTa que se expone mediante el pipeline `feature-extraction` y la librería `coreml`. El repositorio ocupa 0,6 GB y se exportó desde el checkpoint `ac6544c8a46e` (563 MB) del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) cuantizado en int8 y empaquetado en Core ML |
| Parametros totales | no disponible (el repositorio ocupa 0,6 GB; el modelo base reporta 563 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 tokens |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponibles en la metadata; la evaluación publicada incluye coreano, ingles, japones y chino, en linea con el caracter multilingue del modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete Core ML (libreria `coreml`), con script auxiliar `embed.py` y tokenizer |

Dimensiones de salida: embeddings densos de 1.024 numeros. Repositorio: 0,6 GB. Descargas: 15. Likes: 0. Creado el 2026-12-27 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento
El paquete deriva del modelo `Snowflake/snowflake-arctic-embed-l-v2.0`, que emplea una arquitectura XLM-RoBERTa orientada a embeddings de frases y similitud semantica. La conversion realizada por Xylolabs aplica cuantizacion int8 y compila el grafo para Core ML, de modo que el Apple Neural Engine pueda ejecutar la inferencia. El resultado no altera la interfaz: recibe texto de hasta 512 tokens y produce un vector de 1.024 dimensiones.

No se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta en esta ficha ninguna innovacion de decodificacion especulativa ni mecanismos de atencion lineal: al ser un encoder de embeddings, estas tecnicas no aplican. La unica optimizacion documentada es la cuantizacion int8 del paquete Core ML.

## Capacidades
- Generacion de embeddings densos de 1.024 dimensiones para busqueda y similitud semantica.
- Procesamiento de textos de hasta 512 tokens por entrada.
- Recuperacion multilingue: la evaluacion del autor cubre coreano, ingles, japones y chino.
- Busqueda y ranking de pasajes (documentos) frente a consultas, con prefijo `query: ` en la consulta y sin prefijo en los pasajes.
- Ejecucion nativa en Core ML sobre Apple Neural Engine, CPU y GPU de Apple silicon.
- Operacion local sin dependencias de nube ni GPU dedicada.
- No dispone de generacion de texto, tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento: es estrictamente un modelo de extraccion de caracteristicas.

## Casos de uso
- Busqueda semantica local en aplicaciones de escritorio para macOS: el modelo vectoriza documentos personales o corporativos (hasta 512 tokens por fragmento) y permite recuperar pasajes por similitud de embeddings sin enviar datos a servidores externos, gracias a que se ejecuta en el Neural Engine.
- Sistema de preguntas y respuestas sobre una base documental (RAG) en un Mac: el paquete genera embeddings de consultas y pasajes con la misma interfaz, de modo que un recuperador sencillo puede seleccionar los fragmentos mas relevantes antes de pasarlos a un LLM local.
- Busqueda multilingue en corpus mixtos: los datos publicados de MIRACL en coreano, ingles, japones y chino indican que el modelo mantiene calidad int8 muy cercana al FP32 original, lo que lo hace adecuado para indices que mezclan idiomas.
- Deduplicacion y agrupamiento de textos: al producir vectores normalizados de 1.024 dimensiones, se pueden calcular umbrales de similitud coseno para detectar duplicados o clusterizar tickets, articulos o mensajes.
- Clasificacion y filtrado por vecinos cercanos: en lugar de entrenar un clasificador, se almacenan embeddings etiquetados y se asignan categorias por proximidad, por ejemplo para moderacion o enrutado de soporte.
- Indice de notas y activos en herramientas para desarrolladores: integracion en editores o apps de conocimiento que necesitan buscar por significado en miles de notas y corregir errores de consulta; la latencia medida en Neural Engine (4,8 ms para textos de hasta 64 tokens y 52,5 ms hasta 512 tokens) permite actualizar resultados de forma interactiva.
- Busqueda en dispositivos con privacidad estricta: el uso de `computeUnits = .cpuAndNeuralEngine` en Swift permite ejecutar todo el pipeline en el equipo, util en sectores donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento
Metrica publicada: nDCG@10 x 100 (mas alto es mejor), con intervalos del 95 %. Evaluado en el Neural Engine de un Apple M4. MIRACL se evalua aqui como conjunto de negativos duros con coleccion reducida de pasajes, por lo que los valores no son comparables con los de MIRACL completo.

| Conjunto de prueba | Consultas / pasajes | Original FP32 | Paquete int8 | Diferencia | Diferencia con el indice del original |
|---|---:|---:|---:|---:|---:|
| MIRACL coreano | 213 / 43.293 | 66,61 | 66,57 | -0,04 [-0,36, +0,25] | -0,09 [-0,30, +0,07] |
| MIRACL ingles | 799 / 178.768 | 54,38 | 54,56 | +0,19 [-0,03, +0,43] | +0,08 [-0,10, +0,28] |
| MIRACL japones | 860 / 185.319 | 66,79 | 66,66 | -0,14 [-0,37, +0,09] | -0,22 [-0,45, -0,00] |
| MIRACL chino | 393 / 81.309 | 61,33 | 61,46 | +0,13 [-0,27, +0,57] | -0,02 [-0,30, +0,23] |
| Ko-StrategyQA | 592 / 9.251 | 80,42 | 80,43 | +0,01 [-0,13, +0,15] | +0,07 [-0,07, +0,24] |
| SciFact ingles | 300 / 5.183 | 70,59 | 70,35 | -0,24 [-0,61, +0,06] | -0,05 [-0,30, +0,12] |

Latencia para un solo texto, en Apple M4:

| Tokens en el texto | hasta 32 | 33 a 64 | 65 a 128 | 129 a 256 | 257 a 512 |
|---|---:|---:|---:|---:|---:|
| Neural Engine | 4,8 ms | 4,8 ms | 6,7 ms | 19,7 ms | 52,5 ms |
| CPU | 12,2 ms | 19,0 ms | 32,3 ms | 59,6 ms | 119,7 ms |
| GPU | 14,4 ms | 21,4 ms | 37,6 ms | 70,8 ms | 140,2 ms |

El propio autor indica que los intervalos de confianza deben tenerse en cuenta: diferencias de decimas no son concluyentes, aunque la coincidencia con el original es alta en todos los conjuntos medidos.

## Requisitos de hardware
- Plataforma: Apple silicon con macOS 15 o posterior (la medicion publicada se hizo en un Apple M4).
- Unidades de computo: Apple Neural Engine (recomendado), CPU o GPU; en Swift se recomienda `computeUnits = .cpuAndNeuralEngine`.
- Pesos: repositorio de 0,6 GB en Core ML int8; el auge de memoria en ejecucion no esta detallado en la informacion disponible.
- No requiere GPU dedicada NVIDIA: es un paquete exclusivo para el ecosistema Core ML / Apple.
- Compilacion inicial: alrededor de 90 segundos la primera vez tras la descarga; arranques posteriores de unos 2 segundos.
- Latencia: 4,8 ms hasta 64 tokens y 52,5 ms hasta 512 tokens en Neural Engine; los datos de CPU y GPU figuran en la tabla anterior.
- Throughput: no disponible en la informacion proporcionada.
- Despliegue: Core ML / `coremltools` en Python y Core ML nativo en Swift; el script `embed.py` se descarga con `hf download Xylolabs/snowflake-arctic-embed-l-v2.0-CoreML embed.py --local-dir .`. No hay versiones GGUF, vLLM, Ollama ni TGI en esta ficha.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Embeddings | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `Xylolabs/snowflake-arctic-embed-l-v2.0-CoreML` | Core ML int8 sobre XLM-RoBERTa | 512 tokens | 1.024 dim | Apache-2.0 | Hugging Face, 15 descargas, 0 likes | Optimizado para Apple Neural Engine; nDCG@10 vs FP32 casi identico |
| `Snowflake/snowflake-arctic-embed-l-v2.0` | Modelo base original | 512 tokens | 1.024 dim | Apache-2.0 | Hugging Face | Referencia FP32 frente a la que se mide la conversion; requiere otro runtime (PyTorch/ONNX) para Apple |
| `Snowflake/snowflake-arctic-embed-m-v2.0` | Modelo de menor tamano de la misma familia | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face | Existe como alternativa mas ligera; no se incluya en datos proporcionados |
| Alternativas de embeddings multilingues para Apple | no disponible | no disponible | no disponible | no disponible | no disponible | No hay modelos comparables en Core ML documentados en la informacion suministrada |

## Limitaciones y advertencias
- No es un modelo generativo: no responde preguntas ni escribira texto; cualquier uso RAG necesita otro modelo para la generacion.
- Solo funciona con el stack Core ML y requiere Apple silicon con macOS 15 o posterior; no puede ejecutarse en Linux ni en GPU NVIDIA.
- Limite de 512 tokens por texto; documentos mas largos deben trocearse antes de vectorizar, lo que puede perder contexto en los bordes de los fragmentos.
- Prefijo obligatorio en la consulta (`query: `) y ausencia de prefijo en los pasajes; no aplicarlo degrada la recuperacion, tal como indica el script `embed.py`.
- En Python hay que conservar los ultimos arrays de entrada de cada ventana mientras el modelo esta cargado (como hace `embed.py`); en caso contrario, una pausa entre llamadas puede provocar el cierre del proceso.
- La primera ejecucion tras la descarga tarda unos 90 segundos por la compilacion del paquete.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los embeddings pueden devolver resultados semanticamente cercanos aunque no relevantes; conviene fijar umbrales y validar con conjuntos propios.
- Sesgos: no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- Idiomas: la metadata no lista los idiomas soportados; la evidencia experimental cubre coreano, ingles, japones y chino. El comportamiento en castellano no esta medido en esta ficha.
- Los valores de MIRACL corresponden a una coleccion reducida con negativos duros y no son comparables con puntuaciones del MIRACL completo publicadas por otros modelos.
- Licencia Apache-2.0 con NOTICE adjunto: permite uso comercial, pero deben conservarse los avisos y atribuciones del proyecto.
- Verificar que la distribucion del modelo y sus derivados cumple con los terminos del modelo base y con la licencia de los textos indexados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/snowflake-arctic-embed-l-v2.0-CoreML
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/snowflake-arctic-embed-l-v2.0-coreml/
- Activos de marca y repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: `BENCHMARKS.md` en el repositorio
- Nota de licencia: `NOTICE` en el repositorio
- Script de ejemplo: `embed.py` en el repositorio
