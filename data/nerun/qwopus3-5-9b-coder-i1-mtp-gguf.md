# nerun/Qwopus3.5-9B-Coder-i1-MTP-GGUF

## Resumen

Qwopus3.5-9B-Coder-i1-MTP-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario nerun sobre el modelo Qwopus3.5-9B-Coder (de Jackrong), un fine-tuning de Qwen3.5-9B orientado a programación agéntica, uso de herramientas y razonamiento. El valor añadido de este repositorio no es el modelo en sí, sino que cada fichero GGUF incorpora un bloque MTP (Multi-Token Prediction) embebido que habilita decodificación especulativa en llama.cpp mediante `--spec-type draft-mtp`.

El bloque MTP (`blk.32.*`) no se ha entrenado sobre Qwopus3.5-9B-Coder: se ha transplantado tensor a tensor, sin entrenamiento, desde Qwen3.5-9B-MTP-ONLY-GGUF de a4lg, que a su vez lo extrajo de Qwen3.5-9B original. Al compartir `token_embd` y `output` con el modelo principal, el sobrecoste por fichero es de apenas ~0,2 GiB, mucho menor que cargar un modelo draft separado. Se incluyen además los proyectores de visión (mmproj) tomados de mradermacher/Qwopus3.5-9B-Coder-GGUF, entrenados para este modelo.

El repositorio ofrece 14 cuantizaciones desde IQ2_XS (3,4 GiB) hasta Q6_K (7,2 GiB), con licencia Apache 2.0. Es relevante para desarrolladores que quieran acelerar la generación en local con llama.cpp sin sacrificar VRAM adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (arquitectura `qwen35` en llama.cpp), con capas de atención completa y capas recurrentes/SSM; bloque MTP adicional en `blk.32` |
| Parametros totales | No disponible (el nombre del modelo indica 9B, dato no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso fija `-c 0` y `-fitc 32768`) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix i1 para el modelo principal; Q4_K_M/Q5_K_M/Q6_K para el bloque MTP) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con bloque MTP embebido y proyectores de visión mmproj) |

## Arquitectura y entrenamiento

El modelo principal es Qwopus3.5-9B-Coder, un fine-tuning de Qwen3.5-9B para programación agéntica, tool calling y razonamiento. La arquitectura `qwen35` combina capas de atención completa con capas recurrentes (etiquetas `ssm_*` en el grafo de llama.cpp), lo que explica el error de longitud de array `qwen35.attention.recurrent_layers` que apareció al transplantar el bloque MTP. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica de este repositorio es el injerto del bloque MTP: se ha copiado tensor a tensor desde Qwen3.5-9B-MTP-ONLY-GGUF con el script `convert.py` de @buzz (método 2 del README de a4lg), extendiendo los arrays por capa para añadir `False` en la capa MTP (que es de atención completa, con `attn_q/k/v/output` y sin tensores `ssm_*`). El resultado permite decodificación especulativa con un único fichero, sin modelo draft aparte. Como el cabezal MTP se entrenó sobre Qwen3.5-9B y no sobre el Coder, la tasa de aceptación del draft puede ser inferior a la de un cabezal específico.

## Capacidades

