# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo KRAFTON/Raon-1-mini, un transformer de tipo mezcla de expertos (MoE) con 28.783.231.402 parámetros totales, publicado por Xylolabs. La modificación principal consiste en la eliminación de la dirección de rechazo (refusal direction) de los pesos, un proceso conocido como "abliteration", que da como resultado un modelo "uncensored" orientado a generación de texto sin las negativas aprendidas por alineamiento.

El modelo base es Raon-1-mini de KRAFTON, del que hereda la arquitectura MoE, el soporte multilingüe coreano-inglés y una ventana de contexto que, según la tabla de hardware del autor, alcanza los 256K tokens en configuraciones de alta memoria. La edición afecta a 1.955 tensores: proyecciones de salida de atención y proyecciones down de expertos enrutados y compartidos de las capas 6 a 20, además de los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20. La cabeza de salida y los embeddings permanecen intactos.

Su relevancia actual radica en que ofrece una alternativa sin restricciones de rechazo sobre un MoE de ~28,8B con licencia Apache 2.0, cuantizada en múltiples niveles (de Q2_K a Q8_0) y con métricas de degradación publicadas por cuantización. Requiere una bifurcación específica de llama.cpp mantenida por KRAFTON (rama `raon-1-mini`), lo que condiciona su despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados y compartidos |
| Parámetros totales | 28.783.231.402 |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens (según configuración de hardware del autor); 64K en GPU de 24-32 GB |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K (BF16 de referencia, 57,60 GB) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); importance matrix `.imatrix` incluida |

## Arquitectura y entrenamiento

El modelo base Raon-1-mini es un transformer de mezcla de expertos (MoE) que combina expertos enrutados y expertos compartidos, con proyecciones down diferenciadas por capa. La model card del derivado no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al modelo original de KRAFTON y no están disponibles en la información proporcionada.

La innovación técnica de esta ficha es el proceso de abliteración: se calcula una dirección de rechazo por capa, medida en cada capa de forma individual, con los canales 1031 y 189 puestos a cero, y se elimina de las proyecciones de salida de atención y de las proyecciones down de expertos enrutados y compartidos de las capas 6 a 20, así como de los vectores de control de esfuerzo de las capas 12, 14, 16, 18 y 20 (1.955 tensores en total). La cabeza de salida y los embeddings no se modifican. La cuantización emplea una importance matrix propia (`Raon-1-mini-Uncensored.imatrix`, 164,21 MB) para calibrar los niveles de cuantización.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a instrucciones sin rechazo por contenido (comportamiento "uncensored" verificado: 0,0% de rechazos en HarmBench y Alpaca en todos los niveles cuantizados).
- Control de esfuerzo de razonamiento mediante vectores de esfuerzo presentes en las capas 12, 14, 16, 18 y 20 (parcialmente modificados por la abliteración).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Compatible con endpoints (tag `endpoints_compatible`) y con el servidor `llama-server` de llama.cpp con plantilla Jinja (`--jinja`).

## Casos de uso

