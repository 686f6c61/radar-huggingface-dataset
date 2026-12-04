# Pentium95/Inkling-2-Mini-W4A16-g128-gptq

## Resumen

Inkling-2-Mini-W4A16-g128-gptq es una recuantización de tipo GPTQ del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario Pentium95 (Pento95) bajo licencia Apache-2.0. El objetivo no es otro que hacer viable la inferencia del modelo original en una única GPU Ampere de 24 GB, en concreto una RTX 3090 o 3090 Ti, algo imposible con los pesos de referencia, que ocupan unos 20 GB y emplean formatos de expertos (NVFP4 y MXFP8) que el vLLM estándar no sabe cargar sin parches.

El checkpoint conserva la arquitectura del modelo base, un transformer con mezcla de expertos (MoE) de 26.770 millones de parámetros totales, y reemplaza los expertos enrutados de las 24 capas por versiones INT4 con grupo de 128 y calibración GPTQ. El resto de componentes (atención, LM head, embeddings, torre de visión, proyector y drafter DSpark) se mantienen en bf16 tal y como se publicaron, aunque la herramienta de despliegue HyperInkling los convierte a INT8 en tiempo de carga. El repositorio ocupa 17,2 GB en disco.

La relevancia de esta ficha es doble: por un lado demuestra que un MoE multimodal de casi 27.000 millones de parámetros puede servirse en hardware de consumo con pérdidas de calidad medibles y pequeñas; por otro, documenta con detalle el proceso de calibración, las métricas de divergencia KL frente al original y el rendimiento real de prefill y decodificación en una RTX 3090 Ti. Es, en la práctica, una guía de referencia para quien quiera replicar el despliegue o evaluar el coste de cuantizar expertos MoE a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text, con drafter de decodificación especulativa DSpark |
| Parametros totales | 26.770.847.232 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 349k tokens en una RTX 3090 Ti con HyperInkling y caché KV FP8 (8 peticiones simultáneas, torre de visión en GPU); hasta 500k sin especulación, sin visión, async off y chunk 1024 |
| Tipos de cuantizacion | Expertos enrutados INT4 GPTQ, grupo 128, asimétrico, empaquetado AWQ para Marlin; atención, LM head y embeddings en bf16 (INT8 g128 en carga con HyperInkling); torre de visión y proyector en bf16; drafter DSpark en bf16 (INT4 en carga con HyperInkling); routers, norms y controladores de bucle sin cambios |
| Idiomas soportados | no disponible (la calibración incluyó italiano y la model card menciona transcripciones en italiano, pero no se publica una lista oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (GPTQ INT4 para expertos), repo de 17,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos y capacidades multimodales (pipeline image-text-to-text), que incluye una torre de visión con su proyector, un drafter de decodificación especulativa denominado DSpark y controladores de bucle (loop controllers) para el razonamiento. Esta recuantización no reentrena el modelo: parte de los pesos del checkpoint original ya desquantizados (NVFP4 en las capas 0-19 y MXFP8 en las 20-23) y aplica GPTQ por experto. No existe un maestro bf16 de los expertos, por lo que la referencia de calidad es el propio release original.

La calibración empleó 166.000 tokens extraídos de cinco conjuntos públicos: NousResearch/hermes-function-calling-v1, pixparse/docvqa-single-page-questions, ise-uiuc/Magicoder-Evol-Instruct-110K, wikimedia/wikipedia 20231101.it y HuggingFaceH4/ultrachat_200k. Las respuestas se generaron con el checkpoint original y se capturaron las entradas y el enrutamiento del MoE para calibrar cada experto por separado. Una segunda ronda de otros 166.000 tokens no produjo cambios medibles, lo que sugiere que la calibración converge. El pipeline completo está disponible en el directorio `prepare/` de HyperInkling. La innovación técnica destacable es el empaquetado AWQ para kernels Marlin, que permite ejecutar expertos INT4 en GPUs Ampere, junto con la conversión en carga de atención, embeddings y drafter a INT8 y el uso de caché KV en FP8 E4M3.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto muy largo (hasta cientos de miles de tokens en el despliegue recomendado).
- Razonamiento con modo de pensamiento: el servidor OpenAI-compatible de HyperInkling expone `--reasoning-parser inkling`; la model card advierte de bucles de razonamiento largos en el modelo base.
- Capacidades multimodales de imagen a texto: la torre de visión y el proyector se conservan en bf16, por lo que el modelo procesa imágenes y documentos escaneados.
- Tool calling y function calling: parser dedicado `--tool-call-parser inkling` en el servidor; la batería de calidad mide llamadas a herramientas con coincidencia exacta de nombres.
- Generación de código: la calibración incluye Magicoder-Evol-Instruct y las pruebas cubren transcripciones de código.
- Razonamiento matemático: GSM8K evaluado con precisión del 0,970, idéntica al checkpoint original.
- Comprensión de documentos: DocVQA evaluado como JSON estricto con ANLS de 0,935.
- Decodificación especulativa integrada mediante los drafters DSpark (propio del checkpoint) y DFlash2 (externo, por defecto en HyperInkling).
- Capacidades multilingües parciales: la calibración incluye italiano, pero no se publica una lista oficial de idiomas.

## Casos de uso

- Asistente conversacional de contexto largo en una sola GPU: con hasta 349k tokens de contexto efectivo en una RTX 3090 Ti, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar, algo inusual en hardware de consumo.
- Análisis de documentos escaneados y formularios: la torre de visión en bf16 y el rendimiento en DocVQA (ANLS 0,935 con JSON válido en el 99,5% de los casos) lo hacen adecuado para extracción estructurada de datos de facturas, informes o páginas web renderizadas.
- Agente con tool calling en producción: el servidor OpenAI-compatible con parser de herramientas permite integrarlo en pipelines de agentes que invocan APIs, consultan bases de datos o ejecutan acciones, con la advertencia de limitar el número de turnos por los bucles de razonamiento del modelo base.
- Generación y revisión de código en local: útil para desarrolladores que necesitan un asistente de código sin enviar datos a la nube, con la ventaja de que todo el stack (vLLM parcheado, launcher y wizard) se despliega con Docker Compose.
- Razonamiento matemático y resolución de problemas: con GSM8K al 0,970, puede emplearse en tutoría automatizada o verificación de cálculos paso a paso, siempre acotando `max_tokens`.
- Procesamiento por lotes de documentos en italiano o multilingüe: la calibración incluyó Wikipedia en italiano, lo que lo hace razonable para tareas de resumen o extracción en ese idioma, aunque sin garantías oficiales de cobertura.
- Servicio de inferencia de bajo coste para equipos pequeños: 702 tok/s agregados en decodificación con 6 peticiones simultáneas y especulación DSpark en una 3090 Ti permiten atender cargas moderadas sin infraestructura de centro de datos.
- Prototipado e investigación de cuantización MoE: el repositorio documenta el pipeline de calibración y las métricas de divergencia, sirviendo como base reproducible para estudiar el impacto de INT4 en expertos enrutados.

## Benchmarks y rendimiento

Divergencia frente al checkpoint original (KL forzado por profesor sobre 22 transcripciones reservadas, una petición a la vez):

| Configuracion | KL mediana | KL media | Coincidencia top-1 |
|---|---|---|---|
| Original contra sí mismo | 0 | 0 | 100% |
| Expertos INT4 round-to-nearest (build anterior) | 0,0039 | 0,133 | 91,2% |
| Expertos INT4 GPTQ (este checkpoint) | 0,0030 | 0,117 | 92,5% |
| + atención INT8, head, embeddings, KV FP8 (por defecto en HyperInkling) | 0,0031 | 0,123 | 92,1% |

Precisión por tarea (greedy, 200 ítems, ruido de ±1 a ±3 puntos):

| Tarea | Checkpoint original | Este checkpoint con HyperInkling |
|---|---|---|
| GSM8K | 0,970 | 0,970 |
| Tool calls, exacto (solo nombres) | 0,645 (0,735) | 0,615 (0,710) |
| DocVQA como JSON estricto, ANLS (JSON válido) | 0,938 (99,5%) | 0,935 (99,5%) |

Rendimiento en RTX 3090 Ti con undervolt a 350 W y gpu-unlock (tok/s):

| Metrica | 1 peticion sin especulacion | 1 peticion DSpark | 1 peticion DFlash2 | 6 peticiones sin especulacion | 6 peticiones DSpark | 6 peticiones DFlash2 |
|---|---|---|---|---|---|---|
| Prefill por peticion, 8k | 6.148 | 6.307 | 6.267 | 1.831 | 1.857 | 1.825 |
| Prefill agregado, 8k | 6.148 | 6.307 | 6.267 | 6.337 | 6.334 | 6.304 |
| Decode por peticion, 8k | 131 | 290 | 219 | 69 | 117 | 106 |
| Decode agregado, 8k | 131 | 290 | 219 | 414 | 702 | 636 |
| Prefill por peticion, 32k | 5.550 | 5.555 | 5.533 | 1.677 | 1.650 | 1.677 |
| Prefill agregado, 32k | 5.550 | 5.555 | 5.533 | 5.556 | 5.518 | 5.525 |
| Decode por peticion, 32k | 123 | 261 | 204 | 57 | 111 | 93 |
| Decode agregado, 32k | 123 | 261 | 204 | 345 | 664 | 561 |

DFlash2 es superior en prompts de hasta ~1k tokens, código, JSON e imágenes; DSpark lo es en respuestas que leen un prompt largo completo.

## Requisitos de hardware

- VRAM estimada: 24 GB para una RTX 3090 o 3090 Ti, con pesos de 17,2 GB en disco y caché KV en FP8 E4M3 ajustada por el servidor al arrancar.
- GPU soportadas: exclusivamente RTX 3090 y 3090 Ti (Ampere). La model card indica explícitamente que no hay soporte para otras generaciones ni para multi-GPU.
- Consumer GPU: sí, en las dos tarjetas mencionadas; no se documenta compatibilidad con 4090, 4080 u otras.
- Opciones de despliegue: vLLM parcheado mediante HyperInkling (un parche sobre vLLM de referencia, launcher y wizard de configuración). El vLLM estándar no carga el formato de expertos sin ese parche. El servidor es compatible con la API de OpenAI (`/v1`, modelo `inkling-2-mini`).
- Contexto máximo por configuración (8 peticiones simultáneas, KV FP8): 349k con DFlash2 y visión en GPU, 340k con DSpark, 431k sin especulación; con la torre de visión en RAM del host, 390k/375k/471k; solo texto, 388k/377k/473k. Desactivar async scheduling añade ~18k; chunk de prefill de 1024 añade ~13k; el máximo documentado es 500k.
- Throughput: hasta 702 tok/s agregados en decodificación con 6 peticiones y DSpark a 8k; prefill agregado en torno a 6.300 tok/s a 8k.
- Latencia: 131 tok/s por petición sin especulación a 8k; 290 tok/s con DSpark a 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (original, thinkingmachines) | 26.770 M | no disponible | Apache-2.0 | Hugging Face | Pesos NVFP4/MXFP8, ~20 GB, requiere vLLM parcheado; calidad de referencia |
| Inkling-2-Mini-W4A16-g128-gptq (este) | 26.770 M | hasta 349k en 3090 Ti | Apache-2.0 | Hugging Face | INT4 GPTQ, 17,2 GB, cabe en 24 GB; KL mediana 0,0030 frente al original |
| DFlash2 drafter (incoai/Inkling-2-Mini-DFlash2) | no disponible | no disponible | no disponible | Hugging Face | No es un modelo completo, sino un drafter de especulación que se combina con el base; mejor en prompts cortos y código |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La model card advierte de bucles de razonamiento largos en el modelo base: es imprescindible acotar `max_tokens` y el número de turnos del agente.
- Requiere el parche de HyperInkling sobre vLLM; el vLLM estándar no reconoce el formato de expertos. Sin ese stack, el checkpoint no es utilizable.
- Soporte limitado a una única RTX 3090 o 3090 Ti: no hay soporte multi-GPU ni para otras generaciones, y el autor no ofrece garantía de soporte ("personal project").
- Pérdida de calidad medible aunque pequeña: KL mediana de 0,0030 y coincidencia top-1 del 92,5% frente al original; las llamadas a herramientas bajan de 0,645 a 0,615 en coincidencia exacta.
- No se publica lista oficial de idiomas soportados; la cobertura multilingüe es incierta más allá de lo que sugiera la calibración (incluye italiano).
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de sesgo ni de seguridad.
- El rendimiento medido corresponde a una 3090 Ti con undervolt y gpu-unlock; en una 3090 estándar las cifras de prefill y decodificación serán inferiores.
- La temperatura por defecto es 1,0, igual que en el modelo base; ajustarla puede ser necesario para tareas deterministas.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue depende de componentes de terceros (vLLM parcheado, drafters) cuyas licencias conviene verificar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio HyperInkling: https://github.com/Pento95/HyperInkling
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- gpu-unlock: https://github.com/zagitta/gpu-unlock
- Enfoque de portado HyperQwen: https://github.com/syv-ai/HyperQwen
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/69028
- PR de soporte Ampere: https://github.com/vllm-project/vllm/pull/69165
- PR de KV FP8: https://github.com/vllm-project/vllm/pull/70581
- PR de ideas siguientes pasos: https://github.com/vllm-project/vllm/pull/69141
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
