# Tiendat88/bekko-embedding-v1-a25m-mlx-8bit

## Resumen

`bekko-embedding-v1-a25m-mlx-8bit` es una cuantizacion a 8 bits en formato MLX del modelo de embeddings de frases `hotchpotch/bekko-embedding-v1-a25m`, que emplea una arquitectura ModernBERT. Lo publica el usuario Tiendat88 como conversion comunitaria, sin afiliacion con los autores originales, y esta pensado para ejecutar busqueda semantica sobre Apple Silicon (chips M de Apple) mediante la libreria `mlx-embeddings`.

El modelo base produce representaciones vectoriales para tareas de similitud de frases y recuperacion de informacion, con pooling de tipo media (mean pooling) y contexto de 512 tokens en los ejemplos de uso. La version cuantizada reduce el tamano del repositorio a 139 MB (0,2 GB en el repo de Hugging Face), frente a los 493 MB del modelo original, manteniendo una similitud coseno de 0,9996 con respecto a este.

Su relevancia actual es practica: permite desplegar un modelo de embeddings multilingues cuantizado en portatiles y equipos con memoria unificada de Apple, habilitando busqueda semantica local sin depender de servicios en la nube. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | No disponible (el recuento del Hub figura como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (segun los ejemplos de truncado de la model card; no se especifica un maximo oficial distinto) |
| Tipos de cuantizacion | 8 bits (formato MLX); existe tambien una variante comunitaria de 6 bits |
| Idiomas soportados | Multilingues (etiqueta `multilingual`); las evaluaciones publicadas solo miden ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors cuantizado para MLX |

## Arquitectura y entrenamiento

El modelo base es `hotchpotch/bekko-embedding-v1-a25m`, un encoder basado en ModernBERT dedicado a embeddings de frases con pooling por media de tokens. Esta version aplica cuantizacion de 8 bits en el formato nativo de MLX y se distribuye con la libreria `mlx-embeddings`, que ya aplica el mean pooling de forma automatica (la salida es directamente el vector medio).

La model card de esta conversion no documenta el proceso de entrenamiento del modelo original: no se indican el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otras tecnicas. Tampoco se detalla la innovacion tecnica de la cuantizacion mas alla de ser una conversion 8-bit que preserva la calidad del original (coseno 0,9996). Para los detalles de entrenamiento, la ficha remite a la model card de `hotchpotch/bekko-embedding-v1-a25m`.

La evaluacion publicada en la model card de la conversion corresponde a esta cuantizacion: XQuAD en (600 consultas sobre 240 documentos) y SciFact (300 consultas sobre 2.000 documentos muestreados de 5.183), con textos truncados a 512 tokens y solo en ingles.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion de informacion.
- Busqueda semantica local sobre Apple Silicon mediante MLX y `mlx-embeddings`.
- Soporte multilingue declarado por la etiqueta `multilingual` del modelo base (sin evaluacion publicada fuera del ingles en esta conversion).
- Pooling por media aplicado por la libreria sobre la salida del encoder.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un modelo generativo: no produce texto, solo vectores de representacion.

## Casos de uso

- Busqueda semantica local en macOS: indexar documentos y consultas en un portatil con chip Apple usando el modelo cuantizado (139 MB), evitando enviar texto a servicios externos y trabajando con memoria unificada.
- Asistentes de documentacion en aplicaciones de escritorio: integrar el embedding en una app nativa de Apple Silicon para recuperar fragmentos relevantes de una base de notas. La similitud coseno de 0,9996 con el original asegura que el comportamiento sea practicamente identico al modelo completo.
- RAG ligero en dispositivos con recursos limitados: usar el modelo como recuperador en pipelines de pregunta-respuesta donde el contexto se trunca a 512 tokens por fragmento, reduciendo el consumo de memoria del recuperador frente a la version de 493 MB.
- Clasificacion y agrupamiento de textos por similitud: comparar embeddings de consultas y documentos con producto escalar de vectores normalizados (el script de la model card normaliza por norma L2) para construir un clasificador o deduplicador por vecino mas cercano.
- Prototipado y evaluacion de sistemas de recuperacion: ejecutar experimentos locales de recuperacion sobre corpus pequenos (XQuAD, SciFact) con el modelo cuantizado para validar un pipeline antes de mover el sistema a produccion.
- Busqueda multilingue en aplicaciones: aprovechar la etiqueta `multilingual` del modelo base para consultas y documentos en varios idiomas, teniendo en cuenta que las metricas publicadas solo cubren ingles.
- Indexacion en entornos sin GPU dedicada: usar el modelo como backend de embeddings en CI o pruebas automaticas sobre maquinas macOS con MLX, sin depender de CUDA.

## Benchmarks y rendimiento

La model card de la conversion incluye una comparativa frente al modelo original (solo en ingles, truncando a 512 tokens; corpora muestreados que elevan los scores respecto al corpus completo y no son comparables con leaderboards):

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 493 MB | 97,3 | 79,5 | – |
| 8-bit (esta conversion) | 139 MB | 97,2 | 79,4 | 0,9996 |
| 6-bit (variante comunitaria) | 108 MB | 97,2 | 79,3 | 0,9937 |

XQuAD en usa 600 consultas sobre 240 documentos; SciFact usa 300 consultas sobre 2.000 documentos muestreados de 5.183. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 139 MB en pesos de 8 bits; en memoria unificada de Apple Silicon, la carga del modelo junto con el tokenizador se mantiene en un rango de cientos de megabytes, pero no se proporciona una cifra oficial de memoria de inferencia.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 o superiores) con soporte MLX; no esta orientado a GPUs NVIDIA/AMD, al estar en formato MLX.
- Cabe con holgura en cualquier Mac con chip Apple, incluidos modelos base con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-embeddings` sobre MLX (libreria `mlx`); no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponible; la model card no publica mediciones de latencia ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Evaluacion publicada |
|---|---|---|---|---|---|
| Tiendat88/bekko-embedding-v1-a25m-mlx-8bit | No disponible (cuantizado 8 bits, 139 MB) | 512 tokens en ejemplos | MIT | Safetensors MLX | XQuAD en 97,2 nDCG@10; SciFact 79,4 nDCG@10 |
| Tiendat88/bekko-embedding-v1-a25m-mlx-6bit | No disponible (cuantizado 6 bits, 108 MB) | 512 tokens en ejemplos | MIT | Safetensors MLX | XQuAD en 97,2 nDCG@10; SciFact 79,3 nDCG@10 |
| hotchpotch/bekko-embedding-v1-a25m (original) | No disponible | 512 tokens en ejemplos | MIT | Safetensors | XQuAD en 97,3 nDCG@10; SciFact 79,5 nDCG@10 |

No se dispone de comparativa con otros modelos de embeddings de la misma categoria fuera de esta familia.

## Limitaciones y advertencias

- Conversion comunitaria: no esta afiliada a los autores del modelo original y el recuento de parametros del Hub figura como no verificado.
- Evaluaciones limitadas: solo se han medido tareas en ingles (XQuAD en y SciFact); el rendimiento multilingue no esta cuantificado.
- Los corpora de evaluacion estan muestreados, por lo que los scores no son comparables con los leaderboards.
- Contexto de trabajo de 512 tokens en los ejemplos, con truncado de textos mas largos.
- Al ser un modelo de embeddings, no genera texto y no puede usarse como chatbot ni para razonamiento generativo; no dispone de tool calling ni capacidades de agente.
- Riesgo de sesgo: al no estar documentado el dataset de entrenamiento del modelo base, no es posible evaluar sesgos conocidos; se remite a la model card original.
- Licencia MIT: permite uso comercial manteniendo el aviso de copyright; conviene verificar las condiciones del modelo base antes de redistribuir.
- Dependencia de ecosistema: el formato MLX limita su uso a Apple Silicon, salvo conversion adicional a otros formatos.
- No se publican datos de latencia ni de memoria en produccion.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/Tiendat88/bekko-embedding-v1-a25m-mlx-8bit
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Variante de 6 bits: https://huggingface.co/Tiendat88/bekko-embedding-v1-a25m-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
