# RikkaBotan/NexteraBERTv2-JaEn-small-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-small-jsnli-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-small-jsnli, desarrollado por RikkaBotan, un investigador independiente japones centrado en NLP. El modelo base es un encoder afinado para una tarea de clasificacion (el sufijo "jsnli" sugiere un ajuste sobre un corpus tipo NLI en japones e ingles) que trabaja con pares de frases y devuelve logits de clasificacion.

La relevancia de esta publicacion es practica: ofrece seis variantes de cuantizacion (de F32 a Q4_K_M) en un unico archivo autocontenido que incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. El formato es el contenedor GGUF de ggml, pero la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding`; se cargan mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.

El modelo esta pensado para entornos con recursos limitados donde se necesita inferencia de clasificacion en japones e ingles con un footprint de entre 60 y 333 MiB, manteniendo una concordancia con el modelo fp32 del 97,40 % en la cuantizacion mas agresiva (Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; pesos, hiperparametros, tokenizador y cabeza incluidos) |
| Tamano del repositorio | 0,8 GB |
| Libreria | gguf |
| Pipeline | text-classification |
| Modelo base | RikkaBotan/NexteraBERTv2-JaEn-small-jsnli |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, una arquitectura tipo transformer bidireccional orientada a tareas de comprension y clasificacion de texto. La model card del repositorio cuantizado no documenta el numero de capas, dimensiones ocultas ni el numero de tokens de entrenamiento; estos datos corresponden al modelo base RikkaBotan/NexteraBERTv2-JaEn-small-jsnli, cuya ficha no se incluye en la informacion proporcionada. El sufijo "jsnli" indica un ajuste fino para una tarea de inferencia de relacion entre frases (natural language inference) en japones e ingles, y la cabeza de clasificacion se conserva dentro de cada archivo GGUF.

En cuanto al proceso de cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada archivo se desquantiza y ejecuta en el mismo modelo PyTorch que los pesos originales, de modo que la unica diferencia medida es la derivada de la cuantizacion.

## Capacidades

- Clasificacion de secuencias y de pares de frases (entrada de una o dos frases con `tokenizer("first sentence", "second sentence")`), devolviendo logits.
- Procesamiento bilingue japones-ingles en el mismo modelo.
- Inferencia en CPU o GPU con un footprint muy reducido (desde 59,5 MiB en Q4_K_M).
- Carga autocontenida: el archivo GGUF incluye pesos, hiperparametros, tokenizador y cabeza, sin necesidad de descargar el modelo base por separado.
- Compatibilidad con el ecosistema PyTorch tras la desquantizacion mediante `nexterabert_v2_gguf.load_model`.
- No dispone de generacion de texto, tool calling, modo de razonamiento ni capacidades multimodales: es un encoder de clasificacion.

## Casos de uso

- Clasificacion de pares de frases en japones e ingles: el modelo recibe dos frases y devuelve logits de relacion (por ejemplo, implicacion, contradiccion o neutralidad), adecuado para filtrar pares de preguntas y respuestas o detectar duplicados en corpus bilingues.
- Moderacion y filtrado de contenido en foros japoneses: con 59,5 MiB en Q4_K_M y una concordancia del 97,40 % con fp32, puede desplegarse en servidores modestos para clasificar comentarios por categoria sin GPU dedicada.
- Enrutamiento de tickets de soporte: al clasificar la relacion entre la consulta del usuario y respuestas candidatas, permite asignar incidencias a colas especializadas en entornos con mezcla de japones e ingles.
- Deteccion de similitud semantica en buscadores internos: la salida de logits sobre pares de frases sirve para reordenar resultados o agrupar documentos duplicados en repositorios bilingues.
- Evaluacion de calidad de traduccion automatica: comparando la frase original en japones con su traduccion al ingles mediante la cabeza de clasificacion, se pueden marcar pares sospechosos para revision humana.
- Clasificacion de resenas de producto: el modelo puede etiquetar resenas japonesas e inglesas en categorias predefinidas por el ajuste fino, con despliegue en contenedores ligeros gracias al tamano reducido de los ficheros.
- Investigacion reproducible en cuantizacion: los seis niveles publicados con metricas de concordancia y coseno frente a fp32 permiten estudiar el impacto de la cuantizacion en modelos encoder pequenos.

## Benchmarks y rendimiento

La model card publica la concordancia de cada cuantizacion frente al modelo fp32, medida sobre 500 ejemplos de validacion con posiciones enmascaradas (encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | Concordancia con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| PyTorch fp32 | - | - | - |
| F32 | 100,00 | 1,0000 | 333,4 MiB |
| F16 | 100,00 | 1,0000 | 170,3 MiB |
| Q8_0 | 99,80 | 1,0000 | 93,8 MiB |
| Q6_K | 99,60 | 0,9997 | 76,5 MiB |
| Q5_K_M | 98,60 | 0,9990 | 67,8 MiB |
| Q4_K_M | 97,40 | 0,9962 | 59,5 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JSNLI u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 60 MiB (Q4_K_M) y 333 MiB (F32) solo para los pesos; el pico real depende del runtime PyTorch y del tamano del lote, pero en cualquier caso es inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de memoria, e incluso en CPU.
- Opciones de despliegue: no es compatible con `llama-server` ni `llama-embedding` de llama.cpp, porque llama.cpp no reconoce la arquitectura NexteraBERTv2. La unica via documentada es `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza a PyTorch. No se documenta soporte en vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, los modelos encoder de clasificacion bilingues de tamano pequeno (por ejemplo, variantes de BERT o DeBERTa afinadas para NLI) suelen publicarse en safetensors y con soporte directo en transformers, mientras que este modelo se distribuye en GGUF con un runtime propio. No se incluyen cifras comparativas porque no hay benchmarks publicados en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Soporte en llama.cpp |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jsnli-gguf | no disponible | no disponible | cc-by-sa-4.0 | GGUF | No |
| Alternativas encoder bilingues pequenas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que los archivos GGUF no se pueden usar con las herramientas estandar del ecosistema (llama-server, llama-embedding, Ollama). Requiere el script de carga del repositorio NexteraBERTv2.cpp.
- El modelo es un encoder de clasificacion: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Solo cubre japones e ingles; no hay datos sobre otros idiomas.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un corpus NLI bilingue hereda los sesgos de dicho corpus, que no se describe en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido de generacion libre, pero la clasificacion puede ser erronea en dominios alejados de los datos de ajuste; no se publican metricas de exactitud absoluta, solo de concordancia con fp32.
- La licencia cc-by-sa-4.0 es copyleft: obliga a compartir las obras derivadas bajo la misma licencia y a atribuir al autor, lo que condiciona el uso comercial y la redistribucion de modelos derivados.
- La cuantizacion Q4_K_M pierde un 2,60 % de concordancia frente a fp32; para tareas sensibles conviene usar Q8_0 o F16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni comunidad que reporte incidencias.
- La fecha de creacion indicada (2026-12-18) y el tamano del repositorio (0,8 GB) deben verificarse antes de integrar el modelo en un pipeline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
