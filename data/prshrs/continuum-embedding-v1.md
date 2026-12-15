# prshrs/continuum-embedding-v1

## Resumen

continuum-embedding-v1 es un modelo de embeddings bidireccional desarrollado por el usuario prshrs, disenado especificamente para busqueda de codigo, recuperacion en ciberseguridad y analisis de sistemas. Se trata de un encoder estilo ModernBERT de 12 capas con 512 dimensiones ocultas y 8 cabezas de atencion, que produce embeddings Matryoshka de 512 dimensiones con una longitud de contexto de 4.096 tokens. El modelo esta pensado para ejecutarse comodamente en una unica GPU NVIDIA DGX Spark GB10.

El modelo resuelve el problema de la recuperacion semantica en dominios tecnicos especializados donde los embeddings genericos rinden peor: datos de amenazas (ATT&CK, CWE, CVE, reglas Sigma, playbooks SOC), documentacion tecnica y codigo fuente. Su relevancia radica en que combina un entrenamiento en cuatro fases (MLM, contraste debil, recuperacion supervisada y destilacion desde Qwen3-Embedding-8B) con soporte nativo de dimensiones Matryoshka, lo que permite indexar en dimensiones reducidas (256, 128, 64, 32) sin reentrenar.

La ficha se basa en la informacion publicada en la model card del repositorio de Hugging Face; los datos de rendimiento son evaluaciones internas del autor, no resultados de leaderboards publicos como MTEB o CoIR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional estilo ModernBERT, 12 capas, 512 ocultas, 8 cabezas |
| Parametros totales | 50.915.328 (segun model card); 67.692.544 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (soporta embeddings Matryoshka de 512, 256, 128, 64 y 32 dimensiones; la model card menciona cuantizacion binaria para indices de baja dimension) |
| Idiomas soportados | Ingles y multilingue (calidad multilingue no evaluada exhaustivamente) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura es un encoder bidireccional de 12 capas con atencion alterna global y de ventana deslizante local (ventana de 128 tokens), FFN con activacion GeGLU y 1.152 dimensiones intermedias, y un vocabulario congelado de 32.768 tokens (continuum-tokenizer-v3.1). La salida se obtiene mediante mean-pooling, proyeccion a 512 dimensiones y normalizacion L2. El checkpoint final corresponde al paso 9.000 de la fase D.

El entrenamiento se estructuro en cuatro fases: (A) modelado de lenguaje enmascarado (MLM) sobre 16.000 millones de tokens de codigo, ciberseguridad, sistemas y corpus multilingue; (B) contraste debil con 29,01 millones de pares minados durante dos epocas; (C) recuperacion supervisada con 2,07 millones de pares procedentes de CoIR train qrels, datos ATT&CK/CWE/CVE y STS-B; y (D) destilacion desde el modelo profesor Qwen/Qwen3-Embedding-8B con 1,92 millones de consultas y siete negativos duros minados por consulta, usando perdidas cosine, KL-contrastiva y hard-InfoNCE con regularizacion GOR y Matryoshka. La fase D aporto +0,0471 de nDCG@10 respecto al mejor resultado de la fase C.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y similitud, no es un modelo generativo.
- Busqueda de codigo y recuperacion de documentacion tecnica.
- Recuperacion especializada en ciberseguridad: ATT&CK, CWE, CVE, reglas Sigma y playbooks SOC.
- Embeddings Matryoshka con dimensiones truncables a 512, 256, 128, 64 y 32 sin reentrenar.
- Soporte de prefijos de instruccion para consultas (formato "Instruct: ... Query: ..."), mientras que los documentos se codifican sin prefijo.
- Agrupamiento (clustering) y similitud semantica sobre texto de codigo y sistemas.
- Capacidades multilingues declaradas, aunque no evaluadas exhaustivamente.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda de codigo en repositorios internos: indexar funciones y ficheros como documentos y recuperar fragmentos relevantes ante consultas en lenguaje natural, aprovechando el entrenamiento especifico en CoIR y su contexto de 4.096 tokens para ficheros completos.
- Recuperacion de inteligencia de amenazas: construir un indice vectorial de informes de amenazas, reglas Sigma y entradas ATT&CK para que los analistas SOC recuperen tecnicas y mitigaciones relacionadas con una alerta concreta.
- Asistente de vulnerabilidades: dado un CVE o descripcion tecnica, recuperar CWEs relacionados y documentacion de parches mediante similitud semantica, con la cautela de que la similitud no sustituye la validacion de vulnerabilidades.
- Preguntas y respuestas tecnicas sobre documentacion: integrar el modelo en un pipeline RAG para responder dudas sobre sistemas y configuraciones a partir de documentacion indexada.
- Deduplicacion y agrupamiento de incidencias: agrupar tickets, alertas o informes similares mediante clustering sobre los embeddings para reducir ruido en colas de triaje.
- Indices de baja latencia en produccion: usar las dimensiones Matryoshka de 128 o 64 (o cuantizacion binaria) para reducir el coste de almacenamiento y acelerar la busqueda vectorial en entornos con millones de documentos.
- Analisis de sistemas y dependencias: generar embeddings de ficheros de configuracion y codigo de infraestructura para detectar patrones o anomalias por similitud.

