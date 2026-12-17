# nerun/OxCoder-9B-i1-MTP-GGUF

## Resumen

OxCoder-9B-i1-MTP-GGUF es un repositorio de cuantizaciones GGUF del modelo OxCoder-9B (desarrollado originalmente por OrionLLM sobre la base de Qwen3.5-9B), publicado por el usuario nerun. Se trata de una variante orientada a programación y uso agéntico que incorpora un bloque MTP (Multi-Token Prediction) embebido, lo que permite aplicar decodificación especulativa directamente en llama.cpp sin cargar un modelo borrador separado.

La innovación principal de este repositorio no es el modelo base en sí, sino la técnica de injerto del bloque MTP: los tensores del bloque `blk.32.*` se extrajeron de Qwen3.5-9B (vía a4lg/Qwen3.5-9B-MTP-ONLY-GGUF) y se copiaron sin entrenamiento adicional sobre las cuantizaciones imatrix de mradermacher. El bloque comparte `token_embd` y `output` con el modelo principal, por lo que el incremento de tamaño es de aproximadamente 0,2 GiB por archivo y el consumo de VRAM es menor que usando un draft model independiente.

El repositorio ofrece 14 cuantizaciones entre IQ2_XS y Q6_K, con tamaños desde 3,2 GiB hasta 7,1 GiB, e incluye proyectores de visión (mmproj) tomados de mradermacher/OxCoder-9B-GGUF. Con licencia Apache 2.0 y más de 4.500 descargas, es una opción práctica para desplegar un modelo de código de 9B con aceleración especulativa en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (con capas de atención recurrente y bloque MTP adicional) |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso sugiere `-fitc 32768`) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) con bloque MTP embebido; proyectores mmproj incluidos |

## Arquitectura y entrenamiento

El modelo base OxCoder-9B deriva de Qwen3.5-9B, una arquitectura transformer de 32 capas que combina mecanismos de atención con capas recurrentes (según se deduce del error de llama.cpp sobre `qwen35.attention.recurrent_layers`). Sobre esa base, OrionLLM especializó el modelo para tareas de programación y flujos agénticos con soporte de tool calling y razonamiento.

