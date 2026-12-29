# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF es una versión cuantizada en formato GGUF del ajuste fino de Muse-Glimmer-1.5-30B (meta-models), un modelo multimodal de 30B parámetros, especializado en programación agéntica y razonamiento mediante destilación de trazas de Claude Fable 5.1 Max. El autor del repositorio es verycoololiver y la licencia publicada es Apache-2.0.

El modelo base ha sido ajustado con datos de dos datasets de trazas de razonamiento y depuración de código, y la versión GGUF incorpora múltiples cuantizaciones calibradas con imatrix, incluyendo una build GPTQ de precisión mixta diseñada para caber en GPU de 8 GB de VRAM. La página del modelo declara una mejora en la loss de trazas de código (de 0,6053 a 0,3619) y en EvalPlus pass@1 (de 87,5% a 89,6%) respecto al modelo base.

El interés actual del modelo radica en la combinación de: código abierto (Apache-2.0), soporte multimodal de visión, cuantizaciones que permiten ejecutarlo en hardware de consumo (hasta 4-8 GB de VRAM con offload híbrido), y compatibilidad con ecosistemas locales como llama.cpp, Ollama y LM Studio para flujos de agentes de programación (Cline, Roo Code, OpenCode).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; el modelo base se describe como multimodal con backbone de texto + mmproj de visión) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32K verificados en la build True 8GB; soporte de 64K-131K mencionado para usos de programación con KV cache cuantizada; el valor máximo nativo no se especifica |
| Tipos de cuantizacion | GGUF con imatrix: Q4_K_M, IQ4_XS, IQ3_M, Q5_K_M, Q6_K, Q8_0, y una cuantización GPTQ de precisión mixta (True8GB) |
| Idiomas soportados | Inglés (en) según los metadatos del modelo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio; PEFT/LoRA en repositorios separados) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (destilación) del base `meta-models/Muse-Glimmer-1.5-30B`, que es un modelo multimodal de tipo image-text-to-text. Según la model card, el fine-tuning se aplicó sobre el backbone de texto, dejando intactas las capacidades de visión y vídeo, que se distribuyen como archivos `mmproj` (BF16 y Q8_0) en el mismo repositorio.

