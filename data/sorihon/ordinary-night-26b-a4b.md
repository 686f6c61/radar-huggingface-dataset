# Sorihon/Ordinary-Night-26B-A4B

## Resumen

Ordinary-Night-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) obtenido mediante la fusión de tres modelos derivados de la familia Gemma 4, publicado por el usuario Sorihon en Hugging Face. No se trata de un entrenamiento desde cero, sino de un merge de pesos realizado con mergekit aplicando el método DARE TIES, tomando como base Lunar-Memories-26B-A4B e incorporando los modelos electroglyph/gemma4-26b-fiction-bf16 y Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B. El objetivo declarado es combinar las capacidades de sus progenitores, presumiblemente orientados a escritura de ficción y conversación, en un único checkpoint de aproximadamente 26.000 millones de parámetros.

El modelo conserva la arquitectura Gemma 4, que en su variante de 26B emplea un diseño de mezcla de expertos (MoE) con aproximadamente 4B de parámetros activos por token, de ahí el sufijo A4B. Esta configuración busca ofrecer la calidad de un modelo grande con el coste de inferencia de uno mediano, algo relevante para despliegues en producción con presupuesto de cómputo limitado. Al ser un merge y no un modelo oficial de Google, carece de documentación de entrenamiento, benchmarks publicados o garantías de calidad por parte del autor original de la arquitectura.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo típico de la práctica comunitaria de fusionar modelos para especializarlos en dominios concretos (narrativa, rol conversacional); por otro, advierte de las limitaciones de evaluar este tipo de artefactos, ya que la información disponible es mínima y no se han publicado métricas objetivas. Cualquier uso en producción debería ir precedido de una evaluación propia sobre el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 con mezcla de expertos (MoE), según nomenclatura A4B del checkpoint base |
| Parametros totales | 25.999.063.326 (≈26B) |
| Parametros activos | no disponible con precisión; el sufijo A4B sugiere ≈4B activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es el resultado de un merge DARE TIES (paper arXiv:2311.03099) ejecutado con mergekit. DARE TIES combina dos técnicas: DARE (Drop And REscale), que poda deltas de pesos pequeños antes de fusionarlos para reducir interferencias, y TIES (Trim, Elect Sign, Merge), que resuelve conflictos de signo entre los deltas de distintos modelos. La configuración YAML publicada especifica tres fuentes con densidades y pesos distintos: Lunar-Memories-26B-A4B (densidad 0,8, peso 0,6), gemma4-26b-fiction-bf16 (densidad 0,6, peso 0,4) e Irrlicht-Untied-26B-A4B (densidad 0,3, peso 0,2), con dtype bfloat16. El modelo base del merge es Lunar-Memories, lo que implica que su estructura de expertos y su tokenizador determinan la del resultado.

No se dispone de información sobre el entrenamiento original de los modelos progenitores: no se documentan volúmenes de tokens, composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se especifica si el merge alteró el enrutamiento de expertos del MoE o si se preservó intacto. Al ser un artefacto comunitario, no existe validación por parte de Google ni de los autores de Gemma 4.

## Capacidades

