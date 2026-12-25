# Zapdev-Labs/Auren-Flash-GGUF

## Resumen

Auren-Flash-GGUF es la colección de cuantizaciones GGUF de ocho precisiones distintas del modelo Auren-Flash (checkpoint Step 208 en BF16), publicada por Zapdev-Labs. El modelo base es multimodal (texto e imagen) y está orientado a tareas de seguridad defensiva, triaje de incidentes y edición de código. Esta publicación contiene únicamente los pesos cuantizados para llama.cpp, junto con un proyector de visión BF16 sin modificar.

El modelo base cuenta con 27.854.794.240 parámetros según los metadatos del Hub y un tamaño de repositorio de 188,9 GB. La colección ofrece ocho formatos de cuantización que van de 10,69 GB (Q2_K) a 29,61 GB (Q8_0) para los pesos de texto, más un proyector de visión de 3,85 GB.

Su relevancia inmediata radica en que permite ejecutar un modelo de casi 28.000 millones de parámetros en hardware de consumo con llama.cpp: Q4_K_M ocupa 16,94 GB y mantiene una coincidencia del 94,45% en el siguiente token respecto al BF16 de referencia, mientras que Q8_0 alcanza el 98,76% con 29,61 GB en disco. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto-imagen, cuantizado para llama.cpp) |
| Parámetros totales | 27.854.794.240 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión mmproj BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (tipo de transformer, capas, mecanismo de atención ni estrategia de entrenamiento). Se sabe que es un modelo multimodal con proyector de visión, ya que el repositorio incluye un archivo `mmproj-Auren-Flash-BF16.gguf` de 3,85 GB que se carga aparte para el procesamiento de imágenes. La cuantización se realizó directamente desde los mismos pesos de texto del modelo BF16, con el proyector de visión sin modificar en BF16, y se etiqueta con `imatrix`, lo que indica el uso de una matriz de importancia para calibrar las cuantizaciones.

El autor publica métricas internas de degradación por cuantización sobre un conjunto de 32 ventanas de 512 tokens de WikiText-2 (8.160 predicciones de siguiente token). El BF16 de referencia obtiene una perplejidad de 6,1627. Q8_0 sube solo un 0,03% (6,1644) y mantiene el 98,76% de coincidencia en el token predicho; Q4_K_M sube un 0,97% (6,2228) con 94,45% de coincidencia; Q2_K llega a +15,18% (7,0983) con 82,59%. También se documenta una evaluación por tareas (92 casos de desarrollo, 4.759 tokens de respuesta) en las categorías de defensa, codificación, triaje y general.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes (pipeline `image-text-to-text`), mediante el proyector de visión BF16.
- Seguridad defensiva: respuesta a preguntas sobre defensas web, sistemas operativos, remediación de CVE, codificación segura y cloud/acceso.
- Triaje de incidentes: el autor evalúa esta capacidad con un panel de 14 preguntas (13/14 en Q8_0, Q6_K y Q4_K_M; 14/14 en IQ3_XXS).
- Edición de código y práctica de Python: evaluadas mediante una métrica de pérdida sobre casos de código.
- Capacidad general de razonamiento y pregunta-respuesta: panel de 36 preguntas (31/36 con Q4_K_M).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Triaje de alertas de seguridad en SOC: el modelo responde preguntas de clasificación y guía sobre incidentes (el panel de triaje obtiene 13/14 con Q4_K_M), por lo que puede integrarse en flujos de primera línea para clasificar alertas antes de escalar a analistas humanos.
- Revisión de código enfocada en seguridad: el modelo muestra buena puntuación en los casos de codificación segura del panel (20/20 en la primera pasada), lo que lo hace útil en pipelines de revisión estática o pre-commit para señalar patrones inseguros.
- Remediación de CVE: en el panel de 100 preguntas defensivas obtiene 20/20 en la categoría de remediación de CVE (18/20 en ambos órdenes), por lo que puede usarse como asistente para proponer pasos de mitigación a partir de descripciones de vulnerabilidades.
- Edición de código asistida en local: con Q4_K_M (16,94 GB) cabe en GPUs de consumo y soporta edición de código evaluada en la métrica de coding loss; útil para asistentes de programación que requieren privacidad y ejecución sin API externa.
- Asistente de documentación técnica multiformato: al aceptar entrada de imagen, puede analizar capturas de configuración o diagramas de red y producir explicaciones o guías en texto, apoyándose en la ventana de contexto del modelo base.
- Despliegue en entornos air-gapped: al estar cuantizado en GGUF y funcionar con llama.cpp, puede ejecutarse en máquinas sin acceso a internet, lo que encaja con entornos de seguridad que no pueden enviar datos a APIs externas.
- Formación y concienciación en seguridad: la disponibilidad de formatos pequeños (IQ3_XXS de 11,14 GB, Q2_K de 10,69 GB) permite ejecutar el modelo en portátiles con GPU modestas para generar cuestionarios y material formativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). La model card sí aporta métricas internas de cuantización:

