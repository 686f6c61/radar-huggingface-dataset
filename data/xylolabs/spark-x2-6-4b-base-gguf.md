# Xylolabs/Spark-X2.6-4B-Base-GGUF

## Resumen

Spark-X2.6-4B-Base-GGUF es la colección de cuantizaciones GGUF calibradas con imatrix del modelo base XHToken/Spark-X2.6-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo original tiene 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y está pensado para generación de texto en formato conversacional, según los metadatos del repositorio.

La relevancia de esta publicación radica en que ofrece versiones cuantizadas desde Q2_K (1,79 GB) hasta Q8_0 (4,38 GB), lo que permite desplegar el modelo en GPUs de consumo y en Apple Silicon con contextos de hasta 32K tokens. El repositorio incluye métricas de fidelidad (divergencia KL y acuerdo top-1) frente a la referencia BF16 en WikiText-2 y prosa reservada, lo que facilita elegir el nivel de cuantización según el compromiso entre tamaño y precisión.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. No se dispone de información sobre la arquitectura interna del modelo base, los datos de entrenamiento ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.112.079.360 (~4,1B) |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | hasta 32K tokens (según la model card, con Q8_0) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base XHToken/Spark-X2.6-4B-Base en la documentación disponible: no consta si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas de atención o dimensión oculta. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica concreta sobre el proceso de cuantización es que las versiones GGUF están calibradas con imatrix (importance matrix), una técnica que pondera los errores de cuantización según la importancia de cada peso estimada a partir de un corpus de calibración. La model card reporta métricas de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite evaluar la degradación introducida por cada nivel de cuantización.

## Capacidades

- Generación de texto en formato conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Ejecución mediante llama.cpp, con soporte para cuantizaciones desde Q2_K hasta Q8_0.
- Contexto de hasta 32K tokens según la model card (con Q8_0 en hardware de 24 GB o Apple Silicon).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se especifican capacidades multilingües; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Inferencia local en GPU de consumo: las versiones Q4_K_M (2,60 GB) y Q5_K_M (2,98 GB) caben en GPUs de 8-12 GB de VRAM y permiten ejecutar el modelo en equipos de escritorio con llama.cpp, manteniendo un acuerdo top-1 superior al 91% y 94% respectivamente frente a BF16.
- Despliegue en Apple Silicon: la model card indica que el modelo cabe en Macs con Apple Silicon hasta 32K de contexto usando Q8_0, lo que lo hace adecuado para asistentes locales en portátiles y equipos de sobremesa.
- Generación de texto conversacional en aplicaciones embebidas: el formato GGUF y el tamaño reducido de las cuantizaciones Q2_K (1,79 GB) y Q3_K_M (2,17 GB) permiten integrar el modelo en aplicaciones de escritorio o dispositivos con recursos limitados, aceptando una mayor divergencia KL (0,34 y 0,087 respectivamente).
- Prototipado y evaluación de pipelines de generación de texto: al ser un modelo base cuantizado con métricas de fidelidad publicadas, resulta útil para comparar el impacto de la cuantización en tareas downstream antes de comprometerse con un despliegue en producción.
- Servicio de generación de texto con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que el modelo puede servirse a través de infraestructura de endpoints del Hub, adecuado para pruebas de integración con APIs de texto.
- Investigación sobre cuantización: el repositorio publica tablas comparativas de KL y acuerdo top-1 por nivel de cuantización, lo que lo convierte en un caso de estudio para evaluar técnicas de calibración con imatrix en modelos de ~4B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 0,342462 | 73,60% | 0,327963 | 72,89% |
| Q3_K_M | 2,17 GB | 0,086883 | 86,20% | 0,073539 | 86,87% |
| IQ4_XS | 2,38 GB | 0,039405 | 90,56% | 0,031179 | 91,35% |
| Q4_K_S | 2,43 GB | 0,037025 | 90,67% | 0,031269 | 91,32% |
| Q4_K_M | 2,60 GB | 0,032443 | 91,21% | 0,026768 | 92,02% |
| Q5_K_M | 2,98 GB | 0,010625 | 94,84% | 0,007802 | 95,36% |
| Q6_K | 3,38 GB | 0,005166 | 96,63% | 0,002594 | 97,25% |
| Q8_0 | 4,38 GB | 0,001883 | 98,44% | 0,000674 | 98,93% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,79 GB (Q2_K) y 4,38 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV para el contexto, que a 32K tokens puede requerir varios GB adicionales.
- GPU recomendadas: la model card indica que el modelo cabe en GPUs de 24 GB o más y en Apple Silicon Macs hasta 32K de contexto con Q8_0. Las cuantizaciones Q4_K_M y Q5_K_M son adecuadas para GPUs de consumo de 8-12 GB.
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M en GPUs de 8-12 GB (por ejemplo, RTX 3060, RTX 4070); Q8_0 requiere más margen para el contexto.
- Opciones de despliegue: llama.cpp (comando documentado: `llama-cli -hf Xylolabs/Spark-X2.6-4B-Base-GGUF:Q4_K_M`); también compatible con endpoints del Hub según los metadatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría (modelos de ~4B parámetros en GGUF). Los datos disponibles se limitan a las métricas de fidelidad de cuantización de este repositorio.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni sobre la composición de sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la documentación disponible; al tratarse de un modelo base (no instruido explícitamente, aunque etiquetado como conversacional), el comportamiento en tareas de razonamiento o hechos verificables no está garantizado.
- Limitaciones de contexto: el contexto máximo documentado es de 32K tokens con Q8_0 en hardware de 24 GB; en cuantizaciones menores o hardware más limitado el contexto efectivo puede reducirse.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento adecuado fuera del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_M presentan una divergencia KL notablemente mayor (0,34 y 0,087) y un acuerdo top-1 inferior al 87%, lo que puede degradar la calidad en tareas sensibles; se recomienda Q4_K_M o superior para producción.
- El repositorio ocupa 39,0 GB en total al contener todas las cuantizaciones; la descarga selectiva de un único archivo es posible con llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
