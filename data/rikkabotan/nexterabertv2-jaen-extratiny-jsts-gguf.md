# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts-gguf

## Resumen
NexteraBERTv2-JaEn-extratiny-jsts-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (pipeline `text-classification`) en japones e ingles. Lo publica el investigador independiente RikkaBotan y esta pensado para tareas de clasificacion y puntuacion de pares de frases, no para generacion de texto.

El modelo base es un encoder de tipo BERT (arquitectura `nexterabert_v2`) de tamano "extratiny", con una cabeza de clasificacion de secuencias. Esta publicacion ofrece seis ficheros GGUF (F32 a Q4_K_M) que empaquetan pesos, hiperparametros, tokenizer y cabeza del modelo en un unico contenedor, con el objetivo de reducir el tamano en disco y la memoria de inferencia manteniendo la precision del modelo fp32.

Su relevancia practica es acotada pero concreta: permite ejecutar un clasificador japones/ingles muy ligero (24,4 MiB en Q4_K_M) con perdida de calidad minima respecto a fp32 (Spearman 85,96 frente a 86,26). Conviene senalar que estos GGUF no son compatibles con `llama-server` ni `llama-embedding`, sino que requieren la herramienta propia NexteraBERTv2.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder transformer de tipo BERT) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible (el repo ocupa 0,3 GB; el fichero F32 pesa 126,0 MiB, lo que sugiere del orden de decenas de millones de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de la familia NexteraBERTv2, con arquitectura `nexterabert_v2` y una cabeza de clasificacion de secuencias. El modelo base `RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts` esta afinado para clasificacion de secuencias en japones e ingles; no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion de esta publicacion es el proceso de cuantizacion: solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un numero de pesos multiplo de 256; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Los ficheros se generan con NexteraBERTv2.cpp y se cargan mediante `python/nexterabert_v2_gguf.py`, que desquantiza los pesos al modelo PyTorch original.

## Capacidades
- Clasificacion de secuencias (pipeline `text-classification`), incluyendo la puntuacion de pares de frases.
- Procesamiento de texto en japones e ingles.
- Ejecucion con tokenizer y cabeza de clasificacion incluidos en el mismo fichero GGUF.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades de vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso
- Clasificacion de pares de frases en japones e ingles: el modelo acepta dos oraciones y devuelve logits de clasificacion, util para tareas de similitud, equivalencia o deteccion de duplicados en corpus bilingues.
- Filtrado de contenido en pipelines de datos: con 24,4 MiB en Q4_K_M puede ejecutarse en CPU para etiquetar o descartar documentos en lotes grandes antes de alimentar a un LLM.
- Moderacion o triaje ligero de comentarios: la cabeza de clasificacion permite asignar categorias a textos cortos con una huella de memoria minima.
- Busqueda semantica y deduplicacion: la puntuacion de pares de frases sirve para reordenar candidatos o eliminar registros repetidos en un indice.
- Servicios en entornos con recursos limitados: al caber en 24,4 MiB, puede desplegarse en contenedores pequenos o dispositivos edge sin GPU.
- Evaluacion de calidad de traducciones o respuestas: comparar la frase original con la generada mediante la puntuacion del modelo como senal auxiliar en un pipeline de QA.

## Benchmarks y rendimiento
El autor publica una comparativa de precision frente al modelo fp32 en 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas de la coseno estan multiplicadas por 100.

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 86,26 | - |
| F32 | 86,26 | 1,0000 |
| F16 | 86,26 | 1,0000 |
| Q8_0 | 86,23 | 1,0000 |
| Q6_K | 86,25 | 0,9999 |
| Q5_K_M | 86,35 | 0,9996 |
| Q4_K_M | 85,96 | 0,9982 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JGLUE, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el fichero Q4_K_M pesa 24,4 MiB y el F32 126,0 MiB, por lo que la memoria necesaria es del orden de decenas a cientos de MiB, muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no aplica; el modelo cabe en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) sin restricciones practicas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: los ficheros GGUF no cargan en `llama-server` ni `llama-embedding`; deben cargarse con `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que desquantiza los pesos al modelo PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (encoder de clasificacion japones/ingles) con encoders BERT pequenos, pero no hay cifras publicadas para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jsts-gguf | no disponible | no disponible | cc-by-sa-4.0 | GGUF |
| NexteraBERTv2-JaEn-extratiny-jsts (base) | no disponible | no disponible | cc-by-sa-4.0 | PyTorch |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un modelo generativo: solo clasifica secuencias; no debe usarse para generar texto, codigo ni razonamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado en japones e ingles, su comportamiento fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la cabeza de clasificacion puede producir etiquetas erroneas con confianza alta en dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y solo se declaran japones e ingles.
- Restricciones de licencia: cc-by-sa-4.0 exige atribucion y compartir igual; la cuantizacion no cambia los terminos del modelo base.
- Caveat de produccion: los ficheros GGUF no son compatibles con llama.cpp estandar (`llama-server`, `llama-embedding`); es necesario usar NexteraBERTv2.cpp, lo que limita las opciones de despliegue.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
