# yagizyaman/Akort-Bilge-9B-base-GGUF

## Resumen
Akort-Bilge-9B-base-GGUF es un conjunto de 14 archivos GGUF cuantizados por el usuario yagizyaman (Yağız Yaman) a partir del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Bilge-9B-base es un modelo de lenguaje de tipo base (no ajustado para chat) con 9.031.693.312 parámetros y soporte de turco e inglés, orientado a tareas de generación de texto y como punto de partida para ajuste posterior. Lo relevante de esta publicación es el proceso de cuantización: cada archivo GGUF se generó con llama.cpp usando importance matrix (imatrix) y se midió frente al original en BF16 con métricas de divergencia KL y perplejidad, en lugar de publicar cuantizaciones sin evaluar.
El repositorio cubre un rango desde Q8_0 (9,60 GB, prácticamente sin pérdida) hasta IQ2_S (3,09 GB), con Q4_K_M (5,53 GB) como opción por defecto recomendada. La publicación es una derivada no oficial: no cuenta con respaldo, pruebas ni certificación de TÜBİTAK BİLGEM, y hereda la licencia de la comunidad Bilge (bilge-community-1.0) y sus restricciones de uso aceptable.
Esta ficha documenta la cuantización GGUF y no el modelo original: los datos arquitectónicos y de entrenamiento corresponden al modelo base BILGEM-AI/Bilge-9B-base cuando se indica, y se marcan como no disponibles cuando la información proporcionada no los detalla.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun la referencia a pesos en safetensors BF16; no se detalla en la informacion disponible) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la model card; el autor estima una caché de contexto de 0,15 MB por token (aprox. 1,2 GB para 8.192 tokens con caché F16 por defecto) |
| Tipos de cuantizacion | GGUF mediante llama.cpp con importance matrix: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_XS, Q2_K, IQ2_M, IQ2_S |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement); campo Hub: other |
| Formato de pesos | GGUF (14 archivos); el modelo base se distribuye en safetensors BF16 |
| Tamano del repositorio | 72,1 GB (14 archivos GGUF) |
| Requisito de runtime | llama.cpp b13263 o superior (PR ggml-org/llama.cpp#34408) |
| Libreria | gguf / llama.cpp |
| Fecha de publicacion | Creado el 2026-12-17; ultima actualizacion el 2026-12-21 |

## Arquitectura y entrenamiento
No se ha publicado en la informacion disponible la arquitectura interna de Bilge-9B-base (tipo de atención, número de capas, cabezas, función de activación ni ventana de contexto nativa). Se conoce que el original se distribuye en safetensors en BF16 y que esta publicación es una conversión de formato más cuantización, sin entrenamiento ni fusión de pesos: "No weights were trained or merged".
La única innovación técnica documentada de este repositorio es la cuantización con importance matrix (imatrix) en llama.cpp y la evaluación de calidad de cada uno de los 14 archivos frente a la referencia BF16 sobre texto turco reservado (held-out), con tres métricas por archivo: divergencia KL media (KLD), porcentaje de acuerdo en el token top-1 ("same top token") y perplejidad (PPL). Los resultados crudos están en el archivo `Akort-Bilge-9B-base.quality.json`. No se dispone de datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO para el modelo base.

## Capacidades
- Generacion de texto en turco e ingles (modelo de tipo base, no ajustado para seguir instrucciones de chat).
- Punto de partida para ajuste fino (SFT, LoRA) en turco y en dominios concretos.
- Inferencia cuantizada en local con llama.cpp en CPUs y GPUs de NVIDIA y AMD, con pesos desde 3,09 GB hasta 9,60 GB.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub) para despliegue gestionado.
- Eleccion fina de compromiso calidad/memoria: 14 niveles de cuantizacion medidos objetivamente frente a BF16.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- No consta capacidad multilingue fuera de tr/en.

