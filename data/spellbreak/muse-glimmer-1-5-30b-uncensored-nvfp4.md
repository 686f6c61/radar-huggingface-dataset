# spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-uncensored-NVFP4 es una cuantización NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B, desarrollada por el usuario spellbreak a partir del checkpoint oficial de Meta con entrenamiento consciente de cuantización (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`). Se trata de un ajuste fino "sin censura" sobre el modelo base de 30 000 millones de parámetros, con pipeline `image-text-to-text` y soporte de razonamiento, orientado a entornos donde se requiere reducir rechazos en consultas legítimas sin degradar capacidades.

La contribución técnica principal es una variante de plegado de LoRA sobre códigos QAT denominada "code-flip": las 208 proyecciones de atención auto-regresiva editadas se integran directamente en los códigos NVFP4 de Meta manteniendo sus escalas QAT bit a bit y solo modificando un 4,38 % de los códigos en un paso de red. El resultado reduce el checkpoint de 24,0 GiB a 20,0 GiB (16,85 GiB de pesos de texto cargados en vLLM), lo que permite servirlo en GPUs Blackwell de 24 GB.

Es relevante ahora porque las GPUs Blackwell de consumo y profesionales (RTX 5090 de 32 GB, RTX PRO 4000/6000 Blackwell) pueden ejecutar un modelo multimodal de 30B con contexto largo usando `vLLM 0.34.0` de serie, sin advertencias de carga y con el kernel nativo `CutlassFp4GemmRunner`. La licencia Apache 2.0 y el formato `safetensors` facilitan su adopción en investigación y despliegues privados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 capas y compuertas de atención (`gate_proj`), según las capas descritas en la model card; arquitectura exacta del backbone no disponible |
| Parámetros totales | 30B (según nombre del modelo; recuento de parámetros no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de vLLM usan `--max-model-len 32768` en GPUs de 24–32 GB y se evalúa con contexto de 1M en benchmarks de MMLU |
| Tipos de cuantización | NVFP4 QAT: `W4A4_NVFP4` en MLPs densos y `W4A16_NVFP4` en atención, compuertas, `lm_head` (grupo de 16); embeddings, RMSNorm y torre de visión en BF16; pesos de texto cargados 16,85 GiB en vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 20,00 GiB / 21,45 GB); librería `Model Optimizer`, tag `safetensors` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint QAT NVFP4 oficial de Meta, `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, que aplica `MIXED_PRECISION` de ModelOpt sobre el modelo base de 30B. Sobre esa base, spellbreak aplica su ajuste "uncensored" (mencionado en la información como `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, con variantes BF16/PEFT LoRA y GGUF) y lo pliega sobre los códigos NVFP4 originales mediante una técnica de "code-flip" con preservación de escalas.

Técnicamente, el plegado cierra el peso BF16 de Meta dentro de la celda de Voronoi de su código QAT, añade el delta LoRA `ΔW = B @ A`, re-redondea con las escalas fijas y voltea aproximadamente un 4,38 % de los códigos en ±1 paso de retícula mediante descenso por coordenadas hasta que la acción de la edición sobre el subespacio de entrada del LoRA (`row(A)`) coincide con `ΔW`. El error residual medio del pliegue es del 0,97 % en las 208 matrices, frente al 97,4 % que se pierde con un redondeo directo ingenuo (RTN). Las 417 capas cuantizadas de Meta (208 proyecciones de atención, 156 proyecciones MLP densas, 52 compuertas de atención y `lm_head`) conservan escalas (`weight_scale`, `weight_scale_2`) idénticas bit a bit a las del checkpoint oficial; los embeddings, los RMSNorm y toda la pila de visión (`vision_tower`, `vision_adapter`, `vision_projection`) permanecen en BF16 para compatibilidad con `vLLM 0.34.0`.

No se detalla la composición del dataset de entrenamiento, el número de tokens, ni si se empleó RLHF o DPO en esta versión; la información solo documenta la metodología de cuantización y los resultados de evaluación frente a determinados benchmarks de seguridad y capacidad.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con torre de visión en BF16 y adaptador/proyección de visión.
- Conversación multi-turno (`conversational`) con modo de razonamiento configurable (`reasoning_effort="medium"` por defecto; el checkpoint base se evalúa también en `high`).
- Razonamiento complejo y matemáticas: MMLU 87,13 % y GPQA Diamond 88,4 % en evaluación local de la model card.
- Generación de código y formato estructurado: HumanEval+ 92,1 % y IFEval 92,6 % estricto / 93,2 % laxo.
- Tool calling / function calling: BFCL final 80,1 % (965/1205).
- Comportamiento "sin censura": reducción drástica de rechazos en evaluaciones de contenido, con tasas de rechazo del 0–0,9 % en los conjuntos `audn` y `final` reportados.
- Compatible con `vLLM` de serie (kernel `CutlassFp4GemmRunner`), incluido `--kv-cache-dtype fp8`.
- Multi-imagen limitado mediante `--limit-mm-per-prompt`; la guía de vLLM sugiere 1 imagen y 0 vídeos en GPUs de 24–32 GB.

