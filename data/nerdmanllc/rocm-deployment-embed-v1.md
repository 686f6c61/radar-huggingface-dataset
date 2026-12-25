# NerdManLLC/rocm-deployment-embed-v1

## Resumen

`rocm-deployment-embed-v1` es un modelo de embeddings de recuperación densa (dense retrieval) desarrollado por NerdMan LLC, una consultora estadounidense de workflows de IA con sede en West Allis (Wisconsin). Se trata de un fine-tune de `sentence-transformers/all-MiniLM-L6-v2`, un transformer BERT de 22,7 millones de parámetros que genera vectores de 384 dimensiones mediante mean pooling y normalización L2, pensado para similitud coseno.

El modelo está especializado en un dominio muy concreto: emparejar descripciones en inglés de cargas de trabajo de IA empresarial con perfiles de arquitectura de despliegue basados en AMD ROCm e Instinct (MI300X, MI325X, MI355X), GPUs Radeon, NPUs Ryzen AI, instalaciones air-gapped y diseños híbridos con cloud burst. Resuelve el problema de la búsqueda semántica dentro de documentación técnica de hardware y despliegue, donde la búsqueda por palabras clave falla.

Su relevancia es acotada pero clara: es un modelo minúsculo (0,1 GB de repositorio) que corre en CPU, con licencia Apache-2.0 y compatible con text-embeddings-inference y endpoints, lo que lo hace utilizable como componente de recuperación en un pipeline RAG de nicho sin requerir GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: sentence-transformers/all-MiniLM-L6-v2) |
| Parametros totales | 22.713.216 (~22,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el modelo se distribuye en safetensors y el autor indica que corre en CPU |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de `all-MiniLM-L6-v2`: un transformer encoder de tipo BERT de 6 capas y 384 dimensiones de embedding, con pooling por media y normalizacion L2 para producir representaciones comparables por similitud coseno. El fine-tune se realizo sobre un corpus propio de 28 perfiles distintos de arquitectura de despliegue (Instinct MI300X/MI325X/MI355X para serving, entrenamiento y stacks RAG; workstations Radeon PRO; escritorios Radeon de 24 GB con GGUF; portatiles con NPU Ryzen AI y mini PCs de memoria unificada; edge industrial; emplazamientos air-gapped; cloud burst hibrido; Kubernetes en nube privada; serving multi-tenant; recuperacion ante desastres; despliegues on-prem para pequenas empresas y sanidad regulada).

El conjunto de entrenamiento consta de 280 descripciones de cargas de trabajo empresariales (10 por perfil), divididas por perfil en 224 consultas de entrenamiento y 56 de test reservadas (8/2 por perfil, semilla 42), sin solapamiento exacto entre train y test. La model card documenta comprobaciones de fuga de datos mediante similitud coseno TF-IDF. No se especifica en la informacion disponible el numero de tokens de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO, ni detalles del optimizador o la funcion de perdida.

## Capacidades

- Generacion de embeddings de frases en ingles con dimensionalidad 384, orientados a similitud coseno.
- Recuperacion densa (dense retrieval) sobre documentacion tecnica de despliegue de IA.
- Busqueda semantica de arquitecturas de despliegue: empareja consultas en lenguaje natural con perfiles de hardware y topologia.
- Feature extraction para pipelines de sentence-transformers.
- Soporte de tool calling / function calling: no disponible (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: dominio restringido a ROCm, AMD Instinct, Radeon, Ryzen AI, air-gapped y despliegue hibrido.

## Casos de uso

- Busqueda semantica en documentacion interna de ROCm: indexar guias de despliegue, notas de version y manuales de hardware y recuperar los fragmentos relevantes ante consultas formuladas con vocabulario distinto al del documento.
- Asistente de seleccion de hardware: dado un requisito del cliente ("necesito servir un modelo de 70B en un solo equipo interno"), recuperar el perfil de despliegue mejor ajustado (por ejemplo, un MI300X de 192 GB en BF16/FP8) y presentarlo como recomendacion.
- Enrutado previo en un pipeline RAG empresarial: usar el embedding para clasificar la consulta del usuario hacia una de las 28 categorias de despliegue antes de invocar un LLM generativo de mayor coste.
- Soporte a preventa y consultoria: recuperar propuestas de arquitectura air-gapped, hibrida o multi-tenant a partir de descripciones informales de requisitos regulatorios o de seguridad.
- Indexacion CPU-only en entornos sin GPU: al ser un modelo de 22,7 M de parametros, se puede ejecutar en servidores sin acelerador para construir y consultar indices de documentos tecnicos.
- Filtrado y deduplicacion de documentacion tecnica: agrupar descripciones de despliegue casi identicas mediante similitud coseno de sus embeddings.
- Compatibilidad con text-embeddings-inference y endpoints: desplegarlo como servicio de embeddings detras de una API para alimentar un buscador interno.

## Benchmarks y rendimiento

Evaluacion sobre 56 consultas de test reservadas, cada una clasificada frente a los 28 perfiles de despliegue por similitud coseno (datos de la model card):

| Metrica | Baseline all-MiniLM-L6-v2 | rocm-deployment-embed-v1 | Delta |
|---|---|---|---|
| Recall@1 | 0,8393 | 0,9643 | +0,1250 |
| Recall@3 | 0,9464 | 0,9821 | +0,0357 |
| Recall@5 | 0,9464 | 0,9821 | +0,0357 |
| MRR@5 | 0,8869 | 0,9732 | +0,0863 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo no es generativo y esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 22,7 M de parametros; el autor indica explicitamente que corre en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU. Puede ejecutarse en GPU si se desea, pero no aporta ventaja apreciable para este tamano.
- Cabe en cualquier GPU consumer, e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput: el autor afirma que codifica en milisegundos en CPU; no se proporcionan cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rocm-deployment-embed-v1 | 22,7 M | No disponible | Recall@1 0,9643; MRR@5 0,9732 | Apache-2.0 | Hugging Face, 51 descargas |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | No disponible | Recall@1 0,8393; MRR@5 0,8869 (baseline en este dominio) | Apache-2.0 | Hugging Face, ampliamente usado |
| Otros modelos de embedding generalistas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos frente a otros modelos especificos del dominio ROCm en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo esta ajustado para describir y emparejar arquitecturas de despliegue de IA; su rendimiento fuera de ese dominio no esta evaluado y probablemente sea inferior al de un modelo de embeddings generalista.
- Solo ingles: la model card declara exclusivamente el idioma ingles; no hay evaluacion multilingue.
- Corpus de entrenamiento pequeno: 280 consultas y 28 perfiles, con 56 consultas de test; las metricas tienen un tamano de muestra reducido y pueden no generalizar a formulaciones muy distintas.
- Riesgo de falsos positivos: al emparejar siempre la consulta con uno de 28 perfiles, una pregunta fuera del dominio puede recibir una arquitectura irrelevante con puntuacion alta.
- Sin evaluacion de sesgos: no se han publicado analisis de sesgos.
- Longitud de contexto no especificada: se desconoce el limite exacto de tokens de entrada del modelo base en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene conservar el aviso de licencia y la atribucion.
- Estado del repositorio: creado el 22 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, con 51 descargas y 1 like; es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NerdManLLC/rocm-deployment-embed-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Demo (ROCm Local AI Sizing Lab): https://huggingface.co/spaces/NerdManLLC/rocm-local-ai-sizing-lab
- Web del autor: https://nerdmanai.com
- LinkedIn del autor: https://www.linkedin.com/in/anthony-horton-024689457/
- Contacto: hello@nerdmanai.com
