# TechPrototyper/Qwen3.8-27B-GridBook-13GB-vision-abliterated-vllm

## Resumen

Qwen3.8-27B-GridBook-13GB-vision-abliterated-vllm es un derivado cuantizado y "abliterated" del modelo Qwen3.8-27B de Qwen, publicado por el usuario TechPrototyper en Hugging Face. La innovación principal no es la abliteración (eliminación de comportamientos de rechazo mediante ablación direccional de rango 1 con Heretic), sino el hecho de que esta se aplica **dentro del formato de cuantización original**, sin recuantizar: se trasplantan pesos de un donante BF16 abliterado al checkpoint cuantizado existente y se recodifican sobre la misma rejilla de cuantización (mismos codebooks, mismo ancho de palabra de código por tensor, mismo tamaño en bytes). Solo cambian 113 de 1363 tensores y la cabecera safetensors es idéntica bit a bit a la del padre.

El modelo subyacente es una arquitectura híbrida `Qwen3_5ForConditionalGeneration` de 64 capas (16 capas de atención, 48 capas SSM y 64 MLPs), con torre de visión incluida (333 tensores, 921.500.008 bytes, BF16 passthrough en un archivo `visual.safetensors` separado) y cabezas MTP. La cuantización GridBook, desarrollada por Robert Tand (`rdtand`), es una cuantización por vectores de producto contra codebooks sobre una rejilla hardware, con un asignador AQUA que elige formato y ancho de código por cada capa Linear. El resultado: un cuerpo de 13 GB que, con la torre de visión cargada y caché KV NVFP4, cabe en una RTX 5090 de 32 GB con 262.144 tokens de contexto servidos y 760.477 tokens de presupuesto de caché KV.

La relevancia actual reside en la combinación de tres factores: un modelo de 27B con visión y contexto de un cuarto de millón de tokens ejecutándose en una GPU de consumo; una técnica de abliteración que preserva el artefacto de despliegue validado; y un formato de cuantización mixta (FP8 y NVFP4 con codebooks) que reporta 3.604 bpp sobre las Linears del cuerpo. Es un checkpoint claramente orientado a experimentación e inferencia local, no a producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `Qwen3_5ForConditionalGeneration`: 64 capas (16 atención, 48 SSM, 64 MLPs) |
| Parametros totales | 13.533.806.192 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens servidos (presupuesto de caché KV de 760.477 tokens) |
| Tipos de cuantizacion | GridBook product-vector quantization: FP8_CB_K28, FP8_CB_K48, NVFP4_CB_K16, NVFP4_CB_K12, NVFP4_CB_K14, NVFP4_CB_K18, FP8_CB_K32, FP8_CB_K40; `lm_head` en FP8 E4M3 con escala por fila; `embed_tokens` en BF16; torre de visión en BF16; contrato de ejecución `nvfp4_w4a4` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 15,7 GB; `visual.safetensors` separado); requiere plugin out-of-tree de vLLM (GridBook) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido con 64 capas que combina 16 capas de atención con 48 capas de espacio de estados (SSM) y 64 MLPs, bajo la clase `Qwen3_5ForConditionalGeneration`. La cuantización GridBook asigna a cada una de las 496 Linears del cuerpo su propio formato y ancho de código mediante el asignador AQUA, que evalúa cada candidato por el coste real en pérdida en lugar de aplicar una precisión uniforme. La distribución resultante es deliberadamente desigual: 355 Linears en `FP8_CB_K28`, 94 en `FP8_CB_K48`, 20 en `NVFP4_CB_K16`, 8 en `NVFP4_CB_K12`, 8 en `NVFP4_CB_K14`, 6 en `NVFP4_CB_K18`, 4 en `FP8_CB_K32` y 1 en `FP8_CB_K40`. El autor del formato reporta 3.604 bpp sobre las Linears del cuerpo y 3.855 bpp sobre todas las unidades asignadas. La configuración incluye `quant_method=gridbook`, `format=nvfp4_cb`, `layout_version=2`, 9 grupos de configuración, 224 entradas `ignore` y codebooks en `cb_codebooks.pqcb`.

El proceso de abliteración parte de un donante BF16 de Qwen3.8-27B producido con Heretic en modo ARA (ablación direccional de rango 1, adaptadores PEFT reales fusionados a BF16 denso). El conjunto objetivo son las Linears que escriben en el flujo residual: `o_proj` (16, atención) y las proyecciones equivalentes en las capas SSM y MLPs. Los pesos se trasplantan al checkpoint cuantizado y se recodifican sobre la rejilla original, preservando codebooks, ancho de palabra de código, número de bytes por superbloque y renderer. El autor documenta que la cuantización no destruye la abliteración: un donante BF16 abliterado puntuó 33 rechazos duros y el mismo donante recuantizado puntuó 24, sobre un mismo conjunto de prompts y un mismo clasificador. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de visión BF16 de 333 tensores.
- Contexto largo: hasta 262.144 tokens servidos, con recuperación verificada en pruebas needle-in-haystack a 32k y 128k.
- Comportamiento "abliterated"/"uncensored": reducción de rechazos mediante ablación direccional, orientado a usos donde el filtrado por defecto resulta limitante.
- Cabezas MTP (multi-token prediction) presentes en el checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local de contexto largo en GPU de consumo**: con 14,07 GiB de pesos residentes y 760.477 tokens de caché KV en una RTX 5090 de 32 GB, permite procesar documentos extensos (manuales, expedientes, bases de código) en una sola pasada sin fragmentar en trozos.
- **Análisis de documentos con imagen y texto**: la torre de visión permite extraer información de capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales largas, útil para digitalización de archivos técnicos.
- **Investigación sobre alineación y seguridad**: el checkpoint abliterated sirve como artefacto de estudio para medir cómo varía la tasa de rechazo entre un donante BF16 y su versión cuantizada, con la ventaja de que el formato es idéntico al de despliegue.
- **Prototipado de pipelines RAG de ventana amplia**: la ventana de 262.144 tokens permite inyectar decenas de fragmentos recuperados sin recortes agresivos, reduciendo la pérdida de contexto en sistemas de recuperación aumentada.
- **Evaluación de cuantización mixta**: investigadores pueden comparar el comportamiento de la escalera de 19 peldaños (FP8_CB_K28 frente a NVFP4_CB_K16, por ejemplo) sobre tareas concretas, ya que la asignación por capa está documentada y es reproducible.
- **Despliegue de asistentes conversacionales sin filtrado por defecto**: para entornos controlados donde se requiere que el modelo no rechace peticiones legítimas sobre temas sensibles (ficción, análisis de seguridad, contenido para adultos consentido), con la advertencia de que la abliteración no elimina sesgos ni alucinaciones.
- **Concurrencia moderada en una sola GPU**: con 2,90× de concurrencia a contexto completo, admite un pequeño equipo de usuarios simultáneos sobre una única tarjeta, adecuado para demos internas y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de despliegue y recuperación en contexto:

| Prueba | Resultado |
|---|---|
| Pesos residentes (RTX 5090, 32 GB, sm_120) | 14,07 GiB |
| Presupuesto de caché KV | 760.477 tokens |
| Longitud máxima de secuencia servida | 262.144 tokens |
| Concurrencia a contexto completo | 2,90× |
| Needle-in-haystack @ 32k (profundidades 0,1/0,5/0,9) | 3/3 (28.889 tokens, 6,1–6,8 s) |
| Needle-in-haystack @ 128k | 3/3 (115.436 tokens, 35,3–39,5 s) |
| Bits por peso (Linears del cuerpo) | 3.604 bpp |
| Bits por peso (todas las unidades asignadas) | 3.855 bpp |

## Requisitos de hardware

- **VRAM estimada**: 14,07 GiB de pesos residentes medidos con torre de visión cargada y caché KV NVFP4; el repo ocupa 15,7 GB en disco.
- **GPU recomendadas**: RTX 5090 (32 GB, sm_120) es la plataforma validada por el autor. GPU con menos de 32 GB no dejan margen para el contexto largo y la torre de visión simultáneamente.
- **Cabe en GPU de consumo**: sí, en RTX 5090 de 32 GB. En tarjetas de 24 GB (RTX 4090, 3090) el margen para KV cache y visión sería muy reducido o nulo, aunque no se documenta una medición.
- **Opciones de despliegue**: exclusivamente vLLM con el plugin out-of-tree GridBook de Robert Tand. El autor advierte explícitamente: "Do not try to run in vanilla vLLM". No hay soporte documentado para llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: needle-in-haystack a 32k en 6,1–6,8 s y a 128k en 35,3–39,5 s por consulta. No se publica throughput agregado (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-GridBook-13GB-vision-abliterated-vllm | 13,53 B (checkpoint) | 262.144 | GridBook mixta (FP8/NVFP4 con codebooks) | Sí | apache-2.0 | Hugging Face, requiere plugin vLLM |
| Qwen/Qwen3.8-27B (base) | 27 B (nominal) | no disponible | BF16 | no disponible | apache-2.0 (según derivado) | Hugging Face |
| rdtand/Qwen3.8-27B-PrismaAQUA-gridbook-13GB-5080-vllm | 13,53 B (checkpoint) | no disponible | GridBook mixta | No (torre eliminada) | no disponible | Hugging Face, plugin vLLM |

La comparación con alternativas de otros fabricantes (Llama, Mistral, Gemma) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento comparables ni especificaciones de esos modelos en el contexto de esta ficha.

## Limitaciones y advertencias

- **No ejecutable en vLLM estándar**: requiere el plugin out-of-tree GridBook; el autor lo advierte de forma explícita en la model card. Un intento de carga en vLLM vanilla fallará o producirá resultados incorrectos.
- **Abliteración no equivale a ausencia de sesgos**: la reducción de rechazos no elimina sesgos de género, raza, religión ni ideológicos; el modelo puede generar contenido dañino o inexacto con mayor facilidad que su base.
- **Riesgo de alucinación**: no se documentan evaluaciones de fidelidad factual; como todo modelo generativo, puede inventar datos, citas y referencias.
- **Idiomas no documentados**: la model card no especifica la cobertura lingüística; no debe asumirse un rendimiento uniforme en castellano.
- **Licencia**: apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del checkpoint abliterated ni sobre el cumplimiento normativo en jurisdicciones con restricciones de contenido.
- **Formato propietario**: la cuantización GridBook depende de codebooks y un renderer concretos; la portabilidad a otros runtimes es nula sin reimplementación.
- **Hardware muy específico**: las mediciones están hechas en sm_120 (RTX 5090); el comportamiento en arquitecturas anteriores (sm_90, sm_80) no está verificado.
- **Artefacto de investigación**: 42 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente.
- **Trazabilidad de la abliteración**: el donante BF16 y el conjunto de prompts de evaluación no se publican en el repo, lo que impide reproducir la medición de rechazos (33 frente a 24).

## Enlaces

- Hugging Face: https://huggingface.co/TechPrototyper/Qwen3.8-27B-GridBook-13GB-vision-abliterated-vllm
- Modelo base cuantizado (Robert Tand): https://huggingface.co/rdtand/Qwen3.8-27B-PrismaAQUA-gridbook-13GB-5080-vllm
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del plugin GridBook: https://github.com/RobTand/gridbook
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Perfil del autor de la cuantización: https://huggingface.co/rdtand
