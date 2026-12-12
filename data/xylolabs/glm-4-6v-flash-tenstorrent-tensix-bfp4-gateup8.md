# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 es una cuantización del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole, runtime tt-metal/ttnn). El modelo base es un image-text-to-text de la familia GLM-4.6V orientado a tareas de visión y lenguaje, con un decodificador de texto de aproximadamente 9.400 millones de parámetros y un total de 10.292.777.472 parámetros en el checkpoint safetensors.

El problema que resuelve esta variante es la falta de pesos empaquetados en formatos block-floating-point (BFP) compatibles con el hardware de Tenstorrent. Para ello aplica una cuantización post-entrenamiento tipo GPTQ con formatos `bfloat4_b` y `bfloat8_b`: atención y `mlp.down_proj` en BFP4, `mlp.gate_proj` y `mlp.up_proj` en BFP8, y el resto en BF16. El resultado es un peso de 9,317 GB empaquetado con una divergencia KL media de 0,023789 frente a BF16, lo que lo hace viable para servir el modelo en aceleradores Tensix con pérdida de calidad acotada.

Es relevante ahora porque el ecosistema de inferencia open source está diversificándose más allá de GPU NVIDIA/AMD, y esta ficha documenta una de las primeras cuantizaciones publicadas de un modelo multimodal GLM para silicio de Tenstorrent. La licencia MIT del checkpoint facilita su uso comercial, aunque el modelo solo declara soporte para chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de visión), cuantizado a block-floating-point para Tensix |
| Parametros totales | 10.292.777.472 (decodificador de texto + LM head: ~9,40 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atención y `mlp.down_proj`; BFP8 (`bfloat8_b`) en `mlp.gate_proj` y `mlp.up_proj`; BF16 en el resto. Variante `bfp4-mix-packed`: BFP8 en q/k/v y `mlp.down_proj` de las capas 0-2 |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 30,0 GB; carpeta `bfp4/` empaquetada 9,317 GB; `bfp4-mix-packed/` 9,430 GB, 8,03 bits por peso) |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash es un transformer multimodal de la familia GLM-4.6V, con pipeline `image-text-to-text`: procesa entradas de imagen y texto y genera texto. El checkpoint cuantizado conserva la estructura completa (torre de visión, decodificador de lenguaje con atención multi-cabeza, MLP con proyecciones gate/up/down y LM head), pero los pesos se han convertido a formatos block-floating-point propietarios de Tensix mediante la herramienta `tensix-bfp-gptq` de Xylolabs. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

La innovación técnica central es la cuantización BFP con calibración GPTQ: los tensores se agrupan en bloques que comparten exponente y se almacenan con mantisa de 4 u 8 bits. El autor reporta una divergencia KL media de 0,023789 (BFP4) y 0,021668 (BFP4 mix, top-1 92,8%) sobre 16.248 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat; como referencia, llama.cpp Q4_K_M obtiene 0,023830 en el mismo protocolo. Además, el checkpoint incluye utilidades de empaquetado (`pack_tensix.py`, `verify_grid.py`) y una permutación específica de las 80 matrices `q_proj`/`k_proj` para alinear las cabezas de 128 filas con el layout de tiles de TT-NN y sus pares rotatorios.

## Capacidades

- Generación de texto multimodal: responde a preguntas sobre imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat.
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y extracción de información de capturas o documentos.
- Capacidades multilingües limitadas a chino e inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta modo thinking, audio ni otras modalidades adicionales.
- Inferencia optimizada para NPU Tensix (Blackhole) mediante tt-metal/ttnn y tensix-runner.

## Casos de uso

