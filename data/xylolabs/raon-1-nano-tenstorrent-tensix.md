# Xylolabs/Raon-1-nano-Tenstorrent-Tensix

## Resumen

Raon-1-nano-Tenstorrent-Tensix es una cuantizacion en formato block-floating-point (bfloat8_b) del modelo base KRAFTON/Raon-1-nano, publicada por Xylolabs y empaquetada especificamente para aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura del original (MLP, delta-attention y gated MLA) pero sustituye los pesos de esas capas por tensores bfloat8_b almacenados como tiles de Tensix, listos para cargarse con el runtime tensix-runner o desempaquetarse a bf16 para su uso con Transformers.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones publicas orientadas al ecosistema TT-Metal/TT-NN en lugar de CUDA, con una perdida de calidad medida de 0.0019 de KL medio frente al checkpoint BF16. El repositorio ocupa 5.7 GB y solo incluye la carpeta `bfp8-packed/`, lo que lo hace directamente desplegable en hardware Tenstorrent sin conversiones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLP, delta-attention y gated MLA (multi-head latent attention con compuerta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point bfloat8_b (MLP, delta-attention, gated MLA excepto `kv_b_proj`, per-layer-input y LM head); resto en bf16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetable a bf16 safetensors para Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de KRAFTON/Raon-1-nano (revision `fcf2d1d`), que combina capas MLP, delta-attention y gated MLA. La cuantizacion de Xylolabs aplica bfloat8_b (block-floating-point de 8 bits) a las matrices de MLP, delta-attention, gated MLA (salvo `kv_b_proj`), per-layer-input y LM head, manteniendo el resto de pesos en bf16. Los pesos cuantizados se almacenan como bytes de tile Tensix, con metadatos en `tensix_pack.json` y `quant4.json`. La capa de multi-token-prediction del modelo base no se incluye en esta distribucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base fue entrenado con RLHF o DPO. La unica metrica publicada por el autor es la divergencia KL media frente al checkpoint BF16: 0.0019, lo que indica una degradacion muy baja por la cuantizacion.

## Capacidades

- Generacion de texto en coreano e ingles.
- Razonamiento y comprension de lenguaje natural (capacidades heredadas del modelo base).
- Atencion con arquitectura MLA y delta-attention, orientada a contextos eficientes.
- Compatible con el runtime tensix-runner para ejecucion nativa en hardware Tenstorrent.
- Desempaquetado a bf16 para uso con Transformers 5.22.1 o superior (requiere `trust_remote_code=True`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado como tiles Tensix y se carga directamente con tensix-runner sobre Wormhole o Blackhole, sin necesidad de conversion previa.
- Prototipado y validacion de cuantizacion BFP8: util para evaluar el impacto de bfloat8_b en la calidad de un modelo real midiendo KL frente a BF16.
- Despliegue en entornos con restricciones de memoria: el empaquetado ocupa 5.66 GB, lo que reduce el footprint frente al checkpoint BF16 original.
- Aplicaciones de generacion de texto en coreano e ingles: chatbots, resumen y generacion de contenido en esos dos idiomas.
- Investigacion en compilacion de modelos para aceleradores: sirve como referencia para pipelines TT-Metal/TT-NN.
- Integracion en pipelines de Transformers: tras desempaquetar a bf16, puede usarse con la API estandar de Hugging Face para evaluacion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la divergencia KL media frente al checkpoint BF16: 0.0019.

## Requisitos de hardware

- VRAM/tamano en disco: 5.66 GB para la carpeta `bfp8-packed/` (pesos empaquetados); el repo completo ocupa 5.7 GB.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (tiles Tensix).
- No esta disenado para GPU NVIDIA/AMD; para uso en GPU seria necesario desempaquetar a bf16 y usar Transformers.
- Despliegue: tensix-runner (commit `e4361257` o posterior) para ejecucion nativa; Transformers 5.22.1+ tras desempaquetar con `tensix_bfp.packed` de tensix-bfp-gptq.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Tenstorrent-Tensix | no disponible | no disponible | Tiles Tensix BFP8 | Tenstorrent Wormhole/Blackhole | Apache 2.0 |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | BF16 safetensors | GPU/CPU | Apache 2.0 |
| Otras cuantizaciones BFP8 de modelos nano | no disponible | no disponible | GGUF/AWQ/GPTQ | GPU NVIDIA | variable |

No se dispone de datos suficientes para una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; no hay soporte documentado para otros idiomas.
- La cuantizacion bfloat8_b introduce una degradacion medible (KL 0.0019) frente a BF16, aceptable pero no nula.
- Requiere hardware Tenstorrent para ejecucion nativa; no es directamente ejecutable en GPU sin desempaquetado.
- El uso con Transformers exige `trust_remote_code=True`, lo que implica ejecutar codigo del modelo base; se recomienda revisar el modeling file antes.
- La capa de multi-token-prediction del modelo base no esta incluida, por lo que no se dispone de esa capacidad.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- No se documentan capacidades de tool calling, agentes ni vision.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
