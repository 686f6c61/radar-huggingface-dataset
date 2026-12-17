# nerun/MiMo-V2.6-Distill-Qwen-9B-i1-MTP-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-i1-MTP-GGUF es un repositorio de cuantizaciones GGUF del modelo MiMo-V2.6-Distill-Qwen-9B, un merge basado en Qwen3.5-9B de 9.000 millones de parámetros publicado por el usuario nerun. Su particularidad es que incorpora un bloque MTP (Multi-Token Prediction) incrustado en el propio archivo GGUF, lo que permite usar decodificación especulativa en llama.cpp con la opción `--spec-type draft-mtp` sin cargar un modelo borrador separado.

El bloque MTP no fue entrenado para MiMo-V2.6, sino que se trasplantó tensor a tensor desde Qwen3.5-9B-MTP-ONLY-GGUF (un subconjunto de Qwen/Qwen3.5-9B), compartiendo `token_embd` y `output` con el modelo principal. Según el autor, la tasa de aceptación del borrador es de aproximadamente 0,6-0,7 en sus pruebas.

El repositorio incluye 14 cuantizaciones que van de 3,2 GiB (IQ2_XS) a 7,1 GiB (Q6_K), junto con proyectores de visión (mmproj) entrenados para este modelo. Es relevante porque ofrece una ruta práctica para acelerar la inferencia de un modelo de 9B en hardware de consumo mediante MTP integrado, con licencia MIT y más de 27.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (arquitectura `qwen35` en llama.cpp), con bloque MTP añadido |
| Parametros totales | 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso configura `-fitc 32768`) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix i1); MTP en Q4_K_M, Q5_K_M o Q6_K según archivo |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con bloque MTP incrustado y proyectores mmproj para visión) |

## Arquitectura y entrenamiento

El modelo principal es un merge basado en Qwen3.5-9B, cuantizado con imatrix (esquema i1) por mradermacher. La arquitectura `qwen35` de llama.cpp tiene 32 capas; el bloque MTP añade una capa 33 (`blk.32.*`) que es de atención completa (`attn_q/k/v/output`, sin tensores `ssm_*`). El bloque MTP se copió tensor a tensor desde Qwen3.5-9B-MTP-ONLY-GGUF mediante el script `convert.py` de @buzz (método 2 del README de a4lg), sin entrenamiento adicional. El autor tuvo que extender el script para ampliar las matrices por capa (`qwen35.attention.recurrent_layers`) de 32 a 33 entradas, añadiendo `False` para el bloque MTP.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base. Los proyectores de visión (mmproj) proceden de mradermacher/MiMo-V2.6-Distill-Qwen-9B-GGUF y sí fueron entrenados para este modelo. La innovación técnica destacable es el MTP incrustado: comparte `token_embd` y `output` con el modelo principal, añade solo unos 0,2 GiB por archivo y reduce el uso de VRAM frente a cargar un modelo borrador independiente.

## Capacidades

