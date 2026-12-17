# schukka271/embeddinggemma-300m-510k-ft

## Resumen

embeddinggemma-300m-510k-ft es un modelo de embeddings densos obtenido por ajuste fino de google/embeddinggemma-300m (302,86 millones de parametros) para una tarea muy concreta: recuperar dispositivos predicado en solicitudes 510(k) ante la FDA. Dado el resumen de un nuevo dispositivo (nombre, indicaciones de uso y descripcion), el modelo ordena resumenes 510(k) anteriores que podrian citarse como predicados.

El modelo lo desarrolla schukka271 (Saumil Harsha Chukka) como parte del proyecto final del curso COMS 4705, *Retrieving 510(k) Predicate Devices with Fine-Tuned Text Embeddings*, junto a Julianna Lamm y Keyvan Azami Gharehtapeh. Se publica como model derivative bajo los terminos de la licencia Gemma, con la libreria sentence-transformers y pesos en safetensors.

Su relevancia es acotada pero clara: demuestra como un embedder pequeno (300M) puede especializarse mediante negativos duros TF-IDF en un dominio regulatorio altamente tecnico, ofreciendo una alternativa ligera a busquedas lexicas o a LLM de gran tamano para una tarea de recuperacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 text (gemma3_text), embedder denso |
| Parametros totales | 302.863.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud usada en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma Terms of Use (modelo derivado) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un transformer de la familia Gemma 3 orientado a extraccion de caracteristicas y generacion de embeddings. El ajuste fino emplea MNRL (Multiple Negatives Ranking Loss) con cache y dos negativos duros por par obtenidos mediante TF-IDF (ranks 11-40, excluyendo los dispositivos citados). Se utilizan los prompts de consulta y documento propios de Gemma, secuencias de 1.024 tokens y 2 epocas de entrenamiento.

Los datos de entrenamiento son pares (sujeto, predicado citado) extraidos de resumenes 510(k) publicos autorizados entre 2010 y 2023. La seleccion de modelo se hizo sobre 2024 (dev) y el conjunto de test corresponde a 2025-26. El repositorio del proyecto incluye los splits, la configuracion de entrenamiento y el informe con los resultados (tablas 1 y 2).

## Capacidades

- Generacion de embeddings densos para recuperacion (retrieval) de documentos tecnicos.
- Ranking de resumenes 510(k) anteriores como posibles dispositivos predicado.
- Codificacion de consultas y documentos con prompts especificos de Gemma.
- Extraccion de caracteristicas (pipeline feature-extraction).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento (es un embedder, no un modelo generativo).

## Casos de uso

- Busqueda de predicados regulatorios: dado el resumen de un nuevo dispositivo, el modelo genera su embedding y recupera los 510(k) previos mas similares para evaluar su uso como predicado en la presentacion ante la FDA.
- Triaje de solicitudes 510(k): un equipo regulatorio puede prefiltrar cientos de resumenes historicos y priorizar los candidatos mas relevantes antes de la revision manual.
- Asistencia en la redaccion de la seccion de equivalencia sustancial: los resultados del ranking sirven como punto de partida para justificar la similitud con dispositivos ya autorizados.
- Analisis de tendencias regulatorias: agrupar y comparar familias de dispositivos por similitud semantica de sus indicaciones de uso.
- Construccion de un indice vectorial interno: desplegar el modelo con text-embeddings-inference para servir busquedas semanticas sobre un corpus privado de resumenes 510(k).
- Evaluacion de pipelines de recuperacion: servir como baseline especializado frente a embedders generalistas en tareas de similitud documental del sector sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados del proyecto estan en las tablas 1 y 2 del informe (`docs/paper/final/report.pdf` del repositorio), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (302,86M de parametros) y en torno a 0,6 GB en fp16/bf16; el repo ocupa 1,3 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe con holgura en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta endpoints_compatible), y servidores compatibles con la API de embeddings.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-300m-510k-ft | 302,86M | 1.024 tokens | Retrieval de predicados FDA 510(k) | Gemma | Hugging Face |
| google/embeddinggemma-300m | 300M (aprox.) | no disponible | Embeddings generalistas multilingues | Gemma | Hugging Face |
| Modelos de embeddings generalistas (p. ej., familia BGE/E5) | variable | variable | Retrieval general | variable | Hugging Face |

El modelo se distingue del base por el ajuste fino especifico en el dominio 510(k); frente a embedders generalistas, su ventaja esperada es la recuperacion de dispositivos predicado, aunque no hay cifras comparativas publicadas en la informacion disponible.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; no se garantiza rendimiento en otros idiomas.
- Ventana de 1.024 tokens: resumenes 510(k) mas largos deben truncarse o dividirse.
- Es un embedder: no genera texto ni razona; no debe usarse como sustituto de un LLM.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el ranking puede devolver predicados poco adecuados si los resumenes son atipicos.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use; es un modelo derivado y debe distribuirse bajo los mismos terminos.
- Modelo de proyecto academico con 0 descargas y 0 likes en el momento de la consulta; sin soporte ni mantenimiento garantizados.
- Los datos de entrenamiento cubren 2010-2023; el comportamiento sobre dispositivos muy recientes (2025-26) solo esta documentado en el test del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/schukka271/embeddinggemma-300m-510k-ft
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Repositorio del proyecto: https://github.com/schukka28/predicate-data-pipeline
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
