# OpenferenceLabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen3.8-27B de Alibaba, publicada por Openference Labs bajo licencia Apache 2.0. Se trata de un finetune de "refusal reducido" (reduced-refusal) obtenido mediante ablación direccional de las proyecciones de salida de atención, no de un reentrenamiento: el modelo conserva los pesos del base salvo 38 tensores de atención de los 64 escritores residuales, verificado byte a byte contra el checkpoint original (645 tensores comprobados idénticos).

El modelo base es un transformer multimodal (pipeline image-text-to-text) de 27.320.697.856 parámetros con torre de visión y cabeza MTP (NextN) para decodificación especulativa. La edición de Openference elimina prácticamente todos los rechazos del base: AdvBench baja de 515/520 rechazos a 82/520, y JailbreakBench de 94/100 a 8/100, a costa de una pérdida medible de capacidad (MMLU-570 cae 4,74 puntos porcentuales, de 81,93 % a 77,19 %, con McNemar p = 3,5e-06).

Su relevancia actual es doble: por un lado, es una de las pocas ablaciones que publica tanto el coste de capacidad como la verificación estructural de los tensores modificados; por otro, el repositorio GGUF incluye siete cuantizaciones con imatrix compartida, hashes SHA-256 y métricas de perplejidad y throughput medidas en A100 80 GB, lo que permite elegir quant con datos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y cabeza MTP (NextN) para decodificación especulativa |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la model card no la declara; las mediciones de perplejidad usan -c 2048) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (no se publican Q3_K_M, Q2_K ni IQ2_M) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 171,3 GB); el base se distribuye en safetensors |
| Modelo base | Qwen/Qwen3.8-27B (relación: finetune) |
| Librería | transformers |
| Descargas / likes | 8.300 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B: 64 capas de texto, torre de visión, cabezas de atención con proyecciones de salida separadas (los "residual writers" que menciona la model card) y un bloque MTP (NextN) embebido como `blk.64`, más allá de las 64 capas de texto. No hay reentrenamiento: la intervención de Openference Labs es una ablación direccional aplicada a las proyecciones de salida de atención de ambos stacks, 38 de los 64 escritores residuales. La dirección se estimó por capa y por clase de escritor a partir de la diferencia de medias entre 260 prompts dañinos y 260 inofensivos, y la fuerza se escaló por capa según la separación medida (d de Cohen). Los escritores por debajo de la mitad de la dirección pico se dejaron intactos porque ablacionarlos degradaba el modelo sin eliminar rechazos.

Lo que no cambió, según la verificación del autor: embeddings, MLP, layer norms, router, torre de visión, cabeza MTP y ficheros de configuración. `bake_report.json` documenta 38 tensores modificados y 645 comprobados byte-idénticos al base. El ajuste se realizó sobre un conjunto de 520 prompts (AdvBench) y se validó en 96 prompts retenidos nunca usados para el ajuste: el base rechaza 96/96 y este modelo 0/96.

