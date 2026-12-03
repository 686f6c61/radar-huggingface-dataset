# Xylolabs/Qwen3.6-35B-A3B-GGUF

## Resumen

Xylolabs/Qwen3.6-35B-A3B-GGUF es una recopilación de cuantizaciones GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su uso con llama.cpp y otros runners compatibles con el formato GGUF. El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 34.660.610.688 parámetros totales (aproximadamente 34,7 mil millones) y, según la nomenclatura "A3B", unos 3 mil millones de parámetros activos por token. Está pensado para generación de texto conversacional y de razonamiento.

La relevancia de esta ficha radica en que ofrece un abanico amplio de niveles de cuantización (desde IQ2_M de 11,5 GB hasta Q8_0 de 36,9 GB), con matrices de importancia (imatrix) propias generadas por el autor a partir de texto de chat, razonamiento, prosa, código y coreano. Esto permite desplegar un modelo MoE de ~35B en hardware de consumo con pérdidas de calidad medibles y documentadas mediante KL-divergence y top-1 frente a los pesos BF16 de referencia.

El repositorio tiene 4.066 descargas y licencia Apache-2.0. Los idiomas declarados son inglés y coreano. No se dispone de información sobre la longitud de contexto, la composición exacta del dataset de entrenamiento ni resultados de benchmarks de tareas (MMLU, HumanEval, etc.) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según nomenclatura del modelo base; detalles internos no disponibles |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (según nomenclatura "A3B"; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS-Q8_0, Q4_K-Q8_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de referencia en BF16 |
| Tamano del repo | 209,5 GB |
| Imatrix | Sí, dos matrices propias: `kc1` y `chat2raw` (384,34 MB cada una) |
| Capa MTP | No incluida en ningún fichero |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B es un transformer de tipo Mixture of Experts con ~34,7B parámetros totales y ~3B activos por token, según la convención de nombres "A3B". No se dispone en la información proporcionada de detalles sobre número de expertos, dimensión oculta, número de capas, mecanismo de atención ni innovaciones concretas (atención lineal, decodificación especulativa, etc.).

Respecto al entrenamiento, no hay datos disponibles sobre número de tokens, composición del dataset ni si se aplicaron fases de RLHF o DPO. Lo que sí está documentado es el proceso de cuantización de esta ficha: Xylolabs generó sus propias importance matrices a partir de texto de chat, razonamiento, prosa, código y coreano; para las cuantizaciones Q4_K_M, Q6_K, Q5_K_M, Q3_K_M, IQ3_XXS, Q2_K e IQ2_M la matriz incluye además Wikipedia en coreano y texto de código. La cuantización Q8_0 no usa imatrix. Los tipos por tensor de Q6_K, Q5_K_M, Q3_K_M, IQ3_XXS, Q2_K e IQ2_M siguen los de los ficheros UD (Unsloth Dynamic) correspondientes, leídos de sus cabeceras. Todos los ficheros omiten la capa MTP (multi-token prediction).

## Capacidades

- Generación de texto conversacional y de razonamiento, según la model card y la matriz de importancia "chat2raw".
- Generación de código: la imatrix incluye texto de código, lo que sugiere capacidad de generación y comprensión de código.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del repositorio.
- Compatibilidad con llama.cpp mediante `llama-cli -m <fichero> --jinja`, lo que permite usar plantillas de chat Jinja.
- Etiqueta `endpoints_compatible` en Hugging Face, lo que indica compatibilidad con los endpoints de inferencia de Hugging Face.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo "thinking" en la información proporcionada. La model card menciona que el comando de ejecución omite el codificador de visión y el proyector, lo que sugiere que el modelo base podría tener componentes multimodales no incluidos en esta cuantización de texto.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (22,1 GB) o IQ4_XS-Q8_0 (19,5 GB) permite ejecutar un MoE de ~35B en GPUs con 24 GB de VRAM, como una RTX 4090, manteniendo un top-1 del 95,2 % y 94,5 % respectivamente frente a BF16 en WikiText-2.
- Servicio de chat multiusuario en servidor: la cuantización Q8_0 (36,9 GB) ofrece la mayor fidelidad (top-1 del 97,1 % en WikiText-2) y puede servirse con llama.cpp o runners compatibles en una A100 de 40 GB o H100.
- Generación de código asistida: la inclusión de texto de código en las imatrix y la compatibilidad con plantillas Jinja permiten integrar el modelo en asistentes de programación vía llama.cpp, con la cuantización Q6_K (29,3 GB) como equilibrio entre calidad y huella de memoria.
- Procesamiento de texto en coreano: es uno de los dos idiomas declarados y las imatrix incluyen Wikipedia en coreano y texto coreano, lo que lo hace adecuado para tareas de generación y resumen en ese idioma.
- Prototipado e investigación con presupuesto de VRAM reducido: las cuantizaciones IQ2_M (11,5 GB) y Q2_K (12,3 GB) permiten probar el modelo en GPUs de 12-16 GB, aceptando una caída de top-1 hasta el 84-86 % en WikiText-2.
- Evaluación comparativa de cuantizaciones: la tabla de precisión publicada (KL y top-1 en WikiText-2, chat y held-out) permite seleccionar el nivel de cuantización según el compromiso calidad/memoria requerido en producción.
- Inferencia en CPU o entornos sin GPU: al ser GGUF y compatible con llama.cpp, puede ejecutarse en CPU, aunque el rendimiento y la latencia no están documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente a los pesos BF16 de referencia:

| Cuantización | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 36,903 GB | 0,005337 | 97,098 % | 0,008858 | 97,510 % | 0,008898 | 96,853 % |
| Q6_K | 29,308 GB | 0,006321 | 96,799 % | 0,007997 | 97,235 % | 0,010514 | 96,706 % |
| Q5_K_M | 26,456 GB | 0,007206 | 96,627 % | 0,011832 | 96,990 % | 0,012993 | 96,010 % |
| Q4_K_M | 22,123 GB | 0,012551 | 95,176 % | 0,015006 | 96,284 % | 0,020796 | 95,157 % |
| Q4_K-Q8_0 | 20,543 GB | 0,015488 | 94,775 % | 0,020343 | 95,657 % | 0,027959 | 94,529 % |
| IQ4_XS-Q8_0 | 19,536 GB | 0,017360 | 94,485 % | 0,025865 | 95,392 % | 0,029922 | 93,892 % |
| Q3_K_M | 16,846 GB | 0,040602 | 91,436 % | 0,050130 | 92,804 % | 0,066743 | 90,618 % |
| IQ3_XXS | 13,211 GB | 0,083193 | 87,853 % | 0,117544 | 89,608 % | 0,136249 | 86,961 % |
| Q2_K | 12,291 GB | 0,107824 | 86,270 % | 0,113427 | 89,294 % | 0,171652 | 85,373 % |
| IQ2_M | 11,523 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card incluye además comparaciones con los ficheros UD (Unsloth Dynamic) equivalentes, con resultados de KL y top-1 ligeramente distintos según la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~11,5 GB (IQ2_M) y ~36,9 GB (Q8_0) solo para los pesos; hay que añadir el espacio para el contexto KV, cuyo tamaño depende de la longitud de contexto y que no está documentado.
- GPU recomendadas:
  - Q8_0 (36,9 GB): A100 40 GB, H100, o dos GPUs de 24 GB.
  - Q6_K (29,3 GB) y Q5_K_M (26,5 GB): A100 40 GB o configuraciones multi-GPU.
  - Q4_K_M (22,1 GB) e IQ4_XS-Q8_0 (19,5 GB): caben en una RTX 4090 (24 GB) o RTX 3090 (24 GB).
  - Q3_K_M (16,8 GB) e IQ3_XXS (13,2 GB): caben en GPUs de 16 GB como RTX 4080 o A4000.
  - Q2_K (12,3 GB) e IQ2_M (11,5 GB): caben en GPUs de 12-16 GB como RTX 3060 12 GB o RTX 4070.
- Cabe en GPU de consumo: sí, desde la RTX 3060 12 GB (con IQ2_M o Q2_K) hasta la RTX 4090 24 GB (con Q4_K_M o IQ4_XS-Q8_0).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extensión cualquier runner compatible con GGUF (Ollama, LM Studio, etc., aunque no se confirman explícitamente en la model card). Etiqueta `endpoints_compatible` para los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-GGUF | ~34,7B | ~3B | no disponible | Apache-2.0 | GGUF | Cuantizaciones con imatrix propia y tabla de fidelidad publicada |
| Unsloth UD-Q8_K_XL / UD-Q6_K / UD-Q5_K_M / etc. (mismo modelo base) | ~34,7B | ~3B | no disponible | Apache-2.0 | GGUF | Cuantizaciones dinámicas de referencia; la model card de Xylolabs las compara directamente en KL y top-1 |
| Qwen/Qwen3.6-35B-A3B | ~34,7B | ~3B | no disponible | Apache-2.0 | safetensors (BF16) | Modelo base sin cuantizar; requiere ~69 GB en BF16 |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación en la información disponible.
- Las cuantizaciones agresivas (IQ2_M, Q2_K, IQ3_XXS) degradan notablemente la fidelidad: top-1 en WikiText-2 del 86,3 % para Q2_K y del 87,9 % para IQ3_XXS frente al 97,1 % de Q8_0.
- La capa MTP no está incluida en ningún fichero, por lo que no se puede usar decodificación multi-token prediction con estas cuantizaciones.
- El codificador de visión y el proyector se omiten; esta ficha es solo para el modelo de texto.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen3.6-35B-A3B por si hubiera condiciones adicionales.
- El repositorio tiene 0 likes y 4.066 descargas; es una cuantización de terceros, no oficial de Qwen, por lo que la calidad depende del proceso de Xylolabs (que documenta sus imatrix y métricas).
- No hay datos de latencia ni throughput, lo que dificulta estimar costes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-GGUF/blob/main/LICENSE
- Código llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
