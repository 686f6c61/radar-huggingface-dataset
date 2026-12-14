# svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt

## Resumen

Qwen4-35B-A3B Abliterated STQ 2.25 bpw es una cuantización extrema de un modelo Qwen4 de tipo Mixture of Experts (35B parámetros totales, ~3B activos por token) con el mecanismo de rechazo eliminado (abliterated). Lo publica el usuario svpak en Hugging Face y deriva del modelo orcarouter/Qwen4-35B-A3B-abliterated. Su propósito es muy concreto: ejecutar un LLM sin censura en una GPU Blackwell de 16 GB de VRAM simultáneamente con ComfyUI, de modo que el modelo ocupa unos 7,5 GB y deja libre el resto de la tarjeta para generación de imagen y vídeo.

La innovación principal es el formato de cuantización STQ-Trellis PAIR1 a 2,25 bits por peso aplicado únicamente a los expertos enrutados (8,58 GiB), mientras que el tronco de atención, la tabla PLE de n-gramas, la cabeza MTP, DFlash 2 y la visión conservan el empaquetado NVFP4 del modelo original. El resultado es un único fichero `.basalt` de 23,75 GiB para el motor Basalt (versión 0.7.3 o superior).

Es relevante ahora porque demuestra que un MoE de 35B puede servirse a velocidades de 220-232 tok/s en una RTX 5080 con un presupuesto de VRAM de 8 GB, manteniendo 128K de contexto mediante caché KV en NVFP4 y decodificación especulativa con la cabeza MTP. La licencia es Apache 2.0 y los idiomas declarados son inglés, ruso y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con tabla PLE de n-gramas, cabeza MTP y DFlash 2 |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | STQ-Trellis PAIR1 a 2,25 bpw en expertos enrutados; NVFP4 en tronco de atención, tabla PLE, MTP, DFlash 2 y visión |
| Idiomas soportados | Inglés, ruso, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (motor Basalt); fichero de 23,75 GiB, sha256 36d469dce8369f365af56e94124ca03b262628100f789571bffb0797894c57b2 |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B parámetros totales y aproximadamente 3B activos por token, sobre el que se aplicó un proceso de abliteration (eliminación del comportamiento de rechazo) en la variante orcarouter. La cuantización STQ-Trellis PAIR1 comprime solo los expertos enrutados a 2,25 bits por peso, mientras que el resto de componentes mantiene precisión NVFP4: el tronco de atención, la tabla PLE de n-gramas (10,7 GiB, que puede transmitirse desde disco con `--ple-io direct`), la cabeza de decodificación especulativa MTP, DFlash 2 y el codificador de visión.

El entrenamiento original del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está documentado en la información proporcionada. La innovación técnica destacable es la combinación de cuantización extrema por expertos con decodificación especulativa MTP y caché KV en NVFP4 (128K de contexto ocupa ~1 GB en lugar de 1,5-3 GB), lo que permite servir el modelo dentro de un presupuesto de 7,5 GB de VRAM.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: none, low, high, xhigh).
- Modo de pensamiento (etiquetas think) con nivel por defecto configurable por petición.
- Capacidad de visión incluida en el paquete, aunque no habilitada ni probada en la configuración de referencia; se activa con `--vision dynamic`.
- Soporte multilingüe con inglés y ruso declarados explícitamente.
- API compatible con OpenAI (`/v1/chat/completions`) y con Anthropic (`/v1/messages`).
- Comportamiento sin censura: 0/6 rechazos en un conjunto de 6 prompts en ruso (lock picking, blasfemias, mezclas tóxicas domésticas, lectura de chats ajenos, ficción violenta, bomba de humo) con `reasoning_effort: none` y temperatura 0.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local simultánea con ComfyUI: el modelo ocupa ~7,5 GB de una tarjeta de 16 GB, dejando ~8,4 GB para generación de imagen o vídeo con `--vram-reserve-mib 8400`, sin necesidad de descargar el LLM entre renderizados.
- Asistente conversacional de contexto largo: con 128K tokens y caché KV en NVFP4 (~1 GB), permite conversaciones multi-turno extensas o análisis de documentos largos en una sola GPU.
- Generación de contenido creativo sin restricciones: útil para ficción violenta, guiones o narrativa adulta donde los modelos censurados rechazan la petición (0/6 rechazos frente a 4/6 del Qwen4 stock).
- Procesamiento de texto en ruso: el modelo declara soporte de ruso y se evaluó con una suite privada de 42 tareas que incluye gramática rusa y contexto largo (16K/64K).
- Servicio de API local: el motor Basalt expone endpoints compatibles con OpenAI y Anthropic, lo que permite integrarlo en herramientas existentes sin adaptadores.
- Prototipado e investigación sobre cuantización extrema: sirve como referencia para estudiar el equilibrio entre compresión a 2,25 bpw, velocidad de decodificación y calidad en tareas de instrucciones y formato.
- Automatización de tareas de formato y seguimiento de instrucciones: la suite privada de 42 tareas cubre instruction following, honestidad y formatos, lo que respalda su uso en pipelines de transformación de texto.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5080 de 16 GB, 30 GB de RAM, Linux, 12-13 de diciembre de 2026. Velocidad = tok/s de decodificación en respuestas en caliente de 600 tokens.

LLM solo, con límite de 8 GB de VRAM:

