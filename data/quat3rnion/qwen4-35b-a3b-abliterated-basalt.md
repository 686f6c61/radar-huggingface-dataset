# Quat3rnion/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es un conjunto de cinco paquetes de cuantizacion (packs) para el runtime Basalt v0.7.0, derivados del modelo Qwen4-35B-A3B en su variante "abliterated" (con las direcciones de rechazo eliminadas mediante edicion de pesos). El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen, con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, segun se deduce de la nomenclatura A3B.

El repositorio no contiene pesos en formato convencional (safetensors o GGUF), sino ficheros binarios propietarios del formato Basalt, un runtime de inferencia alternativo. Cada pack incorpora los expertos enrutados en NVFP4, la tabla PLE (per-layer embedding) embebida y la capa MTP (multi-token prediction) actualizada a la revision "1207" de Qwen. La relevancia actual radica en que demuestra un flujo de cuantizacion agresiva (hasta ~33 GB para un modelo de 35B) con verificacion de calidad medida en perplejidad y divergencia KL frente al modelo BF16 de referencia.

La licencia es Apache 2.0, lo que permite uso comercial, aunque las condiciones practicas de despliegue estan limitadas por la dependencia del runtime Basalt y de un parche especifico para uno de los packs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capa MTP y atencion con indexer; pesos en formato Basalt propietario |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (los tests de cualificacion usaron 128 tokens) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_NL (PLE), Q8_0 (PLE en un pack), int8 (dense y output head en packs one-copy), FP8 (hyper-connections), GPTQ (pack calibrado), FP16/FP32 (escalas dense) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), cinco variantes; sin safetensors ni GGUF nativo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con aproximadamente 35B parametros totales y ~3B activos por token. La variante "abliterated" del repositorio base (Quat3rnion/Qwen4-35B-A3B-BF16-abliterated) aplica una edicion de pesos orientada a eliminar las direcciones de rechazo, un procedimiento habitual en la comunidad para reducir las negativas del modelo ante ciertas peticiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica principal de este repositorio es el proceso de cuantizacion y empaquetado para Basalt v0.7.0. Los expertos enrutados se almacenan en NVFP4 (formato de 4 bits a nivel de bloque con escalas FP8), mientras que la tabla PLE se embebe en el propio fichero (eliminando la necesidad de un fichero PLE separado). El pack calibrado aplica GPTQ completo sobre los expertos NVFP4 usando 320 conversaciones de Databricks Dolly 15k (30,720 tokens); el enrutamiento BF16 observo 9,882 de 10,240 pares capa-experto, y los 358 pares sin impactos usaron unicamente el prior de capa documentado. La capa MTP se reconstruyo con los pesos "Update MTP weights (1207)" de Qwen, e incorpora 31 tensores `mtp.*`. Los packs one-copy usan pesos dense y output-head en int8, hyper-connections en FP8 y PLE en IQ4_NL, con las proyecciones Q y K del indexer de atencion conservando copias BF16 e int8.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Generacion de codigo y matematicas: presumiblemente presente por el linaje Qwen, pero no confirmado en la model card.
- Modo "abliterated": los pesos han sido editados para reducir rechazos ante peticiones que el modelo original declinaria; esto afecta al comportamiento en dominios sensibles.
- Multi-token prediction (MTP): la capa MTP esta incluida en los cinco packs y se ha validado con un smoke test independiente (los tests de calidad se ejecutaron con `--spec 0`, es decir, sin decodificacion especulativa).
- Solo texto: la model card indica explicitamente que los packs son "text-only"; no contienen torre de vision ni drafter importado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un MoE de 35B en hardware de gama media: con packs de ~33 GB, el modelo puede cargarse en una GPU consumer de 24-48 GB (por ejemplo, RTX 4090 o RTX 5090) usando el runtime Basalt, lo que permite ejecutar un modelo de 35B totales con solo ~3B activos por token y un coste computacional por token relativamente bajo.
- Investigacion sobre cuantizacion extrema: los cinco packs (baseline, one-copy FP32, Q8_0 PLE, GPTQ calibrado, one-copy FP16) permiten comparar el impacto de distintas estrategias de cuantizacion sobre la perplejidad y la divergencia KL, con tablas de cualificacion pareadas ya publicadas.
- Experimentacion con modelos "abliterated": util para investigadores que estudian el efecto de la edicion de direcciones de rechazo sobre el comportamiento del modelo, comparando contra el modelo base sin editar.
- Evaluacion de decodificacion especulativa con MTP: la capa MTP incluida permite probar decodificacion multi-token en Basalt, aunque la model card advierte que los tests de calidad se hicieron con `--spec 0`.
- Servicio de inferencia de bajo coste por token: al tener solo ~3B parametros activos, el throughput por token es favorable frente a un modelo denso de 35B, adecuado para entornos con presupuesto de computo limitado.
- Reproducibilidad y auditoria de cuantizaciones: los SHA-256 por seccion y por fichero completo permiten verificar la integridad de cada pack y reproducir el proceso de conversion con el commit exacto de Basalt (`bf55f01d`).