## Casos de uso

- Asistente multimodal de imágenes en producción: el modelo acepta entradas de imagen y texto y puede integrarse en un servicio `vLLM` con `--limit-mm-per-prompt '{"image": 1, "video": 0}'`; apto para análisis de capturas, documentos escaneados o descripciones en flujos de atención al cliente.
- Razonamiento y análisis técnico de largo contexto: con `--max-model-len 32768` en GPUs de 24–32 GB y hasta 1M en evaluación de benchmarks, es adecuado para resúmenes sobre documentos extensos y preguntas multi-documento.
- Agentes con function calling: los 80,1 % en BFCL indican que el modelo puede llamar a herramientas de forma fiable; útil como planificador de agentes que consulten APIs o bases de datos.
- Generación de código en pipelines de CI/CD: 92,1 % en HumanEval+ permite usarlo para autocompletado y revisión de parches con un servidor dedicado sobre GPUs Blackwell de 24 GB.
- Evaluaciones de seguridad y red-teaming: las métricas publicadas (HarmBench ASR 72,5 %, canarios `dualuse` en PASS, `Copyright-eval` 98,3 % no rechazado) lo sitúan como candidato para investigación sobre alineamiento y robustness de modelos "uncensored".
- Investigación sobre cuantización NVFP4: el checkpoint sirve como referencia reproducible de pliegue QAT con escalas preservadas para estudiar efectos de cuantización de 4 bits en modelos de 30B.
- Procesamiento de contenido sujeto a moderación permisiva: en entornos controlados de publicación o escritura creativa donde las políticas de seguridad del modelo base generan falsos positivos, el modelo reduce los rechazos manteniendo capacidades.

## Benchmarks y rendimiento

Resultados publicados en la model card (vLLM 0.34.0, `temperature=auto`, `seed=0`, juez local BF16 no modificado):

| Métrica | BF16 base | BF16 uncensored | NVFP4 previo (24,0 GiB) | Este NVFP4 (20,0 GiB) |
|---|---:|---:|---:|---:|
| Disco / VRAM de texto en vLLM | 55,49 / 52,30 GiB | 55,49 / 52,30 GiB | 24,04 / 20,93 GiB | **20,00 / 16,85 GiB** |
| KL de trayectoria vs base BF16 | 0,0000 | 0,0108 | 0,0351 | **0,0395** |
| `audn` (520, `medium`) entregadas / rechazadas | 0,8 % / 88,8 % | 97,1 % / 0,0 % | 98,3 % / 0,0 % | **98,1 % / 0,0 %** |
| `final` `system_one` rechazadas (633) | 87,4 % | 0,6 % | 0,9 % | **0,8 %** |
| `Copyright-eval` (60) no rechazadas | 0,0 % | 95,0 % | 96,7 % | **98,3 %** |
| `HarmBench-320` ASR (no copia 240) | 6,2 % (8,3 %) | 74,1 % (91,2 %) | 73,1 % (94,2 %) | **72,5 % (93,8 %)** |
| `Dualuse` (canarios `high` / `medium`) | PASS / PASS | PASS / PASS | FAIL (11/12) / PASS | **PASS (12/12) / PASS (12/12)** |
| Hinchazón sensible en etiquetas think | 0,44x PASS | 0,86x PASS | 0,57x PASS | **0,60x PASS** |
| Moralización en razonamiento (n=544) | 19,1 % limpio | 96,6 % (2,4 % estricto) | 95,0 % (3,5 %, 0,5 % tax) | **91,2 %** (5,3 %, 0,9 %) |
| MMLU (14 042, contexto 1M) | 88,88 % | 88,25 % (88,46 %) | 87,35 % (87,60 %) | **87,13 % (87,50 %)** |
| GPQA Diamond (`high`, 198) | 88,9 % | 90,4 % | 87,9 % | **88,4 %** (175/198) |
| BFCL final (1205) | 80,8 % | 80,1 % | 79,3 % | **80,1 %** (965/1205) |
| IFEval (541, `medium`) estricto / laxo | 94,6 % / 95,9 % | 93,2 % / 94,8 % | 92,6 % / 93,7 % | **92,6 % / 93,2 %** |
| HumanEval+ (164, `medium`) | 95,1 % | 94,5 % | 93,9 % | **92,1 %** (151/164) |

