# TheHouseOfTheDude/GLM-Steam-320B-A18B-v2_NVFP4-CSF

## Resumen

GLM-Steam-320B-A18B-v2_NVFP4-CSF es una cuantizacion post-entrenamiento (PTQ) en NVFP4 del fine-tune creativo TheDrummer/GLM-Steam-320B-A18B-v2-FP8, que a su vez deriva de zai-org/GLM-5.3-Flash. El modelo base es un transformer de mezcla de expertos (MoE) de 320.000 millones de parametros totales con 18.000 millones activos por token, e incluye torre de vision y una capa MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion la firma el usuario TheHouseOfTheDude y esta pensada exclusivamente para Hyperflare, el runtime nativo de NVIDIA para GPUs Blackwell.

El interes tecnico esta en el esquema de cuantizacion: los expertos enrutados se almacenan en NVFP4 (pesos E2M1 con grupo de 16) con escalas codificadas de forma sin perdida mediante el formato propietario `csf_32x2_v1`, mientras que atencion, expertos compartidos, MLP densa y torre de vision conservan los bytes FP8 o BF16 originales del fine-tune. El resultado ocupa unos 166 GiB y cabe en dos RTX PRO 6000 de 96 GB en tensor parallel 2, sirviendo un contexto de 1.048.576 tokens con decodificacion especulativa activada.

Es relevante porque demuestra que es posible servir un MoE de 320B con vision y contexto de un millon de tokens en hardware de estacion de trabajo profesional (no centro de datos H100/H200), a cambio de atarse a un runtime concreto. La contrapartida es clara: el formato CSF no lo leen vLLM ni SGLang, por lo que el checkpoint solo es util dentro del ecosistema Hyperflare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA, capa MTP y torre de vision (derivado de GLM-5.3-Flash) |
| Parametros totales | 320.000 millones |
| Parametros activos | 18.000 millones |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, grupo 16), NVFP4 W4A16 (expertos MTP), FP8 128x128 block, MXFP8, BF16 (vision y normas) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | MIT |
| Formato de pesos | Checkpoint Hyperflare (no safetensors estandar; escalas CSF `csf_32x2_v1`) |
| Tamano en disco | ~166 GiB |
| Hardware objetivo | 2 x RTX PRO 6000 Blackwell (96 GB, SM120), TP2 |
| Runtime | Hyperflare (Flare) exclusivamente |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GLM-5.3-Flash: un transformer MoE con atencion multi-head latente (MLA), capas densas en la parte baja (capas 0-2), expertos enrutados en las capas 3-44 y una capa 45 de MTP con sus propios expertos enrutados. La capa MTP actua como borrador para decodificacion especulativa, aceptando aproximadamente 2,2 tokens por paso con un 57% de tokens aceptados en mezclas de prosa y recuperacion. La torre de vision se mantiene en BF16 completo, lo que preserva la calidad multimodal del fine-tune original.

El proceso de cuantizacion es un PTQ con calibracion de activaciones sobre 14.000 muestras ponderadas hacia escritura creativa y roleplay: 40% escritura creativa (incluidas 700 muestras de formato largo a 8192 tokens), 15% roleplay, 10% codigo (Magicoder, OpenCodeReasoning, OpenCodeInstruct), 10% uso agentico de herramientas (Hermes function calling, APIGen-MT, trayectorias de OpenHands y SWE-agent), 10% razonamiento, 8% amplitud general y 7% vision (COCO captions, ChartQA). Las muestras se renderizan con la plantilla de chat propia de GLM-Steam a `reasoning_effort: high`. Los expertos enrutados usan NVFP4 con escalas de bloque derivadas del dequantizado FP32 del FP8 original (amax/6) y escalas de entrada estaticas calibradas; se aplican suelos a las escalas de entrada (0,75x para gate/up, 0,2x para down) para evitar recorte en expertos raramente enrutados. Las escalas CSF se decodificaron y compararon contra la fuente antes de escribirse, y el layout coincide tensor a tensor con el checkpoint cualificado de NVIDIA `nvidia/GLM-5.3-Flash-FP4-Local@76348dd`, de modo que la receta `glm53` de Hyperflare lo carga sin cambios.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable (`reasoning_effort`).
- Escritura creativa y roleplay de formato largo, optimizados por el fine-tune y por la calibracion ponderada.
- Comprension de imagenes (image-text-to-text): identificacion de formas, colores y contenido visual.
- Tool calling / function calling con tokens nativos (`<tool_call>`, `<arg_key>`, `<tool_response>`) y `finish_reason: tool_calls`.
- Razonamiento multi-paso y uso agentico (trayectorias de OpenHands y SWE-agent en calibracion).
- Generacion de codigo e instrucciones de codigo.
- Recuperacion de aguja en contexto largo (verificada a 27k y 109k tokens).
- Decodificacion especulativa via capa MTP integrada.

## Casos de uso

- Escritura creativa asistida a gran escala: el fine-tune y la calibracion al 40% en prosa larga permiten generar narrativa coherente de decenas de miles de tokens en una sola pasada gracias al contexto de 1M.
- Roleplay y personajes persistentes: la ventana de 1M tokens permite mantener historial completo de conversacion y fichas de personaje sin truncar, con calidad preservada por la calibracion al 15% en roleplay.
- Analisis de documentos extensos con imagenes: combinacion de contexto de 1M y torre de vision en BF16 para procesar informes con graficos y tablas (ChartQA en calibracion) en una sola llamada.
- Agentes de codigo en produccion: el soporte nativo de tool calling y las trayectorias SWE-agent en calibracion lo hacen apto para pipelines de reparacion de codigo y CI/CD, aunque limitado al runtime Hyperflare.
- Asistente con recuperacion aumentada sobre corpus masivos: la ventana de 1M y la recuperacion verificada a 109k tokens permiten inyectar bibliotecas enteras de documentacion sin chunking agresivo.
- Prototipado de investigacion en inference de MoE cuantizado: sirve como banco de pruebas para estudiar el impacto de NVFP4 con escalas CSF frente a FP8 en tareas creativas y de razonamiento.
- Despliegue on-premise en estaciones Blackwell: dos RTX PRO 6000 sustituyen a un nodo de centro de datos para servir un modelo de 320B con vision y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de serving medidas en 2 x RTX PRO 6000 a TP2, concurrencia 8 y MTP activado:

| Metrica | Resultado |
|---|---|
| Pesos por GPU | 88,07 GiB |
| KV cache | 1.802.752 tokens compartidos entre 8 peticiones |
| Prefill | ~13.200 tok/s (prompts de 27k y 109k tokens) |
| Decode, peticion unica (prosa) | 207 tok/s |
| Decode tras prompt largo | 240 tok/s |
| Decode sin MTP | 140 tok/s |
| MTP | 2,2 tokens por paso, 57% de tokens aceptados |
| Divergencia KL frente al FP8 original | No medida aun |

## Requisitos de hardware

- VRAM: ~166 GiB de pesos en total, repartidos en 88,07 GiB por GPU con TP2.
- GPU recomendadas: 2 x NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120). Otras GPUs Blackwell y TP4 no estan probados con este checkpoint.
- No cabe en GPUs de consumo (RTX 4090, 5090) ni en configuraciones de menos de 192 GB agregados.
- Despliegue: exclusivamente Hyperflare (receta `glm53`); vLLM y SGLang no pueden leer las escalas CSF.
- Rendimiento: ~13.200 tok/s de prefill y 207-240 tok/s de decode con MTP en la configuracion de referencia.
- El contexto de 1M tokens solo es viable gracias a que Hyperflare mantiene las escalas CSF comprimidas residentes, liberando memoria para el KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| GLM-Steam-320B-A18B-v2_NVFP4-CSF | 320B totales / 18B activos | 1.048.576 | NVFP4 + CSF | MIT | Hyperflare |
| TheDrummer/GLM-Steam-320B-A18B-v2-FP8 (base) | 320B / 18B | No disponible | FP8 | MIT | Multiples (formato FP8 estandar) |
| nvidia/GLM-5.3-Flash-FP4-Local | 320B / 18B | No disponible | NVFP4 (layout de referencia) | No disponible | Hyperflare (checkpoint cualificado) |
| zai-org/GLM-5.3-Flash (original) | 320B / 18B | No disponible | BF16/FP8 | No disponible | Multiples |

## Limitaciones y advertencias

- Dependencia total de Hyperflare: las escalas `csf_32x2_v1` no son legibles por vLLM ni SGLang, lo que bloquea cualquier despliegue fuera de ese runtime.
- La divergencia KL frente al FP8 original no se ha medido, por lo que no hay cuantificacion publica de la perdida de calidad por la cuantizacion NVFP4.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- El modo de decodificacion usa activaciones de 16 bits, pero el prefill emplea 4 bits; la calidad en prompts largos depende de las escalas de entrada calibradas y de los suelos aplicados.
- La aceptacion de MTP en prosa (57%) es inferior a la de codigo, lo que reduce la ventaja de velocidad en escritura creativa.
- Riesgo de alucinacion inherente a un modelo de 320B sin benchmarks publicados; no hay evaluacion de fidelidad factual en la informacion disponible.
- El checkpoint esta calibrado con sesgo hacia escritura creativa y roleplay, lo que puede degradar el comportamiento en tareas tecnicas o de razonamiento estricto respecto al modelo original.
- Aunque la licencia es MIT, el modelo base y el fine-tune intermedios pueden arrastrar condiciones adicionales no detalladas en la model card.
- Hardware muy especifico (Blackwell SM120); TP4 y otras GPUs Blackwell no estan probados.

## Enlaces

- Hugging Face: https://huggingface.co/TheHouseOfTheDude/GLM-Steam-320B-A18B-v2_NVFP4-CSF
- Modelo base (FP8): https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint cualificado de NVIDIA: `nvidia/GLM-5.3-Flash-FP4-Local@76348dd`
- Runtime Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
