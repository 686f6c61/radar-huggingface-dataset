# PCIFIC/NemoChunk-Nano-PB6000-NVFP4

## Resumen

NemoChunk-Nano-PB6000-NVFP4 es un checkpoint cuantizado en NVFP4 (4 bits en coma flotante con escalas FP8 por bloques de 16) del modelo multimodal y MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario PCIFIC. Incluye ademas una cabeza de lenguaje en FP8 E4M3 exacta y un codificador visual Pixtral de 30 capas en BF16, empaquetado en un unico fichero plano (`nemochonk_nano_95b_nvfp4.ncbin`, ~53,85 GiB) pensado para arrancar directamente en VRAM en aproximadamente 1,5 segundos.

El objetivo del checkpoint es la inferencia en una unica GPU NVIDIA RTX PRO 6000 Blackwell de 96 GiB, con kernels nativos `sm_120a`. Al ser una variante cuantizada de un modelo MoE de 95B parametros totales y 7B activos, reduce la huella de memoria a un nivel que cabe comodamente en esa GPU, manteniendo acceso al codificador visual Pixtral y a pesos de borrador MTP (multi-token prediction) para decodificacion especulativa.

Su relevancia actual reside en que demuestra un flujo de despliegue "pre-packed" para Blackwell: pesos ya reorganizados para NVFP4, tokenizador Tekken v15 de 262.144 entradas y muestreo recomendado oficial de Mistral. No obstante, el repo tiene un uso muy limitado (32 descargas, 0 likes) y no publica benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con codificador visual Pixtral de 30 capas; pesos en NVFP4 con escalas FP8 por bloques de 16 |
| Parametros totales | 95B (segun nombre del modelo base `NemoChonk-Nano-95B-A7B-Preview`) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4-bit float, escalas FP8 por bloque de 16); cabeza LM en FP8 E4M3; codificador visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | `.ncbin` plano pre-empaquetado (dividido en 3 partes por limite de 50 GiB de HF), `vision_encoder.safetensors`, `lm_head_delta_l2.bin`, `tekken.json`, `params.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 95B parametros totales con 7B activos por token, segun la nomenclatura del identificador `NemoChonk-Nano-95B-A7B-Preview`. Este checkpoint concreto no entrena el modelo: es un reempaquetado de inferencia que convierte los pesos a NVFP4 con escalas FP8 por bloques de 16, mantiene la cabeza de lenguaje en FP8 E4M3 para verificacion exacta en dos pasadas (usando `lm_head_delta_l2.bin` con normas L2 por fila) y conserva el codificador visual Pixtral de 30 capas en BF16.

Incluye pesos nativos de borrador MTP (multi-token prediction) para decodificacion especulativa, lo que acelera la generacion al permitir proponer varios tokens por paso. El tokenizador es el Tekken v15 oficial de Mistral con vocabulario de 262.144 entradas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo multimodal, con entrada de imagen a traves del codificador Pixtral.
- Procesamiento de imagenes mediante el codificador visual de 30 capas en BF16.
- Modos de esfuerzo de razonamiento configurables: `reasoning_effort = "low" | "high" | "max"` (por defecto `"high"`).
- Decodificacion especulativa nativa mediante pesos de borrador MTP.
- Muestreo con parametros oficiales de Mistral: `temperature = 1.0`, `top_p = 1.0`, `min_p = 0.005`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en una sola GPU: el checkpoint esta disenado para caber en una RTX PRO 6000 Blackwell de 96 GiB con arranque en ~1,5 segundos, lo que permite servir un modelo de 95B MoE con vision en un unico nodo sin sharding.
- Analisis de documentos con imagenes: el codificador Pixtral de 30 capas en BF16 permite procesar capturas, diagramas o paginas escaneadas junto con texto en la misma peticion.
- Razonamiento con control de coste: los modos `reasoning_effort` (`low`, `high`, `max`) permiten ajustar la profundidad de razonamiento segun la tarea, usando `low` para consultas simples y `max` para problemas complejos.
- Generacion de texto de alta velocidad: los pesos de borrador MTP habilitan decodificacion especulativa, util en cargas interactivas donde la latencia por token es critica.
- Despliegue en entornos con VRAM limitada frente al modelo en BF16: al ocupar ~53,85 GiB en NVFP4, el modelo cabe en una GPU de 96 GiB donde la version sin cuantizar no cabria.
- Evaluacion y prototipado de modelos MoE multimodales: util para investigadores que quieran probar el modelo base en hardware Blackwell sin montar un pipeline de cuantizacion propio.
- Integracion en pipelines de inferencia con tokenizador Tekken: el `tekken.json` incluido (262.144 entradas) facilita la integracion con servidores compatibles con el tokenizador oficial de Mistral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~53,85 GiB para los pesos NVFP4 empaquetados; ~3,2 GiB adicionales para el codificador visual Pixtral en BF16; margen adicional para KV cache y activaciones.
- GPU objetivo: NVIDIA RTX PRO 6000 Blackwell (96 GiB ECC GDDR7), unica GPU soportada de forma nativa segun la model card.
- Compatibilidad de arquitectura: requiere `sm_120a` (Blackwell); no es compatible con GPUs anteriores (Ampere, Hopper, Ada) por los kernels NVFP4.
- Cabe en GPU consumer: no disponible; el modelo esta orientado a la RTX PRO 6000 y no se indica soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: el checkpoint usa un formato propietario `.ncbin` y el runtime `NemoChunk-Nano-PB6000`; no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: arranque en frio de ~1,5 segundos directamente en VRAM; no se publican cifras de throughput ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChunk-Nano-PB6000-NVFP4 | 95B totales / 7B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (32 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta restringido a GPUs Blackwell con `sm_120a`; no funciona en hardware anterior.
- El formato `.ncbin` requiere el runtime especifico `NemoChunk-Nano-PB6000`; no hay soporte documentado en frameworks estandar como vLLM, llama.cpp o TGI.
- El fichero principal esta dividido en tres partes por el limite de 50 GiB de Hugging Face y debe reensamblarse con `cat` antes de usarse.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse antes de produccion.
- No se publican benchmarks, idiomas soportados ni longitud de contexto, lo que impide evaluar su rendimiento frente al modelo base sin pruebas propias.
- El repo tiene un uso muy bajo (32 descargas, 0 likes) y no cuenta con validacion de la comunidad.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Al ser una cuantizacion NVFP4, puede existir degradacion de calidad frente al modelo base en BF16; la model card menciona verificacion exacta solo para la cabeza LM, no para el resto de capas.

## Enlaces

- Hugging Face: https://huggingface.co/PCIFIC/NemoChunk-Nano-PB6000-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