El bloque MTP añadido ocupa la capa 33 (`blk.32.*`) y es una capa de atención completa (`attn_q/k/v/output`, sin componentes `ssm_*`). Fue entrenado originalmente sobre Qwen3.5-9B por el equipo de Qwen, no sobre OxCoder-9B, y se injertó mediante copia tensor a tensor sin reentrenamiento. Según el autor, la tasa de aceptación del draft es de aproximadamente 0,6–0,7 en sus pruebas, lo que permite acelerar la generación sin un modelo borrador externo. Los proyectores de visión (mmproj) provienen de mradermacher/OxCoder-9B-GGUF y sí fueron entrenados para este modelo. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Generación de código y asistencia en programación (modelo especializado en código).
- Soporte de tool calling / function calling y flujos agénticos multi-paso.
- Capacidades de visión mediante los proyectores mmproj incluidos.
- Decodificación especulativa nativa mediante el bloque MTP embebido (`--spec-type draft-mtp` en llama.cpp).
- Modo de razonamiento (etiquetas think, según los tags `reasoning` del repositorio).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Autocompletado y generación de código en IDE local: con cuantizaciones IQ4_XS o Q4_K_M (5,0–5,4 GiB) el modelo cabe en GPUs de consumo de 8–12 GB y la decodificación especulativa MTP reduce la latencia percibida en el editor.
- Agentes de programación con tool calling: el soporte de function calling y razonamiento multi-paso permite integrarlo en pipelines que ejecutan comandos, editan archivos o consultan APIs dentro de un bucle agéntico.
- Revisión y refactorización de código en CI/CD: puede ejecutarse en servidores con GPU modesta usando llama-server y procesar diffs o ficheros completos con contexto de hasta 32K tokens (configuración sugerida `-fitc 32768`).
- Asistente de atención al desarrollador: chat técnico multi-turno con contexto largo para documentación de APIs, depuración de errores y explicación de fragmentos de código.
- Análisis de capturas o diagramas técnicos: gracias a los proyectores mmproj, puede describir interfaces, diagramas de arquitectura o errores mostrados en pantalla.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: las cuantizaciones IQ2/IQ3 (3,2–4,3 GiB) permiten inferencia en GPUs de 6–8 GB o incluso en CPU con llama.cpp, manteniendo la aceleración MTP cuando hay VRAM suficiente.
- Evaluación comparativa de cuantizaciones: el repositorio incluye informes de divergencia KL que permiten elegir el punto de equilibrio tamaño/calidad para un presupuesto de VRAM concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí reporta métricas cualitativas de la decodificación especulativa: tasa de aceptación del draft MTP de aproximadamente 0,6–0,7; `--spec-draft-n-max 2` resultó consistentemente mejor que el valor por defecto 3, y valores de 1 o ≥4 fueron más lentos. En 8 GB de VRAM, con `-ub 1024` o `-ub 2048` la generación con MTP cayó a ~22 t/s, recomendándose mantener `-ub 512`.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,4 GB (IQ2_XS) y ~7,6 GB (Q6_K) solo para pesos; añadir overhead de contexto KV (el ejemplo usa `-ctk q8_0 -ctv q8_0` con `-fitc 32768`).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4–Q6; A100/H100 no son necesarias para un modelo de 9B.
- Cabe en GPU de consumo: sí, desde 8 GB con cuantizaciones IQ2/IQ3 y micro-batch por defecto (`-ub 512`); 12 GB permiten Q4_K_M con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de `--spec-type draft-mtp`; también compatible con Ollama y otros frontends basados en llama.cpp, aunque la decodificación especulativa MTP requiere una build reciente de llama.cpp.
- Latencia y throughput: no se publican cifras absolutas de tokens/s; el autor solo indica que con MTP y `-ub 1024/2048` en 8 GB se observaron ~22 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTP embebido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OxCoder-9B-i1-MTP-GGUF (este) | 9B | no disponible | Sí (injertado, aceptación ~0,6–0,7) | Apache 2.0 | Hugging Face, GGUF |
| mradermacher/OxCoder-9B-i1-GGUF | 9B | no disponible | No | Apache 2.0 | Hugging Face, GGUF |
| a4lg/Qwen3.5-9B-MTP-ONLY-GGUF | 9B (solo bloque MTP) | no disponible | Sí (donante) | no disponible | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B | 9B | no disponible | Sí (original) | no disponible | Hugging Face |

La ventaja diferencial de este repositorio frente a mradermacher/OxCoder-9B-i1-GGUF es la inclusión del bloque MTP sin necesidad de cargar un draft model aparte; frente a Qwen3.5-9B, está especializado en código y flujos agénticos.

## Limitaciones y advertencias

- El bloque MTP fue entrenado sobre Qwen3.5-9B, no sobre OxCoder-9B; la aceptación del draft (~0,6–0,7) es inferior a la que tendría un draft head específico del modelo.
- Requiere una build de llama.cpp con soporte `--spec-type draft-mtp`; versiones antiguas rechazarán el archivo o ignorarán el bloque MTP.
- El script original de injerto (`convert.py` de @buzz) fallaba con la arquitectura `qwen35` por la clave `qwen35.attention.recurrent_layers`; el autor lo extendió, pero conviene verificar la integridad de los archivos en despliegues críticos.
- Se eliminaron cuantizaciones (IQ1_S, IQ1_M, IQ2_XXS, Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL, Q4_1) por degradación excesiva o por ser superadas por cuantizaciones más pequeñas, según pruebas de divergencia KL realizadas sobre Qwen3.5-9B-Unloop (arquitectura compartida, no sobre este modelo).
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 y los componentes derivados pueden tener condiciones adicionales que conviene revisar antes de producción.
- El recuento de parámetros (9B) no está verificado y el tamaño del repo (115,7 GB) corresponde al conjunto de todas las cuantizaciones, no a un único archivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/OxCoder-9B-i1-MTP-GGUF
- Modelo base (cuantizaciones): https://huggingface.co/mradermacher/OxCoder-9B-i1-GGUF
- Modelo original OxCoder-9B: https://huggingface.co/OrionLLM/OxCoder-9B
- Donante del bloque MTP: https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyectores de visión: https://huggingface.co/mradermacher/OxCoder-9B-GGUF
- Script de injerto MTP: https://gist.github.com/buzz/1c439684d5e3f36492ae9f64ef7e3f67
- Informe KL-divergence (wiki): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe KL-divergence (arc, mmlu, wiki): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
