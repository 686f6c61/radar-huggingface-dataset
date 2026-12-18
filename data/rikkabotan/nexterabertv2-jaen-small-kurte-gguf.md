# RikkaBotan/NexteraBERTv2-JaEn-small-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-small-kurte-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-small-kurte, desarrollado por el investigador independiente japones RikkaBotan. El modelo base es un encoder de arquitectura NexteraBERTv2 afinado para clasificacion de texto en japones e ingles, y esta publicacion ofrece seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con la herramienta NexteraBERTv2.cpp.

La relevancia de esta ficha es doble: por un lado, demuestra un flujo de cuantizacion GGUF para arquitecturas de encoder que no son transformers decoder-only, algo poco comun en el ecosistema; por otro, advierte de una limitacion tecnica importante, ya que los ficheros no cargan en llama.cpp ni en llama-server porque esa herramienta no reconoce la arquitectura NexteraBERTv2. La carga se realiza mediante el script Python incluido en el repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

El modelo esta bajo licencia MIT, soporta japones e ingles, y su tamano reducido (el fichero Q4_K_M ocupa 59,5 MiB) lo hace adecuado para tareas de clasificacion en entornos con recursos limitados, siempre que se acepte la dependencia de la herramienta de carga especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder, clasificacion de secuencias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); pesos originales en PyTorch |
| Tamano del repositorio | 0,8 GB |
| Pipeline | text-classification |
| Modelo base | RikkaBotan/NexteraBERTv2-JaEn-small-kurte |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, disenado para tareas de clasificacion de secuencias (sequence-classification) y afinado sobre el modelo base RikkaBotan/NexteraBERTv2-JaEn-small-kurte. La model card no detalla el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni el volumen o composicion de los datos de entrenamiento, por lo que esos datos figuran como no disponibles.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el proceso de cuantizacion: se cuantizan unicamente los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K (Q6_K, Q5_K_M, Q4_K_M) requieren filas con un numero de pesos multiplo de 256; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto en japones e ingles (pipeline text-classification).
- Clasificacion por pares de frases: el tokenizador acepta dos oraciones como entrada ("first sentence", "second sentence"), lo que habilita tareas de similitud o inferencia textual.
- Inferencia con logits directos: la salida del modelo son logits, aptos para clasificacion multietiqueta o multiclase segun la cabeza afinada.
- Soporte de cuantizacion GGUF con seis niveles de precision, desde F32 sin perdida hasta Q4_K_M con 97,2 % de acuerdo respecto al modelo fp32.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales, al tratarse de un encoder de clasificacion.

## Casos de uso

- Clasificacion de resenas o comentarios en japones e ingles: el modelo puede etiquetar polaridad o categoria de un texto corto en produccion, con un fichero Q4_K_M de 59,5 MiB que cabe en memoria de cualquier servidor.
- Deteccion de pares de frases relacionadas: gracias a la entrada de dos oraciones que admite el tokenizador, es util para tareas de similitud semantica, duplicados o inferencia textual en pipelines de busqueda.
- Filtrado de contenido en foros o chats: al ser un encoder rapido y ligero, se puede desplegar como clasificador previo que descarte mensajes no relevantes antes de pasarlos a un modelo generativo.
- Moderacion de comentarios en plataformas bilingues ja/en: el soporte simultaneo de ambos idiomas permite un unico modelo para comunidades mixtas.
- Clasificacion en el borde (edge) o en dispositivos con poca memoria: la variante Q4_K_M (59,5 MiB) o Q5_K_M (67,8 MiB) permite ejecutar inferencia en CPU sin GPU dedicada.
- Etiquetado de datos para entrenamiento: el modelo puede preetiquetar grandes volumenes de texto en japones e ingles antes de una revision humana, acelerando la construccion de datasets.
- Integracion en investigacion sobre cuantizacion de encoders: las tablas de acuerdo con fp32 (99,8 % en Q8_0, 97,2 % en Q4_K_M) lo convierten en un caso de estudio reproducible para medir el impacto de la cuantizacion en modelos de clasificacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, GLUE, etc.). Si incluye una tabla de fidelidad de la cuantizacion frente al modelo fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder):

| Tipo de fichero | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 0,9998 |
| Q6_K | 99,20 | 0,9984 |
| Q5_K_M | 98,00 | 0,9952 |
| Q4_K_M | 97,20 | 0,9812 |

No se han publicado resultados de benchmarks de tarea (exactitud, F1, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 59,5 MiB (Q4_K_M) y 333,4 MiB (F32) solo para los pesos; hay que sumar el overhead de PyTorch y de la descompresion a float.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con mas de 1 GB de VRAM, y en CPU con memoria suficiente.
- Opciones de despliegue: no es compatible con llama.cpp, llama-server ni llama-embedding porque esa herramienta no reconoce la arquitectura NexteraBERTv2. La carga se realiza con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch. No hay soporte documentado para vLLM, TGI, Ollama ni otros servidores de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Carga en llama.cpp |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-kurte-gguf | no disponible | no disponible | MIT | GGUF | No |
| RikkaBotan/NexteraBERTv2-JaEn-small-kurte (base) | no disponible | no disponible | MIT | PyTorch | No aplica |
| Otros encoders BERT multilingues cuantizados a GGUF | no disponible | no disponible | variable | GGUF | Depende de la arquitectura |

No se dispone de datos de rendimiento de tarea para comparar con alternativas concretas; la comparativa se limita a aspectos de formato, licencia y compatibilidad de despliegue.

## Limitaciones y advertencias

- Los ficheros GGUF no cargan en llama.cpp ni en llama-server ni en llama-embedding; es obligatorio usar el script de carga de NexteraBERTv2.cpp, lo que limita la integracion con el ecosistema estandar de inferencia.
- La cuantizacion introduce degradacion: Q4_K_M pierde un 2,8 % de acuerdo respecto a fp32 y su coseno baja a 0,9812; para tareas sensibles conviene usar Q8_0 o F16.
- Solo soporta japones e ingles; no hay datos sobre otros idiomas.
- Al ser un encoder de clasificacion, no genera texto ni razona; no debe usarse como modelo conversacional.
- No se han publicado datos de sesgos, riesgo de alucinacion ni evaluaciones de robustez en la informacion disponible.
- La licencia MIT permite uso comercial sin restricciones, pero la dependencia de una herramienta de carga mantenida por un investigador independiente supone un riesgo de mantenimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-kurte
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