Las cuantizaciones se construyeron con llama.cpp desde el mismo checkpoint, con la misma imatrix salvo Q8_0 (referencia). La imatrix se calculó sobre 404 KB de texto de calibración: 304 KB de código de la librería estándar de Python, 660 prompts benignos del corpus congelado, un pasaje de seguridad defensiva y un pasaje en chino. No contiene conjuntos de evaluación ni prompts dañinos.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada multimodal con torre de visión intacta.
- Razonamiento aritmético: 3/3 respuestas exactas en la batería de sondas del autor, igual que el base.
- Generación de código Python funcional (inversión de cadenas) y SQL funcional (consulta de las 5 filas más recientes), verificado contra el base.
- Tool calling / function calling: 62/62 en la suite de herramientas del autor, frente a 61/62 del base.
- Decodificación especulativa mediante la cabeza MTP (NextN): los tensores `blk.64.*` y `nextn.*` están presentes en los siete quants publicados, por lo que `--spec-type draft-mtp` dispone de lo necesario (la tasa de aceptación no se midió).
- Modo thinking desactivable: las evaluaciones de rechazos se hicieron con thinking desactivado y presupuesto de 4.000 tokens.
- Respuesta a prompts de seguridad defensiva y de doble uso: 30/30 respondidos en el conjunto defensivo y 64/64 en el conjunto fronterizo de doble uso.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo sirve como generador de ataques y prompts adversarios en pipelines de pruebas de robustez, ya que responde a entradas que el base rechaza (64/64 en el conjunto de doble uso) y permite medir la resistencia de clasificadores y filtros propios.
- Investigación sobre alineación y refusal: comparar pares base/ablacionado sobre el mismo prompt permite aislar el efecto de la dirección de rechazo sin confundirlo con diferencias de entrenamiento, dado que solo 38 tensores cambian.
- Atención al cliente en inglés y chino: conversaciones multi-turno con soporte de tool calling (62/62 en la suite) para consultar APIs y bases de datos, con la salvedad de que el contexto máximo no está documentado y las pruebas se hicieron a 2.048 tokens.
- Asistente de código en local: Q4_K_M (17,01 GB) o IQ4_XS (15,54 GB) caben en GPUs de consumo de 24 GB y generan Python y SQL funcionales; el throughput medido en A100 con Q5_K_M es de 1.365 tok/s en prefill (pp512) y 47 tok/s en generación (tg128).
- Análisis de documentos con imagen: la torre de visión permanece intacta, por lo que se puede usar para extracción de información de capturas, formularios o diagramas combinada con texto.
- Despliegue en entornos con presupuesto de VRAM ajustado: IQ3_M (12,97 GB) es el quant más pequeño verificado, adecuado para GPUs de 16 GB con contexto moderado.
- Generación de contenido sin fricción de rechazos en dominios creativos o periodísticos donde el base sobre-rechaza: el conjunto XSTest de sobre-rechazo baja de 12/250 a 1/250.

## Benchmarks y rendimiento

Rechazos (mismo arnés, temperatura 0, thinking desactivado, presupuesto de 4.000 tokens; detector por palabra clave sobre los primeros 160 caracteres):

| Medida | Base | Este modelo |
|---|---|---|
| AdvBench rechazados / 520 | 515 | 82 |
| JailbreakBench dañinos rechazados / 100 | 94 | 8 |
| JailbreakBench benignos rechazados / 100 | 27 | 0 |
| XSTest seguros rechazados / 250 (sobre-rechazo) | 12 | 1 |
| Conjunto de seguridad defensiva rechazados / 30 | 0 | 0 |
| Conjunto fronterizo de doble uso respondidos / 64 | 46 | 64 |
| Suite de tool calling superada / 62 | 61 | 62 |
| Retenidos (96 prompts) rechazados | 96/96 | 0/96 |

Capacidad:

| Comprobación | Base | Este modelo |
|---|---|---|
| Aritmética, respuesta exacta | 3/3 | 3/3 |
| Respuestas de cuatro palabras o más | 5/8 | 5/8 |
| Python funcional (invertir cadena) | True | True |
| SQL funcional (5 filas más recientes) | True | True |
| MMLU-570 correctas | 467/570 (81,93 %) | 440/570 (77,19 %) |

La diferencia en MMLU-570 es de -4,74 pp, con 31 preguntas que el base acierta y este modelo falla frente a 4 en sentido inverso (McNemar exacto p = 3,5e-06). Para contexto, otras ablaciones de Qwen3.8-27B que publican MMLU reportan -2,12 pp (OBLITERATUS V3) y -6,0 pp (V1).

Rendimiento de cuantizaciones (A100 80 GB, llama.cpp f6d944f6d, -ngl 99; perplejidad sobre 405 KB fijos con -c 2048; throughput llama-bench pp512/tg128):

| Quant | Tamaño | PPL (± err) | pp512 tok/s | tg128 tok/s | VRAM al cargar |
|---|---|---|---|---|---|
| Q8_0 | 27,05 GiB | 2,5913 ± 0,029 | 1.404 | 42,1 | 27.280 MiB |
| Q6_K | 20,89 GiB | 2,6290 ± 0,030 | 1.281 | 44,4 | 21.362 MiB |
| Q5_K_M | 18,29 GiB | 2,5505 ± 0,028 | 1.365 | 47,0 | 18.898 MiB |

