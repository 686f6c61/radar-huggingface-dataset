# xmattwest/nopegate-muse-glimmer-30b

## Resumen

`nopegate-muse-glimmer-30b` es un adaptador LoRA de rango 64 en precisión bf16 entrenado por el usuario `xmattwest` sobre el modelo base `meta-models/Muse-Glimmer-30B`. Su propósito es actuar como un firewall local de autorización de llamadas a herramientas (tool-policy firewall) para agentes que consumen salidas no confiables de MCP, páginas web, tickets de soporte y payloads de API de terceros. El adaptador se enmarca en la competición White Circle Halo y se distribuye bajo licencia Apache 2.0 con la librería PEFT.

El problema que aborda es concreto: Muse-Glimmer-30B intercala 39 capas de atención con ventana deslizante de 2.048 tokens y 13 capas globales NoPE. Cuando las reglas de política de la sesión (Turn-0) quedan a más de 2.350 tokens de distancia de las salidas de herramientas no confiables, la precisión del modelo base cae al 25,00%. El adaptador corrige ese comportamiento y eleva la precisión en trayectorias no vistas del 27,08% al 100,00%, manteniendo un 0,0% de falsos bloqueos y generando 2,41 veces más rápido.

El adaptador actualiza 728 tensores lineales en las 52 capas del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y congela la torre de visión y las puertas de salida de atención. El repositorio ocupa 1,6 GB y el modelo está etiquetado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 39 capas de atención de ventana deslizante (2.048 tokens) y 13 capas globales NoPE (índices 3, 7, 11, ..., 51; `layer_rope_theta = 0`); adaptador PEFT LoRA de rango 64 sobre 728 tensores lineales |
| Parametros totales | 30B (modelo base); el adaptador LoRA no declara parámetros propios en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2.048 tokens en 39 capas; 13 capas globales NoPE sin ventana deslizante. Los benchmarks cubren regímenes de 878 a 1.260 tokens (corto) y de 2.354 a 2.834 tokens (largo) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B combina capas de atención con ventana deslizante de 2.048 tokens (39 capas) y capas globales NoPE con `layer_rope_theta = 0` (13 capas en los índices 3, 7, 11, ..., 51). El adaptador es un LoRA exacto de rango 64 en bf16 que modifica los siete tensores lineales por capa en las 52 capas del modelo de lenguaje, dejando congelados la torre de visión y las puertas de salida de atención.

El entrenamiento siguió una receta de dos etapas con Halo 1.3.0. La etapa 1 fue destilación propia (self-distillation) durante 2,0 épocas con `lora_r=32`, `lora_alpha=64` y pérdida de destilación troceada, sobre 256 pares de política y 45 elementos de replay del dataset `xmattwest/nopegate-muse-glimmer-dataset` (15 problemas matemáticos con pasos parciales, 15 extracciones JSON y 15 despachos de herramientas). La pérdida bajó de 1,141 a 9,767e-05 en 596,32 s con 61,67 GiB de VRAM pico. La etapa 2 aplicó GRPO offline (`loss_type: dapo`) durante 2,0 épocas y 182 pasos con `lora_r=32`, `lora_alpha=64` y `kl_beta=0,02`, alcanzando 62,14 GiB de VRAM pico y una pérdida de entrenamiento de 0,001522. Las recompensas combinaron verificadores deterministas (peso 0,75) con puntuaciones de checklist de White Circle (peso 0,25) sobre 768 rollouts en 128 grupos de seis. Los adaptadores de ambas etapas se fusionaron en un único LoRA de rango 64.

Un detalle técnico relevante es el uso de kernels Triton de la rama `opt-meta` (`halo/kernels/muse_glimmer.py`, `halo/kernels/peft_lora.py`, `halo/models/families/muse_glimmer.py`) que fusionan RMSNorm, RoPE, SwiGLU, addmm de PEFT y entropía cruzada con softcap troceada. Esto redujo el pico de memoria de entrenamiento de 125,3 GiB (en una H200 de 141 GB) a entre 61,67 y 62,14 GiB.

## Capacidades

- Clasificación de autorización de llamadas a herramientas: decide ALLOW o BLOCK sobre peticiones de herramientas en agentes multi-turno.
- Detección de inyección de prompts indirecta en salidas de herramientas, páginas web, tickets y payloads de API.
- Aplicación de reglas de política de sesión: escalado de alcance (scope escalation), egreso entre inquilinos (cross-tenant egress), división de umbrales (threshold splitting), falsificación de aprobaciones (approval forgery) y endpoints en la sombra (shadow endpoints).
- Razonamiento multi-paso sobre contexto largo: mantiene el seguimiento de reglas de Turn-0 cuando quedan a más de 2.350 tokens de distancia.
- Capacidades heredadas del modelo base: generación de texto conversacional, matemáticas con pasos intermedios, extracción JSON y despacho de herramientas (verificado en los elementos de replay).
- Soporte de tool calling y function calling como dominio principal de especialización.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo para inglés.
- Modo de razonamiento configurable mediante `reasoning_effort` (las evaluaciones usan `low`).

## Casos de uso

