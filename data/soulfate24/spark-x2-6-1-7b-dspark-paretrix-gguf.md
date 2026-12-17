# Soulfate24/Spark-X2.6-1.7B-DSpark-Paretrix-GGUF

## Resumen

Spark-X2.6-1.7B-DSpark-Paretrix-GGUF es un conjunto de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-1.7B (1.707.657.216 parámetros), publicado por el usuario Soulfate24 bajo el marco metodológico Paretrix Quantization Suite. No se trata de un modelo nuevo, sino de una reedición optimizada del modelo base orientada a la inferencia local eficiente mediante llama.cpp, con cuantizaciones híbridas planificadas tensor a tensor y módulos de decodificación especulativa (drafts DSpark) incluidos.

El problema que resuelve es el clásico de la cuantización uniforme: aplicar una única familia de bits a toda la red penaliza clases de tensores sensibles y desperdicia precisión en las insensibles. Paretrix mide la respuesta de cada clase de tensor frente a cada tipo de cuantización respecto a los logits en BF16, resuelve un problema de mochila exacto para planificar cada escalón ("rung") y valida el resultado con un duelo al régimen de veredicto (contexto 4096 × 3). El resultado son 13 escalones de cuantización desde Q8_0 stock (1736 MiB) hasta Femto-21pc (728 MiB), cada uno con métricas de PPL, KLD, RMS Δp y top-p publicadas.

Su relevancia actual radica en que combina tres técnicas poco habituales en un mismo repositorio: cuantización híbrida guiada por Pareto, drafts de decodificación especulativa entrenados (incluido un rebuild "Lite" podado a 4 capas y ventana de 32K) y una licencia Apache 2.0 permisiva. El repositorio ocupa 26,1 GB y acumula 7825 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark2.5, según etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | 1.707.657.216 (1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el draft Lite se entrenó sobre una ventana de 32K y se menciona una cabeza de 131.072 tokens en el draft oficial |
| Tipos de cuantizacion | GGUF híbridos Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; además Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx como referencias stock; drafts en Paretrix-Balanced y BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / gguf-py); el modelo base también en transformers |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base XHToken/Spark-X2.6-1.7B más allá de las etiquetas `sparkx2_5` y `llm`, ni el número de tokens de entrenamiento, la composición del dataset o si hubo RLHF/DPO. Lo que sí está documentado es la arquitectura del proceso de cuantización y de los módulos auxiliares.

Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure). Para cada clase de tensor se mueve ese tensor solo a cada tipo de cuantización y se mide la divergencia respecto a los logits en BF16; con esas celdas se resuelve una mochila exacta que planifica cada escalón, y un duelo al régimen de veredicto decide si el plan sustituye al campeón. Los escalones se nombran por el porcentaje de parámetros que conservan en precisión alta (por ejemplo, Precision-42pc conserva el 42 % de los parámetros en precisión alta y cuantiza el resto). La regla de selección del escalón recomendado (marcado con estrella) es: entre los escalones con KLD inferior a 0,045, el que tiene top-p más cercano a 91,5 %.

Los drafts DSpark son módulos de decodificación especulativa: el oficial tiene 5 capas y bloque 7, y el Lite lo poda a 4 capas con FFN de 1536, añade una tabla de mapeo propia (`d2t`) sobre 32.768 tokens (el 99,45 % de lo que escribe el modelo) y se entrena con bloques no causales de 3 a 5 tokens. Ambos se cuantizan con Paretrix-Balanced.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Soporte de agentes y razonamiento multi-paso (etiqueta `agent`).
- Decodificación especulativa mediante drafts DSpark, con aceleración medida de ×1,54 (KV q8_0) y ×1,85 (KV q5_1) para el draft Lite.
- Compatible con llama.cpp y con el formato GGUF; también etiquetado como compatible con endpoints.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Inferencia local en GPU de consumo: el escalón Precision-42pc (1378 MiB) o Quality-36pc (1193 MiB) cabe en una RTX 4060 de 8 GB junto con el draft Lite (143 MiB) y caché KV en f16, permitiendo ejecutar un modelo de 1,7B con contexto largo en hardware doméstico.
- Servidores de bajo presupuesto o edge: los escalones Nano-27pc (913 MiB) y Pico-24pc (821 MiB) reducen la huella por debajo de 1 GB, adecuados para dispositivos con VRAM limitada o CPU con llama.cpp.
- Aceleración de latencia en producción: integrar el draft `dspark-lite32K-Paretrix-Balanced.gguf` con `--spec-type draft-dspark --spec-draft-n-max 5` en llama-server para reducir el tiempo por token en tareas de generación larga.
- Asistentes conversacionales en inglés y chino: el modelo está etiquetado como conversacional y soporta ambos idiomas, por lo que puede usarse en chatbots bilingües con plantilla de chat.
- Pipelines de agentes: la etiqueta `agent` indica soporte para flujos multi-paso; combinado con la ventana de contexto del modelo base, puede gestionar tareas encadenadas.
- Evaluación de métodos de cuantización: el repositorio publica métricas completas (PPL, KLD, RMS Δp, top-p) por escalón, lo que lo convierte en un banco de pruebas para investigadores que comparan estrategias de cuantización híbrida frente a uniformes.
- Despliegue en entornos con restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

