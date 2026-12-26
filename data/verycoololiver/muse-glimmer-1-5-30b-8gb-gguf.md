# verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF

## Resumen
Muse-Glimmer-1.5-30B-8GB-GGUF es una cuantización GGUF del modelo denso Muse-Glimmer-1.5-30B de Meta (27.854.794.240 parámetros de pesos completos según los metadatos del Hub), publicada por el usuario verycoololiver el 25 de diciembre de 2026. Su objetivo es ejecutar el modelo base nativo en GPUs de 8 GB de VRAM (RTX 3060 Ti, 3070, 4060, 4060 Ti, 5060 y AMD RX 7600 o superiores) mediante llama.cpp, Ollama y LM Studio sin forks personalizados, y ofrece instrucciones verificadas de descarga híbrida para GPUs de 6 GB y 4 GB.

La cuantización emplea un esquema de GPTQ exacto en bloques de 256 columnas sobre los cuantizadores nativos de ggml (IQ2_XXS, IQ2_XS, Q3_K y Q4_K), con compensación de error mediante la inversa de Cholesky de las matrices hessianas de activación. La versión cuantizada ocupa 7,496 GiB en disco y unos 6,96 GiB en GPU con `-ot emb`, e incluye un proyector visual `mmproj` en Q8_0 procedente de los pesos BF16. Es relevante porque acerca un modelo multimodal de 30B a hardware de consumo con una pérdida de calidad medida y documentada frente a cuantizaciones de 10 GiB o más, que requieren 12 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Muse-Glimmer-1.5-30B (atención global NoPE y atención de ventana deslizante, RMSNorm centrado `1.0 + w`, 52 capas, dimensiones de canal 6656 y 19968 según la model card) |
| Parámetros totales | 27.854.794.240 (metadatos del Hub); el autor se refiere al modelo como "dense 30B" |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16K de contexto declarado en la evaluación de la variante de 8 GB; el máximo del modelo base no está disponible |
| Tipos de cuantización | Mezcla GPTQ exacta en bloques de 256: 313 tensores F32 (normas `1.0 + w`), 26 Q8_0 (K/V globales), 103 Q4_K, 2 Q3_K (`token_embd` y `output.weight`), 22 IQ2_XS y 265 IQ2_XXS; proyector visual `mmproj` en Q8_0 |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`library_name: gguf`), compatible con llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de Meta con 52 capas, canales de 6656 y 19968 y RMSNorm centrado con formulación exacta `1.0 + w` en FP32. La model card describe dos tipos de atención: capas globales con NoPE y capas de ventana deslizante (SWA), con mecanismos `attn_q`, `attn_gate` y `attn_output` diferenciados. El detalle del entrenamiento del modelo original (tokens, composición del dataset, RLHF o DPO) no está disponible en la información proporcionada.

Lo destacable de esta publicación es el proceso de cuantización. El autor acumuló hessianas completas `H = XᵀX` en todas las capas y en `output.weight` sobre TPU v5e-8 (128 GiB de HBM) con 131.072 tokens de calibración sin solapamiento con los conjuntos de test: OpenCoder, trazas de razonamiento de rStar-Coder, GSM8K de entrenamiento, UltraChat y WikiText-2 de entrenamiento. Cada superbloque de 256 columnas se cuantiza mediante los cuantizadores nativos de `libggml-base.so`, propagando la compensación de error con la inversa de Cholesky de H hacia los superbloques restantes y validando frente a `imatrix` en activaciones disjuntas. Según el autor, Safe-GPTQ ganó en 678 de 678 proyecciones sin recurrir a `imatrix`, reduciendo el error de reconstrucción hasta un 57,9 % en capas no vistas. Los tensores más sensibles se mantienen en precisión alta: todas las K/V globales en Q8_0, todas las K/V de ventana deslizante en Q4_K y las normas en F32.

