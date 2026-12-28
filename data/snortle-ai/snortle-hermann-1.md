# Snortle-AI/Snortle-Hermann-1

## Resumen

Snortle Hermann 1 es un modelo de lenguaje de 259 millones de parametros desarrollado por Snortle-AI, construido sobre una arquitectura xLSTM (Extended Long Short-Term Memory) en lugar del transformer convencional. Con 12 bloques, dimension de modelo de 1280 y un vocabulario de 16.384 tokens, el modelo esta disenado para generacion de texto en ingles con una ventana de contexto de 1024 tokens.

Su rasgo mas distintivo es la integracion de un mecanismo de busqueda externa mediante etiquetas de busqueda: el modelo puede emitir una consulta y responder a partir del resultado devuelto por la aplicacion que lo aloja. Este enfoque de augmentation por recuperacion (RAG) resulta relevante porque la propia model card admite debilidades en la recuperacion factual; la busqueda compensa esa limitacion en un modelo de tamano reducido.

El modelo se publica con licencia "other" (personalizada) y esta orientado a experimentacion con arquitecturas xLSTM, un patron que esta ganando interes como alternativa con coste cuadratico menor en secuencias largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xLSTM (12 bloques, d_model 1280) |
| Parametros totales | 259M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other (licencia personalizada, consultar terminos) |
| Formato de pesos | PyTorch (safetensors no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura xLSTM con 12 bloques y dimension de modelo 1280, con un vocabulario de 16.384 tokens. xLSTM sustituye la atencion por celdas recurrentes con puertas exponenciales y matriciales, lo que en teoria ofrece un coste lineal en longitud de secuencia frente al cuadratico de la atencion estandar. No se especifica el tipo de bloque xLSTM (sLSTM, mLSTM o hibrido).

El entrenamiento combina dos fases. La preentrenamiento usa SmolLM-Corpus (ODC-By v1.0), Python-Edu (ODC-By v1.0), OpenMathInstruct-2 (CC BY 4.0) y MetaMathQA (MIT), es decir, texto general, codigo Python y datos matematicos. El ajuste fino usa SmolTalk (Apache 2.0) con los ejemplos de tool-call eliminados, el dataset de RAG rag-dataset-12000 (Apache 2.0) y un conjunto personalizado generado. No se indica si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles dentro de una ventana de 1024 tokens.
- Mecanismo de busqueda integrado: emite etiquetas de busqueda con una consulta y responde a partir del resultado que devuelve la aplicacion.
- Marcadores de rol para conversacion: etiquetas de usuario y asistente.
- Entrenamiento con el dataset de RAG rag-dataset-12000, lo que le habilita para tareas de respuesta aumentada por recuperacion.
- Exposicion parcial a datos de codigo (Python-Edu) y matematicas (OpenMathInstruct-2, MetaMathQA), aunque la model card advierte que el razonamiento matematico no es fiable.

## Casos de uso

- Asistente de preguntas y respuestas con RAG: el modelo emite una consulta mediante etiquetas de busqueda, la aplicacion recupera informacion y el modelo responde a partir del resultado, compensando su debil recuperacion factual directa.
- Prototipado de agentes de busqueda conversacional: el ciclo consulta-resultado-respuesta lo hace apto para demos de asistentes que necesitan datos actuales sin reentrenar el modelo.
- Educacion en arquitecturas recurrentes: con 259M de parametros cabe en GPU de consumo y permite estudiar xLSTM en la practica.
- Generacion de texto general de baja latencia: su tamano reducido y su coste lineal en contexto lo hacen adecuado para inferencia en entornos con recursos limitados.
- Sistemas de ayuda a la redaccion en ingles: generacion de resumenes o borradores de texto corto dentro de los 1024 tokens de contexto.
- Documentacion tecnica interna con base de conocimiento: el flujo de busqueda con rag-dataset-12000 permite responder preguntas sobre un corpus controlado.
- Material didactico de codigo y matematicas: usa los datos de Python-Edu y OpenMathInstruct-2, siempre con revision humana por sus limitaciones de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en FP16/BF16 para 259M de parametros, mas el estado recurrente; alrededor de 1 GB en cuantizacion de 8 bits (estimacion a partir del recuento de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) para inferencia local; modelos de datacenter (A100, H100) no son necesarios.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: PyTorch nativo confirmado por la model card; vLLM, llama.cpp, Ollama y TGI no estan confirmados para arquitecturas xLSTM en esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Snortle Hermann 1 | 259M | 1024 | xLSTM | other | Disponible en HF (0 descargas, 0 likes) |
| SmolLM2-360M | 360M | 8.192 | Transformer | Apache 2.0 | Disponible en HF |
| Qwen2.5-0.5B | 500M | 32.768 | Transformer | Apache 2.0 | Disponible en HF |

Los parametros, contexto y licencia de SmolLM2-360M y Qwen2.5-0.5B provienen de sus respectivas model cards publicas; no hay datos de benchmark de Hermann 1 para comparar rendimiento.

## Limitaciones y advertencias

- Recuperacion factual debil: la propia model card recomienda usar la busqueda para hechos actuales.
- Razonamiento y matematicas poco fiables segun el autor.
- Modelo pequeno: las respuestas pueden ser genericas o desviarse del tema.
- Ventana de contexto limitada a 1024 tokens.
- Solo ingles; no se documenta soporte multilingue.
- Licencia "other" personalizada: verificar los terminos antes de uso comercial.
- Sin resultados de benchmarks publicados, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- Al ser un modelo recien publicado (0 descargas), no hay ecosistema de cuantizaciones ni integraciones comunitarias verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Snortle-AI/Snortle-Hermann-1