El proceso de fusión se realizó en FP32 sobre 416 proyecciones lineales en 52 capas, con `mean |ΔW| = 6,45e-06` y `max |ΔW| = 0,0002`, sin NaN/Inf. Los datos de entrenamiento provienen de dos datasets con trazas de razonamiento y depuración de código de Claude Fable 5.1 Max (`MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x` y `DSFFGFG456/fable-5-coding-and-debugging-traces`). La model card no detalla el número total de tokens de entrenamiento ni si se aplicó RLHF/DPO adicional. Se menciona soporte para `reasoning_effort` configurable (low, medium, high, xhigh) y compatibilidad con decodificación especulativa mediante un drafter externo (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`), aunque este último no forma parte de este repositorio.

## Capacidades

- Generación de texto y razonamiento paso a paso (razonamiento agéntico con etiquetas think y control de profundidad mediante `reasoning_effort`).
- Programación y depuración de código: edición multi-archivo, refactorización y resolución de errores con trazas de codificación de un modelo tipo Claude Fable 5.1 Max.
- Soporte multimodal de visión e imagen-texto (pipeline `image-text-to-text`), con archivos mmproj incluidos para procesar imágenes.
- Tool calling y uso como endpoint compatible con OpenAI para integrarse en agentes de programación (Cline, Roo Code, OpenCode).
- Razonamiento multi-paso y ejecución de tareas agénticas con contexto largo (hasta 64K-131K con KV cuantizada en configuraciones concretas).
- Capacidad de conversación multi-turno.
- Cuantizaciones optimizadas para hardware de consumo, incluyendo una build GPTQ para 8 GB de VRAM.
- Idiomas: inglés únicamente según la model card.

## Casos de uso

- Agentes de programación locales: el modelo se puede servir con `llama-server` y conectarse a Cline, Roo Code u OpenCode mediante endpoint OpenAI-compatible (`http://127.0.0.1:8080/v1`), permitiendo edición y depuración de código en local sin enviar código a la nube.
- Depuración automática de errores en proyectos reales: las trazas de entrenamiento de depuración hacen al modelo adecuado para analizar logs, proponer correcciones y validar parches; la cuantización Q4_K_M permite ejecutarlo en GPUs de 24 GB con contextos de 64K.
- Razonamiento asistido en entornos con 8 GB de VRAM: la build `true8gb-gptq` (7,50 GiB) cabe en una Tesla T4 con 16K f16 KV o 32K q8_0 KV, y también en GPUs de consumo de 8 GB, lo que permite usar el modelo en estaciones de trabajo modestas.
- Análisis de imágenes con texto: gracias a los archivos `mmproj`, el modelo puede describir capturas de pantalla, diagramas o interfaces de usuario y generar explicaciones o código a partir de ellas, por ejemplo para convertir diseños en componentes frontend.
- Refactorización multi-archivo: el contexto extendido (64K-131K con KV q4_1) permite cargar varios archivos de un proyecto y aplicar cambios coherentes entre ellos, útil en pipelines de CI/CD que sugieren parches.
- Asistente técnico con razonamiento configurable: el parámetro `reasoning_effort` permite ajustar la profundidad de razonamiento (medium para ediciones rápidas, high/xhigh para depuración compleja), lo que resulta práctico en herramientas interactivas donde se equilibra latencia y calidad.
- Prototipado en Apple Silicon: las cuantizaciones IQ4_XS (14,17 GiB) e IQ3_M (11,94 GiB) caben en Macs de 16 GB de RAM unificada, permitiendo experimentación local con modelos de 30B en portátiles.

## Benchmarks y rendimiento

Los únicos datos comparativos publicados en la model card son respecto al modelo base sin ajustar:

| Metrica | Base | Ajuste Fable 5.1 Coder Distill | Diferencia |
|---|---|---|---|
| Loss en trazas de codigo Fable 5.1 (held-out) | 0,6053 | 0,3619 | -40,2% |
| EvalPlus combined execution pass@1 | 87,5% | 89,6% (43/48) | +2,1 puntos |
| Cierre limpio de razonamiento (`to=self`) | no disponible | 100% | no disponible |
| Longitud de trazas de razonamiento | no disponible | -13,1% | no disponible |
| WikiText-2 PPL (build True8GB GPTQ) | no disponible | 9,4096 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 7,50 GiB (True8GB GPTQ, verificado con 7.603 MiB @ 16K f16 KV y 7.597 MiB @ 32K q8_0 KV en una Tesla T4) hasta 15,77 GiB (Q4_K_M). Las cuantizaciones intermedias: IQ3_M 11,94 GiB, IQ4_XS 14,17 GiB; Q5_K_M, Q6_K y Q8_0 no tienen tamaño detallado en la información disponible.
- GPUs recomendadas: Q4_K_M para 24 GB+ de VRAM/RAM; IQ4_XS o IQ3_M para máquinas de 16 GB; True8GB GPTQ para GPUs de 8 GB (Tesla T4 y similares) o GPUs de consumo de 8 GB; offload híbrido en 6 GB y 4 GB.
- Caben en GPU de consumo: sí, en GPUs de 8 GB (build True8GB), 16 GB (IQ3_M/IQ4_XS) y 24 GB (Q4_K_M); también en Macs de 16 GB de RAM unificada.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/...`), LM Studio (búsqueda directa del repo). Para contextos largos, se recomienda `-ctk q4_1 -ctv q4_1` y `-fa on`.
- Latencia y throughput: no disponibles. Se menciona una mejora de 2-3x en decode si se empareja con el drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` mediante decodificación especulativa, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill (este) | 27,8B totales | hasta 32K verificado en True8GB; 64K-131K con KV cuantizada | Apache-2.0 | GGUF en HF, Ollama, LM Studio | Fine-tune de código con visión; cuantizaciones para 4-8 GB de VRAM |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,8B totales | no disponible | Apache-2.0 | modelo base en HF | Base multimodal sin destilación de código; el ajuste mejora pass@1 de 87,5% a 89,6% |
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA | 27,8B + LoRA (~200 MB) | igual que el base | Apache-2.0 | LoRA PEFT y GGUF-LoRA | Requiere `--lora` en llama.cpp; menor tamaño del repositorio, misma calidad esperada |
| Muse-Glimmer-1.5-30B-8GB-GGUF | 27,8B totales | no disponible | Apache-2.0 | GGUF en HF | Versión base sin ajuste en 8 GB, para quien no necesita el fine-tune de código |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la model card; al ser un modelo entrenado principalmente con trazas de código en inglés, es probable que tenga menor calidad en otros dominios e idiomas, aunque esto no está cuantificado.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar código o explicaciones plausibles pero incorrectas; se recomienda validación en CI/CD y tests unitarios antes de aplicar parches.
- Limitaciones de idioma: los metadatos indican inglés (`en`) únicamente; el rendimiento en español u otros idiomas no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de destilación (trazas de Claude Fable 5.1 Max), cuya licencia y términos de uso no se detallan en la información disponible; existe un riesgo legal a valorar por el origen de los datos de destilación.
- Caveat de LM Studio: la plantilla Jinja heredada de Meta puede fallar con `is not sameas false`; el autor incluye un parche en la build True8GB, pero en otras builds puede ser necesario editar manualmente la plantilla (3 líneas).
- Contexto: aunque se mencionan ventanas de 64K-131K, estas requieren KV cache cuantizada (q4_1) y no están verificadas con precisión en todas las configuraciones; la verificación publicada llega a 32K q8_0.
- Repositorio grande: 131,2 GB, lo que puede dificultar la descarga y el almacenamiento; se recomienda descargar solo el archivo de cuantización deseado.
- Vision: el fine-tune solo actualizó el backbone de texto; el rendimiento de visión no se ha re-evaluado y podría diferir del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Guía y cuantizaciones del modelo: https://obstudio.org/models/muse-glimmer-1.5-30b/
- Todos los modelos del autor: https://obstudio.org/models/
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión LoRA GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Pesos PEFT/LoRA: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Versión base 8 GB: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de trazas de código: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
