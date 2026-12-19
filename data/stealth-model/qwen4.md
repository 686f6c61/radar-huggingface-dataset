# stealth-model/Qwen4

## Resumen

Qwen4 es un repositorio de cuantizaciones GGUF publicado por Stealth Models que recoge los pesos abiertos del modelo Qwen4-35B-A3B, el primer Qwen 4 con pesos públicos según la model card, junto con Qwen3.8-Flash-Next, un preview anterior de la misma arquitectura. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales de los que solo unos 3.000 millones se activan por token, lo que permite ejecutarlo en equipos de consumo repartiendo los expertos entre GPU y RAM del sistema.

La relevancia del lanzamiento está en la combinación de contexto nativo de 1 millón de tokens, entrada de imagen y vídeo mediante proyector multimodal y cuatro niveles de esfuerzo de razonamiento (xhigh, high, low y off). El repositorio incluye cuantizaciones IQ3, IQ4, Q4, Q5 y Q8 con ajustes recomendados por hardware, además de una tabla n-gram de 20B que llama.cpp lee bajo demanda desde SSD.

Los metadatos del Hub indican 176.943.899.520 parámetros en los pesos completos y un tamaño de repositorio de 668,9 GB, coherente con un paquete que agrupa varias cuantizaciones, proyectores multimodales y ficheros auxiliares. El modelo acumula 36.359 descargas y 13 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con soporte multimodal de imagen y video |
| Parametros totales | 35B (35.000 millones) para Qwen4-35B-A3B; 176.943.899.520 en los pesos completos del repo segun metadatos del Hub |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (y Q2_K_XL, IQ1_S mencionados como referencia de perdida) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (la model card cita Apache 2.0 para el lanzamiento del 4 de diciembre de 2026; los metadatos del Hub indican license: other / qwen-community-1.0) |
| Formato de pesos | GGUF (llama.cpp), con proyectores multimodales mmproj en Q4_K, Q5_K, Q6_K, Q8_0 y F16 |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token. Esa relación de activación permite que la mayor parte de los pesos resida en RAM del sistema mientras la GPU mantiene las capas críticas, y llama.cpp expone los parámetros `--n-cpu-moe` y `-ot per_layer_token_embd=CPU` para decidir cuántos expertos se descargan a CPU. El modelo incorpora además una tabla n-gram de 20B (11,5 GB en las cuantizaciones estándar y 21,8 GB en Q8_K_XL) de la que llama.cpp lee únicamente las filas necesarias mediante mmap, por lo que no consume VRAM ni apenas RAM.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí documenta el proceso de cuantización: las cinco tallas se eligieron con mediciones de Unsloth de divergencia KL media frente a BF16 sobre 11 conjuntos de texto, con valores de 0,076 para IQ3_XXS, 0,053 para IQ4_XS, 0,038 para Q4_K_XL, 0,028 para Q5_K_XL y 0,017 para Q8_K_XL; por debajo de IQ3_XXS la pérdida crece rápido (0,096 en Q2_K_XL y 0,301 en IQ1_S). El soporte en llama.cpp se añadió el 3 de diciembre de 2026 en el PR #33626, por lo que se requiere una build de esa fecha o posterior.

## Capacidades

