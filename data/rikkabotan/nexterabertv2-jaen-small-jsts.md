# RikkaBotan/NexteraBERTv2-JaEn-small-jsts

## Resumen

NexteraBERTv2-JaEn-small-jsts es un modelo encoder de 85,8 millones de parametros desarrollado por el investigador independiente japones RikkaBotan. Se trata de un ajuste fino del encoder bilingue NexteraBERTv2-JaEn-small sobre la tarea JSTS (Japanese Semantic Textual Similarity) del benchmark JGLUE, orientado a regresion de similitud semantica entre pares de frases en japones e ingles.

El modelo resuelve el problema de estimar la similitud semantica entre dos textos mediante una puntuacion continua, una tarea fundamental para sistemas de recuperacion, deduplicacion y ranking. Su relevancia radica en que combina un encoder ligero (85,8 M de parametros, repo de 0,3 GB) con un rendimiento competitivo en JSTS: Pearson 91,62 y Spearman 87,92 en el split de test, por encima de la media de validacion cruzada de 5 folds reportada en la model card del modelo base (87,36 de Spearman medio).

La arquitectura emplea un mixer propietario denominado BGM2S, con codigo personalizado que requiere `trust_remote_code=True`, y dispone de versiones cuantizadas GGUF mediante el proyecto NexteraBERTv2.cpp basado en ggml.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer con mixer BGM2S (NexteraBERT v2) |
| Parametros totales | 85.824.017 (85,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 128 tokens) |
| Tipos de cuantizacion | GGUF (disponible en repo separado NexteraBERTv2-JaEn-small-jsts-gguf); niveles concretos no disponibles |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); codigo del modelo MIT |
| Formato de pesos | safetensors (transformers); GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo es un encoder de 85,8 M de parametros basado en NexteraBERT v2, una arquitectura propia del autor que incorpora un mixer BGM2S (con un kernel opcional de CPU en `bgm_kernels.py`). El codigo del modelo se distribuye dentro del propio repositorio (`modeling_nexterabert_v2.py`, `modeling_nexterabert_v2_hf.py`, `configuration_nexterabert_v2.py`), por lo que es obligatorio cargarlo con `trust_remote_code=True`.

El ajuste fino se realizo sobre el split de entrenamiento de JSTS (JGLUE), con 12.451 ejemplos. La receta emplea learning rate 5e-5, 2 epocas, batch size 32, weight decay 0,01, optimizador AdamW con beta=(0,9; 0,98), decaimiento lineal con 5% de warm-up, longitud maxima de 128 tokens y semilla 19. La seleccion de hiperparametros se hizo maximizando la puntuacion media de validacion y se conserva la ultima epoca. No se mencionan tecnicas de RLHF ni DPO, lo cual es coherente con un modelo de regresion supervisada. La model card indica que los cinco modelos de la validacion cruzada de 5 folds alcanzaron un Spearman medio de 87,36 en JSTS, y este repositorio contiene la misma configuracion reentrenada una vez sobre los 12.451 ejemplos completos.

## Capacidades

- Regresion de similitud semantica entre pares de frases (puntuacion continua).
- Clasificacion de texto mediante `AutoModelForSequenceClassification` con cabeza de regresion.
- Procesamiento bilingue japones-ingles.
- Inferencia en CPU y GPU via transformers, y en CPU via GGUF/ggml con NexteraBERTv2.cpp.
- No soporta generacion de texto, tool calling, agentes, vision ni modo de razonamiento: es un encoder discriminativo.
- No se ha documentado capacidad multilingue fuera de ja/en.

## Casos de uso

- Deduplicacion de articulos y preguntas en foros japoneses: el modelo puntua la similitud entre pares de frases y permite fijar un umbral para eliminar contenido duplicado o casi duplicado en bases de datos de preguntas y respuestas.
- Motor de busqueda semantica ligero: al ser un encoder de 85,8 M de parametros, puede generar embeddings o puntuaciones de reordenacion (reranking) en entornos con recursos limitados, incluida CPU mediante GGUF.
- Deteccion de parafrasis en sistemas de moderacion: comparar mensajes nuevos con una lista de mensajes prohibidos y activar alertas cuando la similitud supera un umbral.
- Agrupacion de tickets de soporte: calcular similitud entre descripciones de incidencias para clusterizar tickets equivalentes antes de asignarlos a agentes humanos.
- Evaluacion de traducciones japones-ingles: comparar una traduccion candidata con una referencia y usar la puntuacion como metrica automatica de calidad.
- Filtrado de datos para entrenamiento: puntuar pares de frases en corpus bilingues para retener solo pares con alta similitud semantica en pipelines de curacion de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuaciones multiplicadas por 100):

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | Pearson | 91,62 |
| test | Spearman | 87,92 |

La model card del modelo base NexteraBERTv2-JaEn-small reporta 87,36 de Spearman medio en JSTS para la validacion cruzada de 5 folds. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos; en fp16/bf16: aproximadamente 0,17 GB. Con activaciones y overhead de transformers, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`, y GGUF mediante NexteraBERTv2.cpp (ggml) para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JSTS (Spearman) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-small-jsts | 85,8 M | 128 tokens de entrenamiento | 87,92 (test) | CC BY-SA 4.0 | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-small (base) | 85,8 M | No disponible | 87,36 (media 5-fold) | MIT (codigo y encoder) | Hugging Face |
| Otros modelos JGLUE/JSTS | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0 en los pesos: el uso comercial es posible pero obliga a compartir derivados bajo la misma licencia y con atribucion; revisar compatibilidad antes de integrarlo en productos propietarios.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; auditar `modeling_nexterabert_v2.py` y `bgm_kernels.py` antes de desplegar en produccion.
- Longitud maxima de entrenamiento de 128 tokens: frases o documentos mas largos deben truncarse, lo que degrada la calidad de la similitud.
- Solo soporta japones e ingles; el rendimiento en otros idiomas no esta documentado.
- Es un modelo de regresion: la puntuacion de salida no tiene una escala calibrada universal, por lo que los umbrales deben ajustarse por caso de uso.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse sobre JGLUE (dominio general), puede tener sesgos de dominio en textos tecnicos o especializados.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la puntuacion de similitud puede ser erronea en pares con negaciones, ambiguedad o sarcasmo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado y menor validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small
- Version GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-small-jsts-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