## Capacidades
- Generación de texto conversacional en inglés (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión de imágenes junto a texto mediante el proyector `mmproj` en Q8_0 derivado de BF16.
- Razonamiento de varios pasos y trazas de razonamiento: la model card menciona el uso con `--jinja` en modo razonamiento y chat, y cita trazas de rStar-Coder en la calibración; el modo "thinking" con etiquetas think está soportado en el chat de llama.cpp según el autor.
- Finalización de código y matemáticas: se menciona verificación con finalización Python en bruto y con la operación `17 * 23 = 391` en modo chat.
- Compatibilidad con adaptadores LoRA: la publicación declara compatibilidad completa con `--lora`, incluido el adaptador Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF, y con borradores especulativos `DFlash-2`.
- Ejecución en `llama.cpp` estándar sin kernels personalizados ni dependencias de NVFP4 o Blackwell.
- Tool calling y soporte de agentes: no se documenta explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso
- Inferencia multimodal en GPU de consumo: ejecutar un modelo de visión y lenguaje de 30B en una RTX 4060 Ti de 8 GB con 16K de contexto, dejando el proyector visual en CPU, gracias al peso en GPU de unos 6,96 GiB.
- Asistentes de escritorio locales con LM Studio u Ollama: el repositorio incluye una corrección de compatibilidad Jinja de tres líneas para LM Studio (`sameas false`) que permite cargar el chat sin editar plantillas a mano.
- Asistencia de programación local con LoRA: apilar el adaptador Coder-Distill sobre el modelo cuantizado para tareas de finalización de código en una estación de trabajo con 8 GB de VRAM.
- Documentación técnica con imágenes: descripción de capturas de pantalla, diagramas o documentación escaneada en inglés pasando imagen y texto al modelo mediante el `mmproj` en Q8_0.
- Despliegue en servidores con GPU modesta: servir el modelo con llama.cpp detrás de una API compatible con OpenAI (la etiqueta `endpoints_compatible` está presente) en máquinas con 8 GB de VRAM.
- Evaluación reproducida de cuantizaciones de 2 bits: el repositorio publica métricas de perplejidad y divergencia KL frente a una referencia Q8_0 en WikiText-2, útil para quien necesite comparar esquemas de cuantización con bajos recursos.
- Prototipado educativo o de investigación en entornos con hardware restringido, donde cargar la versión BF16 oficial no es viable, aceptando una pérdida de calidad medible.

## Benchmarks y rendimiento
La model card incluye una evaluación de perplejidad y divergencia KL en WikiText-2 Test (20 × 512 = 10.240 tokens) contra una referencia Q8_0 (PPL 7,2659 ± 0,27403), ejecutada con `llama-perplexity --kl-divergence` en llama.cpp sin modificar:

| Modelo | Tamaño en disco | Peso en GPU | Cabe en 8 GB | PPL media | Ratio PPL | KLD media | KLD mediana | Coincidencia top-1 |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| muse-glimmer-1.5-30b-true8gb-gptq.gguf (esta versión) | 7,496 GiB | ~6,96 GiB | Sí (16K ctx + visión en CPU) | 9,7481 | 1,345× | 0,3851 | 0,1451 | 76,61 % |
| Ristretto-Universal-True8GB | 7,491 GiB | ~6,95 GiB | Sí | 10,0181 | 1,382× | 0,3931 | 0,1929 | 75,90 % |
| Unsloth UD-IQ2_XXS | 10,003 GiB | ~9,47 GiB | No (12 GB o más) | 7,7821 | 1,074× | 0,0942 | 0,0344 | 88,65 % |
| KLDQ-v4-MCKP-IQ3_XXS | 10,418 GiB | ~9,88 GiB | No (12 GB o más) | 7,7159 | 1,065× | 0,0939 | 0,0293 | 88,29 % |

En un conjunto de validación disjunto y multidominio de 65.536 tokens (código, matemáticas, razonamiento, chat y prosa), el autor reporta PPL de validación de 10,2392 frente a 9,9080 del modelo BF16 de referencia (ratio 1,033×), KLD de 0,23316 y coincidencia top-1 del 83,64 %. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: unos 6,96 GiB en GPU con `-ot emb` (embeddings en CPU) para la variante principal de 7,496 GiB; el autor documenta además comandos verificados de descarga híbrida para GPUs de 6 GB y 4 GB.
- GPUs objetivo de 8 GB: RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4060 Ti, RTX 5060 y AMD RX 7600 o superiores (según la model card).
- Para el contexto máximo de 16K o el proyector visual: el autor indica visión en CPU en la configuración de 8 GB; no se detalla el consumo adicional esperado.
- Opciones de despliegue: llama.cpp (probado con la versión b13710), Ollama y LM Studio; compatible con adaptadores `--lora` y borradores especulativos `DFlash-2`.
- Latencia y throughput: no disponibles. La model card afirma un sobrecoste de latencia del 0 % respecto de la cuantización de referencia, pero no publica cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (PPL/KLD en WikiText-2 frente a Q8_0) | Huella en GPU | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Esta versión (true8gb-gptq) | 27,85B denso | 16K declarado | PPL 9,7481 / KLD mediana 0,1451 | ~6,96 GiB | Apache 2.0 | GGUF en Hugging Face |
| Ristretto-Universal-True8GB | 27,85B denso | No disponible | PPL 10,0181 / KLD mediana 0,1929 | ~6,95 GiB | Apache 2.0 (según modelo base) | GGUF en Hugging Face |
| Unsloth UD-IQ2_XXS | 27,85B denso | No disponible | PPL 7,7821 / KLD mediana 0,0344 | ~9,47 GiB | Apache 2.0 (según modelo base) | GGUF en Hugging Face |
| KLDQ-v4-MCKP-IQ3_XXS | 27,85B denso | No disponible | PPL 7,7159 / KLD mediana 0,0293 | ~9,88 GiB | Apache 2.0 (según modelo base) | GGUF en Hugging Face |

Las dos alternativas de más de 10 GiB ofrecen mayor fidelidad frente a Q8_0, pero no caben en una GPU de 8 GB, mientras que Ristretto compite en el mismo rango de 7,49 GiB con métricas ligeramente peores según la evaluación del autor de esta ficha. Las capacidades de contexto y herramientas de los comparadores no se detallan en la información disponible.

## Limitaciones y advertencias
- Pérdida de calidad cuantificable: la perplejidad es 1,345 veces la de la referencia Q8_0 y la coincidencia top-1 cae al 76,61 %; para tareas de razonamiento o código sensibles a errores, las variantes de 10 GiB o más son más fieles, siempre que haya 12 GB de VRAM.
- Los resultados de la evaluación provienen del propio autor de la cuantización; no se dispone de replicación independiente.
- Idioma: solo inglés según la model card; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Contexto: la configuración de 8 GB se valida con 16K de contexto; no se documenta el comportamiento a longitudes mayores ni con el modelo base.
- Sesgos: no se documentan sesgos específicos del modelo base en la información disponible; al tratarse de un modelo entrenado mayoritariamente con datos en inglés, es esperable un sesgo lingüístico y cultural hacia ese idioma.
- Alucinación: no hay mediciones de tasa de alucinación; el riesgo es inherente a un modelo de lenguaje de este tamaño y aumenta con la pérdida de fidelidad de la cuantización de 2 bits.
- Compatibilidad de software: requiere llama.cpp reciente (probado con b13710); en LM Studio es necesario aplicar la corrección Jinja `sameas false` documentada por el autor.
- Visión: en el perfil de 8 GB el proyector `mmproj` se ejecuta en CPU, lo que puede aumentar la latencia en peticiones con imágenes; no se publican cifras.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que los términos del modelo base de Meta sean igualmente compatibles con el uso previsto.
- Repositorio: 0 descargas y 2 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria extendida.

## Enlaces
- Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización hermana Qwen4-35B-A3B-REAP-20B-12GB-GGUF: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF
- Destilado Coder-Distill-GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Adaptador LoRA Coder-Distill-LoRA-GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Métricas de evaluación publicadas en el repositorio: `./head_to_head_eval.json`
- Artículo o paper del modelo base: no disponible
