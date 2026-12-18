# RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte-gguf

## Resumen

NexteraBERTv2-JaEn-tiny-kurte-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-JaEn-tiny-kurte, un modelo encoder de clasificacion de secuencias (sequence-classification) afinado para japones e ingles, publicado por el desarrollador independiente RikkaBotan. El repositorio contiene seis ficheros GGUF autocontenidos (pesos, hiperparametros, tokenizer y cabeza de clasificacion) generados con la herramienta NexteraBERTv2.cpp.

El modelo base es un encoder de arquitectura NexteraBERTv2 de tamano "tiny", orientado a tareas de clasificacion de texto y pares de frases. Su relevancia practica reside en el empaquetado: al ser ficheros GGUF de entre 43 y 205 MiB, permiten desplegar un clasificador japones-ingles en entornos con recursos muy limitados, aunque con una salvedad importante: la arquitectura no es reconocida por llama.cpp, por lo que la carga requiere el script Python incluido en el repositorio NexteraBERTv2.cpp.

La licencia MIT y el soporte bilingue ja/en lo hacen adecuado para experimentacion e integracion en pipelines ligeros de NLP. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere un proyecto muy reciente o poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (NexteraBERTv2, familia `nexterabert_v2`) |
| Parametros totales | No disponible (variante "tiny"; el fichero F32 pesa 204,6 MiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), autocontenido (pesos, hiperparametros, tokenizer y cabeza) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NexteraBERTv2, un encoder de tipo transformer disenado para clasificacion de secuencias. El repositorio es una conversion cuantizada del modelo base `RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte`, afinado para sequence-classification. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto del modelo base.

En cuanto al proceso de cuantizacion, solo se cuantizan los pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), incluyendo clasificacion de pares de frases (el ejemplo de uso pasa dos frases al tokenizer).
- Soporte bilingue japones-ingles.
- Inferencia sobre CPU o GPU tras dequantizar los pesos a PyTorch mediante el script `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido: es un encoder de clasificacion, no un modelo generativo.

## Casos de uso

- Clasificacion de resenas o comentarios en japones e ingles: el modelo recibe una frase y devuelve logits de clase; con un umbral o una capa softmax se obtiene la etiqueta. Su tamano reducido (43 MiB en Q4_K_M) permite ejecutarlo en servidores pequenos o incluso en portatiles.
- Deteccion de pares de frases relacionadas (paraphrase detection, entailment): el ejemplo de la model card pasa dos frases al tokenizer, lo que encaja con tareas de comparacion semantica entre oraciones.
- Moderacion de contenido en foros bilingues ja/en: un clasificador binario o multiclase afinado sobre el modelo base puede filtrar mensajes en tiempo real con latencia muy baja.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes por categoria o idioma antes de asignarlas a un agente o a un pipeline posterior.
- Etiquetado de datos a gran escala: procesar lotes de documentos para anotar automaticamente conjuntos de entrenamiento de modelos mayores, aprovechando el bajo coste computacional.
- Filtrado previo en pipelines de recuperacion: clasificar fragmentos de texto como relevantes o irrelevantes antes de pasarlos a un modelo generativo, reduciendo el coste de inferencia del sistema completo.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente al modelo en fp32 (500 ejemplos de validacion, posiciones enmascaradas para un encoder; la metrica de acuerdo se multiplica por 100):

| Tipo de fichero | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 99,60 | 0,9997 |
| Q6_K | 99,60 | 0,9997 |
| Q5_K_M | 97,80 | 0,9931 |
| Q4_K_M | 95,80 | 0,9872 |

No se han publicado resultados de benchmarks de tareas (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,3 GB en F32 (204,6 MiB de pesos) y alrededor de 60-100 MB en Q4_K_M (43,1 MiB de pesos) una vez cargado en memoria, segun el framework.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en tarjetas integradas o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (GTX 1050, RTX 3050, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: no es compatible con `llama-server` ni `llama-embedding` de llama.cpp, porque llama.cpp no reconoce la arquitectura. La carga se realiza con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que dequantiza los pesos a un modelo PyTorch. No se mencionan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar directamente con alternativas. A nivel estructural, las alternativas mas cercanas serian encoders bilingues ja/en de tamano pequeno (por ejemplo, variantes de BERT o modelos tipo DeBERTa en versiones tiny/mini), pero no se han proporcionado metricas comparativas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-kurte-gguf | no disponible (tiny) | no disponible | MIT | GGUF |
| Alternativas bilingues ja/en tipo BERT tiny | no disponible | no disponible | variable | safetensors / GGUF |

## Limitaciones y advertencias

- No es compatible con llama.cpp pese a usar el contenedor GGUF: requiere el script Python de NexteraBERTv2.cpp, lo que limita su integracion en herramientas estandar.
- Es un modelo de clasificacion, no generativo: no puede usarse para chat, generacion de codigo ni tareas de razonamiento abierto.
- Solo cubre japones e ingles; no hay soporte declarado para castellano ni otros idiomas.
- No se han publicado datos sobre sesgos, riesgo de alucinacion (limitado en clasificacion, pero posible en etiquetas erroneas) ni sobre el dataset de entrenamiento.
- El repositorio tiene cero descargas y cero likes, y el modelo base es de un autor independiente: no hay evidencia publica de validacion en produccion.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base antes de desplegarlo en produccion.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 95,80 %: para tareas sensibles a la precision conviene usar Q8_0 o F16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-kurte
- Herramienta de conversion NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
