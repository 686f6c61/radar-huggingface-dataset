# RikkaBotan/NexteraBERTv2-tiny-qnli-gguf

## Resumen

NexteraBERTv2-tiny-qnli-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-tiny-qnli, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (tarea QNLI, inferencia de implicacion textual en ingles). Lo publica RikkaBotan, un investigador independiente japones, y el repositorio contiene seis ficheros GGUF con distintos niveles de cuantizacion (de F32 a Q4_K_M) generados con la herramienta propia NexteraBERTv2.cpp.

El modelo base tiene 34.191.124 parametros (aproximadamente 34,2 M) y esta especializado en text-classification en ingles. Su relevancia practica es acotada pero clara: permite ejecutar un clasificador de frases ligerisimo (28,8 MiB en Q4_K_M) con perdida de precision minima respecto al modelo en fp32 (88,40 frente a 88,60 de accuracy en 500 ejemplos de validacion). Es un ejemplo de cuantizacion de encoders con GGUF fuera del ecosistema llama.cpp, ya que esta arquitectura no es reconocida por `llama-server` ni `llama-embedding`.

No es un modelo generativo ni un LLM conversacional: es un encoder de clasificacion. Cualquier evaluacion debe hacerse con esa expectativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2) con cabeza de clasificacion de secuencias |
| Parametros totales | 34.191.124 (aproximadamente 34,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor propio de NexteraBERTv2.cpp, compatible con formatos de cuantizacion ggml) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, una arquitectura tipo BERT con atencion bidireccional, afinada para clasificacion de secuencias. El checkpoint base, RikkaBotan/NexteraBERTv2-tiny-qnli, ha sido entrenado para la tarea QNLI (Question Natural Language Inference), que consiste en determinar si una frase dada es una respuesta correcta a una pregunta o si existe relacion de implicacion entre dos frases. El repositorio de esta ficha es exclusivamente una version cuantizada: no se ha reentrenado nada, solo se han convertido los pesos.

La cuantizacion se ha realizado con NexteraBERTv2.cpp, una implementacion propia del autor. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y los tensores pequenos permanecen en float de 32 bits. Las cuantizaciones de tipo K exigen filas multiples de 256 pesos; en el resto de casos se aplica el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion de secuencias en ingles: inferencia de implicacion textual (QNLI), con salida de logits por clase.
- Clasificacion de pares de frases (el tokenizer admite dos frases como entrada) o de una sola frase.
- Ejecucion en CPU y en entornos con muy poca memoria gracias al tamano reducido de los ficheros GGUF.
- Carga mediante el script `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a un modelo PyTorch.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No hay modo thinking ni etiquetas think en la model card.
- Capacidad multilingue: no disponible; el modelo declara solo ingles.

## Casos de uso

- Filtrado de pares pregunta-respuesta en pipelines de QA: el modelo permite puntuar si una respuesta candidata es relevante para una pregunta antes de pasarla a un modelo generativo, reduciendo coste y alucinaciones en sistemas de retrieval.
- Clasificacion de intenciones en asistentes de bajo recursos: con 28,8 MiB en Q4_K_M se puede desplegar en dispositivos embebidos o en contenedores minimos para etiquetar consultas de usuario en ingles.
- Deteccion de contradicciones en foros o comentarios: util para moderacion automatica que marca pares de afirmaciones incompatibles sin necesidad de un LLM.
- Pre-filtrado en pipelines de RAG: descartar fragmentos recuperados que no responden a la consulta antes de la generacion, ahorrando tokens de contexto en el modelo grande.
- Evaluacion de datasets de NLP: como referencia rapida de QNLI en entornos de investigacion donde no se quiere cargar un modelo grande.
- Clasificacion por lotes en CPU: al ser un encoder de 34 M de parametros, permite procesar grandes volumenes de pares de frases en servidores sin GPU.
- Prototipado de modelos de clasificacion: sirve como baseline ligero para comparar contra clasificadores mas grandes.

## Benchmarks y rendimiento

El autor publica una tabla de precision frente al modelo en fp32 sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Fichero | Tipo | Accuracy | Concordancia con fp32 | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | fp32 | 88,60 | - | - |
| F32 | F32 | 88,60 | 100,00 | 1,0000 |
| F16 | F16 | 88,60 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 88,40 | 99,80 | 0,9998 |
| Q6_K | Q6_K | 88,40 | 99,80 | 0,9998 |
| Q5_K_M | Q5_K_M | 88,80 | 99,00 | 0,9894 |
| Q4_K_M | Q4_K_M | 88,40 | 98,60 | 0,9878 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La tabla anterior es la unica evidencia cuantitativa proporcionada por el autor, y compara unicamente variantes del propio modelo entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones. El fichero mas grande (F32) ocupa 133,9 MiB; el mas pequeno (Q4_K_M), 28,8 MiB.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (incluso integradas) es suficiente; en la practica el cuello de botella sera el tokenizer y el overhead de PyTorch, no los pesos.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: el modelo no carga en `llama-server` ni `llama-embedding` porque llama.cpp no reconoce esta arquitectura. Debe cargarse con `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que descomprime los pesos a PyTorch. No se mencionan integraciones con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Dado el tamano (34 M de parametros), se espera inferencia en milisegundos por lote en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-tiny-qnli-gguf | 34,2 M | No disponible | Clasificacion (QNLI) | cc-by-sa-4.0 | GGUF via NexteraBERTv2.cpp |
| RikkaBotan/NexteraBERTv2-tiny-qnli | 34,2 M | No disponible | Clasificacion (QNLI) | cc-by-sa-4.0 | PyTorch (modelo base) |
| BERT-tiny (p.ej. prajjwal1/bert-tiny) | 4,4 M | 512 | Clasificacion general | Apache-2.0 | PyTorch, ONNX |
| DistilBERT-base | 66 M | 512 | Clasificacion general | Apache-2.0 | PyTorch, ONNX, GGUF via conversiones |

La comparativa con modelos de la misma categoria es aproximada: no se dispone de resultados de benchmarks comunes entre NexteraBERTv2-tiny-qnli y los modelos citados. La ventaja principal de esta ficha es el empaquetado GGUF con cuantizaciones agresivas y su licencia cc-by-sa-4.0, mas restrictiva que Apache-2.0 para uso comercial derivado.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado en otros idiomas.
- Es un encoder de clasificacion, no un generador: no produce texto ni responde instrucciones.
- La licencia cc-by-sa-4.0 impone compartir-al-igual: cualquier obra derivada debe publicarse con la misma licencia, lo que puede ser problematico en productos comerciales cerrados.
- Los ficheros GGUF no son compatibles con llama.cpp estandar (`llama-server`, `llama-embedding`); requieren el script propio de NexteraBERTv2.cpp, lo que limita la portabilidad y el soporte de la comunidad.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones fuera de los 500 ejemplos de validacion del autor.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero la salida de logits puede ser poco calibrada en dominios distintos al de QNLI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La longitud de contexto no esta documentada; no se debe asumir el limite tipico de 512 tokens de BERT sin verificarlo.
- El modelo base y esta version cuantizada comparten autor y fecha de creacion muy reciente (diciembre de 2026), por lo que la madurez del ecosistema de herramientas es baja.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-qnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