## Benchmarks y rendimiento

La model card incluye una tabla de cualificacion pareada que compara cada pack nativo contra el modelo BF16 editado en 12 ventanas de validacion de WikiText-2 (384 filas, 248,320 token IDs por fila, sin reutilizacion de prompt ni actividad de drafter). La columna KL reporta la divergencia KL media sobre el vocabulario completo en nats.

| Pack | PPL BF16 | PPL nativo | Ratio nativo/BF16 | Top-1 estricto | KL media (nats) | Filas |
|---|---:|---:|---:|---:|---:|---:|
| Baseline (NVFP4 + IQ4_NL) | 14.633031520686329 | 14.17149086 | 0.968459 | 334/384 (86.98%) | 0.107140 | 384/384 |
| One-copy FP32-scale | 14.633031520686329 | 14.43436797 | 0.986424 | 333/384 (86.72%) | 0.115557 | 384/384 |
| Q8_0 PLE | 14.633031520686329 | 14.449384151689049 | 0.9874498 | no disponible en el extracto | no disponible en el extracto | 384/384 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores miden fidelidad de cuantizacion, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada: entre ~33 GB (packs one-copy de 32.9 GB) y ~44.5 GB (pack Q8_0 PLE) para los pesos en disco; el consumo en VRAM depende de la implementacion del runtime Basalt y no se detalla.
- GPU utilizadas en la cualificacion: NVIDIA GeForce RTX 5070 Ti (16 GB VRAM) para los smoke tests con contexto de 128 tokens y FP16 KV; no se especifica si los packs completos caben en esa GPU con contextos mayores.
- GPU recomendadas: no disponible de forma explicita; por tamano de pack, se necesitan GPUs con al menos 48 GB (A6000, L40S, A100 80GB, H100) para cargar los packs completos con margen para KV cache, salvo que Basalt permita offloading.
- Compatibilidad con GPU consumer: probable en RTX 4090 (24 GB) o RTX 5090 (32 GB) solo mediante offloading parcial o con contextos muy reducidos; no confirmado.
- Opciones de despliegue: exclusivamente el runtime Basalt v0.7.0 (commit `bf55f01d`); el pack one-copy FP16 requiere un parche especifico (`dense-i8-fp16-v0.7.0.patch`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP esta incluida pero no se han publicado cifras de speedup.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt | 35B | ~3B | no disponible | Apache 2.0 | Basalt | Cuantizacion NVFP4, cinco packs, requiere runtime Basalt |
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 (segun base) | safetensors (presumible) | Modelo base sin editar; formato estandar |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | 35B | ~3B | no disponible | Apache 2.0 (segun base) | BF16 (presumible) | Version abliterated en BF16, sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (MoE de ~35B con ~3B activos) ni de sus resultados de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion "abliterated" elimina las direcciones de rechazo del modelo, lo que puede aumentar el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion: inherente al modelo base; no se han publicado evaluaciones de factualidad en la informacion disponible.
- El pack one-copy FP16-scale requiere un parche del lector de Basalt; el runtime stock v0.7.0 lo lee incorrectamente de forma silenciosa, lo que puede producir resultados erroneos sin aviso.
- Dependencia total del runtime Basalt v0.7.0 y del commit exacto `bf55f01d`; no hay soporte para ecosistemas estandar (vLLM, llama.cpp, transformers).
- Los benchmarks de calidad se midieron con `--spec 0` (sin MTP); el rendimiento real con decodificacion especulativa activa no esta caracterizado.
- El contexto usado en las pruebas fue de solo 128 tokens; no hay datos sobre el comportamiento con contextos largos.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Los packs no contienen torre de vision: es un modelo exclusivamente de texto.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias sobre el comportamiento del modelo abliterated y la dependencia de un runtime no estandar trasladan el riesgo al desplegador.
- El pack calibrado uso solo 320 conversaciones (30,720 tokens) para GPTQ, un corpus pequeno que puede no representar dominios especializados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base abliterated en BF16: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated/tree/e8f9b99fddb1e9cbccf1ffa89f03d8cb4495ac78
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Runtime Basalt v0.7.0: https://github.com/jesdga95/basalt/releases/tag/v0.7.0
- Commit de Basalt usado en la conversion: https://github.com/jesdga95/basalt/commit/bf55f01d0fcaa512f683524e24eaae744f4209d8
- Parche del lector FP16: dense-i8-fp16-v0.7.0.patch (incluido en el repositorio, 14,155 bytes, SHA-256 `c00d92c674ca7f733241e006112d3049ec941fa0e93bf962359f69bf9c15953a`)
