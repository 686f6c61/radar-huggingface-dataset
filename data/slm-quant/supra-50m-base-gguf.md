# SLM-Quant/Supra-50M-Base-GGUF

## Resumen

Supra-50M-Base-GGUF es el conjunto de cuantizaciones en formato GGUF del modelo base SupraLabs/Supra-50M-Base, publicado por el usuario SLM-Quant para su uso directo con llama.cpp. Se trata de un modelo de lenguaje de aproximadamente 51,8 millones de parametros totales, lo que lo situa en la categoria de small language models (SLM) orientados a inferencia en CPU o en hardware muy limitado. El repositorio ofrece tres variantes de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) con tamanos de entre 35,7 MB y 53,6 MB, cubriendo distintos compromisos entre precision y velocidad.

La relevancia de esta publicacion radica en su portabilidad: al estar cuantizado y empaquetado en GGUF, el modelo puede ejecutarse en equipos sin GPU dedicada, con dependencias minimas (llama.cpp o llama-cpp-python) y con un consumo de memoria del orden de decenas de megabytes. Esta pensado para prototipado rapido, entornos embebidos, pruebas de pipelines de generacion de texto y experimentacion con modelos base de escala muy reducida.

Es importante subrayar que se trata de un modelo *base* (no instruido ni conversacional) y que la model card no documenta capacidades especificas, idiomas ni resultados de evaluacion de calidad. La informacion disponible se limita a especificaciones de cuantizacion, rendimiento medido en CPU y detalles de conversion del tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer, segun la nomenclatura de SupraLabs; no confirmado en la model card) |
| Parametros totales | 51.786.240 (metadatos del Hub) |
| Parametros activos | No aplica (no se documenta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Detalles adicionales de los ficheros publicados:

| Fichero | Cuantizacion | Tamano | Generacion (tokens/s) | Prompt (tokens/s) |
|---|---|---|---|---|
| Supra-50M-Base-Q4_K_M.gguf | Q4_K_M | 35,7 MB | 209,4 | 969,5 |
| Supra-50M-Base-Q5_K_M.gguf | Q5_K_M | 39,1 MB | 132,8 | 580,4 |
| Supra-50M-Base-Q8_0.gguf | Q8_0 | 53,6 MB | 106,6 | 618,0 |

Las cifras de velocidad se midieron con `llama-bench` en CPU exclusivamente (Intel Xeon a 2,00 GHz, 2 hilos).

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna, el proceso de entrenamiento ni la composicion del dataset del modelo base SupraLabs/Supra-50M-Base. La model card de esta publicacion unicamente indica que se trata de cuantizaciones GGUF del modelo base original, convertidas para su uso con llama.cpp.

El unico detalle tecnico de la conversion que se menciona es que el tokenizer se convirtio utilizando el pre-tokenizer `gpt-2` de llama.cpp. El autor advierte que los IDs de token coincidieron con los de Hugging Face en las entradas de prueba, pero que esto no constituye una garantia para todas las entradas posibles. Asimismo, se indica que algunos tensores pueden usar un tipo distinto al que sugiere el nombre del fichero, y que esa informacion detallada puede consultarse en el fichero `quant_manifest.json` del repositorio.

## Capacidades

Debido a la ausencia de informacion especifica en la model card, las capacidades se limitan a lo que puede inferirse de la naturaleza del modelo y su formato:

- Generacion de texto autoregresiva (el ejemplo de uso muestra una completacion simple con el prompt "Once upon a time").
- Ejecucion mediante llama.cpp (CLI `llama-completion`) y llama-cpp-python (API `Llama`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los metadatos del Hub).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- No se documenta soporte multilingue ni idiomas concretos.

Al tratarse de un modelo base de ~50M de parametros, es razonable esperar capacidades limitadas, pero la ficha no confirma ni niega ninguna de ellas, por lo que no se puede atribuir capacidad alguna de manera fiable.

## Casos de uso

- **Prototipado rapido de pipelines de generacion de texto**: el modelo puede integrarse en scripts de Python mediante `llama-cpp-python` para validar flujos de completacion sin depender de APIs externas ni de GPU. Su tamano (35,7 MB en Q4_K_M) permite iterar sobre prompts en segundos.
- **Inferencia en CPU para entornos sin GPU**: gracias a las cifras de 209 tokens/s de generacion en Q4_K_M sobre un Xeon de 2 GHz con 2 hilos, el modelo es viable en servidores de bajo coste, contenedores ligeros o equipos de escritorio sin acelerador grafico.
- **Aplicaciones embebidas y edge computing**: con un fichero de decenas de megabytes, es candidato para prototipos en dispositivos con memoria muy limitada, siempre que se valide previamente la calidad de las salidas, que la model card no documenta.
- **Pruebas de herramienta y validacion de infraestructura**: el repositorio sirve para verificar la conversion de tokenizer con pre-tokenizer `gpt-2` y el comportamiento de llama.cpp frente a Hugging Face en entradas concretas, util como caso de test en pipelines de cuantizacion.
- **Investigacion comparativa sobre cuantizacion**: las tres variantes permiten estudiar el compromiso entre tamanos de fichero (35,7 MB / 39,1 MB / 53,6 MB) y velocidad (209,4 / 132,8 / 106,6 tokens/s en generacion), lo que resulta util para disenar estrategias de cuantizacion en modelos pequenos.
- **Base para posteriores ajustes (fine-tuning) en entornos de bajo presupuesto**: el modelo base en su variante Q8_0, la mas cercana a los pesos originales, puede servir como punto de partida para experimentos de adaptacion, aunque no se documentan resultados de calidad que avalen el enfoque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento publicada son los datos de `llama-bench` en CPU (generacion y prompt en tokens/s) recogidos en la seccion de especificaciones. El propio autor aclara que estas cifras no miden la calidad de las salidas y que variaran en otro hardware.

## Requisitos de hardware

- **VRAM estimada**: no se requiere GPU; en CPU el consumo de memoria debe rondar el tamano del fichero GGUF (35,7 MB en Q4_K_M, 39,1 MB en Q5_K_M, 53,6 MB en Q8_0) mas el overhead del proceso de llama.cpp y el contexto, no documentado, por lo que no puede acotarse el total.
- **GPU recomendadas**: no disponibles. La model card no reporta mediciones en GPU; los datos publicados son exclusivamente de CPU.
- **Cabe en GPU consumer**: si, previsiblemente en cualquier GPU consumer actual por el reducido tamano de los pesos, aunque no se aportan mediciones que lo confirmen.
- **Opciones de despliegue**: llama.cpp (CLI `llama-completion`), llama-cpp-python (API `Llama`), y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere soporte para endpoints del Hub, sin mas detalle.
- **Latencia y throughput**: medidos en CPU con `llama-bench` sobre Intel Xeon a 2,00 GHz y 2 hilos: entre 209,4 y 106,6 tokens/s en generacion y entre 969,5 y 580,4 tokens/s en procesamiento de prompt, segun la cuantizacion. No hay datos de latencia en GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo base SupraLabs/Supra-50M-Base es la contrapartida en pesos originales de esta cuantizacion; ambas comparten licencia Apache 2.0 y parametros totales, pero solo se documentan cifras de rendimiento para las variantes GGUF.

| Modelo | Parametros | Formato | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Supra-50M-Base-GGUF (SLM-Quant) | 51,8M | GGUF (Q4_K_M, Q5_K_M, Q8_0) | Apache 2.0 | Tokens/s en CPU para los tres ficheros |
| SupraLabs/Supra-50M-Base | 51,8M (mismo modelo base) | No disponible en el repositorio | Apache 2.0 | No disponible |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria con datos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- **Modelo base, no instruido**: no se documenta alineacion, fine-tuning instruccional ni RLHF; es previsible que las salidas no sigan instrucciones complejas, aunque esto no se confirma explicitamente.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; no se publican evaluaciones que lo cuantifiquen.
- **Sesgos conocidos**: no disponibles.
- **Idiomas**: no se documenta que idiomas soporta; no puede asumirse castellano ni ingles.
- **Contexto**: la longitud de contexto no esta publicada, por lo que no puede asegurarse el comportamiento en prompts largos.
- **Tokenizer**: la conversion usada es `gpt-2`; el autor advierte explicitamente de que la coincidencia de IDs con Hugging Face se comprobo solo en entradas de prueba y no es prueba para cualquier entrada.
- **Tensores mixtos**: algunos tensores pueden usar un tipo distinto al indicado en el nombre del fichero; debe revisarse `quant_manifest.json`.
- **Metricas de velocidad**: los datos publicados provienen de una unica configuracion de CPU (Xeon 2,00 GHz, 2 hilos) y no representan rendimiento en otro hardware ni la calidad de las salidas.
- **Licencia**: Apache 2.0, permisiva para uso comercial, siempre que se respeten las condiciones de la licencia (aviso de copyright y de cambios).
- **Repositorio publicado el 2027-01-01** con 0 descargas y 0 likes; no hay evidencia de uso o validacion por parte de la comunidad en el momento de redactar esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SLM-Quant/Supra-50M-Base-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-50M-Base
- Grafico de tamano y velocidad: https://huggingface.co/SLM-Quant/Supra-50M-Base-GGUF/resolve/main/size_vs_speed.png
- Manifiesto de cuantizacion (referenciado en la model card): `quant_manifest.json` en el repositorio (URL no disponible)
- Paper, blog, demo u otros enlaces: no disponibles
