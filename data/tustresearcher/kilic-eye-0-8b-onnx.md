# TUSTResearcher/Kilic-Eye-0.8B-ONNX

## Resumen

Kilic-Eye 0.8B-ONNX es la version exportada a ONNX y cuantizada a 4 bits del modelo Kilic-Eye 0.8B, desarrollado por TUSTResearcher. Se trata de un modelo especializado en extraccion de informacion estructurada a partir de paginas de registros de sondeos (borehole logs) del ambito de la ingenieria geotecnica: lee el texto de una pagina y lo devuelve como JSON conforme a un esquema predefinido. La relevancia de esta variante concreta reside en que esta pensada para ejecutarse integramente en el navegador mediante Transformers.js y WebGPU, sin necesidad de servidor.

El modelo base pertenece a la familia Qwen3.5-0.8B (arquitectura transformer densa de aproximadamente 0.8 mil millones de parametros, licencia Apache-2.0) y ha sido afinado para una tarea de extraccion con salida estructurada. Esta version ONNX reutiliza los grafos de onnx-community/Qwen3.5-0.8B-ONNX-OPT con los pesos de Kilic-Eye, en cuantizacion de 4 bits por bloques de 32 con puntos cero, e incluye unicamente la parte de texto: el codificador de vision no esta presente.

El caso de uso declarado es la aplicacion GeoModel3D, que emplea el modelo con decodificacion greedy, el system prompt del modelo principal y una restriccion de esquema JSON aplicada sobre los logits (mediante xgrammar compilado a WebAssembly). El autor advierte de forma explicita que todo valor extraido debe ser revisado por una persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), exportado a ONNX para Transformers.js |
| Parametros totales | aproximadamente 0.8 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bloques de 32, con puntos cero); existe exportacion fp32 de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos `embed_tokens_q4` y `decoder_model_merged_q4`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-0.8B: un transformer denso de unos 0.8 mil millones de parametros. Sobre esa base, Kilic-Eye incorpora un ajuste especifico para la tarea de lectura de registros de sondeos y generacion de JSON conforme al esquema publicado en el repositorio del modelo base. Esta variante ONNX conserva los mismos grafos que la exportacion oficial de onnx-community, sustituyendo los pesos por los del modelo afinado.

El proceso de exportacion esta documentado en el repositorio GeoModel3D (`experiments/qwen-logs/onnx_export.py`) y se valido con comprobaciones concretas: cada peso de los grafos se corresponde exactamente con el checkpoint de PyTorch; la exportacion fp32 reproduce exactamente los tokens de PyTorch en 5 registros sinteticos retenidos de 400 tokens cada uno; los tensores de 4 bits se generaron con el mismo procedimiento que onnx-community (se reprodujeron bit a bit el embedding y 186 de los 187 tensores del decodificador de su exportacion de Qwen3.5-0.8B). Con la cuantizacion de 4 bits, el modelo reproduce los tokens de PyTorch en 400 tokens en 3 de los 5 registros, y en los otros 2 diverge dentro de la descripcion de una capa (en los tokens 268 y 238). No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Extraccion de informacion estructurada: convierte el texto de una pagina de registro de sondeo en JSON conforme a un esquema.
- Generacion de texto conversacional (pipeline declarado: text-generation).
- Salida restringida por esquema JSON sobre los logits, lo que garantiza validez sintactica del JSON generado.
- Ejecucion en navegador mediante Transformers.js y WebGPU.
- Inferencia con decodificacion greedy.
- Procesamiento exclusivamente de texto: el codificador de vision no esta incluido en esta exportacion.
- Capacidades multilingues: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos geotecnicos: procesar paginas escaneadas o digitalizadas de registros de sondeos en el propio navegador del ingeniero, sin enviar datos a un servidor, y obtener un JSON listo para importar en una base de datos.
- Integracion en GeoModel3D: el modelo es el componente de extraccion de la aplicacion, de modo que alimenta directamente la construccion de modelos geologicos 3D a partir de registros en papel.
- Flujos de trabajo con privacidad de datos: al ejecutarse en WebGPU dentro del navegador, permite tratar informes de sondeos confidenciales sin salida de datos a la nube.
- Pre-rellenado asistido con revision humana: generar borradores de JSON estructurado que un geologo valida y corrige, reduciendo el tiempo de transcripcion manual.
- Despliegue ligero en portales web: con un repositorio de 0.7 GB y cuantizacion de 4 bits, puede servirse como aplicacion web estatica para tecnicos de campo.
- Validacion de esquema en pipelines de datos: usar la restriccion JSON para garantizar que las extracciones cumplen el esquema antes de cargarlas en sistemas posteriores.
- Prototipado de extraccion documental en dominios similares: la combinacion de modelo pequeno, ONNX y restriccion de esquema sirve como plantilla para otras tareas de extraccion estructurada en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta comprobaciones de fidelidad de la exportacion:

| Comprobacion | Resultado |
|---|---|
| Correspondencia de pesos con el checkpoint PyTorch | Exacta en todos los pesos de los grafos |
| Exportacion fp32 frente a tokens de PyTorch | Identicos en 5 registros sinteticos de 400 tokens |
| Reproduccion de tensores 4 bits de onnx-community | Embedding y 186 de 187 tensores del decodificador, bit a bit |
| Modelo 4 bits frente a tokens de PyTorch | Identicos en 3 de 5 registros; divergencia en los otros 2 (tokens 268 y 238) |
| JSON valido con Transformers.js 4.3.2 y xgrammar WASM | 7 de 7 paginas de prueba (5 registros y 2 paginas que no son registros) |
| Coincidencia con la respuesta de PyTorch | 5 de 7 identicas; las otras 2 con los mismos campos de cabecera y numero de capas |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con cuantizacion de 4 bits y unos 0.8 mil millones de parametros, el peso de los tensores ronda los 0.4-0.5 GB, por lo que el consumo real dependera del backend y del contexto.
- GPU recomendadas: cualquier GPU con soporte de WebGPU para el caso de navegador; en servidor, GPUs de consumo como RTX 3060 o superiores son suficientes por tamano, aunque no hay datos oficiales.
- GPU de consumo: si, el modelo esta disenado para ejecutarse en el navegador sobre WebGPU.
- Opciones de despliegue: Transformers.js con WebGPU (via prevista), ONNX Runtime para ejecucion nativa; vLLM, llama.cpp, Ollama y TGI no estan documentados para esta exportacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kilic-Eye 0.8B-ONNX (este) | aproximadamente 0.8 B | no disponible | ONNX 4 bits | Apache-2.0 | Extraccion estructurada de registros de sondeos en navegador |
| Qwen3.5-0.8B | aproximadamente 0.8 B | no disponible | safetensors | Apache-2.0 | Modelo generalista base |
| onnx-community/Qwen3.5-0.8B-ONNX-OPT | aproximadamente 0.8 B | no disponible | ONNX | Apache-2.0 | Version ONNX optimizada del modelo generalista |

La comparativa con alternativas especializadas en extraccion documental no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que todo valor extraido debe ser verificado por una persona; no debe usarse como fuente de verdad sin revision.
- La cuantizacion de 4 bits introduce divergencias respecto a PyTorch en parte de las salidas (2 de 5 registros en las pruebas), lo que puede afectar a campos dentro de descripciones de capas.
- El modelo es de texto unicamente: no procesa imagenes, pese a que la etiqueta del repositorio incluya image-text-to-text; el codificador de vision no esta incluido.
- El ambito esta acotado a registros de sondeos geotecnicos y al esquema JSON definido; su uso fuera de ese dominio no esta validado.
- No se documentan sesgos conocidos, cobertura idiomatica ni comportamiento ante entradas fuera de dominio mas alla de las 2 paginas que no eran registros en las pruebas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los grafos ONNX de terceros deben respetar sus propias condiciones (ambos Apache-2.0 segun la model card).
- El repositorio registra 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de una publicacion reciente y sin adopcion documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TUSTResearcher/Kilic-Eye-0.8B-ONNX
- Modelo base: https://huggingface.co/TUSTResearcher/Kilic-Eye-0.8B
- Esquema JSON: https://huggingface.co/TUSTResearcher/Kilic-Eye-0.8B/blob/main/schema.json
- Grafos ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX-OPT
- Modelo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GeoModel3D: https://github.com/kilickursat/GeoModel3D
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- ONNX Runtime: https://onnxruntime.ai
