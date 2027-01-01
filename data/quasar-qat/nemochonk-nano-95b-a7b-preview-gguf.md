# QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la publicacion de cuantizaciones GGUF de QUASAR-QAT sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo multimodal de arquitectura MoE con vision y razonamiento. El modelo base cuenta con 95,2B parametros totales y 6,7B parametros activos por token, con una ventana de contexto de 1M tokens, lo que lo situa en la categoria de modelos MoE de gran escala pero coste de inferencia reducido.

La relevancia de esta publicacion reside en que ofrece 10 niveles de cuantizacion no redundantes, desde 21,58 GB (Q1_S_XL) hasta 53,25 GB (MXFP4), permitiendo ejecutar un modelo de 95B parametros en una unica GPU de 24 GB (RTX 3090/4090) mediante el nivel Q1_M_XL (23,98 GB). Ademas, incluye proyectores de vision (mmproj) y borradores especulativos Multi-Token Prediction (MTP) que alcanzan hasta 1,59x de velocidad de decodificacion.

El autor reporta hasta 2,2x menor divergencia KL que publicaciones publicas comparables (Unsloth) en cada nivel de tamano, con archivos estrictamente mas pequenos. La licencia es la mistral-5-ecosystem-open-weight-license, que impone restricciones que deben verificarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con vision y razonamiento; inferida de los tags y la model card, sin detalle de capas |
| Parametros totales | 95,2B (segun model card; no verificado de forma independiente) |
| Parametros activos | 6,7B (segun model card) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | GGUF: Q1_S_XL, Q1_M_XL, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_XL, MXFP4; incluye mmproj (BF16, Q8_0) y MTP (BF16, Q8_0, Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (archivo LICENSE.md) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts (MoE) multimodal de 95,2B parametros totales con 6,7B activos por token, disenado para procesar entradas de imagen y texto (pipeline image-text-to-text) y con capacidades de razonamiento. La model card indica soporte de vision y razonamiento, pero no detalla el numero de capas, la dimension de atencion ni la composicion del dataset de entrenamiento. Tampoco se especifica si hubo RLHF o DPO, ni el numero de tokens de entrenamiento.

La contribucion tecnica de esta publicacion es la cuantizacion GGUF de alta fidelidad. QUASAR-QAT reporta haber optimizado cada nivel de tamano para minimizar la divergencia KL frente a los logits BF16 exactos, medido con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 2048 tokens con WikiText-2 y un conjunto de chat multi-turno. Ademas, se incluyen borradores especulativos MTP (Multi-Token Prediction) con expertos nativos MXFP4 preservados, que permiten decodificacion especulativa con hasta 1,59x de aceleracion (mtp-Q4_K_M, 2,90 GB) o 1,55x con aceptacion identica a BF16 (mtp-Q8_0, 3,53 GB).

## Capacidades

- Generacion de texto y razonamiento: la model card reporta resultados en benchmarks de razonamiento como AIME 2025 y GPQA-Diamond.
- Capacidad multimodal: procesa imagen y texto (pipeline image-text-to-text) mediante los proyectores de vision incluidos (mmproj-BF16, mmproj-Q8_0).
- Razonamiento de multiples pasos: los benchmarks de GPQA-Diamond y AIME sugieren capacidades de razonamiento complejo, aunque no se detalla el modo de pensamiento.
- Decodificacion especulativa: soporta Multi-Token Prediction (MTP) mediante los borradores incluidos.
- Contexto largo: ventana de 1M tokens segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados.

## Casos de uso

- Ejecucion local en GPU de consumo: el nivel Q1_M_XL (23,98 GB) cabe en una RTX 3090/4090 de 24 GB, permitiendo usar un modelo MoE de 95,2B parametros en estacion de trabajo personal sin infraestructura de servidor.
- Analisis de documentos extensos: con una ventana de 1M tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada, aunque la cuantizacion agresiva (Q1/IQ2) degrada la fidelidad.
- Procesamiento de imagenes y texto en produccion: los proyectores de vision permiten tareas como extraccion de informacion de capturas o documentos escaneados; la cuantizacion Q8_0 del mmproj reduce el coste de memoria.
- Servidores de inferencia con presupuesto de 48 GB: el nivel Q2_K_XL (38,16 GB) o IQ3_XXS (41,26 GB) caben en una A6000 o RTX 6000 Ada, dejando margen para vision y MTP, con 78,6-80,5 tok/s reportados en A6000.
- Evaluacion de modelos de razonamiento: los niveles Q2_K_XL e IQ3_XXS reportan 62,5% AIME 2025 y 79,8% GPQA-Diamond respectivamente, adecuados para investigacion comparativa sobre el efecto de la cuantizacion en razonamiento.
- Despliegue en Apple Silicon: los niveles Q1_M_XL a Q2_K_XL caben en Mac de 32-64 GB de memoria unificada, integrandose via llama.cpp para asistentes locales.
- Aceleracion mediante decodificacion especulativa: en escenarios de generacion larga, los borradores MTP (1,55-1,59x) reducen la latencia de decodificacion en un servidor con A6000.

## Benchmarks y rendimiento

Resultados reportados por el autor de la cuantizacion (medidos frente a logits BF16 exactos con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 2048 tokens; velocidad `tg128` en A6000 con `llama-bench -p 512 -n 128 -ngl 99`):

| Nivel | Tamano | Wiki-2048 KLD | Chat KLD | Chat Top-1 | A6000 tg128 |
|---|---:|---:|---:|---:|---:|
| Q1_S_XL | 21,58 GB | 0,25618 | 0,33800 | 80,44% | 93,3 tok/s |
| Q1_M_XL | 23,98 GB | 0,16290 | 0,24284 | 83,22% | 84,9 tok/s |
| IQ2_XXS | 26,68 GB | 0,11080 | 0,17037 | 86,08% | 84,4 tok/s |
| IQ2_XS | 30,47 GB | 0,07658 | 0,13387 | 88,06% | 84,3 tok/s |
| IQ2_S | 34,18 GB | 0,04796 | 0,07624 | 90,40% | 78,5 tok/s |
| Q2_K_XL | 38,16 GB | 0,02900 | 0,05823 | 92,42% | 78,6 tok/s |
| IQ3_XXS | 41,26 GB | 0,01898 | 0,03868 | 93,23% | 80,5 tok/s (2x) |
| IQ3_S | 44,06 GB | 0,01339 | 0,02748 | 94,47% | 81,1 tok/s (2x) |
| Q3_K_XL | 49,72 GB | 0,00452 | 0,01260 | 96,41% | 77,4 tok/s (2x) |
| MXFP4 | 53,25 GB | 0,00127 | 0,00391 | 98,03% | 83,1 tok/s (2x) |

Resultados de razonamiento reportados por el autor: Q2_K_XL (38,16 GB) alcanza 62,5% en AIME 2025 y 78,3% en GPQA-Diamond (superior a BF16 segun el autor); IQ3_XXS (41,26 GB) alcanza 79,8% en GPQA-Diamond (+3,0 pp frente a Unsloth, +2,5 pp frente a BF16); IQ2_XXS gana +4,2 pp en AIME 2025 y +2,5 pp en GPQA-Diamond frente a Unsloth.

Comparativa con Unsloth reportada por el autor:

| Publicacion | Tamano | Wiki-2048 KLD | Chat KLD | Chat Top-1 |
|---|---:|---:|---:|---:|
| QUASAR Q1_M_XL | 23,98 GB | 0,16290 | 0,24284 | 83,22% |
| QUASAR IQ2_XXS | 26,68 GB | 0,11080 | 0,17037 | 86,08% |
| Unsloth UD-IQ2_XXS | 26,76 GB | 0,22016 | 0,24364 | 83,62% |
| QUASAR IQ2_S | 34,18 GB | 0,04796 | 0,07624 | 90,40% |
| QUASAR Q2_K_XL | 38,16 GB | 0,02900 | 0,05823 | 92,42% |

Nota: estos valores proceden de la model card del autor; no se han verificado de forma independiente. No hay benchmarks del modelo base frente a otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 21,58 GB (Q1_S_XL) hasta 53,25 GB (MXFP4), segun el nivel de cuantizacion; los borradores MTP y mmproj anaden espacio (mmproj-BF16, mtp-Q8_0 de 3,53 GB o mtp-Q4_K_M de 2,90 GB).
- GPU recomendadas por perfil (segun model card):
  - 24 GB (RTX 3090, RTX 4090, A5000): Q1_M_XL (23,98 GB) o Q1_S_XL (21,58 GB).
  - 32 GB (RTX 5090) o Mac de 36 GB: IQ2_XXS (26,68 GB) o IQ2_XS (30,47 GB).
  - 48 GB (A6000, RTX 6000 Ada) o Mac de 48 GB: Q2_K_XL (38,16 GB) o IQ3_XXS (41,26 GB).
  - 64 GB Mac o dos GPU de 32-48 GB: IQ3_S (44,06 GB) o Q3_K_XL (49,72 GB).
  - 64-96 GB (H100, RTX PRO 6000) o Mac de 96 GB o mas: MXFP4 (53,25 GB).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q1_M_XL o Q1_S_XL; en RTX 5090 (32 GB) con IQ2_XXS.
- Opciones de despliegue: llama.cpp (formato GGUF), Ollama y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput estimados: 77,4-93,3 tok/s de decodificacion en A6000 con llama-bench (p 512, n 128, ngl 99), segun nivel; los niveles IQ3_XXS en adelante requieren dos GPU (marcados como 2x). Con MTP-Q4_K_M se reporta hasta 1,59x de aceleracion en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUASAR NemoChonk Q2_K_XL (esta publicacion) | 95,2B total / 6,7B activos | 1M | 62,5% AIME 2025, 78,3% GPQA-Diamond; Wiki KLD 0,029 | mistral-5-ecosystem-open-weight-license | GGUF, 38,16 GB |
| Unsloth UD-IQ2_XXS (misma base) | 95,2B total / 6,7B activos | 1M | Wiki KLD 0,22016, Chat Top-1 83,62% | mistral-5-ecosystem-open-weight-license | GGUF, 26,76 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (BF16 base) | 95,2B total / 6,7B activos | 1M | Referencia de fidelidad (KLD 0 por definicion) | mistral-5-ecosystem-open-weight-license | Pesos originales |

No se dispone de datos comparativos con modelos de otros autores o de la misma categoria fuera de las cuantizaciones de la misma base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, no se garantiza la veracidad de las respuestas.
- Degradacion por cuantizacion: los niveles Q1 e IQ2 presentan divergencia KL elevada (hasta 0,256 en Wiki-2048 para Q1_S_XL), con posible perdida de calidad en tareas de razonamiento y generacion larga; los niveles superiores (MXFP4, Q3_K_XL) mantienen fidelidad cercana a BF16.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la ventana de 1M tokens no se ha verificado de forma independiente y el uso de contexto largo consume memoria adicional (la model card indica que los niveles para 24 GB dejan margen para "long ctx / vision").
- Restricciones de licencia: la mistral-5-ecosystem-open-weight-license (archivo LICENSE.md) puede imponer condiciones al uso comercial; debe revisarse antes de produccion.
- Caveats para produccion: los datos de rendimiento y KLD provienen del autor de la cuantizacion y no se han verificado de forma independiente; el recuento de parametros figura sin verificar en la ficha de Hugging Face; el modelo se publico el 1 de enero de 2027 y acumula 0 descargas, por lo que no hay evidencia de comunidad de uso.
- Los niveles IQ3_XXS en adelante requieren dos GPU segun la model card (marcados como 2x en la tabla de rendimiento), lo que debe tenerse en cuenta al planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: archivo LICENSE.md en el repositorio de Hugging Face (enlace directo no disponible)
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