## Benchmarks y rendimiento

Evaluacion interna del autor sobre suite de ciberseguridad y CoIR, con prefijos de instruccion en consultas y limites de 1.024 tokens para consulta y 768 para documento:

| Dataset | nDCG@10 | MRR@10 | R@10 |
|---|---:|---:|---:|
| attack_retrieval | 0,7927 | 0,7631 | 0,8840 |
| cve_similarity | 0,4089 | 0,3923 | 0,4640 |
| cwe_retrieval | 0,7856 | 0,7808 | 0,8000 |
| sigma_retrieval | 0,8291 | 0,8188 | 0,8600 |
| soc_playbook | 0,7862 | 0,7408 | 0,9280 |
| threat_report_retrieval | 0,6515 | 0,6281 | 0,7240 |
| coir/cosqa | 0,2976 | 0,2426 | 0,4820 |
| coir/codetrans-dl | 0,2875 | 0,1470 | 0,7667 |
| coir/codetrans-contest | 0,6751 | 0,6357 | 0,8009 |
| coir/stackoverflow-qa | 0,7455 | 0,7094 | 0,8586 |
| coir/apps | 0,0692 | 0,0573 | 0,1078 |

Media interna: nDCG@10 de 0,5754, MRR@10 de 0,5378 y R@10 de 0,6978. Con consultas sin prefijo de instruccion, la media de nDCG@10 es 0,5741. El autor advierte explicitamente de que son evaluaciones internas y no un resultado completo de MTEB/CoIR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en pesos (safetensors en fp32/bf16 segun checkpoint; el repositorio ocupa 0,3 GB), por lo que cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: el autor indica que se ejecuta comodamente en una NVIDIA DGX Spark GB10; por tamano, funciona en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para cargas por lotes pequenas.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: transformers con trust_remote_code (unico metodo documentado en la model card); el modelo usa codigo personalizado, por lo que el soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado y requeriria adaptacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Notas |
|---|---|---|---|---|---|
| continuum-embedding-v1 | 50,9M (model card) | 4.096 | 512 (Matryoshka hasta 32) | Apache-2.0 | Especializado en ciberseguridad y codigo; evaluacion interna |
| Qwen3-Embedding-8B | 8B | No disponible en la informacion | No disponible | No disponible en la informacion | Modelo profesor usado en la destilacion; mucho mayor |
| Alternativas generalistas de embeddings (p. ej. familia BGE o E5) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de una comparativa externa publicada para este modelo; el unico punto de referencia documentado es su profesor Qwen3-Embedding-8B, de 8.000 millones de parametros frente a los 50,9 millones del modelo destilado.

## Limitaciones y advertencias

- No es un modelo generativo ni sigue instrucciones fuera de los prefijos de recuperacion.
- La evaluacion interna es principalmente en ingles; la calidad multilingue no esta evaluada exhaustivamente.
- Las salidas en ciberseguridad deben ser revisadas por analistas cualificados; la similitud semantica no sustituye la validacion de vulnerabilidades.
- Los datos de entrenamiento pueden contener sesgos e informacion desactualizada; no debe usarse como unica base para decisiones criticas de seguridad.
- Riesgo de contaminacion de benchmarks y cambio de distribucion; el autor recomienda reportar resultados externos por separado.
- Existe una discrepancia entre los parametros declarados en la model card (50.915.328) y los metadatos del Hub (67.692.544); conviene verificarlo antes de planificar recursos.
- El modelo requiere trust_remote_code, lo que implica ejecutar codigo personalizado del repositorio.
- El rendimiento en algunos subconjuntos de CoIR es bajo (coir/apps con nDCG@10 de 0,0692 y coir/cosqa con 0,2976), por lo que no es adecuado como solucion universal de recuperacion.
- Licencia Apache-2.0 para pesos y codigo, pero los terminos de los datasets y del modelo profesor no se redistribuyen; conviene revisar la procedencia de datos en el repositorio del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/prshrs/continuum-embedding-v1
- Modelo profesor citado en la model card: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- No se han encontrado otros enlaces (paper, blog, repositorio del proyecto o demos) en la informacion proporcionada.