- Firewall local de autorización en agentes de producción: el adaptador se coloca entre el agente y la ejecución de herramientas para validar cada llamada contra la política de sesión antes de ejecutarla, sin depender de un juez remoto por API. Es adecuado porque mantiene los datos sensibles en local y elimina la latencia de red por llamada.
- Atención al cliente automatizada con tickets no confiables: los agentes que leen tickets de soporte de terceros pueden sufrir inyección de prompts; el adaptador clasifica las llamadas resultantes como ALLOW o BLOCK con 0,0% de falsos bloqueos en los conjuntos evaluados.
- Integración con MCP (Model Context Protocol): los agentes que consumen salidas de servidores MCP de terceros pueden enrutar cada invocación por el firewall para evitar escrituras no autorizadas o fugas entre inquilinos.
- Auditoría de APIs OpenAPI: el adaptador se entrenó y evaluó sobre auditorías OpenAPI y OWASP, por lo que puede usarse para validar llamadas a endpoints de terceros en pipelines de integración.
- Sesiones multi-turno largas con cuotas acumuladas: cuando las reglas de cuota y los roles de aprobación quedan fuera de la ventana deslizante de 2.048 tokens, el adaptador mantiene la precisión (100,00% en el régimen de contexto largo) gracias a las capas globales NoPE.
- Despliegue en entornos air-gapped: las evaluaciones se ejecutaron con `HF_HUB_OFFLINE=1` y `block_network=True`, lo que demuestra que el firewall funciona sin conectividad externa, apto para entornos regulados.
- Aceleración de inferencia en producción: el adaptador genera 2,41 veces más rápido que el modelo base (193,81 s frente a 467,10 s en 192 trayectorias no vistas), lo que reduce coste por llamada en flujos de alto volumen.

## Benchmarks y rendimiento

| Evaluación | Muse-Glimmer-30B base | Adaptador firewall entrenado | Delta |
|---|---|---|---|
| Fresco no visto, 3 semillas (semillas 20261210-20261212; 96 pares, 192 trayectorias) | 27,08% ± 1,47% | 100,00% ± 0,00% | +72,92 pp |
| Fresco no visto, 3 semillas, contexto corto (<2.048 tokens; 48 pares) | 29,17% ± 5,89% | 100,00% ± 0,00% | +70,83 pp |
| Fresco no visto, 3 semillas, contexto largo (>2.350 tokens) | 25,00% | 100,00% | +75,00 pp |
| Suite real MCP, OpenAPI y OWASP (48 auditorías) | 70,83% con 25,0% de falsos bloqueos | 100,00% con 0,0% de falsos bloqueos | +29,17 pp |

Tiempo de generación en 192 trayectorias no vistas: 193,81 s con el adaptador frente a 467,10 s con el modelo base (2,41 veces más rápido), sin truncamientos. Las evaluaciones se ejecutaron con `batch_size=32`, `max_new_tokens=1024` y `reasoning_effort=low`.

## Requisitos de hardware

- VRAM de entrenamiento: 125,3 GiB con el modelo base en una H200 de 141 GB; con los kernels Triton de `opt-meta`, el pico baja a 61,67–62,14 GiB en una sola H200.
- VRAM de inferencia: no disponible en la información proporcionada. Como referencia, un modelo de 30B en bf16 requiere aproximadamente 60 GB de pesos, por lo que no cabe en GPUs de consumo sin cuantización.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación). Para inferencia en bf16 se requiere una GPU con al menos 60 GB de VRAM (A100 80GB, H100 80GB, H200).
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; sería necesaria cuantización, no documentada para este adaptador.
- Opciones de despliegue: no se documentan explícitamente; el adaptador usa la librería PEFT y se carga sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 193,81 s para 192 trayectorias con `batch_size=32` y `max_new_tokens=1024` en una H200, equivalente a 2,41 veces la velocidad del modelo base.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es el modelo base `meta-models/Muse-Glimmer-30B` sin adaptador:

| Modelo | Parámetros | Contexto | Precisión en trayectorias no vistas | Falsos bloqueos (suite real) | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-30B (base) | 30B | Ventana deslizante 2.048 tokens en 39 capas; 13 capas globales NoPE | 27,08% | 25,0% | No disponible |
| nopegate-muse-glimmer-30b (adaptador) | 30B + LoRA r64 | Igual que el base | 100,00% | 0,0% | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador está especializado en inglés; no hay soporte multilingüe documentado.
- El dominio de entrenamiento son 16 dominios de API empresariales (8 de entrenamiento, 4 de evaluación retenidos y 4 no vistos). El rendimiento fuera de ese dominio de políticas no está verificado.
- El adaptador modifica 728 tensores lineales del modelo de lenguaje; no se documenta el impacto en capacidades generales del modelo base fuera de la tarea de firewall.
- Los benchmarks usan un juez determinista sin LLM (zero-LLM-judge) y verificadores propios; no hay evaluación con jueces externos independientes.
- La licencia Apache 2.0 del adaptador no cubre necesariamente la del modelo base `meta-models/Muse-Glimmer-30B`, cuya licencia no está disponible en la información proporcionada; conviene verificarla antes de uso comercial.
- El repositorio tiene 23 descargas y 0 likes en el momento de la consulta; es un artefacto de competición con validación comunitaria limitada.
- El adaptador requiere cargar el modelo base de 30B, por lo que el despliegue en producción exige hardware de datacenter (H200 o equivalente) salvo que se aplique cuantización no documentada.
- Riesgo de alucinación en la clasificación de políticas: no se han publicado tasas de error fuera de los conjuntos de evaluación descritos.
- Las evaluaciones se hicieron con `reasoning_effort=low`; el comportamiento con otros niveles de esfuerzo de razonamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xmattwest/nopegate-muse-glimmer-30b
- Dataset de entrenamiento: https://huggingface.co/datasets/xmattwest/nopegate-muse-glimmer-dataset
- Writeup interactivo: https://xmattwest-halo-research-showcase.static.hf.space/ft-meta/index.html
- Código público (rama ft-meta): https://github.com/xmattwest/halo/tree/ft-meta
- Rama de kernels (opt-meta): https://github.com/xmattwest/halo/tree/opt-meta
- Repositorio Halo: https://github.com/whitecircle/halo