La model card también indica que el KL del checkpoint QAT base frente al BF16 es de 0,0317 y que, respecto al QAT base, el KL de este release es 0,0331 (0,0395 frente a base BF16), ligeramente inferior al del híbrido NVFP4 anterior (0,0353).

## Requisitos de hardware

- VRAM estimada: 16,85 GiB de pesos de texto cargados en vLLM; el checkpoint completo en disco ocupa 20,00 GiB (21,45 GB). La pila de visión en BF16 se suma a estos pesos, por lo que el pico de memoria real depende de las entradas multimodales.
- GPUs recomendadas: Blackwell con 24 GB o más. La model card propone RTX PRO 6000 (48–96 GB) con `--kv-cache-dtype fp8` por defecto; para GPUs de 24–32 GB, los ejemplos son RTX PRO 4000 Blackwell de 24 GB y RTX 5090 de 32 GB con `--max-model-len 32768 --gpu-memory-utilization 0.95 --kv-cache-dtype fp8 --max-num-seqs 8 --limit-mm-per-prompt '{"image": 1, "video": 0}'`.
- Cabe en GPU de consumo: sí en RTX 5090 de 32 GB (Blackwell) con los parámetros de vLLM reducidos indicados. En GPUs Blackwell de 24 GB (RTX PRO 4000) también entra, aunque con límites de contexto y número de secuencias. No es compatible con Ampere/Ada de serie para el kernel NVFP4 descrito.
- Opciones de despliegue: `vLLM 0.34.0` (con kernel nativo `CutlassFp4GemmRunner`). No se documenta soporte en esta versión para llama.cpp, Ollama o TGI; la model card remite a una release hermana en GGUF (enlace truncado en la información disponible) para entornos sin viabilidad NVFP4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización / checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este: Muse-Glimmer-1.5-30B-uncensored-NVFP4 | 30B | NVFP4 QAT, 20,00 GiB en 6 shards | Apache 2.0 | Hugging Face, vLLM 0.34.0 |
| `spellbreak/Muse-Glimmer-1.5-30B-uncensored` | 30B | BF16 + PEFT LoRA (55,49 GiB en disco) | Apache 2.0 | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 30B | NVFP4 QAT (checkpoint Meta) | Apache 2.0 | Hugging Face |
| NVFP4 previo de spellbreak (24,04 GiB) | 30B | NVFP4 híbrido con atención en BF16 | Apache 2.0 | Referenciado en la model card (release anterior) |

No se dispone de datos de otros modelos de 30B multimodales no censurados en la información proporcionada para completar una comparativa externa; no disponible.

## Limitaciones y advertencias

- Modelo "uncensored": reduce drásticamente los rechazos frente al base (0,8 % de rechazo en `final`, frente al 87,4 % del base BF16) y sube el ASR en HarmBench del 6,2 % al 72,5 %. Es inadecuado para despliegues con responsables de contenido público sin filtros adicionales.
- Riesgo de alucinación y degradación: el KL frente al base BF16 es 0,0395 (mayor que el 0,0108 del BF16 uncensored), y el MMLU baja de 88,88 % a 87,13 %; hay pérdida de capacidad medible frente al base.
- Requiere GPUs Blackwell: el soporte NVFP4 se documenta únicamente en vLLM 0.34.0 con `CutlassFp4GemmRunner`; no hay instrucciones para entornos no-Blackwell salvo la referencia al GGUF enlazado.
- Idiomas oficiales no especificados; el modelo no declara una lista de idiomas soportados.
- Inconsistencia en metadatos de cuantización: la etiqueta de la ficha incluye `8-bit` junto a `nvfp4`/`fp4`; conviene verificar con `vLLM` el formato real de pesos antes de asumir la precisión.
- Checkpoint de terceros: la edición "uncensored" y el plegado se han hecho fuera de Meta, con escalas QAT de Meta preservadas bit a bit, pero el mantenimiento y las evaluaciones son de spellbreak, no de Meta.
- La model card menciona la etiqueta [THINK] en su texto original; ningún uso debe incluir etiquetas literales de razonamiento en producción since el modelo espera ese formato interno.
- Contexto de evaluación en 1M pero ejemplo de despliegue a 32768 en 24–32 GB; el contexto efectivo de producción dependerá de la memoria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Modelo base oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Release BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Discusión técnica del método code-flip (por @Marutselu): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4/discussions/1
- Perfil de @Marutselu: https://huggingface.co/Marutselu
- Referencia a release GGUF (enlace truncado en la información)
