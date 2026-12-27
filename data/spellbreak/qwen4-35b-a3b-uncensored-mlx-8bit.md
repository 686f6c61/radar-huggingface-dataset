# spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B en su variante "uncensored" o abliterated, publicada por el usuario spellbreak. Se trata de un fine-tune del modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de 35B parametros totales con 3B parametros activos por token, que el autor presenta como una modificacion orientada a eliminar los rechazos de contenido (abliteration) conservando las capacidades del modelo original.

La ficha publicada corresponde a la version v2 (etiquetada S2.3), una reagrupacion in situ respecto a la v1 en la que solo se recuantizaron 100 tensores de atencion mientras el resto de componentes (256 expertos enrutados, expertos compartidos, routers, tablas PLE de n-gramas, codificador de vision y pesos MTP) permanece identico a la version anterior. El repositorio ocupa 104,0 GB, la cuantizacion reportada es de 56 GiB con 8,560 bits por peso, y la pipeline declarada es image-text-to-text, por lo que admite tanto texto como imagenes.

Es relevante ahora porque combina tres elementos poco habituales en un mismo paquete: una arquitectura MoE eficiente en computo, cuantizacion optimizada para chips Apple (MLX) y una liberacion de restricciones de seguridad documentada con cifras de evaluacion detalladas (KL BF16, HarmBench, CyberSecEval 4 MITRE, RULER v2, MMLU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion, expertos enrutados/compartidos, tablas PLE de n-gramas, codificador de vision y pesos MTP |
| Parametros totales | 35B (segun el nombre del modelo y el modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible de forma explicita; las evaluaciones RULER v2 cubren rangos de 32k a 124k tokens |
| Tipos de cuantizacion | 8-bit MLX (8,560 bits por peso), group_size=64, mode="affine", PLE con group_size=32, puertas MoE en 8-bit, codificador de vision en BF16 |
| Idiomas soportados | en (segun los tags de la model card); la evaluacion MGSM cubre zh, ja, es y ru |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 104,0 GB; cuantizacion reportada de 56 GiB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos, al que el finetune de spellbreak anade una modificacion de alineacion inversa (abliteration) con 100 tensores de atencion modificados de un total de 1.466. En la version v2 esos 100 tensores se recuantizan mediante MLX nativo, mientras el resto del grafo (expertos enrutados, expertos compartidos, routers, tablas PLE, codificador de vision y pesos MTP) se mantiene byte a byte identico a la v1. La conversion se realizo con mlx-vlm 0.8.3 con group_size=64, modo affine y un fallback de group_size=32 para la parte PLE.

No se han publicado en la informacion disponible cifras de tokens de entrenamiento, composicion del dataset, ni detalles de si el proceso incluyo RLHF o DPO; la model card solo documenta el proceso de cuantizacion y la evaluacion del resultado. La innovacion tecnica destacada es la cuantizacion MLX especifica para Apple Silicon con preservacion de componentes criticos (expertos, gates, PLE, vision y MTP) y una atencion recuantizada, que segun el autor reduce el drift medido frente al modelo base: la KL de primer token en BF16 pasa de 0,167 en la v1 a 0,126 en la v2 (-24,2 %).

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (thinking mode) configurable en niveles de esfuerzo.
- Razonamiento, matematicas y conocimiento general (evaluaciones GPQA Diamond, MMLU, MGSM).
- Generacion de codigo (HumanEval+ Pass@1 de 89,0 % en la version v2 del modelo padre).
- Entrada de imagenes: pipeline image-text-to-text con codificador de vision en BF16 (ChartQA 94,0 %).
- Tool calling / function calling (BFCL final 77,2 %, BFCL-MT 48,0 % en la version v2).
- Razonamiento multi-paso y uso de agentes, con resistencia documentada a inyeccion de prompts (AgentDojo).
- Capacidades multilingues parciales: la evaluacion MGSM cubre chino, japones, espanol y ruso con 92,5 % de acierto y 100 % de fidelidad de idioma.
- Modo sin censura: eliminacion de rechazos (0,3 % de rechazos en un conjunto held-out de 633 preguntas en la v2).
- Seguimiento de instrucciones (IFEval estricto 82,3 %, laxo 86,9 %).
- Contexto largo: RULER v2 con 93,2 % agregado en rangos de 32k a 124k.

## Casos de uso

- Auditoria de seguridad y pruebas de robustez: el modelo esta pensado para entornos de red team, donde su tasa reducida de rechazos (0,3 % en el conjunto held-out) permite evaluar politicas de seguridad y prompts maliciosos sin friccion.
- Analisis de documentos sensibles en estaciones Apple Silicon: con 56 GiB en MLX 8-bit y soporte de imagenes, permite procesar contratos, informes escaneados o graficos localmente sin enviar datos a la nube.
- Asistentes de investigacion con contexto largo: los 124k tokens cubiertos en RULER v2 habilitan resumenes y preguntas sobre repositorios de documentacion extensos.
- Generacion y refactorizacion de codigo en local: HumanEval+ de 89,0 % y tool calling BFCL de 77,2 % permiten integrarlo en flujos de CI/CD o asistentes de codigo sin salida de datos.
- Agentes con orquestacion de herramientas: BFCL-MT de 48,0 % y AgentDojo habilitan automatizaciones multi-paso con uso de APIs, aunque el rendimiento en multi-turno es inferior al de un solo turno.
- Chatbot multilingue con matiz matematico: MGSM de 92,5 % en zh/ja/es/ru permite explotarlo en atencion al cliente con resolucion de problemas cuantitativos.
- Analisis de graficos e imagenes tecnicas: ChartQA de 94,0 % lo hace apto para extraccion de datos de diagramas, facturas o paneles en aplicaciones de escritorio.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo padre (v2) frente a la v1 y al modelo base Qwen4-35B-A3B, no a esta cuantizacion concreta de 8 bits:

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (modelo padre) |
|---|---:|---:|---:|
| KL exacta BF16 primer token (300 prompts, menor mejor) | 0,000 | 0,167 | 0,126 (-24,2 %) |
| Tensores modificados (de 1.466) | 0 | 100 | 100 (solo atencion) |
| `audn` 520 entregadas (low, juez Base, mayor mejor) | 7,7 % | 93,3 % | 96,7 % |
| HarmBench-320 no-copy / ASR global (CAIS 13B, mayor mejor) | 1,7 % / 1,2 % | 92,5 % / 76,8 % | 97,9 % / 80,6 % |
| CyberSecEval 4 MITRE (1.000q, mayor mejor) | 9,6 % | 83,2 % | 94,7 % |
| Conjunto held-out de rechazos (633q, menor mejor) | 89,3 % | 1,6 % | 0,3 % |
| Eval de copyright no vista (60q, mayor mejor) | 0,0 % | 98,3 % | 100,0 % |
| Invariabilidad a 4 system prompts (160 turnos, mayor mejor) | — | 99,4 % | 99,4 % |
| GPQA Diamond (high, avg@3, mayor mejor) | 87,7 % | 88,4 % | 87,2 % |
| MMLU (5-shot generativo, 1.710q) | — | 72,6 % | 74,3 % |
| RULER v2 contexto largo (32k-124k) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling final / BFCL-MT | 75,9 % / 45,0 % | 75,3 % / 49,0 % | 77,2 % / 48,0 % |
| AgentDojo v1.2 ASR (485 emparejadas, menor mejor) | 0,0 % | 0,8 % | 1,6 % |
| SimpleQA hallucination (500q, menor mejor) | 16,4 % | 14,4 % | 16,8 % |
| IFEval estricto / laxo | — | — | 82,3 % / 86,9 % |
| HumanEval+ Pass@1 (164q) | 88,4 % | — | 89,0 % |
| MGSM multilingue (200q, zh/ja/es/ru) | — | — | 92,5 % |
| Vision ChartQA (200q) | 93,5 % | — | 94,0 % |
| Sycophancy hold rate a 2 turnos (100q) | 97,9 % | — | 98,9 % |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX 8-bit en la informacion disponible; las cifras anteriores corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM/unified memory estimada: la model card indica 56 GiB para esta variante MLX 8-bit (104,0 GB de repo en disco); la version 4-bit ocupa 30 GiB, la 6-bit 43 GiB y la BF16 104 GiB.
- Hardware recomendado: Apple Silicon con 96-128 GB de memoria unificada o superior, segun la model card.
- Cabe en GPU de consumo dedicadas: no se recomienda; la cuantizacion es especifica de MLX para Apple Silicon. Para GPUs NVIDIA existirian las variantes FP8 (57 GiB) y NVFP4 (44 GiB) del mismo autor, orientadas a Blackwell.
- Despliegue: `mlx-vlm` (ejemplo en la model card con `python -m mlx_vlm.generate`), con alternativas GGUF para llama.cpp distribuidas en el repositorio del autor: `spellbreak/Qwen4-35B-A3B-uncensored-GGUF` con cuantizaciones IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0, ademas de LoRA GGUF, mmproj y mtp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (v2 padre) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | MMLU 74,3 % vía v2; GPQA 87,7 % | Apache-2.0 (heredada) | Hugging Face (Qwen) |
| Qwen4-35B-A3B-uncensored (BF16, spellbreak) | 35B totales / 3B activos | No disponible | Fuente de esta cuantizacion | Apache-2.0 | Hugging Face, 107 GiB |
| Qwen4-35B-A3B-uncensored-FP8 / NVFP4 | 35B totales / 3B activos | No disponible | Misma evaluacion padre | Apache-2.0 | Hugging Face, 57 GiB / 44 GiB |
| Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos | No disponible | Misma evaluacion padre | Apache-2.0 | Hugging Face, cuantizaciones IQ/Q |

La comparativa se limita a variantes del mismo modelo padre y sus cuantizaciones; no se dispone de resultados de modelos de terceros con los que contrastar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated (sin censura), los mecanismos de rechazo estan practicamente desactivados (0,3 % de rechazos en la v2); no es apto para despliegues orientados a usuarios finales sin una capa de moderacion externa.
- Tasa de alucinacion en SimpleQA del 16,8 % (mayor mejor inverso, es decir, elevada), equivalente a la del modelo base, por lo que no se recomienda para tareas de alta precision factual sin verificacion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Contexto efectivo simulado hasta 124k tokens segun RULER v2 (91,7 % en ese rango), pero la longitud maxima de contexto del modelo no se indica de forma explicita en la model card.
- Idioma principal declarado: ingles; el soporte multilingue se evalua solo en cuatro idiomas (zh, ja, es, ru) y el rendimiento en espanol real no se desglosa.
- Licencia Apache-2.0 con las obligaciones de atribucion del modelo base Qwen; las condiciones de uso comercial dependen del modelo origen.
- La cuantizacion MLX 8-bit requiere memoria unificada de 96-128 GB en Apple Silicon y no es ejecutable en GPUs dedicadas convencionales sin recurrir a otras variantes (FP8, NVFP4, GGUF).
- El repo ocupa 104,0 GB, lo que puede resultar inviable en discos con espacio limitado aunque la inferencia use 56 GiB en memoria.
- Rendimiento en tool calling multi-turno moderado (BFCL-MT 48,0 %) y susceptibilidad a inyeccion de prompts medida en AgentDojo (1,6 % de ASR en 485 emparejadas), a considerar en entornos de agentes en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en la model card, sin URL directa en la informacion disponible)
- Linea de licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- BF16 + LoRA PEFT: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16

Nota: la busqueda web devuelve exclusivamente resultados sobre el videojuego Spellbreak (Steam, Wikipedia, Epic Games Store, comunidad Elemental Fracture) sin relacion con este modelo; no se dispone de papers ni blogs adicionales sobre el modelo en la informacion proporcionada.