| Formato | Tamaño | Perplejidad | vs. BF16 | Coincidencia top-token | Pérdida defensa | Pérdida código | Triaje /14 | General /36 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | no disponible | 6,1627 | — | — | 1,58054 | 0,51134 | 13 | 30 |
| Q8_0 | 29,61 GB | 6,1644 | +0,03% | 98,76% | 1,58030 | 0,51383 | 13 | 30 |
| Q6_K | 22,87 GB | 6,1790 | +0,27% | 97,21% | 1,58016 | 0,50664 | 13 | 30 |
| Q5_K_M | 19,81 GB | 6,1845 | +0,35% | 96,13% | 1,59243 | 0,50545 | 12 | 30 |
| Q4_K_M | 16,94 GB | 6,2228 | +0,97% | 94,45% | 1,58494 | 0,48887 | 13 | 31 |
| IQ4_XS | 15,22 GB | 6,2849 | +1,98% | 93,66% | 1,60665 | 0,51343 | 10 | 29 |
| Q3_K_M | 13,68 GB | 6,6350 | +7,66% | 89,30% | 1,63530 | 0,51619 | 12 | 27 |
| IQ3_XXS | 11,14 GB | 6,6293 | +7,57% | 87,32% | 1,66631 | 0,53312 | 14 | 28 |
| Q2_K | 10,69 GB | 7,0983 | +15,18% | 82,59% | 1,79264 | 0,57993 | 5 | 27 |

Panel defensivo de 100 preguntas (Q4_K_M): 99/100 en primera pasada y 95/100 cuando se exige acierto en ambos órdenes de opciones. Por dominio: defensas web 20/20, sistemas operativos 19/20 (17/20 ambos órdenes), remediación CVE 20/20 (18/20), codificación segura 20/20, cloud y acceso 20/20.

## Requisitos de hardware

- VRAM para inferencia (texto): desde unos 9-10 GB efectivos con Q2_K hasta unos 28 GB con Q8_0, añadiendo memoria extra para la caché de contexto y el runtime. Para entrada de imagen hay que sumar el proyector de visión de 3,85 GB.
- GB recomendados: para Q8_0 (29,61 GB) se necesita hardware con 32 GB de VRAM o más; para Q4_K_M (16,94 GB) basta una GPU de 24 GB (A10, L4 ampliado, RTX 3090/4090 con 24 GB) o hardware Apple con memoria unificada ≥24 GB.
- CPUs y GPU de consumo: Q2_K (~10,7 GB) y IQ3_XXS (~11,1 GB) caben en GPUs de 12 GB como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4080 16 GB; Q4_K_M y Q5_K_M requieren 16-20 GB, compatibles con RTX 4080 16 GB, RTX 4090 24 GB o Apple M3/M4 con 24-32 GB.
- Opciones de despliegue: llama.cpp (librería oficial del repositorio); Ollama puede cargar archivos GGUF compatibles aunque no está documentada su compatibilidad específica con este modelo; vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput: no se han publicado datos de latencia ni de tokens por segundo.
- El autor realizó la evaluación de tareas en CPU, lo que indica que el modelo puede ejecutarse también sin GPU, aunque sin datos de rendimiento.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables de Zapdev-Labs u otros autores de tamaño y capacidades similares. No disponible.

## Limitaciones y advertencias

- Solo inglés: el modelo declara soporte únicamente para el idioma inglés; no está disponible evidencia de capacidades en castellano u otros idiomas.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación fuera de los paneles internos del autor; el autor advierte explícitamente que los resultados del panel no pueden establecerse como rendimiento en respuesta real a incidentes.
- Los casos de evaluación (92 casos de desarrollo y 100 preguntas del panel defensivo) informaron el desarrollo del modelo, por lo que las diferencias observadas pueden no persistir en tareas nuevas.
- Paneles pequeños: cada dominio del panel defensivo tiene solo 20 preguntas, lo que limita la significancia estadística.
- La variabilidad entre órdenes de opciones es notable en algunos dominios (por ejemplo, sistemas operativos pasa de 19/20 a 17/20 en ambos órdenes; remediación CVE de 20/20 a 18/20), lo que sugiere fragilidad en respuestas de opción múltiple.
- Las cuantizaciones de baja precisión degradan notablemente el rendimiento: Q2_K cae a 5/14 en triaje y a 82,59% de coincidencia con BF16; Q3_K_M y IQ3_XXS tienen pérdida de defensa un 3-5% mayor que Q8_0.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el título de la licencia y el archivo LICENSE se heredan del modelo base.
- No se han documentado sesgos del modelo ni limitaciones de contexto específicas (longitud de contexto no disponible), por lo que hay que validar su comportamiento en producción.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Zapdev-Labs/Auren-Flash-GGUF
- Modelo base BF16: https://huggingface.co/Zapdev-Labs/Auren-Flash
- Proyector de visión BF16 (mmproj): https://huggingface.co/Zapdev-Labs/Auren-Flash-GGUF/resolve/main/mmproj-Auren-Flash-BF16.gguf
- Release record con todas las puntuaciones: evidence/release.json (en el repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