- Generación de texto y razonamiento conversacional (etiquetas think según los tags del repositorio).
- Programación y generación de código (fine-tuning específico para coder).
- Tool calling / function calling y uso agéntico en varios pasos.
- Capacidades de visión mediante los proyectores mmproj incluidos, tomados de mradermacher/Qwopus3.5-9B-Coder-GGUF y entrenados para este modelo.
- Decodificación especulativa integrada con MTP en llama.cpp (`--spec-type draft-mtp`), con `--spec-draft-n-max 2` recomendado por el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación en local: con cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB) cabe en GPU de consumo de 8-12 GB y ofrece generación acelerada por MTP, adecuado para autocompletado y edición de código en IDE sin conexión.
- Agentes de código con tool calling: el fine-tuning para agentic coding y tool use permite integrar el modelo en bucles de ejecución de herramientas (lectura de ficheros, ejecución de tests) en pipelines de CI/CD o entornos de desarrollo locales.
- Servidor de inferencia con llama-server: el ejemplo del autor (`-ngl auto -c 0 -fit on -fitc 32768 -fa on -ctk q8_0 -ctv q8_0`) configura un servidor con caché KV cuantizada a q8_0 y ventana de ajuste de 32768 tokens, útil para atención al cliente o asistentes multi-turno con contexto largo.
- Análisis de capturas y diagramas: los proyectores de visión mmproj permiten consultar imágenes (capturas de error, diagramas de arquitectura) junto con el código, útil en soporte técnico de desarrollo.
- Despliegue en hardware limitado: las cuantizaciones IQ2_XS a IQ3_M (3,4-4,7 GB) permiten ejecutar el modelo en GPUs de 6-8 GB o incluso en CPU, con la penalización de calidad que documenta el autor (descartó IQ1_S, IQ1_M e IQ2_XXS por degradación excesiva).
- Evaluación comparativa de cuantizaciones: el autor aporta informes de KL-divergence sobre Qwen3.5-9B-Unloop (misma arquitectura) que permiten elegir el punto de equilibrio tamaño/calidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí documenta pruebas de KL-divergence sobre Qwen3.5-9B-Unloop (arquitectura compartida) que justifican la eliminación de ciertas cuantizaciones (IQ1_S, IQ1_M, IQ2_XXS por degradación; Q2_K_S, Q3_K_S, IQ3_S, Q3_K_M, Q4_0, IQ4_NL, Q4_1 por ser igualadas o superadas por cuantizaciones más pequeñas). No se aportan cifras de throughput ni de tasa de aceptación del draft MTP.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del fichero más el overhead de contexto. Con Q4_K_M (5,5 GiB / ~5,9 GB) y caché KV q8_0 se puede operar en 8 GB de VRAM; IQ3_M (4,4 GiB) o IQ2_M (3,6 GiB) para GPUs de 6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090, A100/H100 para mayor contexto o concurrencia. El autor probó explícitamente en 8 GB de VRAM.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ2_XS (3,4 GiB) hasta Q6_K (7,2 GiB) en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp/llama-server con soporte de MTP draft (`--spec-type draft-mtp`), requerido. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Notas de rendimiento del autor: `--spec-draft-n-max 2` fue consistentemente mejor que el valor por defecto 3; valores de 1 o >=4 resultaron más lentos. En 8 GB de VRAM, mantener `-ub 512` (con `-ub 1024` o `-ub 2048` la generación con MTP se degradó por falta de VRAM para las capas bajo `-fit on`).
- Latencia y throughput: no disponibles (sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTP embebido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nerun/Qwopus3.5-9B-Coder-i1-MTP-GGUF | ~9B (no verificado) | no disponible | Sí (transplantado de Qwen3.5-9B) | Apache 2.0 | GGUF, 14 cuantizaciones |
| mradermacher/Qwopus3.5-9B-Coder-i1-GGUF | ~9B | no disponible | No | Apache 2.0 | GGUF (modelo base de este repo) |
| a4lg/Qwen3.5-9B-MTP-ONLY-GGUF | bloque MTP aislado | no disponible | Sí (solo bloque) | no disponible | GGUF (donante del MTP) |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Sí (original) | no disponible | Pesos originales |

La ventaja diferencial frente a mradermacher/Qwopus3.5-9B-Coder-i1-GGUF es la decodificación especulativa sin modelo draft separado; frente a Qwen3.5-9B, el fine-tuning para coder y agentic. No hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- El bloque MTP se entrenó sobre Qwen3.5-9B, no sobre Qwopus3.5-9B-Coder: la tasa de aceptación del draft puede ser menor que con un cabezal específico.
- El injerto se hizo sin entrenamiento (copia tensor a tensor); no hay garantía de que el cabezal MTP sea óptimo para las distribuciones de salida del Coder.
- Requiere una build de llama.cpp con soporte de MTP draft (`--spec-type draft-mtp`); builds sin esa opción no cargarán o ignorarán el bloque.
- No se debe pasar el fichero también como `--model-draft`; el bloque ya está embebido.
- Las cuantizaciones IQ1_S, IQ1_M e IQ2_XXS se eliminaron por degradación excesiva; el autor recomienda no usarlas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los habituales de un modelo de ~9B cuantizado.
- Idiomas soportados y longitud de contexto: no disponibles; verificar en la model card del modelo base antes de uso en producción.
- La licencia Apache 2.0 del repositorio de cuantizaciones no necesariamente cubre los pesos base; verificar la licencia de Qwopus3.5-9B-Coder y Qwen3.5-9B para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/Qwopus3.5-9B-Coder-i1-MTP-GGUF
- Modelo base GGUF (mradermacher): https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-i1-GGUF
- Modelo Qwopus3.5-9B-Coder (Jackrong): https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Donante del bloque MTP (a4lg): https://huggingface.co/a4lg/Qwen3.5-9B-MTP-ONLY-GGUF
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyectores de visión (mmproj): https://huggingface.co/mradermacher/Qwopus3.5-9B-Coder-GGUF
- Script convert.py de @buzz: https://gist.github.com/buzz/1c439684d5e3f36492ae9f64ef7e3f67
- Informe KL-divergence (wiki, 160 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28wiki%29.md
- Informe KL-divergence (arc, mmlu, wiki, 64 chunks): https://huggingface.co/nerun/Qwen3.5-9B-Unloop-i1-MTP-GGUF/blob/main/docs/kld_report%20%28arcc%2C%20mmlu%2C%20wiki%29.md
