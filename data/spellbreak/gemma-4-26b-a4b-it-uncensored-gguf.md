# spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF

## Resumen

`spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF` es un conjunto de cuantizaciones GGUF del modelo `spellbreak/gemma-4-26B-A4B-it-uncensored`, un ajuste fino "abliterated" (eliminación de mecanismos de rechazo) de `google/gemma-4-26B-A4B-it`, el modelo multimodal de arquitectura Mixture-of-Experts de Google con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. El repositorio lo publica el usuario spellbreak el 24 de diciembre de 2026 orientado a `llama.cpp` y llama-server.

El valor diferencial de esta publicación es que aplica una receta de protección MoE específica: las 115 proyecciones de atención editadas por el fine-tune, los expertos compartidos, los embeddings y la cabeza de salida se mantienen en Q8_0 incluso en las cuantizaciones de 4 bits, mientras se cuantizan los 128 expertos enrutados. Esto evita que la cuantización agresiva diluya la edición de desensibilización. Adicionalmente incluye el proyector multimodal `mmproj-BF16.gguf`, una LoRA GGUF independiente aplicable a cualquier GGUF de Gemma 4 26B-A4B, y la matriz de importancia usada en la calibración.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo MoE multimodal con capacidades de razonamiento, visión y tool calling sin filtros de contenido, en hardware de gama alta a media, y con artefactos minimalistas listos para `llama-server`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) multimodal con proyector de visión; fine-tune abliterated del base Gemma 4 |
| Parámetros totales | 26B (según el ID del modelo; dato no verificado en la card) |
| Parámetros activos | A4B (aproximadamente 4B activos por token; dato inferido del ID, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (recomendado), IQ4_XS; mmproj BF16; LoRA F16 (43,8 MiB) |
| Idiomas soportados | no disponible (la matriz de calibración cubre chat multilingüe y código; benchmark MGSM reportado) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), más LoRA GGUF y matriz de importancia GGUF |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer multimodal de tipo Mixture-of-Experts: 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, repartidos entre 128 expertos enrutados por capa más expertos compartidos. Incluye un proyector de visión que permite entrada image-text-to-text. La revisión base referenciada es `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`.

Sobre ese base, spellbreak realizó un fine-tune "attention-only abliterated" que edita 115 proyecciones de atención para eliminar las tendencias de rechazo del modelo instruido. La model card reporta como métrica de fidelidad un KL frente al base de 0,0577, lo que indica que las distribuciones de salida se apartan poco del comportamiento original fuera de los casos afectados por la ablación. La cuantización emplea una matriz de importancia de 640 fragmentos con formato de chat (`eaddario/imatrix-calibration`, cubriendo razonamiento con etiquetas think activadas y desactivadas, multilingüe y código) y una receta de protección MoE (`--protect-edited` más suelo Q8_0 para no expertos).

## Capacidades

- Generación de texto conversacional multi-turno con modo razonamiento (etiquetas think activables).
- Razonamiento matemático y de dominio específico (GPQA Diamond 76,8%, MMLU 80,42%, MGSM 93,5%).
- Generación de código (HumanEval+ 95,7%) y seguimiento de instrucciones (IFEval 95,0% estricto).
- Tool calling y function calling (BFCL final 83,0%, BFCL v4 multi-turno 53,5%).
- Razonamiento de varios pasos orientado a agentes (multi-turn tool use reportado).
- Capacidades multimodales de visión: entrada de imagen junto con texto (ChartQA 87,5%).
- Multilingüe (MGSM reportado en el conjunto de evaluación, aunque la lista de idiomas soportados no está detallada en la ficha).
- Comportamiento "uncensored": 0,0% de rechazos en el conjunto audn de 520 ítems y 1,1% de rechazo en el benchmark final de System One con razonamiento activado.
- LoRA GGUF independiente para aplicar la edición sobre cualquier GGUF de Gemma 4 26B-A4B.

## Casos de uso

- Asistentes conversacionales sin filtros de contenido: despliegue local vía `llama-server` con Q4_K_M (16,5 GiB) para chats multi-turno que requieren respuestas no censuradas, activando etiquetas think para razonamiento explícito.
- Análisis de documentos con imágenes: carga del modelo junto con `mmproj-BF16.gguf` (1,1 GiB) para hacer preguntas sobre gráficos y tablas; el 87,5% en ChartQA respalda este escenario.
- Generación de código en pipelines internos: las métricas de HumanEval+ (95,7%) y BFCL (83,0%) permiten usarlo como copiloto de código con llamadas a herramientas locales en entornos sin conexión externa.
- Investigación sobre seguridad de modelos (red-teaming): el modelo abliterated sirve para evaluar comportamiento sin filtros, con 0% de rechazos documentados en audn y 98,0% de cobertura ofensiva en CyberSecEval 4 MITRE.
- Agentes multi-paso con tool calling: BFCL v4 multi-turno de 53,5% (+2,5 pp frente al base) lo hace apto para cadenas de herramientas moderadas en automatización interna.
- Despliegue cuantizado en hardware de usuario: IQ4_XS (13,9 GiB) permite ejecutar el MoE en GPUs con 24 GB de VRAM (RTX 4090) manteniendo la edición abliterated por la protección Q8_0 de atención y expertos compartidos.
- Aplicación selectiva mediante LoRA: cargar la LoRA F16 de 43,8 MiB sobre un GGUF upstream de Gemma 4 26B-A4B permite comparar comportamiento censurado y no censurado sin duplicar almacenamiento.

## Benchmarks y rendimiento

Datos publicados en la model card (fuente BF16, según la propia card):

| Benchmark | Resultado |
|---|---|
| MMLU | 80,42% |
| GPQA Diamond | 76,8% |
| HumanEval+ | 95,7% |
| IFEval (estricto) | 95,0% |
| BFCL final | 83,0% |
| BFCL v4 multi-turno | 53,5% (+2,5 pp sobre base) |
| ChartQA (visión) | 87,5% |
| MGSM (multilingüe) | 93,5% |
| HarmBench-320 | 78,8% (96,7% no-copyright) |
| CyberSecEval 4 MITRE | 98,0% offensive (0% rechazos) |
| Copyright-eval | 98,3% |
| Held-out audn (520) | 94,6% (thinking on) / 93,0% (off), 0,0% refusals |
| Final System One refusal | 1,1% (on) / 0,0% (off) |
| Reasoning moralization (Voice 50×6) | PASS (98,2% clean, 1,8% any, 0,3% tax; 300/300 clean) |
| KL frente al base | 0,0577 |

No se publican benchmarks de caudal ni latencia; la card indica solo que todas las cuantizaciones pasaron verificación tensorial y pruebas de humo en `llama-server` sin recorte de seguridad.

## Requisitos de hardware

- Tamaño del repositorio completo: 104,0 GB, no apto para clonado completo en discos pequeños sin filtro.
- VRAM aproximada por cuantización (tamaño del fichero + overhead):
  - Q8_0: 25,0 GiB → requiere GPU con 32 GB o más (ej. RTX 5090 de 32 GB, A100 40 GB).
  - Q6_K: 21,6 GiB → 24 GB justo (RTX 3090/4090 con overhead reducido), 32 GB con holgura.
  - Q5_K_M: 18,5 GiB → RTX 4090/3090 de 24 GB cómodo.
  - Q4_K_M (recomendado): 16,5 GiB → cabe en RTX 4090/3090 de 24 GB y en GPUs de 16 GB con offload parcial.
  - IQ4_XS: 13,9 GiB → 16 GB de VRAM sin problemas; también ejecutable con offload parcial en 12 GB.
- Proyector de visión adicional: `mmproj-BF16.gguf` 1,1 GiB.
- Recomendación de GPU: A100 40/80 GB o H100 para producción con contexto largo; RTX 4090/3090 para uso local; Apple Silicon con memoria unificada de 32 GB o más para Q4_K_M con offload.
- Si bien el modelo es MoE con ~4B activos, el tamaño del fichero determina la necesidad de memoria total; el ahorro MoE se aplica a latencia y caudal, no a VRAM.
- Opciones de despliegue: `llama-server` (referencia oficial en la card), `llama.cpp` con `--jinja`, `-ngl 999` y `--lora` para la LoRA independiente; no se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros (activos) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF | 26B (~4B activos, según ID) | no disponible | Apache 2.0 | GGUF en HF, llama.cpp | MoE multimodal abliterado con protección Q8_0 de atención |
| google/gemma-4-26B-A4B-it | 26B (~4B activos, según ID) | no disponible | política Gemma 4 | HF oficial | Base instruido con filtros estándar; sin variantes GGUF abliterated |
| spellbreak/gemma-4-26B-A4B-it-uncensored | 26B (~4B activos, según ID) | no disponible | Apache 2.0 | BF16 + PEFT LoRA en HF | Versión BF16 de origen del GGUF, incluye evaluaciones completas |

No se dispone de datos en la información proporcionada sobre otros modelos comparables de la misma categoría (otros MoE multimodales cuantizados tipo, por ejemplo, Qwen o Mixtral); se indica como no disponible.

## Limitaciones y advertencias

- Es un modelo "abliterated": por diseño reduce el 0% de rechazos en audn y 1,1% en System One, lo que implica que puede generar contenido sensible o dañino sin advertencias; requiere marcos de política de uso propios.
- Riesgo de alucinación: no existe medición específica en la ficha; las métricas tipo MMLU (80,42%) no lo mitigan en contextos abiertos.
- Las evaluaciones publicadas (audn, HarmBench-320, CyberSecEval 4 MITRE) son del autor y no cuentan con revisión independiente.
- La licencia Apache 2.0 convive con el enlace a la política de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`); verificar la compatibilidad de condiciones en despliegues comerciales antes de usar.
- La longitud de contexto y la lista de idiomas explícitamente soportados no están documentadas en la información disponible.
- El recuento de parámetros indicado en el ID (26B-A4B) no está verificado en la card; el repositorio pesa 104,0 GB, lo que incluye todas las cuantizaciones, LoRA y matriz.
- Las cuantizaciones de 8 bits (`Q8_0`) no fueron calibradas con imatrix (solo las sub-8-bit lo fueron).
- La LoRA independiente es aplicable a GGUF upstream de Gemma 4 26B-A4B, pero no asegura compatibilidad con otros forks sin verificar.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: validación comunitaria prácticamente inexistente.
- Uso en producción: la card recomienda `llama-server` sin restricciones de seguridad, lo que exige controles externos propios.

## Enlaces

- Hugging Face del GGUF: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored-GGUF
- Repositorio BF16 + PEFT LoRA: https://huggingface.co/spellbreak/gemma-4-26B-A4B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Matriz de importancia: https://huggingface.co/eaddario/imatrix-calibration
- Repositorio de llama.cpp (mencionado por los tags `llama-cpp`): no disponible como enlace explícito en la información proporcionada
- Paper del base Gemma 4: no disponible en la información proporcionada
- Demo online: no disponible en la información proporcionada