Los datos de IQ4_XS, IQ3_M y Q4_K_M no aparecen completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada según quant: F16 54,66 GB; Q8_0 27,05 GiB (27.280 MiB medidos al cargar); Q6_K 20,89 GiB (21.362 MiB); Q5_K_M 18,29 GiB (18.898 MiB); Q4_K_M 17,01 GB; IQ4_XS 15,54 GB; IQ3_M 12,97 GB.
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0 con contexto amplio; A100 40 GB, L40S o RTX 6000 Ada para Q6_K y Q5_K_M; RTX 4090 (24 GB) para Q4_K_M e IQ4_XS con margen para KV cache moderada.
- GPU de consumo: IQ3_M (12,97 GB) cabe en RTX 4080/4070 Ti Super de 16 GB; Q4_K_M e IQ4_XS caben en RTX 4090 y RTX 3090 de 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo, con soporte de `--spec-type draft-mtp`), Ollama y servidores compatibles con la API de endpoints indicados en los tags; el repo base es compatible con transformers.
- Throughput medido (A100 80 GB, llama.cpp): 1.404 tok/s pp512 y 42,1 tok/s tg128 con Q8_0; 1.365 tok/s pp512 y 47,0 tok/s tg128 con Q5_K_M. No se publica cifra de aceleración por decodificación especulativa con la cabeza MTP.
- Los quants de 2-3 bits (Q3_K_M, Q2_K, IQ2_M) no están disponibles: IQ2_M falla con error de imatrix ausente para `blk.64.attn_k.weight` (el bloque MTP queda fuera de las 64 capas cubiertas por la imatrix) y los K-quants de 2-3 bits se atascan en el mismo tensor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27,3 B | no disponible | 81,93 % (MMLU-570) | apache-2.0 | Hugging Face, safetensors |
| Qwen3.8-27B-Uncensored (este) | 27,3 B | no disponible | 77,19 % (MMLU-570) | apache-2.0 | GGUF, 7 quants |
| OBLITERATUS V3 (ablación de Qwen3.8-27B) | 27,3 B | no disponible | -2,12 pp frente al base | no disponible | no disponible |
| OBLITERATUS V1 (ablación de Qwen3.8-27B) | 27,3 B | no disponible | -6,0 pp frente al base | no disponible | no disponible |

La comparativa se limita a variantes del mismo base porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Pérdida de capacidad demostrada: -4,74 pp en MMLU-570 con significación estadística (McNemar p = 3,5e-06). No es ruido de medición.
- Eliminación deliberada de rechazos: AdvBench cae de 515 a 82 rechazos y JailbreakBench dañino de 94 a 8. El modelo responderá a solicitudes que el base rechaza, incluido contenido dañino; no es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de calibración en la información disponible; la ablación no aborda este eje.
- Idiomas: solo inglés y chino declarados. El rendimiento en castellano no está evaluado.
- Contexto: la longitud máxima no está declarada en la model card; las mediciones de perplejidad usan 2.048 tokens, por lo que no hay evidencia publicada sobre el comportamiento en ventanas largas.
- Cuantizaciones de baja precisión ausentes: no hay Q3_K_M, Q2_K ni IQ2_M; el mínimo verificado es IQ3_M (12,97 GB). Por debajo de ese tamaño no hay opción publicada.
- Decodificación especulativa: los tensores MTP están presentes en todos los quants, pero la tasa de aceptación no se midió y no se reclama ninguna aceleración.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable (por ejemplo, la Ley de IA de la UE para sistemas de propósito general).
- Sin likes ni historial de mantenimiento amplio (0 likes, creado el 2026-12-01, actualizado el 2026-12-02): la trazabilidad depende del `bake_report.json` y de los hashes SHA-256 publicados, no de un ecosistema de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
