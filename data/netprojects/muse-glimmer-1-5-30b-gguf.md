# netprojects/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es el conjunto de cuantizaciones en formato GGUF para llama.cpp del modelo Muse-Glimmer-1.5-30B de Meta, publicado por netprojects. El modelo base tiene 30.000 millones de parámetros (27.854.794.240 según los metadatos del Hub), es denso y está orientado a programación y tareas de agente, con un límite de contexto de 1M tokens y soporte de entrada de imagen y de tool calling. La cuantización permite ejecutar el modelo en equipos de consumo con llama.cpp, algo inviable con los pesos BF16 completos.

El repositorio incluye cuantizaciones desde IQ2_XXS (10,7 GB) hasta Q8_0 (29,6 GB), además de ficheros `mmproj` para la torre de visión. La receta propia LayerFit figura en varias de las cuantizaciones más ajustadas de tamaño, y el autor publica métricas de fidelidad frente al BF16 original (por ejemplo, LayerFit-Q4_K_M alcanza un 98,89 % de fidelidad con un fichero de 16,9 GB). Los ficheros se produjeron entre el 19 y el 24 de diciembre de 2026.

La relevancia práctica es doble: por un lado, Muse-Glimmer-1.5-30B aporta capacidades de programación, agentes y visión con contexto largo; por otro, el conjunto ofrece opciones de compromiso tamaño-calidad medido y probado (fidelidad de token siguiente, divergencia KL y una prueba GSM8K reducida) para decidir qué fichero descargar según la memoria disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer 1.5, según el autor "dense model") |
| Parámetros totales | 27.854.794.240 (30B nominales) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | IQ2_XXS, IQ2_M, IQ3_XXS, Q3_K_XL, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q6_K_XL, Q8_0 (LayerFit en varias de ellas); mmproj en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + ficheros mmproj GGUF para visión |
| Repositorio | netprojects/Muse-Glimmer-1.5-30B-GGUF (258,6 GB en total) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros diseñado por Meta para programación y trabajo de agente, con esfuerzo de razonamiento ajustable y una ventana de 1M tokens. No obtuvo detalles más finos de arquitectura (atención lineal, decodificación especulativa implementada internamente, etc.) en la información disponible.

En cuanto al proceso de cuantización, netprojects parte de los pesos BF16 de Meta y genera los ficheros GGUF con una receta propia llamada LayerFit, que se aplica a las variantes de menor tamaño (IQ2_XXS, IQ2_M, IQ3_XXS, Q3_K_XL, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M). El repositorio etiqueta la cuantización con mecanismos de decodificación especulativa y "dflash", imatrix y layerfit; no hay más detalle sobre qué combina exactamente cada técnica en el proceso de cuantización. Las métricas publicadas comparan cada fichero con el BF16 en llama.cpp (commit `f35cbcac`) sobre texto no utilizado para crear las cuantizaciones: 24 ventanas de 512 tokens de documentos y 9 ventanas de respuestas propias del modelo, con coincidencia de siguiente token y divergencia KL. También se incluye una prueba de 50 preguntas fijas de GSM8K a esfuerzo de razonamiento bajo, decodificación greedy y hasta 700 tokens por respuesta.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con endpoints (`endpoints_compatible`).
- Razonamiento con esfuerzo ajustable (bajo, medio, alto, según el autor).
- Programación y tareas de desarrollo, según el enfoque declarado del modelo base.
- Tool calling / function calling: la model card indica que las llamadas a herramientas funcionan en los ficheros GGUF.
- Capacidades de imagen (image-text-to-text): entrada de imagen mediante los ficheros `mmproj`; las pruebas del autor cubren conteo, formas, gráficos, una factura, código y un pase de embarque (14/14 aciertos en los tres mmproj).
- Contexto de 1M tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Decodificación especulativa y dflash etiquetados en el repositorio (implementación concreta no disponible).
- Multilingüismo: no disponible.

## Casos de uso

- Atención al cliente automatizada: el contexto de 1M tokens permite arrastrar historiales largos y documentación de producto en una misma conversación; el modelo puede gestionar turnos múltiples con llamadas a herramientas para consultar sistemas internos.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión de código, generación de pruebas o ejecución de acciones controladas mediante función.
- Agente de escritorio con visión: con un fichero `mmproj` Q8_0 (2,1 GB) el modelo puede responder preguntas sobre capturas de pantalla, gráficos o facturas; encaja en un Mac de 32 GB con LayerFit-Q4_K_M (16,9 GB) más el mmproj.
- Análisis de documentos extensos en local: el límite de 1M tokens permite cargar contratos, expedientes o libros completos sin trocear, con cuantizaciones Q5_K_M o Q6_K si la memoria lo permite.
- Asistente de programación en una estación de trabajo con GPU de consumo: LayerFit-Q4_K_M (16,9 GB, 98,89 % de fidelidad según QuantMark) cabe en 24 GB de VRAM con contexto reducido o en 32 GB con margen.
- Extracción estructurada y clasificación sobre texto e imágenes: las 50 preguntas GSM8K y las 14 preguntas visuales del autor indican que las cuantizaciones bajas (IQ2_XXS, IQ2_M) mantienen un rendimiento razonable en tareas de respuesta corta, útiles para procesamiento por lotes en equipos de 18 GB.
- Desarrollo de agentes con razonamiento ajustable: en tareas de bajo razonamiento el modelo reduce tokens de salida, útil en entornos con presupuesto de latencia; en tareas complejas se puede elevar el esfuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completos, etc.) en la información disponible. El autor sí publica métricas de fidelidad de las cuantizaciones frente al BF16 y una prueba reducida de matemáticas:

