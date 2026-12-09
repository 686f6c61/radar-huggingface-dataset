# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Qwen3.6-27B-GGUF es una distribución de pesos cuantizados en formato GGUF del modelo Qwen3.6-27B, desarrollado originalmente por el equipo Qwen (Alibaba) y convertido y optimizado por Xylolabs. El modelo base cuenta con 26.895.998.464 parámetros (aproximadamente 26,9 mil millones) y está orientado a generación de texto, con soporte opcional de visión mediante proyectores multimodales incluidos en el repositorio. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha reside en que Xylolabs no se limita a una conversión mecánica: aplica una metodología de cuantización propia (Full-Hessian Block-OBS combinada con GPTQ intra-bloque) y publica métricas de divergencia KL y acuerdo top-1 frente a los pesos de referencia en BF16. Esto permite a los desarrolladores elegir el archivo adecuado según su presupuesto de memoria con datos objetivos de degradación.

El repositorio ofrece tres niveles de cuantización (Q8_0, Q6_K y Q4_K_M) más dos proyectores de visión (F16 y Q8_0), con un tamaño total de 69,5 GB. Está pensado para su uso con llama.cpp y es compatible con endpoints, lo que facilita su despliegue en infraestructuras existentes basadas en GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.6-27B); pesos en GGUF para llama.cpp |
| Parámetros totales | 26.895.998.464 (≈26,9 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 256K tokens (según hardware y cuantización; 32K en GPU de 24 GB, 128K en 48 GB, 256K en 80 GB o más) |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M; proyectores de visión en F16 y Q8_0 |
| Idiomas soportados | Inglés (en), coreano (ko) según metadatos; el modelo base podría soportar más, no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.6-27B más allá de que se trata de un transformer de aproximadamente 26,9 mil millones de parámetros. El repositorio de Xylolabs se centra en el proceso de cuantización, no en el entrenamiento original. Se menciona que los pesos de referencia eran BF16 y que el archivo Q4_K_M no incluye capa MTP (multi-token prediction), lo que sugiere que el modelo base sí dispone de dicha capa en otras configuraciones.

El trabajo técnico destacable de esta distribución es el pipeline de cuantización: Xylolabs emplea Full-Hessian Block-OBS junto con GPTQ intra-bloque para generar los archivos Q8_0, y publica matrices imatrix (Qwen3.6-27B.imatrix y Qwen3.6-27B-Q4_K_M.imatrix) que permiten reproducir o auditar el proceso. La actualización del 7 de diciembre de 2026 mejoró el Q8_0 hasta una KL media de 0,00208. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general, con soporte de plantillas Jinja (`--jinja`) en llama.cpp.
- Modo de razonamiento configurable: la model card muestra el flag `--reasoning off`, lo que indica que el modelo base incorpora etiquetas think y un modo de razonamiento activable.
- Capacidades de visión opcionales mediante los proyectores mmproj (F16 o Q8_0), que se pasan a llama.cpp con `--mmproj`.
- Soporte multilingüe limitado a inglés y coreano según los metadatos del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: usando Q4_K_M (16,8 GB) se puede ejecutar el modelo con 32K de contexto en una RTX 4090 o RTX 3090, adecuado para asistentes de código y análisis de documentos extensos sin depender de la nube.
- Servicio de inferencia en producción con llama.cpp: el formato GGUF y la compatibilidad con endpoints permiten montar un servidor de generación de texto con Q8_0 en una H100 (80 GB) y 256K de contexto para aplicaciones de resumen de corpus largos.
- Procesamiento de documentos con imágenes: combinando Q6_K o Q8_0 con el proyector mmproj-Qwen3.6-27B-Q8_0 (0,629 GB), se pueden analizar capturas, diagramas o páginas escaneadas en flujos de extracción de información.
- Atención al cliente multilingüe inglés-coreano: el modelo cubre ambos idiomas y puede gestionar conversaciones multi-turno con contexto amplio, útil para empresas con operaciones en mercados anglófonos y coreanos.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten a equipos de MLOps decidir con criterio qué archivo usar según su tolerancia a la degradación, por ejemplo Q4_K_M con top-1 del 95,5 % frente a Q8_0 con 98,8 %.
- Investigación en hardware de consumo y Apple Silicon: la tabla de hardware del autor incluye Mac Studio M5 Max y M5 Ultra con memoria unificada, lo que permite ejecutar Q8_0 con 256K de contexto en entornos de desarrollo sin GPU dedicada.
- Análisis de código y razonamiento asistido: el modo de razonamiento del modelo base, activable o desactivable con `--reasoning`, encaja en tareas de depuración y explicación de fragmentos de código.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización frente a los pesos BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K no están disponibles).

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,596 GB | 0,002932 | 98,770 % | 0,000940 | 98,873 % |
| Q6_K | 22,431 GB | 0,005024 | 97,873 % | 0,002893 | 97,833 % |
| Q4_K_M | 16,817 GB | 0,015047 | 95,569 % | 0,019468 | 95,510 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,8 GB (Q4_K_M), 22,4 GB (Q6_K), 28,6 GB (Q8_0); añadir 0,6-0,9 GB si se usa el proyector de visión.
- GPU recomendadas según el autor: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K; RTX 6000 Ada o 2×24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB) con Q8_0 y 256K.
- Cabe en GPU de consumo: sí, Q4_K_M en RTX 4090/3090 y Q6_K en RTX 5090.
- Opciones de despliegue: llama.cpp (build concreto indicado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); no se mencionan vLLM, TGI ni Ollama, aunque al ser GGUF son compatibles en teoría con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.
- Hardware de memoria unificada soportado según el autor: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256/512 GB), además de GPU de datacenter como B200 (192 GB) y B300 (288 GB).

## Comparativa con modelos similares

La información proporcionada no incluye datos de modelos comparables de la misma categoría. El autor menciona en el historial de actualizaciones archivos de otros publicadores GGUF (AtomicChat, bartowski, batiai, mradermacher i1), pero no se aportan sus especificaciones ni métricas en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-27B-GGUF (Xylolabs) | ≈26,9 B | hasta 256K | Apache 2.0 | Hugging Face, 5.398 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas documentados limitados a inglés y coreano; el rendimiento en castellano no está garantizado ni evaluado por el autor.
- La cuantización Q4_K_M presenta una degradación medible (top-1 del 95,5 % frente al 98,8 % de Q8_0); para tareas sensibles a la precisión conviene usar Q6_K o Q8_0.
- El archivo Q4_K_M no incluye capa MTP, lo que puede afectar a la decodificación especulativa si el pipeline la espera.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones de fiabilidad publicadas en esta información.
- Sesgos conocidos: no documentados en la información disponible; deben asumirse los del modelo base Qwen3.6-27B.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original y de los pesos convertidos.
- Requiere un build específico o posterior de llama.cpp (commit indicado); versiones antiguas pueden no cargar correctamente los archivos o el proyector de visión.
- El contexto de 256K solo es alcanzable con 80 GB o más de memoria; en configuraciones de 24 GB el límite práctico es 32K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF/blob/main/LICENSE
