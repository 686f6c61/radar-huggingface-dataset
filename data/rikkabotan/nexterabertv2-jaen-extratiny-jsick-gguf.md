# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jsick-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline text-classification) sobre el dataset JSICK. Lo publica el investigador independiente RikkaBotan (perfil de Hugging Face) y esta destinado a tareas de puntuacion y clasificacion de pares de frases en japones e ingles.

El paquete incluye seis ficheros GGUF autocontenidos (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que embeben pesos, hiperparametros, tokenizer y cabeza de clasificacion. Los pesos en F32 ocupan 126 MiB y la variante Q4_K_M solo 24,4 MiB, lo que convierte al modelo en apto para inferencia en CPU sin PyTorch.

Su relevancia actual radica en que demuestra una via de despliegue ligera (runtime C++ propio, kernels int8, latencias hasta 5,0 veces menores que PyTorch fp32 en un Core Ultra 7 265K con 18 hilos) para encoders pequenos de similitud semantica, con control de degradacion frente a fp32 medido con ejemplos de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2), red neuronal transformer bidireccional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ja, en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con tipos de cuantizacion de ggml) |

Tamano del repositorio: 0,3 GB. Ficheros y tamanos en disco: F32 126,0 MiB; F16 66,2 MiB; Q8_0 38,2 MiB; Q6_K 31,4 MiB; Q5_K_M 27,8 MiB; Q4_K_M 24,4 MiB.

## Arquitectura y entrenamiento

Se trata de un encoder transformer bidireccional de la familia NexteraBERTv2, en variante "extratiny" y especializado en clasificacion de secuencias sobre JSICK, el corpus de similitud semantica inferencial bilingue ja/en. La model card de esta cuantizacion no detalla el numero de capas, dimension oculta, cabezas de atencion ni numero de parametros, por lo que esos datos figura en la ficha del modelo base.

El proceso de cuantizacion se realiza con la herramienta NexteraBERTv2.cpp. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y otros tensores pequenos permanecen en float32. Los tipos K requieren filas multiplo de 256 pesos y, para el resto, se aplica la regla de llama.cpp de usar el tipo uniforme mas cercano. El runtime C++ anade, ademas, la cuantizacion de activaciones a 8 bits en los tipos cuantizados.

## Capacidades

- Clasificacion de secuencias y puntuacion de pares de frases (pipeline text-classification); la API expone `logits(sentence1, sentence2)`.
- Bilingue japones-ingles segun los metadatos del modelo.
- Inferencia en CPU mediante el runtime C++ `nexterabertv2-cli` o su binding de Python, sin dependencia de PyTorch.
- Carga opcional en PyTorch desorcionando los pesos para comparar o reproducir resultados.
- No es un modelo generativo: no admite tool calling, ni agentes, ni modo de razonamiento.
- No incluye capacidades multimodales (vision, audio) ni ventana conversacional.

## Casos de uso

- Puntuacion de similitud oracional ja/en en motores de recuperacion: el modelo devuelve logits sobre pares de frases y puede alimentar un ranking reranker en buscadores o bases documentales que mezclen contenido en japones e ingles.
- Deduplicacion de contenidos multililinguo en corpus de entrenamiento: clasificar pares de textos para detectar duplicados o casi duplicados usando Q4_K_M, que reduce el almacenamiento a 24,4 MiB por despliegue.
- Filtrado de QA bilingue en pipelines de versionado: puntuar si una pareja pregunta-respuesta es inferencial o contradice la premisa en conjuntos ja/en, integrandose como paso previo al entrenamiento de modelos generativos.
- Clasificacion en entornos sin GPU: su runtime int8 en CPU con latencias 2,3x-5,0x inferiores a PyTorch fp32 (Core Ultra 7 265K, 18 hilos) encaja en servidores de bajo coste o servicios edge.
- Validacion de datos sinteticos en japones: emplear como filtro de calidad discriminativo en pipelines que generen pares de frases con modelos grandes y necesiten verificar coherencia semantica.
- Prototipado academico de modelos de similitud semantica: el mismo artefacto ofrece seis niveles de precision para estudiar el compromiso tamano/rendimiento (Q8_0 dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3).
- Inferencia en lotes pequenos (batch de 8) sobre CPU multinucleo para tareas de etiquetado masivo que no justifiquen ambientes GPU con PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible. La model card solo aporta fidelidad frente a la cuantizacion fp32 del propio modelo base, con 500 ejemplos de validacion:

| Tipo | Concordancia con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,80 | 0,9999 |
| Q6_K | 99,40 | 0,9992 |
| Q5_K_M | 99,40 | 0,9985 |
| Q4_K_M | 98,40 | 0,9956 |

En velocidad, con Core Ultra 7 265K y 18 hilos, Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que PyTorch fp32 para una secuencia, y entre 2,0 y 3,5 veces para un batch de 8 (medido en encoders extratiny, small y base en ingles). Todos los tipos cuantizados comparten kernel int8, por lo que su velocidad es identica y solo varia el tamano y la precisión.

## Requisitos de hardware

- VRAM: no requiere GPU; el runtime C++ ejecuta en CPU. En memoria RAM el fichero Q4_K_M usa 24,4 MiB y F32 126,0 MiB.
- GPUS recomendadas: no aplica; el modelo no esta integrado en llama.cpp porque esta arquitectura no es reconocida por llama-server ni llama-embedding.
- Cabida en GPU de consumo: el tamano (24-126 MiB) permite en teoria ubicar los pesos en cualquier GPU, pero el runtime publicado es CPU (kernels int8).
- Despliegue: runtime C++ `nexterabertv2-cli` o binding Python del repositorio NexteraBERTv2.cpp; opcionalmente `python/nexterabert_v2_gguf.py` para cargar en PyTorch desorcionando.
- Latencia: 2,3x-5,0x inferior a PyTorch fp32 en Core Ultra 7 265K con 18 hilos; no se proporcionan milisegundos concretos ni throughput.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de otros modelos cuantizados GGUF de la misma familia ni de referencias comparativas de terceros. El propio runtime mide frente a PyTorch fp32 del mismo checkpoint, que constituye la unica referencia cuantitativa:

| Referencia | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Q4_K_M) | no disponible | no disponible | 98,40% concordancia con fp32; 2,3x-5,0x velocidad frente a PyTorch | cc-by-sa-4.0 | GGUF en Hugging Face |
| Modelo base fp32 (PyTorch) | no disponible | no disponible | Referencia (100%) | cc-by-sa-4.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un encoder de clasificacion con cabeza especifica: no sirve para generacion de texto, chat ni razonamiento abierto.
- Los GGUF emplean tipos ggml pero no son compatibles con llama.cpp (`llama-server`, `llama-embedding`); requieren el runtime NexteraBERTv2.cpp o su binding Python.
- Solo se cubren japones e ingles; no se documentan capacidades adicionales.
- La cuantizacion Q4_K_M reduce la concordancia al 98,40% frente a fp32, con un impacto de hasta 1,3 puntos en las metricas evaluadas segun la model card.
- La licencia cc-by-sa-4.0 obliga a compartir adaptaciones bajo la misma licencia y exige atribucion; en entornos comerciales hay que revisar la compatibilidad de esta clausula de shar-alike.
- No se proporcionan datos sobre sesgos, comportamiento ante entradas adversarias ni evaluacion en dominios fuera de JSICK; conviene validar en el dominio propio antes de desplegar.
- No hay informacion sobre longitud de contexto soportada por el modelo base en esta ficha.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsick
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
- Pagina de otro modelo del autor (logo): https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
