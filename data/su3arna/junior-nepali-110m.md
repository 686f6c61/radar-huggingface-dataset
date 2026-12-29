# SU3ARNA/junior-nepali-110m

## Resumen

Junior (जुनियर) es un modelo de lenguaje de 110 millones de parámetros especializado en nepalí y en contenido sobre Nepal, entrenado completamente desde cero por Subarna Dahal (usuario SU3ARNA). Incluye tokenizador propio, código del modelo, preentrenamiento y ajuste fino conversacional. Su relevancia radica en que demuestra que es posible entrenar un modelo de lengua de bajos recursos con infraestructura mínima (dos GPU T4 gratuitas de Kaggle en 12,3 horas) y desplegarlo en el navegador gracias a su tamaño reducido y su formato ONNX cuantizado en int8 (135 MB).

El modelo emplea una arquitectura transformer de 12 capas con dimensión 768, 12 cabezas de atención y una ventana de contexto de 1.024 tokens. Se entrenó con 1.500 millones de tokens procedentes de un corpus de noticias nepalíes (4,3 millones de artículos deduplicados de 99 medios) y se ajustó en una segunda versión (v2) con pares pregunta-respuesta, una base de conocimiento de 58 hechos y ejemplos de rechazo ("no lo sé").

La versión publicada en este repositorio es la v2 en ONNX int8, pensada para inferencia ligera. No es compatible con la librería `transformers` y requiere un script propio con `onnxruntime` y `tokenizers<1`. El autor advierte explícitamente de que el modelo escribe nepalí fluido pero comete errores factuales con frecuencia y no debe usarse para información sanitaria, legal o de actualidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE, RMSNorm, QK-norm, SwiGLU, embeddings atados) |
| Parametros totales | 110 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Nepalí (ne) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8, 135 MB) |

Otros datos técnicos: 12 capas, dimensión 768, 12 cabezas de atención; tokenizador BPE byte-level de 32.000 tokens con 1,26 tokens por palabra nepalí; tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento

Junior es un transformer decoder-only de 12 capas, 768 de dimensión y 12 cabezas, con atención RoPE, normalización RMSNorm, QK-norm, activación SwiGLU y embeddings atados. El tokenizador es un BPE byte-level de 32.000 tokens entrenado desde cero, con una ratio de 1,26 tokens por palabra nepalí. El contexto máximo es de 1.024 tokens.

El preentrenamiento consumió 1.500 millones de tokens en 3.051 pasos, 12,3 horas en 2 × T4. Los datos provienen del Nepali Text Corpus (mridul3301/nepali-text-corpus-64): 4,3 millones de artículos deduplicados de 99 sitios de noticias. El ajuste fino de la v2 consistió en una época de pares pregunta-respuesta mezclados con texto de noticias plano, más una base de conocimiento de 58 hechos y ejemplos de "no lo sé". No se menciona uso de RLHF ni DPO. La pérdida en noticias de validación es 3,06 (frente a 3,11 del modelo preentrenado y 4,72 de la v1).

## Capacidades