Los datos publicados son métricas de cuantización (PPL, ΔPPL, KLD, RMS Δp, top-p), no benchmarks de tareas (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Escalón | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1736 | 36,5458 | +0,3304 | 0,0063 | 1,87 % | 95,8 % |
| Fidelity-48pc | 1569 | 36,9229 | +0,7075 | 0,0112 | 2,31 % | 94,4 % |
| Precision-42pc (recomendado) | 1378 | 36,6112 | +0,3958 | 0,0240 | 3,43 % | 91,9 % |
| Q6_K-imx (stock) | 1341 | 36,0955 | −0,1199 | 0,0412 | 4,58 % | 89,7 % |
| Q5_K_M-imx (stock) | 1194 | 36,9116 | +0,6962 | 0,0783 | 5,87 % | 86,1 % |
| Quality-36pc | 1193 | 35,5382 | −0,6772 | 0,0475 | 4,91 % | 88,3 % |
| Compact-33pc | 1100 | 35,0852 | −1,1301 | 0,0802 | 6,14 % | 85,3 % |
| Mini-30pc | 1008 | 35,8471 | −0,3683 | 0,1080 | 7,19 % | 82,8 % |
| IQ4_XS-imx (stock) | 971 | 37,6804 | +1,4651 | 0,2738 | 11,20 % | 74,8 % |
| Nano-27pc | 913 | 35,9161 | −0,2993 | 0,1804 | 9,08 % | 78,7 % |
| IQ3_M-imx (stock) | 848 | 53,2317 | +17,0163 | 0,5221 | 16,45 % | 65,7 % |
| Pico-24pc | 821 | 35,9624 | −0,2530 | 0,3312 | 12,26 % | 71,9 % |
| Femto-21pc | 728 | 42,4421 | +6,2267 | 0,5523 | 15,88 % | 65,3 % |

Rendimiento de los drafts (medido contra Precision-42pc, draft KV q8_0, build 13145, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, RTX 4060 8 GB, una pasada por celda):

| Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| dspark-Paretrix-Balanced (oficial, 5 capas, bloque 7) | 232 MiB | 143,9 t/s · ×1,36 | 139,4 t/s · ×1,65 |
| dspark-lite32K-Paretrix-Balanced (4 capas, FFN 1536, ventana 32K) | 143 MiB | 162,5 t/s · ×1,54 | 160,7 t/s · ×1,85 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 728 MiB (Femto-21pc) y 1736 MiB (Q8_0) solo para los pesos; hay que sumar la caché KV, que depende del contexto y del tipo de cuantización elegido.
- GPU recomendadas: RTX 4060 8 GB es la referencia usada por el autor para las mediciones de los drafts; cualquier GPU consumer con 4-8 GB puede ejecutar los escalones intermedios y bajos. Para contexto largo en f16 se recomienda 8 GB o más.
- Cabe en GPU consumer: sí, todos los escalones caben en GPUs de 4 GB o más; los escalones Mini-30pc y menores caben incluso en GPUs de 2 GB o en CPU.
- Opciones de despliegue: llama.cpp (llama-server / llama-cli) con soporte de Spark2.5 y DSpark (PR #31372 hasta que se integre upstream); gguf-py para inspección y conversión; el modelo base está disponible en transformers.
- Latencia y throughput estimados: con Precision-42pc y el draft Lite en KV q8_0, 162,5 t/s (×1,54); en KV q5_1, 160,7 t/s (×1,85), medido en RTX 4060 8 GB con prefijo de 16.000 tokens. Sin draft, no se publican cifras absolutas.
- Nota de despliegue: mantener la caché KV del objetivo en f16 mientras quepa; con caché cuantizada, cada bloque verificado reconvierte toda la caché, coste que crece con el contexto. La caché KV del draft permanece en f16 (ventana de 512 tokens, pocos MiB).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con modelos de la misma categoría. La comparación disponible es interna, entre los escalones de cuantización del propio modelo y las cuantizaciones stock de llama.cpp:

| Alternativa | Tamaño | KLD | Observación |
|---|---:|---:|---|
| Precision-42pc (Paretrix) | 1378 MiB | 0,0240 | Recomendado; top-p 91,9 % |
| Q6_K-imx (stock) | 1341 MiB | 0,0412 | Similar tamaño, mayor KLD |
| Quality-36pc (Paretrix) | 1193 MiB | 0,0475 | Domina a Q5_K_M-imx (1194 MiB, KLD 0,0783) |
| IQ4_XS-imx (stock) | 971 MiB | 0,2738 | Domina a Nano-27pc (913 MiB, KLD 0,1804) |
| IQ3_M-imx (stock) | 848 MiB | 0,5221 | Muy degradado; Pico-24pc (821 MiB, KLD 0,3312) lo mejora |

No hay comparación con otros modelos de 1,7B de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo base de 1,7B entrenado en inglés y chino, es esperable un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual; en modelos de 1,7B el riesgo de alucinación es alto en tareas de conocimiento abierto.
- Limitaciones de contexto o idioma: solo inglés y chino; la longitud de contexto del modelo base no está documentada en esta ficha. El draft Lite está optimizado para los primeros 32.768 tokens, lo que puede degradar la aceleración más allá de esa ventana.
- Restricciones de licencia: Apache 2.0, sin restricciones para uso comercial.
- Caveats para producción: los drafts requieren un build de llama.cpp con soporte Spark2.5 y DSpark (PR #31372); builds anteriores ignoran la clave `dflash.backbone = spark2_5` y los archivos re-subidos el 2026-12-01 corrigen un fallo que detenía el servidor por `blk.0.attn_q_norm.weight` no encontrado. Las métricas de rendimiento se midieron con una sola pasada por celda, sin intervalos de confianza. Los escalones Femto-21pc e IQ3_M-imx muestran degradación severa (KLD > 0,5) y no son recomendables para producción. El repositorio ocupa 26,1 GB, aunque cada escalón individual es pequeño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Spark-X2.6-1.7B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Draft DSpark del modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B-DSpark-GGUF
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Spark2.5 y DSpark: PR #31372 de llama.cpp
