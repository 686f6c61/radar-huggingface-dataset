# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF es una cuantización GGUF de un modelo multimodal de 30.000 millones de parámetros derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `smoothovalrock`. El autor aplica sobre los pesos cuantizados de `oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF` un conjunto de deltas quirúrgicos propios ("Plato v2.5 ShortThink") que modifican el modo de razonamiento por defecto y añaden una proyección de rechazo post-norm, además de cabeceras de muestreo calibradas.

El objetivo declarado es ofrecer pesos autónomos que quepan en GPUs de 12 GB y 16 GB manteniendo el cuerpo `IQ*` calibrado en BF16 del modelo Ora sin doble cuantización. El repositorio incluye cuatro variantes de tronco (2,5 bpw y 3,1 bpw, en formatos Base y Compact), un LoRA FP32 de rango bajo, un borrador de decodificación especulativa DFlash-2 v5 y un proyector de visión ViT-G/14.

El modelo está orientado a generación de código, razonamiento, tool calling y entrada imagen-texto, con soporte únicamente de inglés. La licencia es mixta: los pesos base son Apache-2.0 y los deltas quirúrgicos del autor se publican bajo MITNC-1.0 (MIT con cláusula de exclusión de Claude).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención SWA; detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la configuración de ejemplo usa `-c 16384`) |
| Tipos de cuantizacion | GGUF: Ora 2.5bpw (8,27 GiB Base / 9,39 GiB Compact), Ora 3.1bpw (11,59 GiB), Q4_K (borrador y proyector INT4), Q5_K/Q6_K en capas quirúrgicas |
| Idiomas soportados | inglés (`en`) |
| Licencia | MITNC-1.0 para los deltas del autor; Apache-2.0 para los pesos base |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF v3 FP32, proyector mmproj GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de referencias a capas `ffn_down`, atención SWA (`attn_output`) y un proyector de visión `ViT-G/14`. El modelo base `meta-models/Muse-Glimmer-1.5-30B` no viene acompañado de información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles.

Las modificaciones del autor consisten en: (1) una proyección de reflexión circular en `ffn_down` y una proyección de rechazo post-norm ("clean-basis refusal projection"), aplicadas como deltas FP32 de rango 3 en 38 capas `ffn_down` y rango 2 en 29 capas SWA `attn_output`, empaquetadas en un LoRA de 13,97 MiB; (2) la fijación de `reasoning_effort = 'medium'` (32) en la plantilla de chat, sustituyendo el valor `xhigh` (512) del modelo original; (3) cabeceras de muestreo calibradas (`temp = 0.6`, `top_k = 40`, `top_p = 0.95`, `min_p = 0.01`); y (4) un borrador de decodificación especulativa DFlash-2 v5 con bloques paralelos de 15 tokens, comprimido a 1,02 GiB (Slim) o 1,75 GiB (Q4_K). El autor afirma que el cuerpo `IQ*` de Ora se preserva bit a bit sin doble cuantización.

## Capacidades

