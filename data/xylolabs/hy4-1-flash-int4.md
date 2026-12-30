# Xylolabs/Hy4.1-flash-INT4

## Resumen

Hy4.1-flash-INT4 es una cuantización en INT4 del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs para su uso con vLLM. El modelo base es un transformer MoE de 220.000 millones de parámetros totales (de los cuales 64.000 millones corresponden a tablas Engram de memoria) con 12.000 millones de parámetros activos por token, orientado a razonamiento, código, uso de herramientas y entrada de texto e imágenes. Esta versión cuantizada reduce el repositorio a 153,4 GB, unos 62 GB menos que el fichero INT4 oficial de Tencent, y declara una divergencia KL entre un 32 % y un 41 % inferior en cuatro textos de prueba.

La relevancia de esta ficha radica en que permite desplegar un MoE multimodal de gran tamaño con una sola GPU H200: los pesos ocupan 90,4 GiB de VRAM y las tablas Engram requieren 64,7 GB de memoria principal. Incluye soporte de decodificación especulativa mediante un modelo borrador (DFly), modo de pensamiento desactivable por petición y parsers específicos (`hy_v4`) para tool calling y razonamiento en vLLM.

El modelo está publicado bajo la Tencent Hy License v1.0, igual que el modelo original, y solo declara soporte para inglés y chino. Su fecha de creación es el 24 de diciembre de 2026 y la actualización más reciente es del 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con tablas Engram; familia `hy_v4_flash` |
| Parametros totales | 91.749.579.309 según metadatos del Hub; 220.000 millones según la model card del modelo base, de los cuales 64.000 millones son parámetros Engram |
| Parametros activos | 12.000 millones (modelo base) |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo en vLLM con `--max-model-len 131072`) |
| Tipos de cuantizacion | INT4 con `compressed-tensors` (formato publicado); el autor ofrece además NVFP4, GGUF (con variantes IQ3_XXS e IQ3_S), MLX 4-bit, EXL3 3.0 bpw, Sushi STQ 4 bpw, Basalt y Strata |
| Idiomas soportados | Inglés (`en`) y chino (`zh`) |
| Licencia | `tencent-hy-license` (Tencent Hy License, Version 1.0) |
| Formato de pesos | `safetensors` (repo de 153,4 GB); librería declarada: vLLM |
| Pipeline | `image-text-to-text` |
| Backend de atención | `FLASHMLA_SPARSE` |
| Parsers en vLLM | `--tool-call-parser hy_v4` y `--reasoning-parser hy_v4` |
| Modelo base | `tencent/Hy4.1-flash` (relación: cuantizado) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un Mixture of Experts con 220.000 millones de parámetros totales, de los que 64.000 millones corresponden a parámetros Engram, y 12.000 millones activos por token. La atención usa un backend MLA disperso (`FLASHMLA_SPARSE` en vLLM), lo que encaja con una arquitectura de atención latente multi-cabeza con sparsity. La model card del modelo base no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La cuantización de Xylolabs se apoya en el módulo `compressed-tensors` de vLLM y produce un fichero INT4 compatible con el parser `hy_v4`. Frente al INT4 publicado por Tencent, la model card reporta una divergencia KL desde el modelo BF16 de 0,0303 en respuestas propias, 0,0511 en WikiText-2, 0,0513 en un conjunto reservado y 0,0304 en modo de pensamiento, con una coincidencia top-1 del 96,4 %. El despliegue admite decodificación especulativa con el modelo borrador DFly: con `num_speculative_tokens: 7` el throughput de una sola petición pasa de 96 a 143 tokens por segundo. El razonamiento se puede desactivar por petición mediante `chat_template_kwargs` con `reasoning_effort: "no_think"`.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable o desactivable por petición.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Generación de código, con foco declarado en desarrollo frontend.
- Uso de ordenador (computer use) y tareas interactivas de agente, según las mejoras destacadas en la model card del modelo base.
- Tool calling y function calling, con parser dedicado `--tool-call-parser hy_v4` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y flujos de agente, con parser de razonamiento específico `--reasoning-parser hy_v4`.
- Capacidades multilingües limitadas a inglés y chino.
- Tareas de conocimiento cotidiano ("everyday knowledge work") según la model card del base.
- Decodificación especulativa con modelo borrador DFly para reducir latencia en peticiones individuales.
- Compatibilidad con la API OpenAI de vLLM (`--served-model-name`).

## Casos de uso

- Atención al cliente multi-turno: con 131.072 tokens de contexto y modo de pensamiento desactivable, el modelo puede gestionar conversaciones largas manteniendo latencia baja cuando no se necesita razonamiento explícito.
- Agentes de automatización de escritorio (computer use): el modelo base declara mejoras específicas en esta tarea, y el parser `hy_v4` de tool calling permite encadenar acciones sobre interfaces.
- Desarrollo frontend asistido: la model card destaca mejoras en desarrollo frontend, por lo que encaja en generación y edición de código de interfaz con soporte de imágenes para comparar capturas de pantalla.
- Razonamiento sobre documentos con imágenes: al aceptar entrada image-text, sirve para extraer y razonar sobre capturas, diagramas o documentos escaneados en pipelines de análisis.
- Servicio de inferencia en producción con vLLM: el despliegue documentado sobre una sola H200 con 90,4 GiB de VRAM y 64,7 GB de RAM para las tablas Engram permite servir el modelo con la API OpenAI y `--max-num-seqs 16`.
- Evaluación de calidad de cuantizaciones: los datos de divergencia KL y top-1 publicados permiten usar esta variante como referencia al comparar otras cuantizaciones del mismo modelo base (NVFP4, GGUF, MLX, EXL3).
- Investigación sobre MoE con memoria externa: las tablas Engram de 64.000 millones de parámetros fuera de la VRAM son un caso de estudio de arquitecturas híbridas memoria-GPU que requieren gestionar 64,7 GB de RAM del sistema.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí publica métricas de fidelidad de la cuantización frente al modelo BF16 en una H200:

| Metrica | Valor |
|---|---|
| Tamano del repo | 153,4 GB |
| Divergencia KL, respuestas propias | 0,0303 |
| Divergencia KL, WikiText-2 | 0,0511 |
| Divergencia KL, conjunto reservado | 0,0513 |
| Divergencia KL, modo de pensamiento | 0,0304 |
| Coincidencia top-1 | 96,4 % |
| Throughput de una petición (sin especulación) | 96 tokens/s |
| Throughput de una petición (DFly, 7 tokens especulativos) | 143 tokens/s |

No se han publicado resultados de benchmarks de tareas (razonamiento, código, matemáticas, visión) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 90,4 GiB en GPU con los pesos INT4, más 64,7 GB de memoria principal para las tablas Engram.
- Configuración de referencia del autor: una sola GPU H200 con `--max-model-len 131072`, `--max-num-seqs 16` y `--gpu-memory-utilization 0.92`.
- Tarjeta de 24 GB con 64 GB de RAM: el autor recomienda la variante GGUF `IQ3_XXS`.
- Tarjeta de 32 GB: el autor indica la variante GGUF `IQ3_S`, sin ejecución verificada ("calculated, not run").
- No cabe en GPU de consumo para la variante INT4 vLLM de este repositorio; solo las variantes GGUF de menor precisión están indicadas para tarjetas de 24 GB y 32 GB.
- Opciones de despliegue: vLLM con la imagen Docker `vllm/vllm-openai:hy41-flash` o `vllm serve` sobre un build que incluya el commit `a8a0566`; el modelo base también documenta SGLang, Transformers y API compatible con OpenAI. No se documenta soporte de Ollama, llama.cpp ni TGI en la información disponible para esta variante, aunque las variantes GGUF y MLX existen en repositorios separados.
- Latencia y throughput: 96 tokens/s por petición sin decodificación especulativa y 143 tokens/s con DFly y 7 tokens especulativos, medidos en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Hy4.1-flash-INT4 | 220.000 M totales (91.749.579.309 en metadatos), 12.000 M activos | 131.072 tokens | KL de 0,0303 a 0,0513 frente a BF16; 96,4 % top-1; 96-143 tokens/s | Tencent Hy License v1.0 | Hugging Face, vLLM |
| Tencent Hy4.1-flash INT4 (referencia del autor) | Idéntica al base | no disponible | KL de 32 a 41 % superior al de Xylolabs según la model card | Tencent Hy License v1.0 | Hugging Face |
| Xylolabs Hy4.1-flash-NVFP4 | Idéntica al base | no disponible | "Más preciso todavía, pero más lento en prompts largos" según la model card | Tencent Hy License v1.0 | Hugging Face |
| Xylolabs Hy4.1-flash-GGUF (IQ3_XXS, IQ3_S) | Idéntica al base | no disponible | No disponible | Tencent Hy License v1.0 | Hugging Face |

Otras alternativas de la misma categoría (MoE multimodal de gran tamaño) no están evaluadas en la información disponible.

## Limitaciones y advertencias

- Solo declara soporte de inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización INT4 introduce una divergencia respecto al BF16 con un 3,6 % de discrepancia top-1 según los propios datos del autor.
- No se han publicado benchmarks de tareas estándar, por lo que la calidad en código, razonamiento o visión no se puede verificar más allá de las métricas de fidelidad.
- Riesgo de alucinación no cuantificado en la información disponible; el modo de pensamiento activado por defecto puede añadir latencia y tokens de salida no deseados si no se desactiva explícitamente.
- La licencia Tencent Hy License v1.0 tiene condiciones adicionales a una licencia abierta estándar; debe revisarse el texto completo en el fichero `LICENSE` antes de uso comercial.
- Los datos de precisión recogidos en la model card proceden del propio autor de la cuantización y se han medido en una H200; no hay verificación independiente en la información disponible.
- La variante GGUF para tarjeta de 32 GB está calculada y no ejecutada por el autor.
- El despliegue INT4 con vLLM exige un build concreto (commit `a8a0566`) y una imagen Docker específica; no funcionará con cualquier versión de vLLM.
- Las tablas Engram requieren 64,7 GB de RAM del sistema, un requisito que puede descartar servidores con poca memoria principal aunque tengan GPU suficiente.
- El número de descargas y likes (220 y 1 en el momento de la consulta) indica un uso muy temprano; el repositorio se creó el 24 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Model Zoo y guía de ejecución: https://modelzoo.xylolabs.com/m/hy4.1-flash-int4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Commit requerido de vLLM: https://github.com/vllm-project/vllm/commit/a8a0566cc6225723bf522cc023754ee02259dda3
- Variante GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- Variante EXL3 3.0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Variante Sushi STQ 4 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw
- Variante Basalt: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Variante Strata: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Variante NVFP4: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- Sitio oficial: https://hy.tencent.ai/research/hy4-flash
- Repositorio GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