| Fichero | Tamaño | Mac recomendado | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | Matemáticas (de 50) |
|---|---|---|---|---|---|---|---|
| LayerFit-IQ2_XXS | 10,7 GB | 18 GB | 90,1 % | 88,3 % | 0,1340 | 0,1002 | 47 |
| LayerFit-IQ2_M | 12,3 GB | 18 GB | 91,5 % | 90,0 % | 0,0977 | 0,0709 | 48 |
| LayerFit-IQ3_XXS | 13,1 GB | 24 GB (más margen) | 92,2 % | 92,0 % | 0,0704 | 0,0453 | 48 |
| LayerFit-Q3_K_XL | 14,1 GB | 24 GB | 92,7 % | 92,3 % | 0,0579 | 0,0387 | 48 |
| LayerFit-IQ4_XS (recomendado) | 15,7 GB | 32 GB | 94,1 % | 94,8 % | 0,0397 | 0,0204 | 47 |
| LayerFit-Q4_K_M | 16,9 GB | 32 GB | 94,5 % | 94,8 % | 0,0383 | 0,0184 | 48 |
| LayerFit-Q5_K_M | 18,5 GB | 36 GB | 96,0 % | 97,0 % | 0,0186 | 0,0070 | 48 |
| Q6_K | 22,9 GB | 48 GB | 98,0 % | 98,2 % | 0,0088 | 0,0021 | 47 |
| Q6_K_XL | 23,5 GB | 48 GB | 98,0 % | 98,5 % | 0,0071 | 0,0017 | 47 |
| Q8_0 | 29,6 GB | 64 GB o más | 98,8 % | 99,4 % | 0,0003 | 0,0003 | 48 |

Fichero adicional (se mantiene disponible; el autor recomienda IQ4_XS para nuevas descargas):

| Fichero | Tamaño | Mac recomendado | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | Matemáticas (de 50) |
|---|---|---|---|---|---|---|---|
| LayerFit-Q4_K_XL | 15,7 GB | 32 GB | 93,6 % | 94,3 % | 0,0427 | 0,0223 | 48 |

Cuantizaciones de visión (mmproj):

| Fichero | Tamaño | Preguntas de imagen acertadas |
|---|---|---|
| mmproj-BF16 | 3,9 GB | 14/14 |
| mmproj-Q8_0 (recomendado) | 2,1 GB | 14/14 |
| mmproj-Q4_K_M | 1,3 GB | 14/14 |

Notas del autor: la prueba GSM8K es pequeña y diferencias de uno o dos aciertos no son significativas; el texto de respuestas propias es corto, por lo que las diferencias pequeñas en KL no son muy fiables. QuantMark puntúa, de forma independiente, LayerFit-Q4_K_M con un 98,89 % de fidelidad (mejor GGUF de la clase de 16 GB) y Q8_0 con un 99,93 %.

## Requisitos de hardware

- VRAM estimada: entre 10,7 GB (IQ2_XXS) y 29,6 GB (Q8_0) para los pesos; hay que sumar la memoria para la caché KV y, si se usa visión, 1,3–3,9 GB del mmproj.
- GPU recomendadas: para ficheros de 10–13 GB, GPU con 16–24 GB (RTX 4080/4090, A10); para Q4 (16–17 GB) o IQ4_XS en 24 GB de VRAM hay que reducir el contexto; Q5_K_M y Q6_K encajan en 24–48 GB; Q8_0 requiere 64 GB o más (A100 80 GB, H100).
- Cabe en GPU de consumo: sí. LayerFit-Q4_K_M (16,9 GB) e IQ4_XS (15,7 GB) caben en la RTX 4090 (24 GB) con contexto moderado; ficheros IQ2/IQ3 caben en GPU de 16 GB. En Mac (memoria unificada) el autor indica desde 18 GB para IQ2, 32 GB para Q4 y 64 GB o más para Q8_0.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con endpoints (etiqueta `endpoints_compatible`), Ollama y otros clientes basados en GGUF. La compatibilidad con vLLM o TGI no está indicada en el repositorio (GGUF no es el formato nativo de vLLM).
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de la misma categoría en la información disponible. Dentro del propio repositorio, las variantes cuantizadas se comparan entre sí frente al BF16 original (tablas anteriores), lo que permite elegir el fichero según memoria disponible.

## Limitaciones y advertencias

- Las métricas de fidelidad del autor se basan en ventanas de 512 tokens y en 50 preguntas de GSM8K; son pruebas pequeñas y no sustituyen una evaluación completa del modelo cuantizado.
- El autor advierte que las diferencias pequeñas en KL sobre respuestas propias no son significativas debido a la brevedad del texto.
- IQ2_XXS (10,7 GB) pierde alrededor de un 12 % de coincidencia de siguiente token en documentos respecto al BF16; no es recomendable para tareas sensibles a la precisión.
- El modelo base es denso de 30B: incluso en cuantizaciones bajas el requisito de memoria es considerable y la latencia puede ser alta en GPU de consumo con contexto largo.
- No se especifican los idiomas soportados; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0 en el repositorio de cuantizaciones; conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial en producción.
- Los ficheros de visión requieren descargar un mmproj adicional; sin él, las funciones de imagen no están disponibles.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos no documentados en la model card proporcionada.
- La carpeta completa ocupa 258,6 GB; el usuario debe descargar solo el fichero y, en su caso, el mmproj que necesite.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Rama de ficheros antiguos: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF/tree/older-files
- Web del autor: https://netprojects.com
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Pruebas QuantMark: https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
- Propuesta para el Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/discussions/29
- Local LLM Leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
