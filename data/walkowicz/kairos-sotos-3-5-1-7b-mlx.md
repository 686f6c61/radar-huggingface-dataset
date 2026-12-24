# Walkowicz/kairos-sotos-3.5-1.7b-mlx

## Resumen

Kairos Sotos 3.5 · 1.7B (MLX) es una edicion cuantizada para Apple Silicon del modelo Kairos Sotos 3.5 · 1.7B, un ajuste fino (fine-tune) de LiquidAI/LFM3-1.7B especializado en ciberseguridad defensiva, mapeo de causa raiz en inteligencia de amenazas (CTI) y puntuacion CVSS v3.1. Lo desarrolla el usuario Walkowicz y se publica en Hugging Face bajo la licencia lfm1.0.

El modelo es bilingue ingles y portugues (la model card indica una proporcion 50/50 EN · PT-BR) y esta empaquetado en la libreria MLX con tres variantes de precision: bf16, 8 bits y 5 bits. Es relevante porque permite ejecutar localmente en equipos con Apple Silicon un asistente especializado en tareas de seguridad con cuantizacion verificada mediante divergencia KL frente a la version BF16.

El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y su tamano total es de 6.5 GB. La arquitectura subyacente no se documenta en la informacion disponible; simplemente se indica que deriva de LFM3-1.7B, con 1.7 mil millones de parametros nominales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.7B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8 bits, 5 bits (formato MLX affine, group size 64); 4 bits descartado |
| Idiomas soportados | en, pt (50/50 EN · PT-BR segun la model card) |
| Licencia | lfm1.0 (campo license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (libreria MLX); 286 tensores en la variante bf16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en los datos proporcionados. La model card se limita a describirlo como un fine-tune especializado en ciberseguridad defensiva, mapeo de causa raiz CTI y CVSS v3.1, con etiquetas que mencionan CVSS, OWASP, LGPD y GDPR.

La informacion disponible sobre el proceso de cuantizacion si es concreta: las variantes MLX se generaron con strict=True y group size 64 (Affine). La variante bf16 ocupa 3.46 GB con 286 tensores y sirve como referencia (KL 0.0000, cosine 1.0000). La variante de 8 bits alcanza una divergencia KL de 0.2091 frente a BF16 y la de 5 bits una KL de 0.1610; ambas por debajo del umbral de 0.35 que se indica en la model card. La cuantizacion de 4 bits se omitio. Tambien se reporta una evaluacion de "bilingual probes" con resultado 4/4 PASS para la variante bf16. No se especifican los datos de entrenamiento (numero de tokens, composicion del dataset, ni si se uso RLHF o DPO).

## Capacidades

- Generacion de texto en ingles y portugues (proporcion 50/50 EN · PT-BR segun la model card).
- Especializacion en ciberseguridad defensiva.
- Mapeo de causa raiz en inteligencia de amenazas (CTI).
- Evaluacion y puntuacion CVSS v3.1.
- Cobertura tematica de marcos y normativas: OWASP, LGPD y GDPR (segun las etiquetas del repositorio).
- Ejecucion en Apple Silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Triaje de vulnerabilidades: el modelo puede recibir la descripcion de una vulnerabilidad y asignar una puntuacion CVSS v3.1, lo que resulta adecuado porque el fine-tune esta entrenado especificamente en esa tarea. Se integraria en un pipeline que priorice los hallazgos de un escaner de seguridad.
- Analisis de causa raiz en CTI: dado un informe de inteligencia de amenazas, el modelo puede mapear indicadores y tecnicas hacia causas raiz, aprovechando su especializacion en CTI para acelerar la clasificacion manual de informes.
- Revisions de cumplimiento OWASP: puede apoyar la revision de codigo o configuraciones frente a categorias OWASP, generando hallazgos preliminares que un analista humano valida despues.
- Cumplimiento normativo LGPD y GDPR: el modelo esta etiquetado con ambas normativas, por lo que puede asistir en la identificacion de tratamientos de datos que requieran evaluacion segun esas regulaciones, en portugues (contexto LGPD, Brasil) y en ingles.
- Asistencia local en portatiles Mac: al estar empaquetado en MLX con cuantizacion de 5 y 8 bits, puede ejecutarse completamente en un Mac con Apple Silicon sin enviar datos sensibles de seguridad a servicios externos, algo relevante en entornos con requisitos de confidencialidad.
- Documentacion bilingue de informes: puede traducir y redactar informes tecnicos de seguridad entre ingles y portugues, manteniendo terminologia de ciberseguridad consistente gracias a su entrenamiento bilingue.
- Educacion y formacion: puede usarse como asistente de consulta para explicar conceptos de CVSS u OWASP a equipos, aunque con supervisión humana dada la tendencia general a la alucinacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion y sondas bilingues:

| Variante | Tamano | Tensores | KL vs BF16 (menor es mejor) | Cosine (mayor es mejor) | Sondas bilingues | Estado |
|---|---|---|---|---|---|---|
| bf16 | 3.46 GB | 286 | 0.0000 | 1.0000 | 4/4 PASS | referencia |
| 8 bits | no disponible | no disponible | 0.2091 | no disponible | no disponible | KL < 0.35 |
| 5 bits | no disponible | no disponible | 0.1610 | no disponible | no disponible | KL < 0.35 |

Nota: resultan llamativos los valores de KL reportados, donde la variante de 5 bits presenta una KL menor que la de 8 bits; los datos disponibles no explican esta anomalia.

## Requisitos de hardware

- VRAM/RAM estimada: la variante bf16 ocupa 3.46 GB de pesos; la de 8 bits aproximadamente 1.8 GB y la de 5 bits aproximadamente 1.1 GB (estimacion por tamano de pesos; no publicado en la model card).
- Repositorio completo: 6.5 GB (incluye las tres variantes).
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; para entornos NVIDIA o AMD existe la edicion GGUF paralela Walkowicz/kairos-sotos-3.5-1.7b (BF16, Q5_K_M, IQ4_XS).
- Cabe en cualquier Mac con Apple Silicon por el reducido tamano (1.1-3.46 GB), aunque no se documento el minimo de memoria unificada.
- Opciones de despliegue: MLX (libreria mlx); para la edicion GGUF, llama.cpp y Ollama segun la model card. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Kairos Sotos 3.5 · 1.7B MLX | 1.7B | no disponible | Ciberseguridad, CTI, CVSS | lfm1.0 | MLX safetensors |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | Generacion de texto general | lfm1.0 | no disponible |
| Walkowicz/kairos-sotos-3.5-1.7b (GGUF) | 1.7B | no disponible | Ciberseguridad (edicion GGUF) | lfm1.0 | GGUF (BF16, Q5_K_M, IQ4_XS) |

La comparacion con otros modelos especializados en ciberseguridad de tamano similar (por ejemplo, modelos basados en Llama u otras familias) no esta disponible en los datos proporcionados.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 1.7B ajustado para tareas de seguridad; sus puntuaciones CVSS o evaluaciones OWASP deben validarse por un analista antes de usarse en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idiomas: solo ingles y portugues; no esta garantizado un rendimiento adecuado en castellano, a pesar de las etiquetas LGPD/GDPR que pueden implicar contexto europeo.
- Contexto: la longitud de contexto no esta documentada, lo que limita planificar usos con documentos largos.
- Licencia: lfm1.0 (marcada como "other"); las restricciones concretas de uso comercial y despliegue de la licencia LFM no se detallan en la informacion proporcionada y deben consultarse en el archivo LICENSE del repositorio.
- Anomalia en cuantizacion: la KL de la variante de 5 bits (0.1610) es menor que la de 8 bits (0.2091) segun la model card; conviene verificarlo antes de elegir la variante.
- Popularidad: 0 descargas y 0 likes en el momento de redactar la ficha, sin evaluacion independiente de terceros.
- Plataforma: la edicion MLX solo funciona en Apple Silicon; para otros entornos hay que usar la edicion GGUF.
- La variante de 4 bits no se publica, por lo que no hay opcion de menor huella de memoria.

## Enlaces

- Repositorio MLX: https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b-mlx
- Repositorio GGUF: https://huggingface.co/Walkowicz/kairos-sotos-3.5-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: en el archivo LICENSE del repositorio (license_link: LICENSE)
