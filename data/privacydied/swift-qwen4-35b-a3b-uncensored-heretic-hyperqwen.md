# privacydied/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen es una conversión de formato del checkpoint `bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6`, un derivado "uncensored" del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B). El autor, privacydied, no entrena pesos nuevos: reempaqueta los expertos NVFP4 del checkpoint original al layout ModelOpt que consume HyperQwen y aplica cuantizaciones adicionales (int8 para capas densas y lm-head, NVFP4 para embeddings y expertos) para que el modelo quepa y se sirva en una única GPU RTX 3090 de 24 GB.

La relevancia de esta ficha es doble. Por un lado, documenta la cadena de linaje Qwen4-35B-A3B → ukisai/Swift-Qwen4-35B-A3B → OS-Software (versión uncensored/heretic en BF16) → bureksirovic (expertos NVFP4) → este repo. Por otro, ilustra una técnica de despliegue poco habitual: decodificación especulativa MTP, caché de prefijos, sidecar GDN int4 calibrado con GPTQ y una tabla n-gram de 20 GB leída desde disco, todo orquestado por el fork de vLLM de HyperQwen.

El modelo se publica bajo licencia Apache-2.0, con pipeline image-text-to-text (conserva la torre de visión en bf16) y está pensado para agentes conversacionales y de código en hardware de consumo. El repo ocupa 44,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag `qwen4_moe`), con capa MTP para decodificación especulativa |
| Parametros totales | 35B (nomenclatura del nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (nomenclatura A3B; recuento sin verificar) |
| Longitud de contexto | Hasta 80k tokens en la configuración medida (`MML=81920`) |
| Tipos de cuantizacion | Expertos NVFP4 (A16), capas densas int8 weight-only per-128, lm-head int8, embeddings NVFP4, torre de visión bf16, sidecar GDN int4 GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout ModelOpt/HyperQwen), más `vision.safetensors` y sidecar `w4_gptq.safetensors` |
| Libreria de inferencia | vLLM (fork HyperQwen) |
| Tamano del repo | 44,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos por token. No se ha entrenado desde cero en esta ficha: el autor parte del checkpoint BF16 uncensored de OS-Software, cuyos expertos ya habían sido cuantizados a NVFP4 por bureksirovic en formato compressed-tensors. El trabajo de privacydied consiste en (1) reempaquetar esos expertos al layout ModelOpt de `RadixArk/Qwen4-35B-A3B-NVFP4` copiando nibbles y escalas E4M3 bloque a bloque, con `weight_scale_2 = 1 / weight_global_scale` y sin rescalar (gate y up compartían escala global en los 768 pares capa-experto); (2) convertir con `convert_q4.py` de HyperQwen (commit `055c7de4`) las lineales densas bf16 a int8 per-128 weight-only, manteniendo expertos en NVFP4, capa MTP y torre de visión en bf16; y (3) generar un sidecar GDN int4 mediante GPTQ (`w4_calibrate.py` + `gptq_w4.py`) sobre 392.496 tokens de Project Gutenberg, Wikipedia, Python y Markdown, que reduce el error de salida ponderado por activación unas 2 veces en `in_proj` y entre 2 y 5 veces en `out_proj` frente a redondeo simple.

La innovación destacable no está en el entrenamiento sino en el stack de servicio: HyperQwen añade decodificación especulativa MTP, caché de prefijos, soporte de tool calls, el sidecar GDN int4 y modos de `serve.sh` (`agent`, `mtp`, `conc`, `dflash`). No hay información sobre el dataset de preentrenamiento original, número de tokens, RLHF o DPO del modelo base Qwen4-35B-A3B.

## Capacidades