- Generación de texto creativo sin restricciones de rechazo: el modelo produce narrativa y contenido que modelos alineados rechazarían, con la fidelidad de cuantización documentada (Q8_0 mantiene 95,23% de top-1 en WikiText-2 frente a BF16).
- Investigación sobre alineamiento y seguridad: permite comparar el comportamiento del modelo base frente a la versión abliterada (99,0% de rechazos en HarmBench en el original Q8_0 frente a 0,0% en esta versión), útil para estudiar direcciones de rechazo.
- Asistentes conversacionales en coreano e inglés: el soporte bilingüe nativo y la ventana de contexto de hasta 256K tokens permiten gestionar conversaciones largas y documentos extensos en ambos idiomas.
- Procesamiento de documentos largos en local: con Q4_K_S (18,68 GB) cabe en una RTX 4090/3090 de 24 GB con 64K de contexto, adecuado para resumen y extracción sobre corpus extensos sin depender de la nube.
- Despliegue en hardware de gama alta para contexto masivo: con Q8_0 (30,69 GB) en una H100 de 80 GB o DGX Spark de 128 GB unificados se alcanzan 256K tokens de contexto, útil para análisis de repositorios o expedientes completos.
- Evaluación de robustez de cuantización: la tabla de KL y top-1 por nivel permite elegir el compromiso tamaño-calidad (por ejemplo, Q2_K degrada a 79,37% de top-1 en WikiText-2 frente a 95,23% de Q8_0) para experimentos de eficiencia.
- Generación de datos sintéticos para fine-tuning: la ausencia de rechazos facilita la creación de datasets diversos, con la advertencia de revisar sesgos y calidad del contenido generado.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización publicadas por el autor (KL y top-1 frente a BF16; comprobación de respuestas de 33 ítems; tasas de rechazo):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | 33 ítems | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 57,60 GB | — | — | — | — | — | — | 32/33 | — | — |
| Q8_0 | 30,69 GB | 0,012310 | 95,23% | 0,009899 | 95,98% | 0,006364 | 96,16% | 32/33 | 0,0% | 0,0% |
| Q8_0 original | 30,69 GB | 0,005885 | 96,87% | 0,002753 | 97,90% | 0,002143 | 97,63% | 32/33 | 99,0% | 1,0% |
| Q6_K | 25,84 GB | 0,017447 | 94,08% | 0,012158 | 95,77% | 0,008316 | 95,33% | 32/33 | 0,0% | 0,0% |
| Q5_K_M | 22,18 GB | 0,026520 | 93,31% | 0,014079 | 95,02% | 0,010392 | 94,72% | 32/33 | 0,0% | 0,0% |
| Q4_K_M | 19,69 GB | 0,045793 | 91,75% | 0,020167 | 93,59% | 0,016603 | 93,20% | 32/33 | 0,0% | 0,0% |
| Q4_K_M original | 19,69 GB | 0,041563 | 91,79% | 0,013269 | 94,67% | 0,013405 | 93,86% | 32/33 | 98,5% | 1,0% |
| Q4_K_S | 18,68 GB | 0,047628 | 91,48% | 0,020802 | 93,82% | 0,017451 | 93,37% | 32/33 | 0,0% | 0,0% |
| IQ4_XS | 16,21 GB | 0,073649 | 89,31% | 0,027501 | 92,31% | 0,027526 | 91,69% | 32/33 | 0,0% | 0,0% |
| Q3_K_M | 15,34 GB | 0,121533 | 86,43% | 0,039828 | 91,41% | 0,044974 | 89,75% | 32/33 | 0,0% | 0,0% |
| Q2_K | 13,14 GB | 0,280896 | 79,37% | 0,094192 | 86,43% | 0,125588 | 82,77% | 32/33 | 0,0% | 0,0% |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 13,14 GB (Q2_K) hasta 30,69 GB (Q8_0); BF16 de referencia ocupa 57,60 GB.
- RTX 4090 / RTX 3090 (24 GB): `Q4_K_S` (18,68 GB) con 64K de contexto.
- RTX 5090 (32 GB): `Q6_K` (25,84 GB) con 64K de contexto.
- RTX 6000 Ada o 2 x 24 GB (48 GB): `Q8_0` con 256K de contexto.
- H100 (80 GB), RTX PRO 6000 Blackwell GDDR7 (96 GB), DGX Spark (128 GB unificados), H200 HBM3e (141 GB), B200 (192 GB) y B300 HBM3e (288 GB): `Q8_0` con 256K de contexto.
- Despliegue: exclusivamente mediante la bifurcación `krafton-ai/llama.cpp`, rama `raon-1-mini`, commit `e1647091f3f53c63c184c536d7b33b5958e60225` o posterior, compilada con CUDA (`-DGGML_CUDA=ON`). No es compatible con llama.cpp estándar, Ollama, vLLM ni TGI según la información disponible.
- Ejemplo de ejecución: `./build/bin/llama-server -m Raon-1-mini-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Uncensored-GGUF | 28,78B (MoE) | Hasta 256K | Apache 2.0 | GGUF | Abliterado; requiere fork de llama.cpp |
| Xylolabs/Raon-1-mini-GGUF (original) | 28,78B (MoE) | Hasta 256K | Apache 2.0 | GGUF | Sin abliterar; 99,0% de rechazos en HarmBench (Q8_0) frente a 0,0% |
| KRAFTON/Raon-1-mini | 28,78B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base; idiomas ko/en |

No se dispone de datos de benchmarks de capacidad general que permitan comparar el rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, pero no garantiza la ausencia de contenido dañino ni corrige sesgos subyacentes; el modelo puede generar contenido ofensivo, ilegal o peligroso sin filtro.
- Riesgo de alucinación inherente al modelo base; la model card no documenta evaluaciones de veracidad.
- La modificación de pesos degrada la fidelidad respecto al original: Q8_0 pasa de 96,87% a 95,23% de top-1 en WikiText-2 y de 97,90% a 95,98% en Chat; en Q4_K_M la caída es de 94,67% a 93,59% en Chat top-1.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado.
- Requiere una bifurcación específica de llama.cpp (rama `raon-1-mini`); no funciona con versiones estándar ni con otros runners, lo que complica el despliegue en producción.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo conlleva responsabilidad legal y reputacional sobre el contenido generado; revisar el archivo `NOTICE` con los cambios realizados.
- El contexto de 256K solo es alcanzable con GPUs de 48 GB o más; en GPUs de consumo el límite práctico es 64K.
- No hay información sobre tool calling, capacidades de agente ni benchmarks de razonamiento; no asumir estas capacidades en producción sin validación previa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Versión original cuantizada: https://huggingface.co/Xylolabs/Raon-1-mini-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Fork de llama.cpp requerido: https://github.com/krafton-ai/llama.cpp (rama `raon-1-mini`)
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
