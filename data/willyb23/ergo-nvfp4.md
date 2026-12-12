# willyb23/Ergo-NVFP4

## Resumen

Ergo-NVFP4 es una compilación comunitaria en 4 bits del modelo Amazon Ergo, un transformer de mezcla de expertos (MoE) de 1,17 billones de parámetros totales con aproximadamente 55.000 millones activos por token. Lo publica el usuario willyb23 en Hugging Face a partir del lanzamiento oficial en BF16 de Amazon (Amazon-FMR/Ergo-bf16), y no está afiliado ni respaldado por Amazon. El objetivo es hacer servible un modelo de escala frontera que en BF16 ocupa 2,2 TB, reduciéndolo a unos 660 GB sin renunciar apenas a fidelidad respecto al original.

La innovación principal es el esquema de cuantización: los 16.128 expertos enrutados se almacenan en NVFP4 con redondeo compensado de error (GPTQ) calibrado sobre las activaciones del propio modelo original, mientras que el resto de tensores se mantienen tal cual los publicó Amazon. El autor reporta que esta compilación diverge menos del BF16 original que la propia versión MXFP4 de Amazon en todos los tipos de texto medidos, y que rinde a la par en cinco benchmarks puntuados por respuesta final.

Es relevante ahora porque demuestra que un MoE de más de un billón de parámetros puede servirse en hardware de gama profesional (RTX PRO 6000, DGX Spark) con una ventana de contexto de 400.000 tokens y decodificación especulativa, algo impensable con el original en BF16. La licencia es la Amazon Ergo Open Weight License, de tipo "other", lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 16.128 expertos enrutados |
| Parametros totales | 1.173.196.700.928 (1,17 B) |
| Parametros activos | ~55 B por token |
| Longitud de contexto | 400.000 tokens (según el autor de la compilación) |
| Tipos de cuantizacion | NVFP4 (FP4 con escala por cada 16 valores) en expertos enrutados; resto de tensores sin cuantizar; calibración GPTQ |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors, pensado para vLLM; 8-bit en metadatos; tamaño de repo 659,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 1,17 billones de parámetros totales y unos 55.000 millones activos por token, distribuidos en 16.128 expertos enrutados. La compilación NVFP4 no reentrena el modelo: parte del BF16 oficial de Amazon y cuantiza únicamente los expertos enrutados a NVFP4 mediante GPTQ con redondeo compensado de error, calibrado sobre las activaciones del propio modelo original. El resto de tensores (atención, embeddings, capas densas, router) se conserva exactamente como lo publicó Amazon. NVFP4 emplea una escala por cada 16 valores, frente a una por cada 32 en MXFP4, lo que explica en parte la menor divergencia.

El autor no documenta en esta ficha los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO); esa información corresponde a la model card original de Amazon-FMR/Ergo-bf16. La compilación sí documenta su metodología de evaluación: comparación de predicciones token a token contra el BF16 original capa a capa, con KL divergence y coincidencia de token más probable, sobre 120 páginas aleatorias de fuentes fuera del conjunto de calibración y sobre textos del tipo usado en calibración.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU, MMLU-Pro).
- Razonamiento matemático (GSM8K, MATH-500).
- Generación y comprensión de código (etiqueta "coding"; evaluación sobre documentación de Rust, Go, JavaScript y PostgreSQL).
- Etiquetas think para modo de razonamiento, según la model card del modelo base.
- Servicio con decodificación especulativa usando el modelo draft de Amazon.
- Ventana de contexto muy larga: 400.000 tokens según las pruebas del autor.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional de contexto largo: con 400.000 tokens de ventana, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos (manuales, expedientes, historiales) sin truncar, algo que el BF16 original no permite servir en hardware asequible.
- Generación de código en producción: la compilación mantiene una divergencia baja (KL 0,0092) sobre código y documentación, por lo que es adecuada para autocompletado, revisión y generación de parches integrada en pipelines, siempre que se respete la licencia.
- Razonamiento matemático asistido: útil para resolución de problemas paso a paso y verificación de cálculos, con la advertencia de que el scorer estricto penaliza el formato de las unidades.
- Despliegue en clústeres pequeños de GPU profesionales: al ocupar 660 GB, puede servirse en dos RTX PRO 6000 más RAM del sistema, lo que habilita prototipos de investigación con un modelo de escala frontera sin acceso a un datacenter completo.
- Evaluación e investigación de cuantización: sirve como referencia para estudiar el impacto de NVFP4 frente a MXFP4 en MoE de gran escala, con metodología de KL divergence reproducible.
- Atención al cliente automatizada en inglés: el modelo puede gestionar conversaciones multi-turno con contexto largo y responder sobre documentación de referencia, aunque la licencia debe revisarse antes de un uso comercial.
- Procesamiento de documentación técnica: dada su baja divergencia sobre referencias de lenguajes y wikis, es apto para resumir y responder preguntas sobre bases de conocimiento técnicas.