- Generación de texto conversacional y razonamiento con cuatro niveles de esfuerzo configurables: xhigh, high, low y off.
- Entrada multimodal de imagen y vídeo mediante proyector mmproj separado, con cinco niveles de precisión (Q4_K a F16).
- Contexto nativo de 1 millón de tokens, con configuraciones documentadas a 128k y 256k.
- Capacidad de código y matemáticas implícita en el perfil de benchmarks (General Intelligence 41,6 en StealthMark 1.9.2), aunque la model card no desglosa resultados por tarea.
- Ejecución local en hardware de consumo mediante llama.cpp, con reparto de expertos entre GPU y RAM.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla de chat Jinja (`--jinja`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el Hub no lista idiomas.

## Casos de uso

- Asistente local con contexto muy largo: el modelo admite 1M tokens nativos, por lo que puede mantener conversaciones o analizar documentos extensos (contratos, expedientes, bases de código completas) sin técnicas de troceado agresivas, ejecutándose en un equipo con 16 GB de GPU y 32 GB de RAM con Q4_K_XL.
- Análisis de imagen y vídeo en local: con el proyector mmproj-Q8_0 (0,61 GB) se pueden procesar capturas, diagramas o fotogramas de vídeo sin enviar datos a servicios externos, algo relevante para entornos con requisitos de privacidad.
- Automatización de razonamiento con coste controlado: los cuatro niveles de esfuerzo permiten usar `low` u `off` en tareas rutinarias y `xhigh` en problemas complejos, ajustando latencia y consumo según la carga.
- Despliegue en estaciones de trabajo con GPU de gama alta: con Q8_K_XL (40,5 GB en memoria) y una GPU de 48 GB o más, o un Mac de 64 GB, se obtiene una calidad cercana a BF16 (KL 0,017) para tareas de generación de código y análisis técnico.
- Servidor de inferencia en clúster pequeño: llama.cpp con `llama-server` permite exponer una API compatible con endpoints y plantilla Jinja, útil para prototipos internos o entornos de investigación que no justifican infraestructura de datacenter.
- Evaluación comparativa de cuantizaciones: el repositorio publica divergencias KL por talla, lo que facilita elegir el compromiso calidad/memoria en pipelines de investigación que reproducen resultados con presupuestos de hardware distintos.
- Procesamiento de vídeo con contexto largo: la combinación de entrada de vídeo y ventana de 1M tokens permite resumir o indexar grabaciones extensas en una sola pasada, aunque el rendimiento dependerá del hardware.

## Benchmarks y rendimiento

La model card solo publica resultados de StealthMark 1.9.2, sin desglose por benchmarks estándar como MMLU, HumanEval o GSM8K.

| Modelo | StealthMark 1.9.2 | General Intelligence | Visual Intelligence |
|---|---|---|---|
| Qwen4-35B-A3B | 45,7 | 41,6 | 55,6 |
| Qwen3.8-27B | 49,0 | no disponible | no disponible |
| Qwen3.6-35B-A3B | 18,4 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada por cuantización (modelo + tabla n-gram en disco):
  - Q4_K_XL: 24,7 GB en memoria, 36,2 GB de descarga; pensado para GPU de 8-16 GB con 32 GB de RAM.
  - IQ4_XS: 20,5 GB en memoria, 32,0 GB de descarga; GPU de 24 GB (RTX 3090, RTX 4090, RX 7900 XTX) o Mac de 32-36 GB.
  - Q5_K_XL: 27,8 GB en memoria, 43,2 GB de descarga; GPU de 32 GB (RTX 5090) o Mac de 48 GB.
  - Q8_K_XL: 40,5 GB en memoria, 62,3 GB de descarga; 48 GB de VRAM o más, Mac de 64 GB, AMD Strix Halo o NVIDIA DGX Spark.
  - IQ3_XXS: 17,2 GB en memoria, 28,7 GB de descarga; Mac de 24 GB.
- Proyector multimodal: entre 0,46 GB (Q4_K) y 0,90 GB (F16).
- Ajuste de expertos en CPU (`--n-cpu-moe`) documentado para 128k y 256k: 38/40 con GPU de 8 GB y 32 GB de RAM (20,2/21,4 GB de RAM para expertos), 31/33 con GPU de 12 GB (16,1/17,3 GB), y valores menores a medida que crece la VRAM.
- Despliegue: llama.cpp (build posterior al 3 de diciembre de 2026, PR #33626), con `llama-server`, mmap, `--lazy-mode on`, flash attention (`-fa on`) y caché KV en 8 bits (`-ctk q8_0 -ctv q8_0`).
- En Mac de 24 GB se recomienda `sudo sysctl iogpu.wired_limit_mb=20480` para dar 20 GB a la GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | StealthMark 1.9.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B | ~3B | 1M | 45,7 | Apache 2.0 (según model card) / qwen-community-1.0 (metadatos Hub) | GGUF en este repo |
| Qwen3.8-27B | 27B | no disponible | no disponible | 49,0 | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B | ~3B (serie A3B) | no disponible | 18,4 | no disponible | no disponible |

La comparativa se limita a los tres modelos citados en la model card; no hay datos suficientes para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La licencia presenta una discrepancia: la model card menciona Apache 2.0 para el lanzamiento del 4 de diciembre de 2026, mientras que los metadatos del Hub y el frontmatter indican `license: other` con `qwen-community-1.0`. Conviene verificar el fichero LICENSE antes de uso comercial.
- Las cuantizaciones por debajo de IQ3_XXS degradan rápidamente la calidad (KL 0,096 en Q2_K_XL y 0,301 en IQ1_S frente a BF16), por lo que no son recomendables para producción.
- El repositorio mezcla varios artefactos (Qwen4-35B-A3B, Qwen3.8-Flash-Next, paneles y timeline) y pesa 668,9 GB; hay que descargar solo los ficheros necesarios con `--include`.
- Requiere una build de llama.cpp posterior al 3 de diciembre de 2026; versiones anteriores no soportan la arquitectura.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No se publican datos de sesgos, tasas de alucinación ni evaluaciones de seguridad.
- El rendimiento real con 1M de contexto no está cuantificado en la información disponible; las configuraciones documentadas se limitan a 128k y 256k.
- La tabla n-gram de 20B exige lectura desde SSD; en almacenamiento lento puede afectar la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4
- Licencia: https://huggingface.co/stealth-model/Qwen4/blob/main/Qwen3.8-Flash-Next/LICENSE
- Página de benchmarks de Stealth Models: https://stealthmodels.com/benchmarks/models/qwen4-35b-a3b
- Web de Stealth Models: https://stealthmodels.com
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