- Generación de texto y razonamiento en inglés con modo de pensamiento configurable (etiquetas think), fijado por defecto en esfuerzo `medium`.
- Generación de código: la model card reporta evaluaciones sobre HumanEval+ y MATH-500.
- Entrada multimodal imagen-texto mediante el proyector `ViT-G/14` (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`).
- Tool calling y function calling, según las etiquetas del repositorio.
- Decodificación especulativa con borrador DFlash-2 v5 (15 tokens por bloque, hasta 200,8 tok/s en un solo flujo según el autor).
- Variante "uncensored" / "heretic" mediante el LoRA opcional, que el autor describe como proyección de rechazo desactivada.
- Multilingüe: no; solo inglés.

## Casos de uso

- Asistente de código en local para equipos con GPU de 12-16 GB: la variante Compact (9,39 GiB) o la 3.1bpw (11,59 GiB) permiten ejecutar un modelo de 30B en una RTX 4070 Ti / 4080 o similar sin depender de la nube, con el borrador DFlash para reducir latencia en generación de código.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la plantilla de chat con `--jinja` permiten integrarlo en `llama-server` como endpoint OpenAI-compatible para tareas de autocompletado, revisión de parches o generación de tests.
- Análisis de capturas de pantalla y diagramas: con el proyector mmproj el modelo acepta imagen y texto, útil para extraer texto de capturas, describir diagramas de arquitectura o interpretar errores mostrados en pantalla.
- Evaluación de razonamiento matemático en local: los benchmarks reportados (MATH-500 al 98,40 %) lo hacen adecuado para asistencia en problemas de matemáticas de nivel competitivo, siempre que se valide con datos propios.
- Agentes multi-paso con herramientas: el modo de razonamiento `medium` y el tool calling permiten construir agentes que consulten APIs o ejecuten comandos, con la ventaja de que el borrador especulativo acelera las respuestas intermedias.
- Experimentación con alineación y rechazo: la variante con LoRA "heretic" y la proyección de rechazo permiten estudiar el comportamiento de modelos sin censura en entornos de investigación controlados.
- Despliegue en LM Studio / Ollama para uso personal: los ficheros Compact y 3.1bpw están pensados para carga en un clic sin flags adicionales.

## Benchmarks y rendimiento

El autor publica resultados evaluados con `llama-server` sobre NVIDIA H200, con `reasoning_effort = "medium"` y muestreo fijo (`temp = 0.6`, `top_k = 40`, `top_p = 0.95`, `min_p = 0.01`, `seed = 42`). Solo se dispone de cifras parciales en la model card:

| Benchmark | Ora 2.5bpw + LoRA | Ora 3.1bpw |
|---|---|---|
| HumanEval | 99,39 % | 98,78 % |
| MATH-500 | 98,40 % | 98,40 % |
| IFEval (Inst-Strict) | no disponible | 90,05 % |

No se han publicado en la información disponible resultados de MMLU, GSM8K ni comparativas con modelos externos. El autor menciona además evaluaciones sobre XSTest y AdvBench, pero sin cifras en el texto proporcionado. El rendimiento del borrador DFlash-2 v5 se reporta como 187,1 tok/s (Slim) y 200,8 tok/s (Q4_K) en un solo flujo, con una aceptación del 95,5 % en la versión Slim.

## Requisitos de hardware

- VRAM estimada (según el autor): 10-12 GB para Ora 2.5bpw Base + LoRA + DFlash Slim (9,30 GiB en disco); 12 GB para Compact (10,40 GiB con DFlash Slim); 16 GB para Ora 3.1bpw (12,61 GiB con DFlash Slim); 24 GB o más para la variante INT4-Q4_K de 14,61 GiB en el repositorio hermano.
- Proyector de visión opcional: +3,3 GiB de VRAM.
- GPU recomendadas: RTX 4070 Ti / 4080 / 4090 para las variantes de 12-16 GB; A100, H100 o H200 para evaluación y producción a gran escala. El autor evaluó en H200.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con las variantes Compact y 2.5bpw; en 16 GB con la 3.1bpw.
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama, OpenWebUI. La model card no menciona vLLM ni TGI para estos GGUF.
- Latencia y throughput: el autor reporta 187,1 tok/s (DFlash Slim) y 200,8 tok/s (DFlash Q4_K) en un solo flujo con decodificación especulativa; no se indican cifras sin borrador ni en modo batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora (este) | 30B | no disponible | MITNC-1.0 + Apache-2.0 | GGUF en HF |
| Muse-Glimmer-1.5-30B (base, `meta-models`) | 30B | no disponible | Apache-2.0 | HF |
| Muse-Glimmer-1.5-30B-Ora-GGUF (`oracomputing`) | 30B | no disponible | Apache-2.0 | GGUF en HF |
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF (`smoothovalrock`) | 30B | no disponible | MITNC-1.0 + Apache-2.0 | GGUF INT4-Q4_K, 14,61 GiB |

No se dispone en la información proporcionada de comparativas con modelos de otros autores de tamaño equivalente (por ejemplo, familias Qwen, Llama o Mistral de 30B), por lo que no se incluyen cifras de rendimiento cruzadas.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en`; no hay soporte multilingüe verificado.
- La variante "uncensored / heretic" desactiva mecanismos de rechazo mediante una proyección post-norm; en producción implica riesgo de generar contenido inapropiado y responsabilidad legal del operador.
- Licencia MITNC-1.0: incluye una cláusula de exclusión de Claude; conviene revisar el fichero `LICENSE` antes de uso comercial. Los pesos base son Apache-2.0, pero los deltas del autor no.
- Los benchmarks publicados son del autor, sin verificación independiente, y se centran en código y matemáticas; no hay datos de MMLU, GSM8K ni evaluaciones de seguridad.
- El recuento de parámetros (30B) no está verificado por la plataforma; no debe inferirse VRAM exacta a partir de él.
- El modo de razonamiento por defecto se ha reducido de `xhigh` (512) a `medium` (32); esto puede degradar tareas que requieran cadenas de pensamiento largas.
- La decodificación especulativa con DFlash requiere `--spec-type draft-dflash` y `--spec-draft-n-max 15`; no todos los runners lo soportan.
- El proyector de visión añade 3,3 GiB de VRAM y un fichero extra; sin él el modelo funciona solo como texto.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda validación en tareas críticas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF Ora upstream: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- Repositorio hermano INT4-Q4_K: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