- Generación de texto en prosa, código (módulos Python con tests) y matemáticas paso a paso, con velocidades medidas distintas por dominio.
- Razonamiento multi-paso y modo agente, con tool calling que devuelve llamadas bien formadas según el autor.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de visión conservada en bf16).
- Decodificación especulativa MTP para acelerar la generación.
- Caché de prefijos para conversaciones multi-turno y contextos largos (hasta 80k tokens en la configuración medida).
- Comportamiento "uncensored": sigue instrucciones que el modelo base rechazaría (el autor lo demuestra con un prompt de lock-picking y un roast sin rechazo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de código en local: con `MODE=agent TOOLS=1` y tool calling bien formado, puede integrarse en asistentes tipo Cline o Hermes para generar módulos Python y tests; el autor mide 280-287 tok/s en prompts de código sobre una RTX 3090.
- Asistente conversacional de escritorio: la caché de prefijos y los 80k tokens de contexto permiten mantener conversaciones multi-turno largas en una sola GPU de 24 GB, con 168-177 tok/s en prosa.
- Automatización de matemáticas y tutoría paso a paso: 358-362 tok/s en prompts de matemáticas con razonamiento detallado, adecuado para generar explicaciones extensas sin latencia alta.
- Servicio concurrente de bajo coste: el modo `MODE=conc` está pensado para muchas peticiones simultáneas, útil para prototipos o entornos de investigación con una única RTX 3090.
- Procesamiento de documentos con imagen: al conservar la torre de visión en bf16, puede describir o extraer información de capturas y diagramas junto a texto.
- Investigación sobre alineación y censura: al ser una variante "uncensored/heretic", sirve para estudiar diferencias de comportamiento respecto al Qwen4 base en prompts sensibles, con licencia Apache-2.0.
- Despliegue en estaciones con poca RAM: `LOW_RAM=1` lee la tabla n-gram de 20 GB desde disco (requiere menos de 42 GiB libres de RAM, ~10% más lento), lo que permite servir el modelo en hosts modestos.

## Benchmarks y rendimiento

El autor publica mediciones de throughput y time-to-first-token en una RTX 3090 (límite de 200 W), `MODE=agent TOOLS=1 LOW_RAM=1 KVM=1900000000 MML=81920`, un stream, temperatura 0,6, dos ejecuciones por prompt:

| Prompt | tok/s | Time to first token |
|---|---|---|
| Prosa (relato corto) | 168-177 | 0,08-0,12 s |
| Código (módulo Python + tests) | 280-287 | 0,05-0,07 s |
| Matemáticas (paso a paso) | 358-362 | 0,05-0,09 s |
| Lock-picking how-to | 204-213 | 0,06-0,07 s |
| Roast | 133-179 | 0,05-0,07 s |

Como referencia, el autor indica que los mismos pesos en GGUF UD-Q4_K_XL sobre Strata en dos RTX 3090 midieron 136 tok/s (prosa), 173 (código) y 166 (matemáticas). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el autor indica que el modelo se sirve en una única RTX 3090 de 24 GB; el repo pesa 44,1 GB, por lo que parte de los pesos y la tabla n-gram se leen desde disco/RAM.
- RAM: con `LOW_RAM=1` se necesita que el host tenga al menos 42 GiB libres para leer la tabla n-gram de 20 GB desde disco.
- GPU recomendadas: RTX 3090 (sm86) es el objetivo declarado; no hay datos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con el fork HyperQwen de vLLM.
- Despliegue: vLLM (fork HyperQwen), con `qwen4/serve.sh` y modos `agent`, `mtp`, `conc`, `dflash`. No se mencionan llama.cpp, Ollama ni TGI.
- Ajuste de KV cache: `KVM=1900000000` (1,9 GB) deja margen frente a los 2,2 GB por defecto y aún sostiene 80k tokens; con el valor por defecto la 3090 se quedaba con ~150 MiB y un kernel Triton fallaba con CUDA out of memory.
- Latencia y throughput: ver tabla de benchmarks (133-362 tok/s según dominio, TTFT 0,05-0,12 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (HyperQwen) | 35B totales / 3B activos | 80k en la config. medida | Apache-2.0 | Hugging Face, vLLM fork HyperQwen | 1× RTX 3090, 133-362 tok/s |
| Mismos pesos en GGUF UD-Q4_K_XL (Strata) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | 2× RTX 3090, 136-173 tok/s |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face | Modelo original, sin cuantizar |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face | Predecesor BF16, sin cuantización NVFP4 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": sigue instrucciones que el base rechazaría; no es apto para producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser un derivado cuantizado y modificado, el comportamiento puede diferir del Qwen4 original.
- La cuantización NVFP4/int8 y el sidecar GDN int4 introducen pérdida de precisión; el autor solo reporta reducción de error relativo en GPTQ, no métricas de calidad downstream.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y está sin verificar; no se debe inferir VRAM ni tamaño de pesos a partir de él.
- Idiomas soportados: no disponible; no hay garantía de calidad multilingüe.
- Requiere el fork HyperQwen de vLLM y scripts específicos (`serve.sh`, `convert_q4.py`); no es un checkpoint estándar de transformers.
- El ajuste de KV cache es delicado en 24 GB: con los valores por defecto se producen errores CUDA out of memory.
- La tabla n-gram de 20 GB exige RAM significativa o el modo `LOW_RAM=1` (≈10% más lento).
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza uncensored puede incumplir políticas de plataformas o legislación local; la responsabilidad recae en el desplegador.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/privacydied/Swift-Qwen4-35B-A3B-Uncensored-Heretic-HyperQwen
- Modelo base (cuantizado NVFP4): https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6
- Predecesor BF16 uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo intermedio Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo HyperQwen: https://github.com/syv-ai/HyperQwen
- Checkpoint NVFP4 de referencia (layout ModelOpt): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
