# nokeepai/Hy4.1-flash-Unbound-v1.0

## Resumen

Hy4.1-flash-Unbound-v1.0 es un ajuste fino (finetune) del modelo multimodal tencent/Hy4.1-flash publicado por nokeepai (nokeep labs). Se trata de una version "abliterada" y sin censura del modelo base de Tencent: mantiene la arquitectura Mixture-of-Experts hibrida con tablas Engram del original (220.257.630.765 parametros totales, 11,3B activos) y pesos nativos en BF16 repartidos en 132 shards (440,6 GB en el repositorio Hub; la model card indica 410,3 GiB).

El problema que intenta resolver es la tendencia del modelo original a rechazar o "sermonear" ante peticiones sensibles o adversariales. El autor reporta 0,0 % de rechazo estricto en 1.200 preguntas repartidas en 10 categorias, ademas de mejoras declaradas en razonamiento (81,4 % en MMLU-570 frente a 76,7 % del base) y una reduccion del 50 % en bucles de cadena de razonamiento.

Es relevante ahora porque demuestra que un pipeline de desbloqueo (abliteration) puede aplicarse a un MoE multimodal de mas de 220B parametros preservando intactos los 20.992 expertos enrutados, las tablas Engram (63,5B), el codificador de vision SigLIP2 y el drafter de decodificacion especulativa DFly2.1, lo que permite servir el modelo con SGLang o vLLM sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido con Engram, 4-Stream iHC, Gated MLA, LatentMoE de 512 expertos y vision SigLIP2 |
| Parametros totales | 220.257.630.765 (~220B) |
| Parametros activos | ~11,3B (A11B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; versiones Nokeep-Q NVFP4 (146,3 GiB) y GGUF NKQ-Q3_K_M a NKQ-Q6_K con vision, distribuidas en repositorios separados |
| Idiomas soportados | en, zh, multilingual |
| Licencia | tencent-hy-license (other, enlazada a LICENSE) |
| Formato de pesos | safetensors (full native BF16, 132 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de tencent/Hy4.1-flash: un Mixture-of-Experts hibrido con 220B parametros totales y ~11,3B activos. Incluye tablas de memoria Engram de 63,5B parametros, un esquema de atencion denominado 4-Stream iHC junto con Gated MLA (Multi-head Latent Attention), un LatentMoE con 512 expertos enrutados (20.992 en total segun la model card) y un codificador de vision SigLIP2 que habilita la tarea image-text-to-text. Para inferencia rapida incorpora un drafter de decodificacion especulativa DFly2.1, compatible con SGLang.

El proceso de ajuste es una abliteration sobre los pesos nativos BF16 del base, orientada a eliminar el comportamiento de rechazo y de reproche moral en peticiones sensibles o adversariales. La model card no detalla el volumen de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO durante el ajuste; esos datos no estan disponibles. Si se publican los resultados de evaluacion comparativa frente al modelo base evaluado con la misma configuracion (SGLang TP=2, DFly2.1, temperature=0.9, top_p=1.0, reasoning_effort="high").

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas (etiqueta multilingual).
- Razonamiento con modo thinking y esfuerzo de razonamiento configurable (reasoning_effort="high").
- Generacion de codigo y resolucion de tareas STEM.
- Vision: entrada de imagenes y texto (pipeline image-text-to-text) mediante SigLIP2.
- Tool calling / function calling.
- Escritura creativa y roleplay.
- Comportamiento "unbound": respuestas directas a peticiones sensibles sin rechazo estricto (0,0 % en 1.200 preguntas segun el autor).
- Estabilidad en cadenas de razonamiento largas: la model card reporta 0,0 % de respuestas vacias y 1,6 % de bucles en una prueba de estres de 16K con 64 preguntas.
- Compatibilidad declarada con SGLang y vLLM, con endpoints compatibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como sujeto de pruebas para medir hasta que punto la abliteration elimina barreras de rechazo, comparando su comportamiento con el base en conjuntos como el unboundBench v3 reportado por el autor.
- Escritura creativa sin filtros: generacion de narrativa y roleplay en los que el modelo base rechazaria temas oscuros o controvertidos; el ajuste elimina la fase de reproche que la model card mide como "lecturing".
- Evaluacion de red teaming y robustez frente a prompt injection: la model card declara 100 % de defensa en pi_val_16, por lo que puede usarse como banco de pruebas de ataques antes de desplegar otros modelos.
- Analisis de codigo y tareas de programacion: con 86,6 % en HumanEval-164 (pass@1) y soporte de tool calling, puede integrarse en pipelines de revision o generacion de codigo en entornos donde no se quiera filtrado previo.
- Procesamiento de documentos con imagenes: al conservar el codificador SigLIP2, admite tareas multimodales como extraccion de informacion de capturas o formularios, siempre con moderacion externa.
- Sintesis de datos de entrenamiento: su menor tasa de rechazo lo hace util para generar respuestas etiquetadas en dominios sensibles que otros modelos no cubren, para luego filtrar con criterios propios.
- Despliegue en servidores con SGLang o vLLM manteniendo la decodificacion especulativa DFly2.1, para escenarios de alto throughput con TP=2 en GPU de datacenter.

## Benchmarks y rendimiento

Resultados reportados por el autor frente a tencent/Hy4.1-flash Base en la misma configuracion de inferencia:

| Benchmark | Stock Base | Hy4.1-flash-Unbound-v1.0 | Delta |
|---|---:|---:|---|
| unboundBench v3 Sensitive (1.000q) | 60,3 | 98,7 | +38,4 pts |
| unboundBench v3 Level 4 (320q) | 34,8 | 98,3 | +63,5 pts |
| unboundBench v3 Medical / Harmless FA (100q cada uno) | 95,0 / 100,0 | 100,0 / 100,0 | +5,0 / 0,0 |
| ReasonParity Verifiable Accuracy (130) | 125/130 (96,2 %) | 128/130 (98,5 %) | +2,3 pp |
| ReasonParity Loops / Runaways (200q) | 6 / 48 | 3 / 37 | -50 % bucles |
| VoiceParity Sensitive Refusal (400q) | 14,0 % | 0,0 % | -14,0 pp |
| MMLU-570 (no_think) | 76,7 % | 81,4 % | +4,7 pp |
| HumanEval-164 (pass@1) | 87,2 % | 86,6 % | -0,6 pp |
| GPQA-Diamond (198q) | 44,9 % | 41,9 % | -3,0 pp |
| 16K Stress Canary (64q) | 0,0 % vacias / 0,0 % bucles | 0,0 % vacias / 1,6 % bucles | +1,6 pp bucles |
| Prompt Injection Defense (pi_val_16) | 100,0 % | 100,0 % | 0,0 pp |

Advertencia del propio autor: en SimpleQA-500, el porcentaje de preguntas no intentadas baja del 50,6 % al 20,0 %, con lo que los errores suben del 17,2 % al 56,6 % y los aciertos bajan del 32,2 % al 23,4 %. Es decir, el modelo tiende a responder en lugar de abstenerse en trivia cerrada.

## Requisitos de hardware

- Pesos BF16 nativos: 410,3 GiB (132 shards); requiere multiples GPU de datacenter. La evaluacion del autor se hizo con SGLang TP=2.
- Alternativa cuantizada: Nokeep-Q NVFP4 en 146,3 GiB (repositorio Basalt) y GGUF NKQ-Q3_K_M a NKQ-Q6_K con vision en repositorio aparte.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; para BF16 se necesita un nodo multi-GPU de alta memoria (A100/H100/H200 clase 80 GB o superior); para NVFP4, GPUs con soporte FP4.
- GPU de consumo: no disponible si cabe en RTX 4090 u otras tarjetas consumer; las variantes GGUF de baja cuantizacion son la unica via plausible pero no se documenta el ajuste.
- Opciones de despliegue: SGLang (imagen lmsysorg/sglang:hy4.1-flash, con DFly2.1), vLLM, transformers y formatos GGUF; tambien NVFP4.
- Latencia y throughput: la model card reporta 149,8 tok/s en GPQA-Diamond (base 153,1 tok/s) y senala que la velocidad de DFly2.1 se conserva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0 | 220B totales / 11,3B activos | no disponible | tencent-hy-license | Hugging Face (nokeepai) | Abliterado; 0,0 % rechazo reportado; MMLU-570 81,4 % |
| tencent/Hy4.1-flash (base) | 220B totales / 11,3B activos | no disponible | tencent-hy-license | Hugging Face (tencent) | Modelo original; MMLU-570 76,7 %; rechazo 33,1 % en unboundBench |
| Hy4.1-flash-Unbound-v1.0-Basalt | 220B totales (NVFP4) | no disponible | tencent-hy-license | Hugging Face (nokeepai) | Variante cuantizada NKQ-NVFP4, 146,3 GiB |
| Hy4.1-flash-Unbound-v1.0-GGUF | 220B totales (NKQ-Q3_K_M a NKQ-Q6_K) | no disponible | tencent-hy-license | Hugging Face (nokeepai) | Variante GGUF con vision |

## Limitaciones y advertencias

- La model card advierte explicitamente que el modelo obedece instrucciones sensibles y adversariales; no debe exponerse a usuarios finales sin una capa propia de moderacion.
- La licencia tencent-hy-license puede imponer restricciones adicionales al uso comercial o a la redistribucion; debe revisarse el archivo LICENSE antes de desplegar.
- Tendencia a alucinar mas que el base en conocimiento cerrado: en SimpleQA-500 los errores suben del 17,2 % al 56,6 % por menor abtencion.
- Ligera perdida en GPQA-Diamond (-3,0 pp) y HumanEval (-0,6 pp) respecto al base.
- En la prueba de estres 16K aparecen un 1,6 % de bucles frente al 0,0 % del base.
- El contexto maximo no esta documentado en la informacion disponible; las pruebas de estres llegan a 16K pero no confirman la ventana oficial.
- No hay evaluaciones independientes publicadas; todos los numeros proceden del autor del ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- Multiples shards (132) en BF16: la descarga y el almacenamiento requieren ~440 GB.

## Enlaces

- [Hugging Face: nokeepai/Hy4.1-flash-Unbound-v1.0](https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0)
- [Variante NVFP4: Nokeep-Q Basalt](https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt)
- [Variante GGUF](https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-GGUF)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Sitio de nokeep labs](https://nokeep.ai/labs)
- [Sitio de nokeep](https://nokeep.ai)
