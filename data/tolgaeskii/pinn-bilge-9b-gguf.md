# tolgaeskii/Pinn-Bilge-9B-GGUF

## Resumen

Pinn-Bilge-9B-GGUF es una colección de 27 cuantizaciones en formato GGUF del modelo BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (Turquía). La publicación corre a cargo del usuario independiente tolgaeskii y no está afiliada ni certificada por TÜBİTAK. El modelo base cuenta con 9.031.693.312 parámetros y está especializado en turco (`tr`), orientado a generación de texto.

La relevancia de esta release radica en dos aportaciones técnicas: el uso del pre-tokenizador correcto de Bilge (`tokenizer.ggml.pre = bilge`) y una matriz de importancia (imatrix) calibrada con datos turcos propios (BILGE-Synthetic-Web, Apache 2.0). Según el autor, un pre-tokenizador incorrecto (regla Llama 3 o Qwen 3.5) cuesta entre un 3,8 % y un 14,5 % más de bits por carácter en texto turco, y la imatrix reduce la divergencia KL frente a BF16 en un 28,5 % en Q4_K_M.

La release incluye variantes "compat" para Ollama 0.40.22 y LM Studio 0.4.30, que aún no reconocen el pre-tokenizador `bilge`. La licencia es `bilge-community-1.0`, de tipo "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base transformer de 9B; detalles no publicados en la información) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | No disponible (referencia de memoria: ~1,2 GB por cada 8k tokens) |
| Tipos de cuantizacion | 27 tipos: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, IQ4_NL, Q4_K_S, Q4_1, Q4_K_M, Q5_0, Q5_K_S, Q5_1, Q5_K_M, Q6_K, Q8_0, mas conversion BF16 |
| Idiomas soportados | Turco (`tr`) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base BILGEM-AI/Bilge-9B-base, más allá de contar con 9.031.693.312 parámetros y estar orientado a generación de texto en turco. Tampoco se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

La aportación técnica de esta release se centra en el proceso de cuantización. Se emplea una matriz de importancia (imatrix) calibrada sobre datos turcos de TÜBİTAK (BILGE-Synthetic-Web, Apache 2.0), y se fuerza el pre-tokenizador `bilge` en los metadatos GGUF. El autor documenta que un pre-tokenizador incorrecto (por ejemplo, `llama-bpe`, `dbrx` o `qwen35`) divide sufijos apostrofados del turco (como `Ankara'da` en `Ankara | 'd | a`), lo que encarece la codificación. Las mediciones se realizan con `llama-perplexity` sobre 400k caracteres de Wikipedia turca (BILGE-Wiki-Tr-Plus, CC-BY 4.0), con contexto 512 y perplejidad BF16 de 11,24.

## Capacidades

- Generación de texto en turco.
- Completado de texto corto y autocompletado (especialmente en cuantizaciones IQ1/IQ2).
- Integración con llama.cpp mediante el pre-tokenizador `bilge`.
- Compatibilidad con Ollama y LM Studio mediante los archivos con sufijo `compat` (`compat-IQ4_XS`, `compat-Q4_K_M`, `compat-Q5_K_M`, `compat-Q8_0`).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al turco según los metadatos (`language: tr`).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información.

## Casos de uso

- Autocompletado en editores para turco: las variantes IQ2_M (3,3 GB) o IQ3_S (4,14 GB) permiten sugerir la siguiente palabra o completar frases cortas en equipos con poca memoria, con revisión humana posterior.
- Despliegue en dispositivos de gama baja: IQ2_M cabe en GPU de 4 GB, portátiles antiguos o máquinas solo-CPU con 8 GB de RAM, donde no entra ninguna cuantización mayor.
- Pruebas de integración de pipelines llama.cpp: usar IQ1_S o IQ2_M para validar plantillas de prompt, flujos de la aplicación y configuración de llama.cpp de extremo a extremo antes de pasar a una cuantización mayor.
- Generación de texto turco en producción con calidad controlada: Q4_K_M (5,53 GB) ofrece un 92,3 % de coincidencia en el token superior frente a BF16 y una KLD de 0,0152, adecuado para tareas de redacción asistida donde se tolera revisión humana.
- Servicio de generación en GPU de 12 GB: Q5_K_M (6,44 GB) alcanza un 93,5 % de coincidencia con BF16, útil para aplicaciones que requieren mayor fidelidad léxica en turco.
- Evaluación comparativa de cuantizaciones: la tabla completa de KLD, PPL y coincidencia de token superior permite seleccionar el punto de equilibrio tamaño/calidad para un presupuesto de VRAM concreto.
- Investigación sobre pre-tokenización en lenguas morfológicamente ricas: el artículo asociado y los archivos publicados sirven como caso de estudio reproducible sobre el impacto del pre-tokenizador en el coste de codificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de cuantización medidas con `llama-perplexity` sobre 400k caracteres de Wikipedia turca (BILGE-Wiki-Tr-Plus, revisión `ba6cf9c1`, contexto 512). Perplejidad BF16 de referencia: 11,24.

