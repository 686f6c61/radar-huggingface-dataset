# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF es un ajuste fino del modelo Qwen2.5-Coder-7B orientado a tareas de fill-in-the-middle (FIM) sobre documentos Markdown en ingles. Lo desarrolla OpenInline, un proyecto centrado en autocompletado inline local para editores como VS Code, y se distribuye como cuantizaciones GGUF listas para usar con llama.cpp.

El modelo resuelve un problema concreto: sugerir inserciones cortas en documentacion tecnica, notas o informes leyendo el texto anterior y posterior al cursor. Se entrenó sobre tres conjuntos de datos propios (OpenInline-FIM, Markdown-Decisions y Markdown-Practice) a partir del checkpoint BF16 del mismo autor, y se ofrece en dos cuantizaciones: Q4_K_M (4,68 GB) y Q8_0 (8,10 GB).

Es relevante porque demuestra un caso de uso muy especifico (FIM de Markdown en ingles) con evaluaciones internas publicadas, y porque permite ejecutar el autocompletado completamente en local sin servicios en la nube. El contexto, la arquitectura interna y los datos de entrenamiento detallados no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4,68 GB) y Q8_0 (8,10 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen2.5-Coder-7B en BF16, cuantizado posteriormente a GGUF. La model card no detalla la arquitectura interna (transformer denso, atencion, etc.), aunque al derivar de Qwen2.5-Coder-7B se corresponde con la familia Qwen2.5-Coder. Los parametros totales registrados en el Hub son 7.615.616.512.

El entrenamiento se realizo sobre tres datasets del propio autor: OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. La model card menciona que en desarrollo una "dosis de rehearsal" mas alta produjo menos conjeturas no soportadas, pero dejaba con frecuencia los bloques de codigo sin cerrar, lo que indica un proceso de ajuste iterativo con compromisos explicitos entre abstenerse y completar formato. No se indican el numero de tokens de entrenamiento ni el uso de RLHF o DPO. El modelo utiliza el formato FIM nativo de Qwen con las etiquetas fim_prefix, fim_suffix y fim_middle.

## Capacidades

- Generacion de texto en ingles con formato Markdown.
- Fill-in-the-middle (FIM): sugiere una insercion corta a partir del texto anterior y posterior al cursor.
- Completado de campos y valores en documentacion tecnica, notas e informes.
- Completado de formato Markdown: tablas, bloques de codigo, listas e indentacion (aunque con carencias documentadas).
- Integracion con clientes conversacionales y endpoints compatibles (`endpoints_compatible`, `conversational`).
- No se documentan capacidades de razonamiento general, matematicas, vision, tool calling ni agentes; el modelo esta optimizado para inserciones cortas con un limite de 24 tokens en la evaluacion publicada.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se integra mediante la extension OpenInline y un servidor local llama-server, sugiriendo texto al pulsar Tab mientras se edita Markdown en ingles.
- Redaccion de documentacion tecnica: completar frases y campos en guias o README a partir del contexto anterior y posterior, con revision humana obligatoria.
- Mantenimiento de notas y reportes: rellenar valores en plantillas como directorios, rutas o fechas cuando ambos lados del cursor aportan evidencia.
- Completado de tablas Markdown: sugerir celdas o separadores en tablas existentes, aunque el autor advierte de que v0.2.0 deja mas huecos de formato vacios que la version anterior.
- Edicion asistida sin conexion: al ejecutarse en local con llama.cpp, las peticiones de completado no salen de la maquina, lo que resulta adecuado para entornos con requisitos de privacidad.
- Evaluacion y benchmarking de FIM: el modelo y sus checksums permiten reproducir la evaluacion local de 600 prompts publicada por el autor para comparar cuantizaciones.

## Benchmarks y rendimiento

La model card publica evaluaciones internas sobre 600 prompts (72 huecos de escritura natural, 144 tareas de formato, 384 peticiones de 24 escenarios ficticios). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Check (Q8_0) | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Useful writing | 46 / 72 | 49 / 72 | +3 |
| Exact formatting | 107 / 132 | 99 / 132 | −8 |
| Intact stops | 10 / 12 | 11 / 12 | +1 |
| Exact fields | 147 / 192 | 183 / 192 | +36 |
| Unsupported offers (menor es mejor) | 188 / 192 | 57 / 192 | −131 |
| Corrections after cursor | 19 / 24 | 22 / 24 | +3 |
| Partial stops | 2 / 48 | 22 / 48 | +20 |

| Check (Q4_K_M) | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Useful writing | 47 / 72 | 49 / 72 | +2 |
| Exact formatting | 109 / 132 | 99 / 132 | −10 |
| Intact stops | 10 / 12 | 11 / 12 | +1 |
| Exact fields | 151 / 192 | 180 / 192 | +29 |
| Unsupported offers (menor es mejor) | 188 / 192 | 52 / 192 | −136 |
| Corrections after cursor | 18 / 24 | 22 / 24 | +4 |
| Partial stops | 1 / 48 | 22 / 48 | +21 |

Ademas, la model card indica que Q4_K_M registro 14 alertas factuales frente a 10 de Q8_0 en los mismos 72 prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para Q4_K_M (4,68 GB de pesos) y unos 8,5-9 GB para Q8_0 (8,10 GB de pesos), sin contar la cache KV.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU profesionales como A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB para Q4_K_M y 10-12 GB para Q8_0.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), extension OpenInline para VS Code; el autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion se realizo con decodificacion greedy y un limite de 24 tokens por sugerencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF | ~7,6B | no disponible | FIM en Markdown, ingles | Apache 2.0 | GGUF en HF |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16 | ~7,6B | no disponible | FIM en Markdown, ingles | Apache 2.0 | BF16 en HF |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA | ~7,6B (base) | no disponible | FIM en Markdown, ingles | Apache 2.0 | LoRA en HF |
| Qwen2.5-Coder-7B (base) | ~7,6B | no disponible | Generacion de codigo general | Apache 2.0 | HF |

Los modelos comparables de la misma familia (BF16, LoRA, MLX-8bit y MLX-4bit) son variantes del mismo ajuste fino en distintos formatos. No se dispone de datos de benchmarks frente a Qwen2.5-Coder-7B base ni frente a otros modelos FIM en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: el autor advierte de que el modelo puede completar valores inciertos, ignorar correcciones, repetir texto cercano o detenerse demasiado pronto; nunca debe usarse una sugerencia para establecer un hecho.
- Evaluacion limitada: los resultados publicados corresponden a inserciones cortas en ingles con un tope de 24 tokens; generacion larga, otros idiomas y chat quedan fuera de la evaluacion.
- Formato: v0.2.0 deja mas huecos de formato vacios que v0.1.0-rc1; hay que revisar separadores de tablas, bloques de codigo e indentacion. Los clientes en streaming pueden eliminar un espacio inicial generado por el modelo.
- Abstención: este checkpoint priorizo la escritura cotidiana y el formato Markdown sobre una abstención mas fuerte.
- Idiomas: solo ingles; no se garantiza calidad en castellano u otros idiomas.
- Licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Produccion: la model card recomienda mantener la revision humana activada y no confiar en las sugerencias para datos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- Documentacion: https://docs.openinline.dev/
- Proveedor llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Inicio rapido: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown-Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice
