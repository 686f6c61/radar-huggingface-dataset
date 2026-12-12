# Xylolabs/GLM-4.7-Flash-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tensix-BFP4 es una versión cuantizada del modelo zai-org/GLM-4.7-Flash, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs Blackhole y Wormhole) mediante el stack tt-metal/ttnn. El modelo conserva la arquitectura original GLM-4.7-Flash (etiqueta interna `glm4_moe_lite`) con 31.221.488.576 parámetros totales, pero reemplaza buena parte de los pesos por cuantización de bloque en coma flotante de 4 bits (bfloat4_b, BFP4), reduciendo el repositorio empaquetado a 17,764 GB frente a los 62,5 GB del repo completo.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantización BFP4 orientada a hardware no-GPU (Tenstorrent), algo poco frecuente en el ecosistema; por otro, sirve como referencia de cómo se publican pesos cuantizados con métricas de fidelidad explícitas (KL medio de 0,093059 frente a BF16 sobre 16.288 posiciones de inglés y coreano). El modelo base es un MoE ligero de la familia GLM-4.5/4.7, orientado a razonamiento agéntico, código y tool calling, con licencia MIT.

La cuantización afecta a MLA, capas densas y MLP enrutadas y compartidas en bfloat4_b, mientras que el resto de tensores se mantienen en bf16/float32. El resultado es un checkpoint pensado para inferencia en Transformers 5.22.2 o superior y para despliegue en TT-QuietBox 2 (Blackhole), aunque el propio autor advierte de que aún no hay resultados destacados publicados en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `glm4_moe_lite`), con atención MLA |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLA, densas y MLP enrutadas/compartidas; resto bf16/float32 |
| Idiomas soportados | en, zh (coreano usado solo en la evaluación KL) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json` e índice de safetensors |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash pertenece a la familia GLM-4.5/4.7, descrita en el paper arXiv:2508.06471 ("GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models"). Se trata de un transformer con mezcla de expertos (MoE) y atención multi-cabeza latente (MLA), tal como refleja la etiqueta `glm4_moe_lite` y la mención explícita a `q_b_proj` y `kv_a_proj_with_mqa` en la model card. La arquitectura incluye 47 capas de decodificador, cada una con proyecciones MLA y MLP con expertos enrutados y compartidos.

El entrenamiento original del modelo base no se detalla en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO: no disponible). Lo que sí documenta esta ficha es el proceso de cuantización: Xylolabs aplica cuantización de bloque en coma flotante de 4 bits (BFP4) sobre MLA, capas densas y MLP enrutadas/compartidas, manteniendo el resto en bf16/float32. Se incluyen scripts (`pack_tensix.py`, `verify_grid.py`) para empaquetar y verificar los pesos en formato Tensix, con una reordenación específica de `q_b_proj` y `kv_a_proj_with_mqa` (primeras 192/512 filas intactas y permutación par/impar de las últimas 64 filas) para alinear los pares rotatorios con el layout de empaquetado. La fidelidad se mide con KL medio de 0,093059 frente a BF16 sobre 16.288 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Capacidades

- Generación de texto en inglés y chino, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento y código: el modelo base GLM-4.7-Flash está orientado a tareas ARC (agénticas, razonamiento y coding), según el paper citado.
- Tool calling / function calling: herencia del modelo base GLM-4.5/4.7, aunque no se detalla en la model card de esta versión cuantizada.
- Razonamiento multi-paso y uso como agente: capacidad atribuible al modelo base, no verificada específicamente en la versión BFP4.
- Capacidades multilingües limitadas a en y zh según la etiqueta `language`.
- Ejecución en Transformers 5.22.2 o superior y despliegue en hardware Tenstorrent Tensix mediante ttnn/tt-metal.
- No se documentan capacidades de visión, audio ni modo thinking explícito en esta ficha.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: el checkpoint está empaquetado para TT-QuietBox 2 (Blackhole) y permite ejecutar un MoE de 31B en NPUs Tensix con pesos BFP4, reduciendo el footprint a 17,764 GB.
- Evaluación de cuantización BFP4: útil para investigadores que quieran medir la degradación (KL 0,093 frente a BF16) en tareas de generación y comparar con otras estrategias de cuantización de 4 bits.
- Prototipado de pipelines de código: al heredar las capacidades ARC del modelo base, puede integrarse en asistentes de programación siempre que se ejecute sobre Transformers 5.22.2+ o en Tensix.
- Generación de texto bilingüe en/zh: adecuado para aplicaciones de documentación o atención al cliente en inglés y chino, con la salvedad de que el coreano solo se usa como conjunto de evaluación.
- Investigación en hardware no-GPU: sirve como referencia para estudiar el rendimiento de MoE con MLA sobre tt-metal/ttnn y validar la reordenación de `q_b_proj`/`kv_a_proj_with_mqa`.
- Despliegue con licencia permisiva: al ser MIT, puede integrarse en productos comerciales sin las restricciones de licencias copyleft, siempre citando la fuente y el NOTICE.
- Reproducibilidad de cuantizaciones: los scripts `pack_tensix.py` y `verify_grid.py` (Apache-2.0) permiten reproducir el empaquetado y verificar la fidelidad de los pesos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio vs BF16 (16.288 posiciones, en + ko) | 0,093059 |
| Tamano empaquetado BFP4 | 17,764 GB |
| Resultados en Blackhole (TT-QuietBox 2) | no disponible (el autor indica que aún no hay headline result) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo completo ocupa 62,5 GB; la carpeta `bfp4/` empaquetada ocupa 17,764 GB. Para cargar en Transformers se necesita memoria suficiente para los tensores bf16/float32 restantes, por lo que se recomienda al menos 40-48 GB de memoria de dispositivo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB. No se garantiza su funcionamiento en GPUs consumer de 24 GB sin cuantización adicional.
- Cabe en consumer GPU: no confirmado; probablemente no en 24 GB por el peso de los tensores no cuantizados.
- Despliegue: Transformers 5.22.2+ (`AutoModelForCausalLM`, `device_map="auto"`), ttnn/tt-metal para Tensix, y scripts de empaquetado/verificación del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tensix-BFP4 (este) | 31,2B | no disponible | MIT | safetensors BFP4 | Cuantizado para Tensix, KL 0,093 vs BF16 |
| zai-org/GLM-4.7-Flash (base) | 31,2B | no disponible | MIT | safetensors bf16 | Modelo original sin cuantizar |
| Otras cuantizaciones GLM-4.7-Flash | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- La cuantización BFP4 introduce degradación medible (KL 0,093 frente a BF16); no es un checkpoint sin pérdida.
- El autor advierte de que no hay resultados destacados publicados en Blackhole (TT-QuietBox 2); el rendimiento real en ese hardware está pendiente de validación.
- Idiomas soportados limitados a en y zh; el coreano solo se usa en la evaluación KL, no como idioma de producción declarado.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta ficha; se heredan del GLM-4.7-Flash original.
- La licencia MIT permite uso comercial, pero debe respetarse el NOTICE y la atribución al modelo base y a Xylolabs.
- Los scripts `pack_tensix.py` y `verify_grid.py` están bajo Apache-2.0, distinta de la licencia MIT de los pesos.
- Requiere Transformers 5.22.2 o superior para el quickstart de decoder; versiones anteriores pueden no cargar correctamente.
- La reordenación de `q_b_proj` y `kv_a_proj_with_mqa` es obligatoria antes del empaquetado; ignorarla produce resultados incorrectos en Tensix.
- No se documentan límites de contexto ni parámetros activos del MoE en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Paper GLM-4.5 (ARC): https://arxiv.org/abs/2508.06471
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md (en el repo del modelo): https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/LICENSE
- LICENSE-CODE (Apache-2.0): https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tensix-BFP4/blob/main/LICENSE-CODE