- Generación de texto conversacional y narrativo, herencia esperada de los modelos de ficción fusionados.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), lo que permite tareas de descripción, razonamiento visual y diálogo sobre imágenes.
- Razonamiento de múltiples pasos y conversación multi-turno, sujeto a la ventana de contexto del modelo base (no documentada).
- Capacidades multilingües presumiblemente heredadas de Gemma 4, aunque no confirmadas por el autor.
- Soporte de tool calling y function calling: no documentado explícitamente; dependerá de si los progenitores lo conservan.
- Modo thinking o razonamiento explícito: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Escritura asistida de ficción: el merge incorpora un modelo especializado en ficción (gemma4-26b-fiction-bf16), por lo que es adecuado para generar relatos, diálogos y descripciones con estilo narrativo, siempre que se valide la coherencia en sesiones largas.
- Chat de rol y compañía conversacional: la combinación de modelos orientados a conversación y narrativa encaja en aplicaciones de personajes virtuales, con la ventaja del bajo coste de inferencia del MoE (≈4B activos).
- Descripción y análisis de imágenes: al ser image-text-to-text, puede emplearse para generar pies de foto, responder preguntas sobre capturas o asistir en accesibilidad visual.
- Prototipado de agentes conversacionales: su tamaño permite desplegarlo en una sola GPU de 80 GB en bfloat16 o en GPUs de consumo con cuantización, lo que facilita iterar sobre prompts y flujos de agente antes de invertir en modelos mayores.
- Generación de contenido creativo para marketing y entretenimiento: guiones, ideas y variaciones de texto donde prima el estilo sobre la precisión factual.
- Investigación sobre merging de modelos: sirve como caso de estudio reproducible de DARE TIES con configuración publicada, útil para analizar cómo afecta la fusión a las capacidades de los progenitores.
- Asistente educativo con soporte visual: explicación de diagramas o figuras en entornos de aprendizaje, con la advertencia de verificar la exactitud de los datos generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: ≈52 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda GPU de 80 GB (A100, H100) para inferencia cómoda con contexto largo.
- Cuantización a 8 bits: ≈26 GB, viable en una RTX 4090 (24 GB) solo con contexto corto o cuantización más agresiva.
- Cuantización a 4 bits (si se generan GGUF/AWQ, no publicadas): ≈13-15 GB, cabe en RTX 4090, RTX 3090 o incluso GPUs de 16 GB con margen ajustado.
- Despliegue: transformers como vía principal; vLLM y TGI son opciones razonables si el soporte de Gemma 4 MoE está implementado en la versión correspondiente; llama.cpp/Ollama requerirían convertir los pesos a GGUF, paso no realizado por el autor.
- Latencia y throughput: no disponibles; al tratarse de un MoE con ≈4B activos, el throughput por token debería aproximarse al de un modelo denso de ese tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ordinary-Night-26B-A4B | ≈26B totales, ≈4B activos (MoE) | no disponible | no disponible | Hugging Face, safetensors bf16 |
| Sorihon/Lunar-Memories-26B-A4B (progenitor base) | ≈26B totales, ≈4B activos | no disponible | no disponible | Hugging Face |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B (progenitor) | ≈26B totales, ≈4B activos | no disponible | no disponible | Hugging Face |
| electroglyph/gemma4-26b-fiction-bf16 (progenitor) | ≈26B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia objetiva de que el merge mejore a sus progenitores; el rendimiento real debe medirse sobre el dominio de uso.
- Riesgo de degradación por merging: DARE TIES puede introducir interferencias entre expertos y degradar capacidades que los modelos originales tenían, especialmente en tareas no relacionadas con ficción o conversación.
- Licencia no disponible: al derivar de Gemma 4, es probable que hereden los términos de uso de Gemma, pero el autor no lo declara; verificar antes de cualquier uso comercial.
- Idiomas no documentados: no se garantiza un rendimiento equilibrado fuera del inglés.
- Riesgo de alucinación: inherente a los modelos generativos, agravado por la falta de evaluación; no apto para tareas factuales críticas sin verificación.
- Sesgos: no evaluados; los modelos de ficción pueden amplificar estereotipos narrativos.
- Contexto no documentado: planificar el despliegue sin asumir una ventana concreta hasta verificarla empíricamente.
- Soporte de tool calling incierto: no confirmado, lo que limita su uso en pipelines de agentes que dependan de function calling.
- Artefacto comunitario sin mantenimiento garantizado: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/Ordinary-Night-26B-A4B
- Modelo base del merge: https://huggingface.co/Sorihon/Lunar-Memories-26B-A4B
- Progenitor de ficción: https://huggingface.co/electroglyph/gemma4-26b-fiction-bf16
- Progenitor Irrlicht-Untied: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
- Repositorio mergekit: https://github.com/cg123/mergekit
