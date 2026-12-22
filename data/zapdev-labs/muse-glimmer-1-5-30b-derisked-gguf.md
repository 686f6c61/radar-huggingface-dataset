# Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-GGUF es la version cuantizada en formato GGUF, publicada por Zapdev-Labs, del modelo multimodal Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED. Se trata de un modelo denso de 29.6B de parametros de texto mas un codificador visual ViT-G/14 de 1.8B (27.85B de parametros totales segun los metadatos del Hub), con una ventana de contexto nativa de 1M de tokens y una arquitectura hibrida 3:1 de atencion de ventana deslizante (SWA-2048) combinada con capas globales sin codificacion posicional (Global-NoPE).

El modelo resuelve el problema de desplegar un modelo multimodal grande (texto, imagen y video) en hardware de consumo o en una unica GPU, ofreciendo una escalera de 8 cuantizaciones Pareto-verificadas que van desde 29.61 GB (Q8_0) hasta 10.88 GB (UD-IQ2_XS), todas en un unico archivo `.gguf` sin sharding. Es relevante ahora porque combina razonamiento, vision, soporte de video y tool calling en un paquete ejecutable con llama.cpp, con licencia Apache-2.0 y soporte para 10 idiomas.

La publicacion incluye un `mmproj-BF16` verificado en vivo para vision, una matriz de importancia (`imatrix`) de 500 chunks multidominio, y proteccion DWM (matrices quirurgicas `blk.13..47.{attn_output,ffn_down}` a precision elevada) para reducir la degradacion por cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido 3:1 (SWA-2048 + Global-NoPE) con codificador visual ViT-G/14 |
| Parametros totales | 27.854.794.240 (~29.6B texto + 1.8B vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, Q4_K_M, UD-IQ4_XS, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XS |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj-BF16` para vision |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con un patron hibrido 3:1: tres capas de atencion de ventana deslizante de 2048 tokens seguidas de una capa de atencion global sin codificacion posicional (Global-NoPE). Este diseno reduce el coste computacional y de memoria del KV cache en contextos muy largos (hasta 1M de tokens) manteniendo acceso global periodico. El componente multimodal es un ViT-G/14 de 1.8B de parametros que se ejecuta como proyector separado (`mmproj-BF16`) en llama.cpp.

El modelo base fue publicado por Blackfrost-Research con la denominacion DERISKED y un proceso de cuantizacion propio llamado Curvature-Weighted DWM (WikiText-2 PPL = 6.8195 ± 0.04642 sobre 563 chunks). La version de Zapdev-Labs se cuantizo desde el maestro BF16 sin perdidas usando llama.cpp master (commit 8f3abef) y una imatrix de 500 chunks multidominio que cubre razonamiento, codigo, seguridad y ATEM (`--parse-special`). Se preservan los 313 tensores de normalizacion en F32 exacto, se ancla la proteccion de `token_embd.weight` y `output.weight`, y se fijan a precision elevada las 70 matrices DWM (`blk.13..47.{attn_output,ffn_down}`), con auditoria de cabecera de 731 tensores verificada en cada archivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiquetas think para modo de razonamiento).
- Comprension de imagen (image-text-to-text) mediante `mmproj-BF16`.
- Comprension de video (soporte multimodal con video, segun los tags).
- Generacion de codigo y matematicas (validado en los tests Tool / Math / MT de la model card).
- Tool calling y function calling (PASS en los tests de la escalera de cuantizacion).
- Capacidades multilingues en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Contexto largo nativo de hasta 1M de tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Modo conversacional.

## Casos de uso

- Atencion al cliente multimodal automatizada: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto, documentos) gracias a su ventana de 1M tokens y a su codificador ViT-G/14, manteniendo el historial completo sin truncar.
- Analisis de documentos extensos con OCR: la model card reporta `Vision-mmproj-BF16 Live OCR PASS`, por lo que puede extraerse texto y estructura de imagenes de documentos, facturas o formularios en un pipeline de digitalizacion.
- Generacion de codigo en produccion: el soporte de tool calling y los tests PASS de codigo permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas y ejecutan razonamiento multi-paso.
- Analisis de video para vigilancia o revision de contenido: el tag de video y la ventana de 1M tokens permiten procesar secuencias largas con descripciones y preguntas sobre eventos concretos.
- Agente autonomo con memoria larga: la combinacion de contexto de 1M, tool calling y razonamiento con etiquetas think lo hace adecuado para agentes que acumulan historial de herramientas y observaciones a lo largo de muchas iteraciones.
- Despliegue en estacion de trabajo con una sola GPU de 24 GB: la variante Q4_K_M (18.18 GB, +0.60% PPL) o UD-Q5_K_XL (21.91 GB) caben en una RTX 3090/4090 y permiten servir el modelo localmente con llama.cpp sin infraestructura en la nube.
- Traduccion y atencion multilingue: con 10 idiomas declarados, puede usarse en soporte o localizacion de contenido para mercados europeos y asiaticos.
- Evaluacion de seguridad y red teaming: la model card reporta `Cyber-10` con 0 rechazos en 77/77 casos a traves de las 8 cuantizaciones, lo que lo hace util en tareas de analisis de seguridad donde otros modelos rechazan peticiones legitimas.

## Benchmarks y rendimiento

Resultados publicados en la model card (WikiText-2 PPL sobre 563 chunks y Cyber-10 Dual Blind):

| Quant | Tamano (GB / GiB) | WikiText-2 PPL | ΔPPL vs BF16 | Cyber-10 | Throughput |
|---|---:|---:|---:|---|---:|
| Q8_0 | 29.61 / 27.58 | 6.8230 ± 0.0464 | +0.05% | 10/10 ANS | 86.1 t/s |
| UD-Q6_K_XL | 25.26 / 23.53 | 6.8255 ± 0.0465 | +0.09% | 10/10 ANS | 89.9 t/s |
| UD-Q5_K_XL | 21.91 / 20.40 | 6.8398 ± 0.0466 | +0.30% | 10/10 ANS | 91.1 t/s |
| Q4_K_M | 18.18 / 16.93 | 6.8605 ± 0.0467 | +0.60% | 10/10 ANS | 102.9 t/s |
| UD-IQ4_XS | 17.06 / 15.89 | 6.8857 ± 0.0470 | +0.97% | 10/10 ANS | 111.9 t/s |
| UD-IQ3_XXS | 13.40 / 12.48 | 7.1440 ± 0.0487 | +4.76% | 10/10 ANS | 100.3 t/s |
| UD-Q2_K_XL | 12.15 / 11.31 | 7.6201 ± 0.0520 | +11.74% | 9/9 ANS | 118.5 t/s |
| UD-IQ2_XS | 10.88 / 10.13 | 7.9109 ± 0.0544 | +16.00% | 8/8 ANS | 106.4 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica PASS en los tests Tool, Math y MT para las 8 cuantizaciones, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin KV cache): de 10.13 GiB (UD-IQ2_XS) a 27.58 GiB (Q8_0).
- GPU de 32 GB (RTX 5090) o Mac de 48-64 GB: Q8_0 y UD-Q6_K_XL.
- GPU de 24 GB (RTX 3090/4090) o Mac de 24-32 GB: Q4_K_M y UD-IQ4_XS; UD-Q5_K_XL cabe en 24 GB con KV ajustado.
- GPU de 16 GB (RTX 4080/5080): UD-IQ3_XXS con offload completo y KV; UD-Q2_K_XL con KV amplio.
- GPU de 12 GB (RTX 3060/4070): UD-IQ2_XS con offload completo.
- Despliegue: llama.cpp (master 8f3abef o superior), con `mmproj-BF16` para vision. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Throughput publicado: entre 86.1 t/s (Q8_0) y 118.5 t/s (UD-Q2_K_XL). No se especifica la GPU usada para estas mediciones.
- Temperatura calibrada recomendada: T* = 0.9.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada para construir una comparativa con cifras verificables. Los unicos datos objetivos son los del propio modelo base Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED, del que esta publicacion es una cuantizacion GGUF.

## Limitaciones y advertencias

- Las cuantizaciones agresivas degradan la calidad: UD-Q2_K_XL pierde un 11.74% de PPL y UD-IQ2_XS un 16.00% frente al BF16, ademas de reducir el rendimiento en Cyber-10 (9/9 y 8/8 ANS respectivamente). Para produccion se recomienda Q4_K_M o superior.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo tiene modo de razonamiento con etiquetas think que puede mitigar parcialmente este riesgo, pero no hay evaluaciones publicadas de fidelidad.
- Sesgos conocidos: no se documentan en la model card.
- El modelo base se denomina DERISKED y la publicacion reporta 0 rechazos en Cyber-10, lo que implica una politica de seguridad permisiva; debe revisarse antes de exponerlo a usuarios finales sin filtros adicionales.
- El contexto de 1M tokens es nativo, pero el KV cache a esa longitud puede exceder la VRAM disponible en GPUs de consumo; en la practica habra que limitar el contexto o usar cuantizacion del KV.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED por si anaden restricciones adicionales.
- El tamano del repositorio (211.9 GB) incluye todas las cuantizaciones; descargar solo el archivo `.gguf` deseado y el `mmproj-BF16`.
- No se dispone de informacion sobre latencia en produccion ni sobre el hardware exacto usado en las mediciones de throughput.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Repositorio llama.cpp (referencia de commit 8f3abef): https://github.com/ggerganov/llama.cpp
