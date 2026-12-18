# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jsnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline `text-classification`) en japones e ingles. Lo publica el investigador independiente japones RikkaBotan y esta pensado para tareas de inferencia de pares de frases o clasificacion de texto, probablemente en el ambito de inferencia de lenguaje natural (el sufijo `jsnli` sugiere JSNLI, un corpus de NLI en japones).

La relevancia de esta publicacion es practica: ofrece el modelo en seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con ficheros autocontenidos que incluyen pesos, hiperparametros, tokenizador y cabeza de clasificacion, reduciendo el peso desde 126 MiB en F32 hasta 24,4 MiB en Q4_K_M. La contrapartida es que estos GGUF no son compatibles con `llama.cpp`: la arquitectura NexteraBERTv2 no esta soportada por `llama-server` ni `llama-embedding`, y solo se cargan mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.

El modelo es extremadamente pequeno (el nombre indica "extratiny"), lo que lo hace adecuado para entornos con recursos muy limitados, pero tambien implica capacidad de representacion reducida. La licencia es CC-BY-SA 4.0, con obligacion de atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia NexteraBERTv2), con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el nombre indica variante "extratiny"; el fichero F32 pesa 126,0 MiB, lo que sugiere del orden de decenas de millones de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | GGUF (contenedor ggml), ficheros autocontenidos con pesos, hiperparametros, tokenizador y cabeza |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia NexteraBERTv2, derivado del modelo base RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli y afinado para clasificacion de secuencias. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni la longitud maxima de secuencia; tampoco se especifican los datos de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El sufijo `jsnli` apunta a un ajuste sobre un corpus de inferencia de lenguaje natural en japones, pero la model card no lo confirma explicitamente.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion realizado con NexteraBERTv2.cpp. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido y se carga desquantizando a PyTorch mediante el script del repositorio NexteraBERTv2.cpp.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), incluyendo pares de frases al estilo de tareas NLI.
- Procesamiento bilingue japones-ingles.
- Inferencia de relaciones entre frases (el sufijo `jsnli` sugiere entailment/contradiction/neutral, aunque no se detalla en la model card).
- Carga mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, con desquantizacion a PyTorch.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un encoder de clasificacion, no un modelo generativo.
- No es compatible con `llama-server` ni `llama-embedding` de llama.cpp.

## Casos de uso

- Clasificacion de pares de frases en japones e ingles: el modelo recibe dos frases y devuelve logits de clasificacion, adecuado para tareas de inferencia de lenguaje natural (entailment, contradiccion, neutralidad) en pipelines de evaluacion de consistencia textual.
- Filtrado de contenido en sistemas de moderacion bilingues: con 24,4 MiB en Q4_K_M puede desplegarse en entornos muy limitados para clasificar textos cortos en japones o ingles antes de pasarlos a modelos mayores.
- Deteccion de duplicados y similitud semantica: la cabeza de clasificacion sobre pares de frases permite puntuar pares candidatos en procesos de deduplicacion de corpus o busqueda de articulos relacionados.
- Clasificacion de intenciones en chatbots: al ser un encoder pequeno, puede ejecutarse en CPU y servir como primer clasificador de intencion o sentimiento en un pipeline de atencion al cliente.
- Etiquetado de datos a gran escala: su reducido tamano (24,4 MiB en Q4_K_M) permite procesar millones de ejemplos en CPU para preetiquetar datasets de entrenamiento antes de una revision humana.
- Evaluacion de calidad de traducciones japones-ingles: comparando la frase original con la traducida mediante el modelo se puede obtener una senal de fidelidad semantica en pipelines de control de calidad.
- Despliegue en dispositivos con recursos restringidos: los ficheros Q4_K_M y Q5_K_M caben en memoria de dispositivos embebidos o moviles, permitiendo clasificacion local sin conexion.

## Benchmarks y rendimiento

La model card incluye una tabla de fidelidad de la cuantizacion frente al modelo en fp32 (500 ejemplos de validacion, con posiciones enmascaradas por tratarse de un encoder; las puntuaciones distintas del coseno estan multiplicadas por 100):

| Tipo de fichero | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9999 |
| Q6_K | 99,60 | 0,9985 |
| Q5_K_M | 99,00 | 0,9977 |
| Q4_K_M | 96,80 | 0,9904 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero F32 ocupa 126,0 MiB, F16 66,2 MiB, Q8_0 38,2 MiB, Q6_K 31,4 MiB, Q5_K_M 27,8 MiB y Q4_K_M 24,4 MiB. Al desquantizar a PyTorch, el consumo de memoria se aproxima al del modelo en fp32 (del orden de cientos de MiB incluyendo activaciones y tokenizador).
- GPU recomendadas: cualquier GPU consumer es sobrada; el modelo cabe incluso en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp (`llama-server`, `llama-embedding`), Ollama ni TGI. Solo se carga mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU y GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jsnli-gguf | no disponible (F32: 126,0 MiB) | no disponible | ja, en | CC-BY-SA 4.0 | GGUF (solo via NexteraBERTv2.cpp) | Clasificacion de secuencias, cuantizacion verificada frente a fp32 |
| RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli (base) | no disponible | no disponible | ja, en | CC-BY-SA 4.0 | PyTorch (safetensors presumiblemente) | Modelo original sin cuantizar |
| Otros encoders bilingues ja-en (p. ej. familia BERT/mDeBERTa) | no disponible | no disponible | ja, en | variable | safetensors, GGUF via llama.cpp | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de modelos comparables con datos verificados en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Es un encoder de clasificacion, no un modelo generativo: no puede usarse para chat, generacion de texto ni razonamiento multi-paso.
- Los ficheros GGUF no cargan en llama.cpp (`llama-server`, `llama-embedding`), vLLM, Ollama ni TGI; la unica via de carga documentada es el script de NexteraBERTv2.cpp, lo que limita su integracion en stacks estandar.
- El proceso de carga desquantiza a PyTorch, por lo que el ahorro de memoria del formato GGUF se pierde en inferencia respecto al modelo fp32.
- La cuantizacion Q4_K_M reduce la concordancia con fp32 al 96,80 % y el coseno a 0,9904; para tareas sensibles a la calibracion de logits conviene usar Q8_0 o superior.
- Solo soporta japones e ingles; no hay datos sobre otros idiomas.
- La licencia CC-BY-SA 4.0 exige atribucion y compartir igual: las obras derivadas (incluidos modelos afinados) deben distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El modelo es extremadamente pequeno ("extratiny"), con capacidad de representacion limitada; se espera un rendimiento inferior a encoders de mayor tamano en tareas complejas.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos ni evaluaciones de robustez; al ser un clasificador, el riesgo se manifiesta como errores de etiquetado en dominios fuera de distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion ni validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