## Casos de uso
- Ajuste fino para turco en GPU de consumo: usar Q4_K_M (5,53 GB) o Q6_K (7,42 GB) como inicializacion cuantizada para LoRA o QLoRA, aprovechando que el autor mide la degradacion frente a BF16 (KLD 0,0191 y 0,0130 respectivamente).
- Inferencia local en equipos sin GPU dedicada: IQ3_M (4,25 GB) o IQ4_XS (5,00 GB) caben en sistemas con 8 GB de RAM y permiten generar texto turco con calidad intermedia documentada (86,4 % y 89,7 % de acuerdo en token top-1).
- Servicio de texto en produccion con presupuesto de VRAM ajustado: Q4_0 (5,25 GB) es la opcion indicada por el autor para ARM y algunas CPU con repacking online, útil para nodos de CPU heterogeneos.
- Despliegue en servidor con una GPU de 16 GB o superior: Q8_0 (9,60 GB, KLD 0,0019, PPL 19,84 frente a 20,04 de Q4_K_M) es la opcion casi sin pérdida cuando hay memoria; el autor remarca que el salto Q8_0→Q6_K es mayor de lo habitual en este modelo.
- Evaluacion comparativa de metodologias de cuantizacion: el repositorio incluye las métricas KLD, same tok y PPL de los 14 archivos, lo que permite reproducir el analisis de calidad frente a BF16 sobre el mismo texto reservado.
- Base para estudios academicos sobre modelos turcos: Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, es un modelo de referencia en turco; esta versión cuantizada facilita su ejecución en entornos sin GPU de datacenter, siempre que se cumplan las reglas de uso aceptable de la licencia.
- Prototipado de pipelines de generación multilingue tr/en en local: usar Q4_K_M con llama.cpp b13263 o superior y caché F16, reservando 1–2 GB adicionales para el contexto (unos 0,15 MB por token).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor sí publica una evaluación de fidelidad de la cuantización frente al BF16 sobre texto turco reservado:

| Archivo | Tamano | Mean KLD ↓ | Same top token ↑ | PPL ↓ | Nota |
|---|---:|---:|---:|---:|---|
| Q8_0 | 9,60 GB | 0,0019 | 96,5 % | 19,84 | Casi sin perdida |
| Q6_K | 7,42 GB | 0,0130 | 91,8 % | 20,02 | Calidad muy alta |
| Q5_K_M | 6,44 GB | 0,0141 | 91,5 % | 20,03 | Calidad alta |
| Q4_K_M | 5,53 GB | 0,0191 | 90,8 % | 20,04 | Opcion por defecto |
| Q4_K_S | 5,27 GB | 0,0203 | 90,6 % | 20,12 | Algo menor que Q4_K_M |
| Q4_0 | 5,25 GB | 0,0284 | 88,7 % | 20,30 | Rapido en ARM y algunas CPU |
| IQ4_XS | 5,00 GB | 0,0217 | 89,7 % | 20,14 | Similar a Q4_K_S, mas pequeno |
| Q3_K_L | 4,86 GB | 0,0338 | 88,1 % | 20,39 | Calidad inferior |
| Q3_K_M | 4,51 GB | 0,0370 | 87,7 % | 20,43 | Calidad inferior |
| IQ3_M | 4,25 GB | 0,0539 | 86,4 % | 20,69 | Calidad baja, usable |
| IQ3_XS | 3,95 GB | 0,0659 | 85,7 % | 20,94 | Calidad baja |
| Q2_K | 3,57 GB | 0,1070 | 80,5 % | 21,93 | Calidad muy baja |
| IQ2_M | 3,31 GB | 0,1756 | 74,4 % | 23,32 | Calidad muy baja |
| IQ2_S | 3,09 GB | 0,2334 | 71,4 % | 24,78 | no disponible (ultima opcion) |

Observaciones del autor: el salto de Q8_0 a Q6_K es mayor de lo habitual en este modelo; Q6_K, Q5_K_M y Q4_K_M quedan agrupados; por debajo de 4 bits en GPU NVIDIA o AMD los archivos IQ suelen ser mejores que los Q*_K a igual tamano, pero en CPU son mas lentos.

