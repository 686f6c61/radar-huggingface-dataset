# nippipipi/ruri-v3-reranker-310m-llm2026-rs165

## Resumen

Ruri-v3-reranker-310m-llm2026-rs165 es un modelo de reranking para japones desarrollado por el usuario nippipipi, derivado del modelo base cl-nagoya/ruri-v3-reranker-310m. Se trata de un fine-tuning que combina mediante promedio de pesos (weight averaging al 50 %) los pesos entrenados en la iteracion rs175 con los pesos originales de ruri, con el objetivo de reordenar candidatos de articulos en un sistema de busqueda y seleccion documental. El modelo resuelve el problema de la segunda fase de recuperacion de informacion: dado un conjunto de documentos candidatos recuperados por un retriever primario, el reranker asigna una puntuacion de relevancia mas precisa a cada par consulta-documento.

El modelo emplea una arquitectura ModernBERT (segun los tags del repositorio) con 315.203.329 parametros totales y esta especializado exclusivamente en japones. Su relevancia actual reside en que aplica tecnicas de entrenamiento con softmax por grupos y datos derivados de corpus japoneses de alta calidad (auto-wiki-qa, JEMHopQA y Wikipedia en japones), lo que lo hace util para pipelines de RAG y busqueda semantica en entornos de habla japonesa.

La licencia es "other", heredada de la licencia Apache-2.0 del modelo base, aunque el autor no especifica terminos adicionales. El repositorio ocupa 5,0 GB y acumula 59 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (segun tags del repositorio) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | other (modelo base bajo Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura ModernBERT, una evolucion del transformer encoder que incorpora mejoras como attention con rotaing position embeddings (RoPE), alternancia entre attention global y local, y capas de normalizacion optimizadas. Al tratarse de un reranker, la salida es una puntuacion de relevancia por par consulta-documento, no texto generativo.

El entrenamiento descrito en la model card indica que rs175 se entreno durante una epoca con softmax por grupos. Los datos de entrenamiento provienen de tres fuentes: el dataset cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), el dataset JEMHopQA (CC BY-SA 4.0) y un conjunto de chunks derivados de Wikipedia en japones (CC BY-SA 4.0). Se excluyeron las preguntas y articulos de desarrollo, y los candidatos se construyeron a partir de los primeros chunks de los documentos. El modelo final rs165 resulta de promediar al 50 % los pesos de rs175 con los pesos originales de ruri (commit 2c23c61a90583f0348880a2ffb2d7fd29e2d14f1). No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reranking de documentos en japones: asigna puntuaciones de relevancia a pares consulta-documento para reordenar resultados de busqueda.
- Recuperacion de informacion en dos fases: disenado para actuar como segunda etapa tras un retriever primario.
- Manejo de candidatos construidos a partir de chunks de documentos, con entradas que incluyen nombre del articulo, frase de inicio del documento principal y primer chunk del corpus.
- Entrenamiento con softmax por grupos, orientado a discriminar entre candidatos positivos y negativos dentro de un mismo grupo.
- Especializacion en dominio japones: entrenado con corpus japoneses (Wikipedia, auto-wiki-qa, JEMHopQA).
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica en japones: el modelo se situa como segunda etapa de un pipeline de recuperacion, reordenando los documentos candidatos devueltos por un retriever vectorial para mejorar la precision de los resultados finales.
- Sistemas RAG sobre Wikipedia en japones: dado que se entreno con chunks de Wikipedia japonesa, es adecuado para reordenar pasajes de Wikipedia antes de pasarlos a un modelo generativo en un pipeline de generacion aumentada por recuperacion.
- Atencion al cliente en japones: puede reordenar articulos de base de conocimiento para que el sistema devuelva la respuesta mas relevante ante una consulta de usuario.
- Busqueda documental interna: en repositorios de documentos corporativos en japones, el reranker filtra y ordena los fragmentos recuperados por un buscador primario.
- Preguntas multihop: el entrenamiento con JEMHopQA (preguntas que requieren multiples saltos de razonamiento) lo hace util para reordenar evidencias en consultas que necesitan combinar informacion de varios documentos.
- Filtrado de candidatos en pipelines de anotacion: puede priorizar documentos candidatos para revision humana en tareas de curaduria de datos o construccion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 315 millones de parametros, en precision FP16 requiere aproximadamente 0,63 GB solo para los pesos, mas overhead de activaciones y memoria del runtime. En cuantizacion de 8 bits, alrededor de 0,32 GB; en 4 bits, alrededor de 0,16 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia en FP16. GPU de datacenter como A100 o H100 no son necesarias para este tamano, aunque pueden usarse para alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: al ser un modelo de tipo encoder para reranking, puede servirse con frameworks de inferencia de sentence-transformers o con Text Embeddings Inference (TEI) de Hugging Face. No se dispone de informacion sobre soporte en vLLM, llama.cpp u Ollama para este modelo concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| nippipipi/ruri-v3-reranker-310m-llm2026-rs165 | 315 M | no disponible | ja | other | Fine-tuning con promedio de pesos sobre ruri-v3 |
| cl-nagoya/ruri-v3-reranker-310m | 310 M (aprox.) | no disponible | ja | Apache-2.0 | Modelo base original |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | multilingue | no disponible | Reranker multilingue de referencia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en japones: no se ha entrenado ni evaluado para otros idiomas, por lo que su uso en castellano u otras lenguas no esta soportado.
- Licencia "other": aunque el modelo base es Apache-2.0, el autor no especifica los terminos exactos de la licencia del fine-tuning, lo que genera incertidumbre para uso comercial. Es necesario contactar con el autor o revisar el repositorio para aclarar las condiciones.
- Riesgo de sobreajuste a los datos de entrenamiento: al haberse entrenado con una sola epoca sobre corpus especificos (auto-wiki-qa, JEMHopQA, Wikipedia), su rendimiento puede degradarse en dominios distintos.
- Promedio de pesos: la combinacion al 50 % con los pesos originales puede diluir parte de la especializacion adquirida durante el entrenamiento de rs175.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base, lo que dificulta evaluar su calidad objetiva.
- Modelo de reranking, no generativo: no puede usarse para generar texto, responder preguntas directamente ni mantener conversaciones.
- Sin informacion sobre longitud de contexto: se desconoce el maximo de tokens que acepta por par consulta-documento, lo que limita la planificacion de pipelines con documentos largos.
- Riesgo de sesgos inheridos de los corpus de entrenamiento (Wikipedia y datasets derivados), que pueden reflejar sesgos culturales o de cobertura del conocimiento japones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nippipipi/ruri-v3-reranker-310m-llm2026-rs165
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Wikipedia en japones: https://ja.wikipedia.org/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