- Generación de texto conversacional y razonamiento (etiquetas think según los tags `reasoning` y `conversational`).
- Generación de código y tareas de programación (tag `code`).
- Tool calling / function calling (tag `tool-use`).
- Flujos agénticos y razonamiento multi-paso (tag `agentic`).
- Capacidad de visión mediante los proyectores mmproj incluidos (tag `vision`).
- Decodificación especulativa con MTP integrado en llama.cpp (`--spec-type draft-mtp`), con tasa de aceptación estimada de 0,6-0,7.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local: el modelo puede ejecutarse en una GPU de consumo con cuantizaciones Q4_K_M (5,4 GiB) y acelerar la generación mediante MTP, integrándose en editores o pipelines de CI/CD que requieran tool calling.
- Agentes autónomos multi-paso: los tags `agentic` y `tool-use` indican soporte para planificación y llamadas a herramientas, adecuado para orquestadores que necesiten un modelo de 9B con bajo coste de despliegue.
- Atención al cliente automatizada: conversaciones multi-turno con contexto configurable (el ejemplo de uso fija 32.768 tokens con `-fitc 32768`), desplegable con llama-server.
- Análisis de documentos con imágenes: los proyectores mmproj permiten tareas de visión como extracción de información de capturas o diagramas.
- Inferencia en equipos con 8 GB de VRAM: con cuantizaciones IQ3 o Q4_K_S y micro-batch por defecto (`-ub 512`), el modelo cabe en GPU de consumo; el autor reporta que con `-ub 1024` o `2048` la generación con MTP cae a ~22 t/s.
- Evaluación de cuantizaciones y decodificación especulativa: útil para investigadores que comparan tasas de aceptación de MTP y calidad de cuantizaciones imatrix en arquitecturas Qwen3.5.
- Despliegue con endpoints compatibles: el tag `endpoints_compatible` facilita servirlo tras APIs compatibles con OpenAI mediante llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta tasas de aceptación del borrador MTP de ~0,6-0,7 y observaciones de rendimiento cualitativas (por ejemplo, caída a ~22 t/s con `-ub 1024` o `2048` en 8 GB de VRAM).

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,2 GiB (IQ2_XS) y ~7,1 GiB (Q6_K) solo para los pesos; hay que sumar la caché KV (el ejemplo usa `-ctk q8_0 -ctv q8_0`) y los proyectores de visión si se usan.
- GPU recomendadas: RTX 4090, A100, H100 para las cuantizaciones mayores y contextos largos; el autor menciona pruebas en GPUs de 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con cuantizaciones IQ2 a Q4_K_S; Q4_K_M (5,4 GiB) y superiores requieren más margen.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de `--spec-type draft-mtp`; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma sistemática; el autor indica ~22 t/s en 8 GB de VRAM con `-ub 1024` o `2048`, y que `--spec-draft-n-max 2` fue consistentemente mejor que 3, mientras que 1 o 4 y superiores fueron más lentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-i1-MTP-GGUF (este) | 9B | No disponible | Sin benchmarks publicados; aceptación MTP ~0,6-0,7 | MIT | GGUF en Hugging Face |
| mradermacher/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF | 9B | No disponible | Sin benchmarks publicados | MIT (heredada) | GGUF sin MTP |
| a4lg/Qwen3.5-9B-MTP-ONLY-GGUF | 9B (solo bloque MTP) | No disponible | No disponible | No disponible | GGUF donante de MTP |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible | No disponible | Pesos originales |

## Limitaciones y advertencias

- El bloque MTP fue entrenado sobre Qwen3.5-9B, no sobre MiMo-V2.6-Distill-Qwen-9B; la tasa de aceptación (~0,6-0,7) es inferior a la de un borrador específico del modelo.
- El trasplante del bloque MTP es una copia de tensores sin entrenamiento; puede haber degradación sutil en la calidad de las predicciones del borrador.
- Se eliminaron cuantizaciones por degradación excesiva (IQ1_S, IQ1_M, IQ2_XXS) o por ser igualadas o superadas por otras más pequeñas (Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL, Q4_1), según pruebas de KL-divergencia realizadas sobre Qwen3.5-9B-Unloop, no sobre este modelo.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto oficial.
- Requiere una build de llama.cpp con soporte de MTP draft (`--spec-type draft-mtp`); no debe pasarse el archivo también con `--model-draft`.
- En 8 GB de VRAM, usar micro-batch mayor que el valor por defecto (`-ub 512`) degrada el rendimiento con MTP.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los modelos base (Qwen3.5-9B y el merge MiMo-V2.6) antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/MiMo-V2.6-Distill-Qwen-9B-i1-MTP-GGUF
- Modelo base cuantizado: https://huggingface.co/mradermacher/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Proyectores de visión: https://huggingface.co/mradermacher/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Script de trasplante: https://gist.github.com/buzz/1c439684d5e3f36492ae9f64ef7e3f67
- Informe KL-divergencia (wiki): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe KL-divergencia (arc, mmlu, wiki): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
