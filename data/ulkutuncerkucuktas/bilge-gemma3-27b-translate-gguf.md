# UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-GGUF

## Resumen

Bilge-gemma3-27b-translate-GGUF es una conversión no oficial a formato GGUF del modelo Bilge-gemma3-27B-translate, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del Consejo de Investigación Científica y Tecnológica de Turquía). La cuantización la firma el usuario independiente UlkuTuncerKucuktas y su propósito es facilitar la ejecución del modelo en hardware de consumo mediante llama.cpp, algo imposible con los pesos originales en transformers, que ocupan 54,86 GB.

El modelo es un transformer denso de 27.009.346.304 parámetros (aproximadamente 27 mil millones), construido sobre la familia Gemma 3 de Google y especializado en traducción entre turco e inglés. Su tarea principal es la traducción de segmentos de texto, con especial atención a la preservación de nombres propios y entidades, un problema clásico en la traducción automática neural hacia turco.

Es relevante ahora porque ofrece, por primera vez en formato GGUF, un modelo de traducción de gran tamaño y calidad para el par turco-inglés, con una batería de cuantizaciones que van desde Q8_0 hasta Q2_K, permitiendo elegir el equilibrio entre fidelidad y requisitos de memoria. El repositorio incluye métricas de rendimiento y de calidad (M-ETA) medidas sobre una GPU H200, lo que facilita la planificación del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 3) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | gemma (Gemma Terms of Use + TÜBİTAK Bilge Additional Terms) |
| Formato de pesos | GGUF (original en safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo base es Bilge-gemma3-27B-translate, construido sobre Gemma 3 con 27 mil millones de parámetros. Se trata, por tanto, de un transformer denso de la familia Gemma 3, adaptado por TÜBİTAK BİLGEM para la tarea de traducción turco-inglés. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable de esta ficha es la cuantización: el autor publica seis variantes GGUF con métricas de calidad (M-ETA), memoria y velocidad medidas sobre una GPU H200 con 512 tokens de entrada y 128 de salida. La M-ETA se define como la proporción de 1.375 frases en inglés cuya traducción al turco conserva un nombre aceptado de la entidad mencionada, lo que convierte la fidelidad de entidades nombradas en el eje central de la evaluación.

## Capacidades

- Traducción automática entre inglés y turco, con énfasis en la preservación de nombres propios y entidades.
- Generación de texto conversacional en formato chat (etiquetas de rol system/user/assistant).
- Formato compatible con endpoints y con llama.cpp mediante `create_chat_completion`.
- Ejecución local en GPU y CPU gracias al formato GGUF.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidad multilingüe limitada a turco e inglés según los tags del repositorio.

## Casos de uso

- Traducción de documentación técnica y manuales del inglés al turco: el modelo puede procesar segmentos completos y mantener la coherencia terminológica, adecuado por su tamaño de 27B y su especialización en el par de idiomas.
- Localización de interfaces y textos de producto: la métrica M-ETA indica que el modelo conserva nombres de entidades, algo crítico en menús, marcas y nombres de funciones que no deben traducirse.
- Traducción de artículos periodísticos y notas de prensa: el énfasis en entidades nombradas reduce errores en nombres de personas, organizaciones y lugares, un fallo frecuente en traductores genéricos.
- Preprocesado de corpus para investigación en PLN: permite generar traducciones de referencia o aumentar datasets turco-inglés con un modelo local y sin dependencia de APIs externas.
- Atención al cliente bilingüe: con el formato chat y la cuantización Q4_K_M (16,55 GB) puede desplegarse en una GPU de 24 GB para traducir consultas de usuarios entre turco e inglés en tiempo real.
- Traducción en entornos con requisitos de soberanía de datos: al ejecutarse en local con llama.cpp, permite procesar textos sensibles sin enviarlos a servicios en la nube, algo relevante para administraciones públicas y empresas turcas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas por variante, lo que permite a un equipo medir el impacto de la cuantización en la calidad de traducción antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible. El autor sí publica métricas propias de calidad (M-ETA) y de rendimiento por cuantización sobre una H200:

| Fichero | Tamano (GB) | M-ETA | Memoria GPU (GB) | Tokens/s prompt | Tokens/s generados |
|---|---|---|---|---|---|
| original, transformers | 54,86 | 43,42 | 56,32 | 6542 | 15 |
| Q8_0 | 28,71 | 43,42 | 34,26 | 2898 | 70 |
| Q6_K | 22,17 | 42,98 | 27,72 | 2303 | 77 |
| Q5_K_M | 19,27 | 43,27 | 24,83 | 2458 | 79 |
| Q4_K_M | 16,55 | 43,27 | 22,10 | 2428 | 83 |
| Q3_K_M | 13,44 | 41,24 | 18,99 | 2207 | 85 |
| Q2_K | 10,50 | 29,31 | 16,06 | 1861 | 96 |

Las mediciones corresponden a 512 tokens de entrada y 128 de salida. Destaca que Q4_K_M y Q5_K_M igualan o superan ligeramente la M-ETA del modelo original (43,27 frente a 43,42, diferencia dentro del margen de la métrica), mientras que Q2_K degrada la calidad de forma severa (29,31).

## Requisitos de hardware

- VRAM estimada según la tabla del autor: 56,32 GB para el original en transformers, 34,26 GB para Q8_0, 27,72 GB para Q6_K, 24,83 GB para Q5_K_M, 22,10 GB para Q4_K_M, 18,99 GB para Q3_K_M y 16,06 GB para Q2_K.
- GPU recomendadas: H200 (medición de referencia), A100 80 GB o H100 para el original y Q8_0; A100 40 GB o L40S para Q6_K y Q5_K_M.
- En GPU de consumo: Q4_K_M (22,10 GB) encaja en una RTX 4090 de 24 GB; Q3_K_M y Q2_K caben en tarjetas de 20 GB o menos, con la penalización de calidad indicada.
- Opciones de despliegue: llama.cpp (probado por el autor), llama-cpp-python, y cualquier runtime compatible con GGUF; el original requiere transformers.
- Throughput medido en H200: entre 70 y 96 tokens generados por segundo según cuantización, frente a 15 tokens/s del original en transformers; el prompt processing oscila entre 1.861 y 2.898 tokens/s en GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-GGUF | 27,0B | no disponible | tr, en | gemma + terminos Bilge | GGUF |
| Bilge-gemma3-27B-translate (original) | 27,0B | no disponible | tr, en | gemma + terminos Bilge | safetensors |
| Modelos de traduccion genericos de 7B-13B | 7B-13B | variable | multilingue | variable | safetensors, GGUF |

No se dispone en la información proporcionada de resultados comparativos con otros modelos de traducción turco-inglés, por lo que la comparación cuantitativa de calidad frente a alternativas queda como no disponible.

## Limitaciones y advertencias

- La cuantización Q2_K degrada la fidelidad de entidades de forma acusada (M-ETA 29,31 frente a 43,42 del original); no se recomienda para producción.
- El modelo solo cubre turco e inglés; no se documenta soporte para otras lenguas.
- No se especifica la longitud de contexto, lo que impide planificar tareas de traducción de documentos largos sin pruebas previas.
- Riesgo de alucinación inherente a los modelos generativos: puede introducir contenido no presente en el segmento original, especialmente en textos ambiguos.
- Sesgos: no se documentan evaluaciones de sesgo demográfico, político o cultural para este modelo.
- Licencia restrictiva: se aplican los Gemma Terms of Use, la Gemma Prohibited Use Policy y los TÜBİTAK Bilge Additional Terms; el uso comercial está sujeto a esas condiciones y debe revisarse antes de desplegar.
- Esta conversión GGUF es no oficial y no cuenta con el respaldo de TÜBİTAK BİLGEM; la calidad de la cuantización no está validada por el autor original.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UlkuTuncerKucuktas/Bilge-gemma3-27b-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Ficheros de licencia en el repositorio: LICENSE, prohibited_use_policy.md, BILGE_ADDITIONAL_TERMS.txt
