# RikkaBotan/NexteraBERTv2-JaEn-small-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-small-jcola-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-small-jcola, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification) en japones e ingles. Lo publica RikkaBotan, investigador independiente japones, y el modelo base es una variante "small" afinada sobre el dataset jcola.

El repositorio contiene seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion) que van desde F32 sin cuantizar (333,4 MiB) hasta Q4_K_M (59,5 MiB). La particularidad tecnica es que estos GGUF no se cargan con llama.cpp: la arquitectura NexteraBERTv2 no es reconocida por llama-server ni llama-embedding, y deben cargarse mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

Su relevancia practica es acotada pero concreta: permite ejecutar un clasificador de texto japones-ingles en entornos con muy poca memoria (menos de 100 MiB de pesos en Q8_0) con perdida de precision medida y documentada frente al modelo en fp32. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto recien publicado y sin adopcion registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (familia NexteraBERTv2, variante small); arquitectura no soportada por llama.cpp |
| Parametros totales | no disponible (el repo ocupa 0,8 GB con los seis ficheros; F32 pesa 333,4 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2 en su variante small, afinado para clasificacion de secuencias y orientado a pares de frases japones-ingles (el sufijo "jcola" remite al dataset JCoLA, de juicios de aceptabilidad linguistica en japones). La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el numero de tokens de entrenamiento, por lo que esos datos deben considerarse no disponibles.

En cuanto a la cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256, y las filas restantes usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. La model card reporta la fidelidad de cada cuantizacion frente al modelo fp32, evaluada sobre 500 ejemplos de validacion con posiciones enmascaradas (adecuado para un encoder): F32 y F16 alcanzan un 100,00 % de acuerdo y coseno 1,0000; Q8_0 un 100,00 % y coseno 0,9998; Q6_K y Q5_K_M un 99,80 % (coseno 0,9978 y 0,9969); y Q4_K_M un 99,00 % con coseno 0,9862.

## Capacidades

- Clasificacion de secuencias de texto (pipeline text-classification), incluyendo clasificacion de pares de frases.
- Procesamiento bilingue japones-ingles, con tokenizador incluido en cada fichero GGUF.
- Evaluacion de aceptabilidad linguistica en japones, segun el dataset de afinado (jcola).
- Inferencia con pesos cuantizados en memoria reducida, con descompresion a PyTorch mediante NexteraBERTv2.cpp.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio: es un encoder discriminativo, no un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtrado de contenidos en japones: clasificar comentarios o resenas como aceptables o no aceptables en un pipeline de moderacion, ejecutando el modelo en Q8_0 (93,8 MiB) en una CPU sin GPU y con perdida de precision practicamente nula frente a fp32.
- Deteccion de pares de frases en sistemas de traduccion: dado un par japones-ingles, puntuar su correspondencia o su calidad gramatical antes de publicarlo, aprovechando que el modelo se entrena con pares de frases.
- Analisis de aceptabilidad linguistica para herramientas de correccion de japones: integrar el clasificador en un corrector ortografico o de estilo para marcar construcciones dudosas, usando la variante jcola del afinado.
- Clasificacion de documentos bilingues en entornos embebidos: desplegar el fichero Q4_K_M (59,5 MiB) en dispositivos con poca RAM para etiquetar documentos cortos en japones o ingles, aceptando el 99,00 % de acuerdo con fp32.
- Etiquetado masivo de corpus para entrenamiento: preetiquetar conjuntos de datos japones-ingles con el modelo en Q6_K o Q5_K_M (76,5 y 67,8 MiB) y revisar solo los casos de baja confianza, reduciendo el coste de anotacion manual.
- Investigacion reproducible sobre cuantizacion: usar los seis ficheros del repo para replicar la curva de degradacion F32 a Q4_K_M sobre 500 ejemplos de validacion y comparar con otras tecnicas de compresion.
- Servicio de clasificacion de baja latencia en CPU: cargar el modelo una vez con `load_model` y servir peticiones de clasificacion en un microservicio Python, dado que el modelo es pequeno y no requiere GPU.

## Benchmarks y rendimiento

La model card solo publica la fidelidad de las cuantizaciones frente al modelo fp32, no resultados de benchmarks estandar (MMLU, GLUE, JCoLA u otros).

| Fichero | Tipo | Acuerdo con fp32 (%) | Coseno con fp32 | Tamano |
|---|---|---:|---:|---:|
| F32 | sin cuantizar | 100,00 | 1,0000 | 333,4 MiB |
| F16 | media precision | 100,00 | 1,0000 | 170,3 MiB |
| Q8_0 | 8 bits | 100,00 | 0,9998 | 93,8 MiB |
| Q6_K | 6 bits | 99,80 | 0,9978 | 76,5 MiB |
| Q5_K_M | 5 bits (proyecciones de salida a 6 bits) | 99,80 | 0,9969 | 67,8 MiB |
| Q4_K_M | 4 bits (proyecciones de salida a 6 bits) | 99,00 | 0,9862 | 59,5 MiB |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 60 MiB (Q4_K_M) y 334 MiB (F32) solo en pesos; al descomprimir a PyTorch se anade el coste de los tensores en float32 y del grafo de ejecucion, por lo que conviene reservar al menos 1 GB de RAM.
- GPU recomendadas: cualquier GPU consumer con 1 GB o mas de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4090); tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual; el cuello de botella no es la VRAM sino el soporte de la arquitectura.
- Opciones de despliegue: no se puede usar vLLM, llama.cpp, llama-server, llama-embedding, Ollama ni TGI, porque ninguna de estas herramientas reconoce la arquitectura NexteraBERTv2. El unico camino documentado es `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos y los carga en el modelo PyTorch original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el modelo se situa en la categoria de encoders pequenos bilingues japones-ingles para clasificacion de secuencias, donde las alternativas habituales serian encoders BERT o DeBERTa afinados para japones, con formatos y licencias distintos; ninguna de ellas aparece referenciada en la model card.

| Aspecto | NexteraBERTv2-JaEn-small-jcola-gguf | Alternativas de la misma categoria |
|---|---|---|
| Parametros | no disponible (variante small) | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no disponible | no disponible |
| Licencia | cc-by-sa-4.0 | no disponible |
| Disponibilidad | GGUF via NexteraBERTv2.cpp | no disponible |

## Limitaciones y advertencias

- La arquitectura no es compatible con llama.cpp ni con ningun runtime estandar basado en GGUF: los ficheros solo se cargan con el script de NexteraBERTv2.cpp, lo que limita el despliegue a Python y PyTorch.
- La licencia cc-by-sa-4.0 es copyleft: obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El modelo es un encoder discriminativo: no genera texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Cobertura linguistica limitada a japones e ingles; el comportamiento fuera de esos idiomas no esta documentado.
- La longitud de contexto no se indica en la model card, por lo que no se puede planificar el procesamiento de documentos largos sin medirla.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de clasificaciones erroneas o sobreconfiadas, especialmente con el fichero Q4_K_M (99,00 % de acuerdo con fp32 y coseno 0,9862).
- El repositorio registra 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- El autor se identifica como investigador independiente; no hay publicacion tecnica ni informe de evaluacion asociado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jcola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