| Cuantizacion | Tamano (GB) | KLD medio | Mismo token superior que BF16 | PPL |
|---|---:|---:|---:|---:|
| IQ1_S | 2,26 | 0,9274 | 59,4 % | 27,49 |
| IQ1_M | 2,42 | 0,7317 | 63,1 % | 22,81 |
| IQ2_XXS | 2,69 | 0,3769 | 70,9 % | 16,03 |
| IQ2_XS | 2,93 | 0,2776 | 74,0 % | 14,60 |
| IQ2_S | 3,09 | 0,2508 | 75,0 % | 14,28 |
| IQ2_M | 3,31 | 0,1776 | 78,3 % | 13,23 |
| Q2_K_S | 3,35 | 0,1575 | 80,3 % | 13,07 |
| Q2_K | 3,57 | 0,1198 | 82,5 % | 12,56 |
| IQ3_XXS | 3,68 | 0,1056 | 82,7 % | 12,36 |
| Q3_K_S | 4,12 | 0,0801 | 84,6 % | 12,17 |
| IQ3_XS | 3,95 | 0,0649 | 87,4 % | 11,94 |
| IQ3_S | 4,14 | 0,0499 | 88,6 % | 11,73 |
| IQ3_M | 4,25 | 0,0526 | 88,6 % | 11,77 |
| Q3_K_M | 4,51 | 0,0361 | 89,2 % | 11,66 |
| Q3_K_L | 4,86 | 0,0327 | 89,6 % | 11,61 |
| Q4_0 | 5,25 | 0,0266 | 90,2 % | 11,57 |
| IQ4_XS | 5,00 | 0,0179 | 91,7 % | 11,41 |
| IQ4_NL | 5,26 | 0,0178 | 91,9 % | 11,41 |
| Q4_K_S | 5,27 | 0,0167 | 92,1 % | 11,45 |
| Q4_1 | 5,77 | 0,0168 | 92,2 % | 11,43 |
| Q4_K_M | 5,53 | 0,0152 | 92,3 % | 11,42 |
| Q5_0 | 6,31 | 0,0116 | 93,0 % | 11,37 |
| Q5_K_S | 6,29 | 0,0098 | 93,4 % | 11,34 |
| Q5_1 | 6,82 | 0,0097 | 93,4 % | 11,34 |
| Q5_K_M | 6,44 | 0,0095 | 93,5 % | 11,33 |
| Q6_K | 7,42 | 0,0081 | 93,9 % | 11,33 |
| Q8_0 | 9,60 | 0,0016 | 97,3 % | 11,26 |
| Q4_K_M sin imatrix (referencia) | 5,53 | 0,0213 | 91,1 % | 11,46 |

## Requisitos de hardware

- VRAM estimada (solo pesos; añadir ~1,2 GB por cada 8k tokens de contexto más buffers de cómputo):
  - 4 GB: Q2_K_S (3,35 GB) o IQ2_M (3,31 GB).
  - 6 GB: IQ3_S (4,14 GB) o Q3_K_M (4,51 GB).
  - 8 GB: IQ4_XS (5,00 GB).
  - 8-10 GB: Q4_K_M (5,53 GB).
  - 12 GB: Q5_K_M (6,44 GB).
  - 16 GB o más: Q6_K (7,42 GB) o Q8_0 (9,60 GB).
  - 24 GB: BF16 (18,1 GB).
- GPU recomendadas: no disponibles en la información; la tabla de VRAM del autor permite mapear a cualquier GPU con la memoria indicada.
- Cabe en GPU de consumo: sí, desde 4 GB (Q2_K_S / IQ2_M) hasta 16 GB o más (Q6_K / Q8_0).
- Opciones de despliegue: llama.cpp (requiere build con pre-tokenizador `bilge`); Ollama 0.40.22 y LM Studio 0.4.30 únicamente con los archivos `compat-*`.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación interna disponible es frente a la referencia BF16 del mismo modelo y frente a la cuantización Q4_K_M sin imatrix (KLD 0,0213 frente a 0,0152; coincidencia de token superior 91,1 % frente a 92,3 %).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pinn-Bilge-9B-GGUF (esta release) | 9,03B | No disponible | bilge-community-1.0 | Hugging Face (GGUF) |
| BILGEM-AI/Bilge-9B-base | 9,03B | No disponible | No disponible | Hugging Face |
| Alternativas de 9B en turco | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: elevado en las cuantizaciones IQ1 e IQ2; el autor indica explícitamente que IQ1_S solo coincide con el modelo completo en el 59 % de los tokens siguientes y que la perplejidad más que se duplica.
- Las cuantizaciones IQ1 e IQ2 no son adecuadas para respuestas factuales, razonamiento, aritmética, código ni textos largos coherentes.
- Limitación de idioma: el modelo está orientado exclusivamente al turco (`language: tr`); no se documenta soporte de otros idiomas.
- Longitud de contexto: no especificada en la información; el consumo de memoria crece ~1,2 GB por cada 8k tokens.
- Restricciones de licencia: `bilge-community-1.0` (other); las condiciones de uso comercial deben consultarse en https://bilge.gov.tr/license.
- Aviso de afiliación: release independiente de la comunidad, no afiliada, respaldada, probada ni certificada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Compatibilidad: los archivos regulares requieren un build de llama.cpp que reconozca el pre-tokenizador `bilge`; Ollama 0.40.22 y LM Studio 0.4.30 los rechazan y obligan a usar los archivos `compat-*`.
- Penalización de repetición: los archivos descargados antes del 14 de diciembre de 2026 traen el valor por defecto 1,1 del modelo base; se recomienda usar `--repeat-penalty 1.0` o `gguf-set-metadata <file> general.sampling.penalty_repeat 1.0`. En LM Studio hay que fijar Repeat Penalty a 1.0 manualmente.
- Los archivos `compat-*` difieren del split oficial en un 0,024 % de los tokens en texto turco.
- Tamaño del repositorio: 319,0 GB en total, lo que implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/tolgaeskii/Pinn-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Artículo: https://huggingface.co/tolgaeskii/Pinn-Bilge-9B-GGUF/blob/main/ARTICLE.md
- Repositorio del autor: https://github.com/tolgaeskii/bilge
- Medición de penalización de repetición: https://github.com/tolgaeskii/bilge/blob/main/articles/06-tekrar-cezasi/README_en.md
- Guía de Ollama y LM Studio: https://github.com/tolgaeskii/bilge/blob/main/articles/07-ollama-lm-studio/README_en.md