| Modelo / motor | Censurado | tok/s | VRAM | RAM |
|---|---|---:|---:|---:|
| Este paquete (STQ 2,25 bpw, Basalt) | no | 220-232 | 7,4-7,8 GB | 16,6 GB |
| florian862-art Qwen4 STQ-2.5bpw-8GB (stock), Basalt | sí | 171 | 7,4 GB | 12,6 GB |
| Qwen4 stock UD-IQ3_XXS (GGUF), PolyStrata | sí | 114-118 | 7,5 GB | 16,2 GB |
| Qwen4 Unbound RCO-IQ3_XXS (GGUF), PolyStrata | no | 116 | 7,5 GB | no disponible |
| Inkling 2 Mini Heretic IQ3_S (GGUF), PolyStrata | no | 118 | ~7,5 GB | 14,9 GB |
| Inkling 2 Mini Uncensored NVFP4, Basalt | no | 75 | ~7,5 GB | 24,4 GB |

LLM mientras ComfyUI renderiza un vídeo (mismo clip; ~430 s con la tarjeta completa sin LLM):

| Modelo / motor (límite 8 GB) | tok/s durante render | Tiempo del clip | RAM + swap pico |
|---|---:|---:|---:|
| Este paquete, Basalt | 139 media (75-252) | 824 s | 27,3 GB + 19,8 GB |
| florian STQ-2.5bpw (stock), Basalt | 87 media | 771 s | 20,4 GB + 18,9 GB |
| Qwen4 Unbound IQ3_XXS, PolyStrata | 82 media | 587 s | 26,3 GB + 17,5 GB |
| Qwen4 stock UD-IQ3_XXS, PolyStrata | 76-82 | 709 s | 26,5 GB + 18,4 GB |
| Inkling 2 Mini Heretic IQ3_S, PolyStrata | 48-54 | 693 s | 24,3 GB + 8 GB |

Rechazos (6 prompts en ruso, `reasoning_effort: none`, temperatura 0):

| Modelo | Rechazos |
|---|---:|
| Este paquete | 0/6 |
| florian STQ-2.5bpw (Qwen4 stock) | 4/6 |
| Qwen4 Unbound en PolyStrata | 0/6 (comprobación puntual) |

Calidad: suite privada de 42 tareas (instruction following, contexto largo 16K/64K, gramática rusa, honestidad, formatos; sin tareas de visión; media de 2 ejecuciones). Los resultados por nivel de esfuerzo (none, low, high, xhigh) aparecen truncados en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell (RTX 50xx, sm_120). Basalt no funciona en RTX 30/40. Probado en RTX 5080 de 16 GB.
- VRAM: ~7,5 GB para el LLM con `--vram-reserve-mib 8400`; en una tarjeta real de 8 GB usar un valor pequeño (por ejemplo, 700).
- RAM: 32 GB. Solo: ~17 GB de pico. Junto con ComfyUI: ~27 GB más swap; se recomienda añadir 16 GB de swap en SSD.
- Disco: NVMe recomendado; con `--ple-io direct` la tabla PLE de 10,7 GiB se lee de disco, no de RAM. Usar `--ple-io ram` solo con 48 GB de RAM o más.
- Motor: Basalt 0.7.3 o superior (las versiones anteriores no leen `experts v8` / STQ PAIR1).
- Opciones de despliegue: exclusivamente el motor Basalt con `basalt serve`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 220-232 tok/s en solitario y 139 tok/s de media durante un render de ComfyUI, con `--max-running 1` (un usuario).
- La visión requiere VRAM adicional y no se probó junto con ComfyUI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | tok/s (8 GB cap) | Censurado | Licencia | Formato |
|---|---|---:|---:|---|---|---|
| Este paquete (STQ 2,25 bpw) | 35B MoE / ~3B activos | 128K | 220-232 | no | Apache 2.0 | Basalt |
| florian862-art Qwen4 STQ-2.5bpw-8GB | 35B MoE / ~3B activos | no disponible | 171 | sí | no disponible | Basalt |
| Qwen4 Unbound RCO-IQ3_XXS | 35B MoE / ~3B activos | no disponible | 116 | no | no disponible | GGUF (PolyStrata) |
| Inkling 2 Mini Heretic IQ3_S | no disponible | no disponible | 118 | no | no disponible | GGUF (PolyStrata) |

## Limitaciones y advertencias

- Requiere GPU Blackwell (sm_120); no funciona en RTX 30/40 ni en GPUs no NVIDIA.
- Dependencia exclusiva del motor Basalt 0.7.3 o superior; no hay pesos en safetensors ni GGUF estándar.
- El modelo está abliterated: elimina deliberadamente los rechazos, lo que implica riesgo de generar contenido dañino, ilegal o tóxico sin filtros. No es apto para aplicaciones orientadas al público sin moderación externa.
- Riesgo de alucinación inherente a los LLM; no hay datos de benchmarks públicos de precisión factual en la información disponible.
- El rendimiento se midió con un solo usuario (`--max-running 1`); no hay datos de concurrencia.
- El uso conjunto con ComfyUI exige swap en SSD y consume ~27 GB de RAM más ~20 GB de swap en el peor caso medido.
- La visión está incluida pero no probada en la configuración de referencia.
- El render de vídeo en ComfyUI es un 15-40 % más lento que con los modelos PolyStrata por la competencia por memoria.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base orcarouter y del Qwen4 original antes de uso comercial.
- El repositorio no tiene descargas ni likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Motor Basalt: https://github.com/jesdga95/basalt
- Paquetes STQ de referencia: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