- Documentación técnica asistida por imagen: el modelo puede recibir capturas de pantalla o diagramas y generar explicaciones en inglés o chino, aprovechando su naturaleza image-text-to-text.
- Extracción de información de documentos escaneados: preguntas directas sobre facturas, formularios o tablas en imagen, con salida de texto estructurado.
- Asistencia en soporte técnico bilingüe (zh/en): conversaciones multi-turno con contexto de imágenes de error o interfaces de usuario.
- Despliegue en hardware Tenstorrent: servir el modelo en aceleradores Blackhole con la carpeta `bfp4/` o `bfp4-mix-packed/` para reducir el coste energético y de VRAM frente a GPU, usando tensix-runner.
- Prototipado de aplicaciones de visión-lenguaje en entornos con restricciones de memoria: el peso empaquetado de 9,3 GB permite cargar el modelo en DRAM de NPU con presupuesto ajustado.
- Evaluación comparativa de cuantizaciones: el repo incluye scripts de verificación y métricas KL que permiten validar la pérdida de calidad antes de producción.
- Investigación en cuantización BFP: servir como referencia reproducible para estudiar el impacto de BFP4/BFP8 en modelos multimodales.

## Benchmarks y rendimiento

| Metrica | BFP4 (`bfp4/`) | BFP4 mix (`bfp4-mix-packed/`) | llama.cpp Q4_K_M (referencia) |
|---|---|---|---|
| Divergencia KL media vs BF16 | 0,023789 | 0,021668 | 0,023830 |
| Top-1 agreement | no disponible | 92,8% | no disponible |
| Tamano empaquetado | 9,317 GB | 9,430 GB (8,03 bits/peso) | no disponible |
| Posiciones evaluadas | 16.248 | 16.256 | 16.256 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son de fidelidad de cuantización, no de calidad de tarea.

## Requisitos de hardware

- VRAM/DRAM estimada: ~9,3 GB para los pesos empaquetados en BFP4; el repo completo ocupa 30,0 GB en disco. La inferencia en BF16 requeriría ~20 GB adicionales para el modelo descomprimido.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitectura Blackhole, con runtime tt-metal/ttnn y tensix-runner (commit 9f98058 o posterior para `bfp4-mix-packed`).
- GPU consumer: no es el objetivo; el checkpoint está empaquetado para Tensix, aunque la carpeta `bfp4/` se puede cargar con transformers en BF16 (`dtype="bfloat16"`, `device_map="auto"`) si se dispone de memoria suficiente (~20 GB, p. ej. RTX 4090 24 GB o A100 40 GB).
- Opciones de despliegue: transformers (carga BF16), tt-metal/ttnn para empaquetado, tensix-runner para ejecución en silicio Tenstorrent, y ttsim para simulación completa en BFP8.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8 | 10,29 B | no disponible | MIT | Tensix (Blackhole) | Cuantización BFP4/BFP8, KL 0,0238 |
| zai-org/GLM-4.6V-Flash (base) | no disponible | no disponible | no disponible | GPU | Modelo original sin cuantizar |
| llama.cpp Q4_K_M (referencia de cuantización) | n/a | n/a | MIT | CPU/GPU | KL 0,0238 en el mismo protocolo |

No se dispone de datos de benchmarks de tarea para comparar rendimiento con alternativas de la misma categoría; la comparativa se limita a formato, licencia y fidelidad de cuantización.

## Limitaciones y advertencias

- Solo se declaran idiomas chino e inglés; el rendimiento en castellano no está garantizado.
- La cuantización BFP4 introduce pérdida de calidad medible (KL ~0,024); tareas sensibles a precisión pueden degradarse frente a BF16.
- El checkpoint está empaquetado para Tensix; usarlo en GPU requiere cargar la variante BF16 y suficiente memoria.
- La carpeta `bfp4-mix-packed/` requiere una versión concreta de tensix-runner (9f98058 o posterior) y un proceso de desempaquetado previo.
- Las matrices `q_proj`/`k_proj` requieren una permutación específica de filas para TT-NN; un empaquetado incorrecto rompe la coherencia de los pares rotatorios.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia MIT del checkpoint no exime de verificar las condiciones del modelo base zai-org/GLM-4.6V-Flash para uso comercial.
- El modelo tiene 0 likes y 178 descargas; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia: https://arxiv.org/abs/2507.01006
- Benchmarks del autor: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4-GateUp8/blob/main/BENCHMARKS.md