- Generación de texto en nepalí en escritura devanagari.
- Conversación de un turno o multi-turno dentro de la ventana de 1.024 tokens.
- Recuerdo de hechos incluidos en su base de conocimiento de 58 entradas.
- Rechazo explícito ("no lo sé") ante preguntas fuera de lo enseñado, entrenado con ejemplos específicos.
- Inferencia en navegador mediante ONNX int8.
- El demo asociado convierte nepalí romanizado a devanagari antes de la inferencia.
- No se documenta soporte de tool calling, función calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demo educativa en navegador: el modelo cabe en 135 MB en ONNX int8 y puede ejecutarse con `onnxruntime` en el cliente, lo que permite demostrar generación de texto nepalí sin servidor GPU.
- Prototipado de chatbots en nepalí: con 1.024 tokens de contexto puede sostener conversaciones breves de atención al cliente o FAQ sobre temas incluidos en su base de conocimiento.
- Investigación en lenguas de bajos recursos: sirve como línea base reproducible (código, tokenizador y receta de entrenamiento abiertos) para comparar técnicas de entrenamiento desde cero en nepalí.
- Generación de titulares o textos breves de temática nepalí: el preentrenamiento con 4,3 millones de noticias le da estilo periodístico en nepalí, útil para borradores o resúmenes cortos.
- Filtrado y clasificación de texto nepalí: al ser un modelo pequeño y rápido, puede usarse para puntuar perplejidad o generar continuaciones en tareas de aumento de datos.
- Experimentos de cuantización y despliegue en el borde: su tamaño permite probar pipelines ONNX int8 en dispositivos sin GPU y medir latencia en CPU.
- Enseñanza de entrenamiento de LLM: el repositorio incluye tokenizador, código y curva de pérdida, lo que lo hace adecuado como material didáctico para cursos de IA.

## Benchmarks y rendimiento

El autor publica una evaluación por coincidencia de palabras clave sobre un conjunto fijo de 35 preguntas:

| Sistema | Hechos enseñados (8) | Reformuladas (10) | Nunca enseñadas (12) | Debe rechazar (5) |
|---|---|---|---|---|
| Junior v1 | 8 | 5 | 1 | 1 |
| Junior v2 (este modelo) | 8 | 8 | 2 | 5 |

Pérdida en noticias de validación: 3,06 (v2), 3,11 (preentrenado), 4,72 (v1). El propio autor advierte de que el conjunto de test es pequeño y los resultados son solo orientativos. No hay datos de MMLU, HumanEval, GSM8K ni benchmarks estándar.

## Requisitos de hardware

- Inferencia en CPU: viable con el ONNX int8 de 135 MB; no se publican cifras de latencia ni throughput.
- GPU consumer: cabe holgadamente en cualquier GPU con más de 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), aunque no se han publicado mediciones específicas.
- GPU de datacenter: no es necesaria; el entrenamiento se realizó en 2 × T4.
- Despliegue: `onnxruntime` con el script `generate.py` del repositorio; no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Navegador: el autor indica que el modelo es lo bastante pequeño para ejecutarse en un navegador (demo en Hugging Face Spaces).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, los modelos multilingües pequeños de la misma escala (por ejemplo, variantes de 100-150 M parámetros de familias como mT5 o Gemma) no están documentados en esta ficha con cifras verificables, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Alucinación factual alta: acierta 8 de 8 hechos enseñados, pero solo 2 de 12 hechos nunca enseñados en el test del autor.
- El conjunto de evaluación tiene solo 35 preguntas; los resultados no son estadísticamente robustos.
- Los datos de entrenamiento son noticias, por lo que hereda temas, opiniones y errores de esas fuentes.
- Conocimiento congelado: no sabe nada posterior a sus datos de entrenamiento.
- Solo soporta nepalí; las preguntas deben escribirse en devanagari (el demo convierte romanizado).
- Contexto muy corto (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- El autor desaconseja su uso para información sanitaria, legal o de actualidad; el contenido sanitario no ha pasado revisión clínica.
- Aunque la licencia de código y pesos es MIT, los artículos de entrenamiento pertenecen a sus editores y no se incluyen en el repositorio.
- No es compatible con `transformers`; requiere el script propio con `onnxruntime` y `tokenizers<1`.
- El artículo asociado es un preprint no revisado por pares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SU3ARNA/junior-nepali-110m
- Demo (Space): https://huggingface.co/spaces/SU3ARNA/junior-nepali-chat
- Artículo (preprint): https://subarnadahal007.com.np/papers/Dahal_2026_junior_nepali_llm.pdf
- Código: https://github.com/subarna007/junior-nepali-llm
- Dataset: https://huggingface.co/datasets/mridul3301/nepali-text-corpus-64