## Benchmarks y rendimiento

Datos reportados por el autor de la compilación, comparando con la versión MXFP4 de Amazon. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) completos en la información disponible; solo se ofrecen comparativas de fidelidad y algunos resultados parciales.

| Metrica | Ergo-NVFP4 | Amazon MXFP4 |
|---|---|---|
| KL divergence, 120 páginas fuera de calibración | 0,0137 | 0,0195 |
| Coincidencia de token más probable, 120 páginas | 96,1% | 95,4% |
| KL divergence, código y documentación | 0,0092 | 0,0132 |
| KL divergence, GSM8K con respuestas | 0,119 | 0,192 |
| GSM8K (scorer estricto) | 85,9% | 89,2% |
| MATH-500 (respuesta final) | 2,8 puntos por debajo | referencia |

El autor indica que en cinco benchmarks puntuados por respuesta final no hay diferencia significativa entre ambas compilaciones (p = 0,58 en el conjunto agrupado). El rendimiento medido en su hardware es de unos 40 tokens por segundo con prompt corto y unos 34 con 100.000 tokens de contexto.

## Requisitos de hardware

- VRAM estimada: unos 660 GB de pesos en NVFP4; el autor lo sirve repartido entre dos RTX PRO 6000, cuatro DGX Spark y la RAM del sistema.
- GPU recomendadas: RTX PRO 6000, DGX Spark en clúster; no cabe en una sola GPU de consumo.
- GPU de consumo: no es viable en RTX 4090 ni similares por tamaño; el autor menciona que la imagen oficial con solo el parche ha ejecutado versiones recortadas en una GPU.
- Opciones de despliegue: vLLM con la imagen oficial de Ergo más un parche incluido; el autor usa además su propio código de servicio multi-máquina de expertos, no publicado.
- Latencia y throughput: ~40 tokens/s con prompt corto y ~34 tokens/s con 100.000 tokens de contexto, con decodificación especulativa y el modelo draft de Amazon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-NVFP4 | 1,17 B totales / ~55 B activos | 400.000 | NVFP4 | amazon-ergo-open-weight-license | Hugging Face (comunidad) |
| Amazon Ergo BF16 | 1,17 B totales / ~55 B activos | no disponible | BF16 | amazon-ergo-open-weight-license | Hugging Face (oficial) |
| Amazon Ergo MXFP4 | 1,17 B totales / ~55 B activos | no disponible | MXFP4 | amazon-ergo-open-weight-license | Hugging Face (oficial) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es una compilación no oficial: no está afiliada ni respaldada por Amazon.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Mayor tasa de errores de formato numérico: escribe unidades o símbolos de moneda tras la cifra final con más frecuencia que la versión de Amazon, lo que penaliza en evaluadores de coincidencia exacta (GSM8K estricto 85,9% frente a 89,2%).
- Posible brecha real en MATH-500 (2,8 puntos por debajo), aunque no significativa con 500 preguntas.
- Riesgo de alucinación inherente a un modelo de lenguaje de gran escala; no se documentan mitigaciones específicas en esta compilación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Amazon Ergo Open Weight License: hay que revisar los términos antes de cualquier uso comercial; no es una licencia de código abierto estándar.
- El código de servicio multi-máquina del autor no está publicado, lo que limita la reproducibilidad del despliegue a gran escala.
- El tamaño de 660 GB exige infraestructura considerable; no es desplegable en entornos de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willyb23/Ergo-NVFP4
- Modelo base oficial: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: LICENSE.md en el repositorio del modelo
