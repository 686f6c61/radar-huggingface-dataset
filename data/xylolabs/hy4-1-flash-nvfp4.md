# Xylolabs/Hy4.1-flash-NVFP4

## Resumen

Hy4.1-flash-NVFP4 es una cuantización en formato NVFP4 (FP4 de cuatro bits con escalas de punto flotante NVFP4 generadas con NVIDIA ModelOpt) de Hy4.1-flash, el modelo multimodal de Tencent Hunyuan. Lo publica Xylolabs como artefacto listo para servir en vLLM: reduce el repositorio de 440,6 GB en BF16 a 164,9 GB (94,1 GiB de pesos en GPU y 64,7 GB de tablas Engram en memoria principal), manteniendo el modelo base intacto en capacidades.

El modelo base es un MoE multimodal que acepta texto e imagen y genera texto, con 220B parámetros totales —de ellos 64B corresponden a parámetros Engram, tablas de búsqueda tipo n-grama en memoria— y solo 12B parámetros activos por token. Su ventana de contexto llega hasta 1M tokens y su idioma principal es inglés, con soporte de chino.

Es relevante porque permite desplegar un modelo de razonamiento y visión de escala 220B en una única NVIDIA H200, algo inviable con los pesos BF16, con una divergencia de KL de 0,0179 frente al modelo original en respuestas propias y un 97,3 % de coincidencia Top-1. No se ha publicado ninguna cifra de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone lingüístico de 42 capas: 1 capa densa feed-forward y 41 capas MoE, más módulo Engram de tablas de búsqueda; multimodal image-text-to-text |
| Parametros totales | 220B en el modelo base, de los cuales 64B son parámetros Engram |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens; el ejemplo de despliegue usa `--max-model-len 131072` |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits con escalas NVFP4, generado con NVIDIA ModelOpt); el tag de la ficha lo etiqueta como 8-bit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`), igual que el original |
| Formato de pesos | safetensors (cuantizado NVFP4), librería `vllm`, tamaño de repo 165,0 GB |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un transformer multimodal con un backbone de lenguaje de 42 capas que combina una capa densa feed-forward con 41 capas MoE, y suma un componente Engram de tablas de búsqueda de 64B parámetros que se mantienen en memoria principal y no en la GPU. Al ser MoE con activación dispersa, cada token procesa 12B parámetros de los 220B totales, lo que permite contexto largo (hasta 1M tokens) a coste de cómputo propio de un modelo de 12B. La cuantización no ha reintrenado el modelo: es una cuantización post-entrenamiento de los pesos BF16 de la revisión `0db369642c` mediante ModelOpt en formato NVFP4.

La model card del cuantizador no detalla el conjunto de datos de preentrenamiento del modelo base, si hubo RLHF o DPO, ni los detalles del entrenamiento multimodal. Sí documenta el comportamiento de inferencia: el modelo razona antes de responder y ese razonamiento se desactiva enviando `"chat_template_kwargs": {"reasoning_effort": "no_think"}`. En vLLM se usan los parsers `hy_v4` para tool calls y para razonamiento, y el backend de atención `FLASHMLA_SPARSE`, lo que apunta a atención MLA con sparsity en el backbone. El modelo base contempla decodificación especulativa con el draft model DFly2.1; la versión NVFP4 se posiciona como más fiel al BF16 que la variante INT4, que también funciona con ese draft model. Se menciona además un modelo `hy_v4_flash` como tag de arquitectura.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text: acepta entradas de texto e imagen y produce texto.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable por petición con `reasoning_effort: "no_think"`.
- Tool calling y function calling, con parser dedicado `hy_v4` y soporte de auto tool choice en vLLM.
- Idoneidad declarada para computer use: la model card del base destaca mejoras en esta área.
- Desarrollo frontend y trabajo de conocimiento cotidiano ("everyday knowledge work"), según las mejoras clave del base.
- Multilingüismo inglés y chino en el modelo base; la evaluación de fidelidad del cuantizador incluye preguntas en inglés y coreano en una de las columnas.
- Contexto muy largo: se valida una tarea sobre un prompt de 95.000 tokens y se soporta hasta 1M tokens en el base.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas, facturas o fotos de productos, gracias a la entrada image-text-to-text y a un contexto que en el base llega a 1M tokens, adecuado para historiales largos e información de catálogo.
- Desarrollo frontend asistido: la mejora declarada en frontend development y el soporte de tool calling permiten integrar el modelo en un agente que edita código, consulta el repositorio mediante herramientas y verifica el resultado en un navegador.
- Computer use y automatización de escritorio: el modelo puede actuar como agente que interpreta pantallas (visión) y emite acciones estructuradas (tool calling), escenario señalado explícitamente por Tencent.
- Análisis de documentos largos con imágenes: con 131.072 tokens configurados en el ejemplo de vLLM y hasta 1M en el base, se puede procesar informes extensos con figuras o tablas como una sola petición.
- Asistentes de razonamiento en inglés y chino: los dos idiomas del modelo permiten despliegues bilingües; el modo thinking puede activarse para tareas analíticas y desactivarse con `no_think` para respuestas rápidas en producción.
- Evaluación y serving con API OpenAI-compatible: el despliegue en vLLM expone el endpoint estándar, lo que facilita sustituir modelos externos por este en aplicaciones ya construidas sobre esa API.
- Inferencia con memoria heterogénea: al mantener las tablas Engram (64,7 GB) en RAM y los pesos cuantizados (94,1 GiB) en GPU, encaja en infraestructuras con mucha memoria de host y una sola H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica publicada es la fidelidad de la cuantización frente al modelo BF16, medida como divergencia KL en una NVIDIA H200 y con thinking desactivado salvo en la última columna:

| Cuantizacion | Tamano | KL respuestas propias | KL WikiText-2 | KL texto reservado | KL con thinking | Top-1 | Checks |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 164,9 GB | 0,0179 | 0,0342 | 0,0346 | 0,0174 | 97,3 % | 11/11 |

Las métricas provienen de 120 preguntas del propio modelo (mitad inglés, mitad coreano, sin thinking), WikiText-2, texto reservado en coreano y código dentro de un turno de chat, y 40 respuestas con thinking activado. Los 11 checks son tareas cortas en vLLM sobre H200 que incluyen un tool call, dos imágenes y una pregunta sobre un prompt de 95.000 tokens. No se dan números de throughput ni latencia.

## Requisitos de hardware

- VRAM: 94,1 GiB de pesos en GPU; además, las tablas Engram ocupan 64,7 GB en memoria principal. La instrucción recomendada es `--gpu-memory-utilization 0.92`.
- GPU recomendada: una NVIDIA H200 es suficiente según el autor. No hay datos para H100, A100 ni GPU de consumo.
- No cabe en GPU de consumo en el formato publicado (94,1 GiB superan la VRAM de una RTX 4090 o similar); no se indica si existen cuantizaciones alternativas más pequeñas.
- Despliegue: vLLM con imagen `vllm/vllm-openai:hy41-flash` (Docker) o build de vLLM posterior al 24 de diciembre de 2026 (commit `a8a0566`); la release 0.35.0 no carga el modelo. Opciones obligatorias: `--attention-backend FLASHMLA_SPARSE`, `--tool-call-parser hy_v4`, `--reasoning-parser hy_v4`, `--enable-auto-tool-choice`, `--max-num-seqs 16`, `--max-model-len 131072`. El modelo base también lista SGLang y Transformers.
- Arranque: el primer inicio tarda varios minutos porque vLLM compila los kernels.
- Latencia y throughput: no disponible.
- Decodificación especulativa: el modelo base usa DFly2.1 como draft model; la card indica que la variante INT4 también funciona con ese draft model, pero no confirma lo mismo para NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash (BF16, tencent) | 220B totales / 12B activos | Hasta 1M tokens | Referencia; KL 0 frente a sí mismo | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit |
| Hy4.1-flash-NVFP4 (Xylolabs) | 220B totales / 12B activos | Hasta 1M tokens (ejemplo a 131.072) | KL 0,0179 frente al BF16, Top-1 97,3 % | Tencent Hy License 1.0 | Hugging Face, 165,0 GB |
| Hy4.1-flash-INT4 (Xylolabs) | 220B totales / 12B activos | No disponible | Menos fiel al BF16 que NVFP4 en H200, según la card; compatible con el draft model | Tencent Hy License 1.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría (multimodal MoE de aproximadamente 200B) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación propio de un modelo generativo: no se han publicado evidencias de evaluación en tareas de precisión factual.
- Idiomas: el modelo declara solo inglés y chino; las evaluaciones de fidelidad incluyen texto coreano, pero eso no significa soporte oficial de coreano.
- Sesgos: no hay información sobre sesgos en la model card.
- Licencia: Tencent Hy License 1.0, con términos para uso comercial que deben consultarse en `LICENSE` antes de desplegar; no es una licencia open source estándar.
- Dependencia de versión: requiere vLLM posterior al 24 de diciembre de 2026 o la imagen Docker dedicada; la release 0.35.0 falla al cargar.
- Memoria heterogénea: necesita 94,1 GiB de VRAM en una H200 más 64,7 GB de RAM para Engram; una GPU con menos memoria no ejecutará el modelo tal cual.
- Thinking activado por defecto: si no se envía `reasoning_effort: "no_think"`, las respuestas incluyen razonamiento previo, lo que aumenta latencia y tokens de salida.
- Las métricas de fidelidad proceden de un único entorno (H200, vLLM con entradas a expertos en BF16); pueden variar en otras configuraciones.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Variante INT4: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Benchmarks detallados del cuantizador: `/BENCHMARKS.md` y `/accuracy-by-size.csv` en el repositorio del modelo
- Licencia: `LICENSE` y `NOTICE` en el repositorio del modelo
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Commit de vLLM requerido: https://github.com/vllm-project/vllm/commit/a8a0566cc6225723bf522cc023754ee02259dda3
- Imagen Docker: `vllm/vllm-openai:hy41-flash`
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
