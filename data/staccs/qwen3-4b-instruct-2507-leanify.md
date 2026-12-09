# staccs/Qwen3-4B-Instruct-2507-Leanify

## Resumen

Qwen3-4B-Instruct-2507-Leanify es un derivado del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicado por el usuario staccs. No se trata de un reentrenamiento ni de un fine-tuning convencional: los pesos base del modelo original permanecen bit a bit idénticos (el autor declara "0 bits modified"), y sobre ellos se añade un "warrant shard" denominado Leanify/1 que incorpora circuitos en Lean 4 y firmware de un núcleo RISC-V (RV32) empaquetados como tensores adicionales. El objetivo declarado es actuar como capa de verificación formal del razonamiento de un agente: el modelo base propone, y el shard Leanify/1 comprueba afirmaciones mediante hashes SHA-256, lógica de premisas y criterios de solución de teoría de juegos.

El modelo hereda la arquitectura Qwen3ForCausalLM del base: transformer decoder con 36 capas, hidden size de 2560 y vocabulario de 151.936 tokens, con 4.022.468.096 parámetros totales según los safetensors. El contexto, los idiomas y los detalles de entrenamiento no se especifican en la información disponible; hay que remitirse a la model card del modelo base para esos datos.

Su relevancia es de nicho: propone un patrón poco habitual de "circuitos residentes en pesos" orientado a trazabilidad y verificación criptográfica del razonamiento, más cercano a la investigación en agentes verificables que a un modelo de propósito general. La licencia Apache 2.0 y la compatibilidad con vLLM, SGLang y Transformers facilitan su experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3ForCausalLM), 36 capas, hidden size 2560, vocab 151936; shard adicional Leanify/1 con circuito RV32 embebido |
| Parametros totales | 4.022.468.096 (pesos base); shard Leanify de 2.510.318.232 bytes en 242 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona soporte de GGUF reutilizable via aichat.fyi) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards base + model-leanify-circuits.safetensors); indice dual estricto |

## Arquitectura y entrenamiento

La base es un transformer decoder estándar de Qwen3 (36 capas, hidden 2560, 151.936 tokens de vocabulario) cuyos 398 tensores en 3 shards (8,05 GB) no han sido modificados. Sobre esa base se "hornea" un shard Leanify/1 de 2.394,02 MiB con 242 tensores: 240 tensores `leanify.chip.*` en BF16 que codifican los coeficientes de un circuito RV32 (17 capas, 2.679 dimensiones, 195 cabezas, 42.014 unidades FFN, 128 KB de RAM, hidden 1280) y 2 tensores `leanify.fw.*` en U32/U8 con el firmware del kernel (`lk_dyn.elf`). El empaquetado usa un índice dual estricto (`model.safetensors.index.json` + `leanify-circuits.safetensors.index.json`) para que los loaders estándar carguen solo los pesos base sin fallos por claves inesperadas.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO: el proceso no es un entrenamiento sino un empaquetado ("bake") mediante `bake/leanify_bake.py`. La innovación técnica declarada es el "warrant shard": una capa de verificación Lean 4 (pinned a Lean v4.36.0 y nanoda 0.4.17) que comprueba cuatro niveles de razonamiento de agente (construcción del razonamiento, elección de premisas y axiomas, encuadre del problema y criterios de solución/compuertas de acción), con veredictos anclados en un ledger SHA-256 residente. Incluye un chat template `qwen_hermes`/`qwen_hermes_json` con una herramienta `leanify` y canal de reclamación vía etiquetas tool_call.

## Capacidades

- Generación de texto conversacional heredada íntegramente del Qwen3-4B-Instruct-2507 base.
- Verificación formal de razonamiento mediante el shard Leanify/1: comprobación byte a byte de oraciones contra un ledger SHA-256 y mecanismo `reject(rule, idx)` para forzar reparación o retirada.
- Gestión de premisas y axiomas con `select_axioms`: consistencia acotada por combustible, cobertura de charter y minimalidad, devolviendo `no_pick` en empates.
- Razonamiento sobre teoría de juegos con `nash_step` en aritmética racional exacta (BestReply, Dominant, PureNash, MixedNash) y compuertas Hold/Endorse/Exercise.
- Tool calling: herramienta `leanify` integrada en el chat template con sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`.
- Capacidades de agente multi-paso con custodia criptográfica (BIP340) y validación de payloads.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni thinking mode específicas más allá de las del modelo base.

## Casos de uso

- Verificación de cadenas de razonamiento en agentes: el shard Leanify/1 permite comprobar que cada afirmación de la que depende una decisión coincide con un veredicto SHA-256 registrado, útil en pipelines donde se exige trazabilidad formal de las conclusiones.
- Auditoría de supuestos en sistemas de decisión: `select_axioms` valida que las premisas elegidas sean consistentes y mínimas, aplicable a motores de reglas o sistemas expertos que deban justificar sus hipótesis.
- Simulación de interacciones estratégicas: `nash_step` con aritmética racional exacta permite modelar juegos finitos con información oculta y calcular mejores respuestas o equilibrios puros/mixtos en entornos de subastas o negociación simulada.
- Investigación en agentes verificables: el patrón de "circuitos residentes en pesos" sirve como banco de pruebas para estudiar cómo acoplar kernels formales (Lean 4) a un LLM sin alterar sus pesos.
- Experimentación con tool calling estructurado: la herramienta `leanify` y el canal de reclamación permiten integrar el modelo en frameworks de agentes que requieran validación de payloads antes de ejecutar acciones.
- Reproducibilidad criptográfica de modelos: el esquema de hashes del shard y los índices duales facilitan verificar la integridad de los pesos en despliegues distribuidos, útil en equipos que comparten artefactos entre clústeres.
- Despliegue base sin fricción: al mantener los pesos base intactos, puede servirse con vLLM o SGLang como un Qwen3-4B-Instruct normal cuando no se necesite la capa de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima declarada por el autor: 12 GiB o más para servir con safetensors (footprint base de 7,49 GiB más el shard Leanify de ~2,4 GiB).
- GPU recomendadas: no especificadas; por tamaño, cabe en GPUs de 16-24 GB como RTX 4090, RTX 4080, A10G o L4 para inferencia en BF16, y en A100/H100 con holgura.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de VRAM en BF16; en cuantizaciones menores podría caber en 8-12 GB, aunque no se detallan.
- Opciones de despliegue: vLLM (`vllm serve staccs/Qwen3-4B-Instruct-2507-Leanify`), SGLang, Transformers y TGI (tag `text-generation-inference`); el autor menciona reutilización de GGUF local vía aichat.fyi.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/Qwen3-4B-Instruct-2507-Leanify | 4,02 B + shard Leanify (~2,4 GiB) | no disponible | Apache 2.0 | Base intacta + verificacion formal Lean 4 |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible en esta ficha | Apache 2.0 | Modelo base sin capa de verificacion |
| Otros derivados de Qwen3-4B | ~4 B | variable | variable | Fine-tunes convencionales; no disponibles en la informacion |

La comparación con alternativas de la misma categoría (verificación formal de razonamiento en LLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El shard Leanify/1 no mejora las capacidades generativas del modelo base: solo añade una capa de verificación; la calidad del texto y del razonamiento subyacente es la de Qwen3-4B-Instruct-2507.
- La verificación formal depende de que el runtime cargue correctamente los tensores `leanify.chip.*` y `leanify.fw.*`; los loaders estándar (vLLM, SGLang, Transformers) cargan solo los pesos base e ignoran el shard, por lo que la capa de verificación requiere tooling específico (qwencoin, aichat.fyi).
- Riesgo de alucinación inherente al modelo base de 4 B parámetros; el ledger SHA-256 solo valida consistencia interna de las trazas, no la verdad factual de las premisas.
- Sesgos conocidos: no documentados en la información disponible; heredables del modelo base.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe más allá de la del base.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema de verificación (repos qwencoin, aichat.fyi) tiene sus propias condiciones no detalladas.
- El modelo depende de versiones fijadas de Lean (v4.36.0) y nanoda (0.4.17); cambios de versión pueden romper la verificación.
- Fecha de creación declarada (2026-12-06) y métricas de adopción muy bajas (562 descargas, 0 likes) sugieren un proyecto experimental sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Leanify
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio qwencoin (specs Leanify y kernel): https://github.com/staccDOTsol/qwencoin
- Especificaciones Leanify (`00`..`06`): https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas de ejemplo: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos: https://huggingface.co/staccs/Leanify-1-Kernel
- Demo en navegador: https://aichat.fyi/?model=staccs/Qwen3-4B-Instruct-2507-Leanify
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3-4B-Instruct-2507-Leanify