## Requisitos de hardware
- VRAM o RAM del modelo: de 3,09 GB (IQ2_S) a 9,60 GB (Q8_0); opción por defecto Q4_K_M con 5,53 GB. El autor recomienda 1–2 GB adicionales para el contexto; la caché F16 consume unos 0,15 MB por token (aprox. 1,2 GB para 8.192 tokens).
- Guia del autor por memoria disponible: 12 GB o mas → Q8_0; 10 GB → Q6_K; 8 GB → Q4_K_M; 6 GB → IQ3_M; 5 GB → IQ2_M.
- GPUs recomendadas: no se listan modelos concretos en la informacion disponible; cualquier GPU con 8 GB o mas de VRAM puede ejecutar Q4_K_M, y con 12 GB o mas, Q8_0.
- GPU de consumo: si cabe en GPU de consumo de 8 GB (Q4_K_M) y de 6 GB (IQ3_M); para 5 GB se recomienda IQ2_M, con calidad muy baja documentada (KLD 0,1756, 74,4 % de acuerdo top-1).
- CPU: los 14 archivos son compatibles con llama.cpp en CPU; el autor advierte de que los IQ son mas lentos en CPU que los Q*_K, y que Q4_0 es rapido en ARM y algunas CPU por el repacking online.
- Opciones de despliegue: llama.cpp b13263 o superior (requerido por el PR ggml-org/llama.cpp#34408); etiqueta `endpoints_compatible` en el Hub. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Akort-Bilge-9B-base-GGUF (esta publicacion) | 9,03 B | no disponible | tr, en | bilge-community-1.0 | GGUF (14 cuantizaciones, con imatrix) | Derivada no oficial; calidad medida frente a BF16 |
| BILGEM-AI/Bilge-9B-base | no disponible en la informacion (el total del derivado es 9,03 B) | no disponible | tr, en | bilge-community-1.0 | safetensors BF16 | Modelo original de TÜBİTAK BİLGEM; referencia de la cuantizacion |
| Otras cuantizaciones GGUF de Bilge-9B-base | no disponible | no disponible | tr, en | bilge-community-1.0 | GGUF | no disponible en la informacion |
| Modelos comparables de ~9B para turco | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es un modelo base, no un modelo de chat: no se le debe esperar seguimiento de instrucciones ni conversacion sin ajuste posterior.
- Riesgo de alucinacion propio de un modelo de lenguaje base sin evaluacion en tareas de fidelidad factual en la informacion disponible.
- Cobertura lingüistica limitada a turco e ingles; no consta rendimiento en castellano u otros idiomas.
- Las cuantizaciones por debajo de 4 bits pierden calidad de forma significativa y documentada: IQ3_M con KLD 0,0539 y 86,4 % de acuerdo top-1; Q2_K con 80,5 %; IQ2_M con 74,4 %; IQ2_S con 71,4 %.
- En GPU NVIDIA o AMD los archivos IQ por debajo de 4 bits rinden mejor que los Q*_K a igual tamano, pero en CPU son mas lentos.
- Licencia bilge-community-1.0: las reglas de uso aceptable (§8) y los terminos de uso de Bilge-9B-base (bilge.gov.tr/terms-of-use) aplican tambien a estos archivos; si se integra en un producto para terceros, hay que informar a los usuarios de esas restricciones. No se detalla en la informacion disponible si se permite uso comercial irrestricto.
- Publicacion no oficial: no esta respaldada, probada ni certificada por TÜBİTAK ni TÜBİTAK BİLGEM. "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM (ver TRADEMARK.md).
- Los archivos GGUF son versiones modificadas de los pesos originales (conversion y cuantizacion); no se entrenaron ni fusionaron pesos.
- Requiere llama.cpp b13263 o superior para cargar estos archivos.
- El repositorio ocupa 72,1 GB; hay que descargar solo el archivo elegido, no el conjunto completo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/yagizyaman/Akort-Bilge-9B-base-GGUF
- Perfil del autor: https://huggingface.co/yagizyaman
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Bilge-9B-base: https://bilge.gov.tr/terms-of-use/#bilge-9b-base
- Pull request de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/pull/34408
- Herramienta Akort: https://github.com/Yaman-yagiz/akort
- Metricas de calidad crudas: `Akort-Bilge-9B-base.quality.json` (en el repositorio)
