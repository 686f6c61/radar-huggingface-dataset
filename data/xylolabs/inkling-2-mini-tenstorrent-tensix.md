# Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix

## Resumen

Inkling-2-Mini-Tenstorrent-Tensix es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, publicada por Xylolabs, preparada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo original es un transformer de tipo MoE (mixture of experts) orientado a generacion de texto en ingles, y esta version redistribuye sus pesos en formatos block-floating-point nativos de Tensix: bfloat4_b para las proyecciones gate/up de los expertos enrutados y bfloat8_b para el resto de proyecciones de atencion, down de expertos y LM head.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE cuantizado a 4/8 bits sobre hardware NPU de Tenstorrent, un ecosistema alternativo a las GPU NVIDIA/AMD. El paquete empaquetado ocupa 20,041 GB en la carpeta bfp4, frente a los 52,2 GB del repositorio completo, lo que reduce de forma sustancial los requisitos de memoria del acelerador. La licencia es Apache 2.0, heredada del modelo base, con la restriccion adicional de la politica de uso aceptable de Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con loop de capas (tag `inkling2-loop`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos gate/up), bfloat8_b (down de expertos, proyecciones de atencion, LM head), bf16 (embeddings, norms, convoluciones, pesos de router), fp32 (biases de router y loop queries) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 (con politica de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors con valores bf16 sobre rejilla block-floating-point de Tensix, indexados en `export.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE y un mecanismo de "loop" de capas, segun la etiqueta `inkling2-loop` de la model card. La cuantizacion de Xylolabs no modifica la topologia: redistribuye los pesos en precisiones nativas de Tensix. Las proyecciones gate y up de los expertos enrutados usan `bfloat4_b`, mientras que las proyecciones down de expertos, las proyecciones de atencion y el LM head usan `bfloat8_b`. Embeddings, normalizaciones, convoluciones y pesos de router se mantienen en `bf16`, y los biases de router y las loop queries en `fp32`.

Los pesos se distribuyen en `top.safetensors` y en 24 ficheros `layers-00.safetensors` a `layers-23.safetensors`, lo que sugiere 24 capas. Cada tensor se almacena como valores `bf16` muestreados sobre la rejilla block-floating-point objetivo, con la precision por tensor documentada en `export.json`. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion disponible. La model card indica que se excluyo el "MTP drafter" del modelo base.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base; no se detallan en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: no disponible en la informacion proporcionada.
- Ejecucion sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante la libreria `ttnn`.

## Casos de uso

- Inferencia en hardware Tenstorrent: el paquete esta disenado para cargar pesos directamente en DRAM de Tensix usando `ttnn.as_tensor` con layout `TILE_LAYOUT`, lo que permite desplegar el modelo en Wormhole o Blackhole sin conversion adicional.
- Evaluacion de cuantizacion block-floating-point: util para investigadores que quieran medir el impacto de bfloat4_b/bfloat8_b en la calidad de salida de un MoE frente al modelo base en bf16.
- Prototipado de pipelines de generacion de texto en entornos sin GPU NVIDIA: al ejecutarse sobre NPU, sirve para validar aplicaciones de texto en infraestructura Tenstorrent.
- Investigacion de arquitecturas MoE con loop de capas: el modelo conserva la topologia `inkling2-loop`, por lo que puede usarse para estudiar el comportamiento de este patron de repeticion de capas.
- Benchmarking de rendimiento NPU frente a GPU: permite comparar throughput y latencia de un MoE cuantizado en Tensix frente a despliegues equivalentes en CUDA.
- Base para fine-tuning o destilacion sobre hardware Tenstorrent: al estar en Apache 2.0, se puede adaptar para tareas especificas en ingles, siempre respetando la politica de uso aceptable del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `BENCHMARKS.md` con una comparativa completa (actualizacion del 2026-12-05), pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: la carpeta `bfp4` empaquetada ocupa 20,041 GB; el repositorio completo ocupa 52,2 GB. La memoria necesaria en el dispositivo Tensix depende del grafo de ejecucion y de los buffers intermedios, no disponibles.
- GPU recomendadas: no aplica; el modelo esta preparado para NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU consumer: no disponible; los formatos bfloat4_b y bfloat8_b son especificos de Tensix y no se cargan directamente en GPU NVIDIA/AMD sin conversion.
- Opciones de despliegue: `ttnn` (libreria de Tenstorrent) con `ttnn.open_device`, `ttnn.as_tensor` y `ttnn.TILE_LAYOUT`; descarga via `hf download` con el patron `bfp4/*`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Inkling-2-Mini-Tenstorrent-Tensix | no disponible (MoE, 24 capas) | no disponible | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | GPU generica (bf16) |
| Alternativas MoE cuantizadas para NPU | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base `thinkingmachines/Inkling-2-Mini`, del que esta version difiere por la cuantizacion a bfloat4_b/bfloat8_b y la exclusion del MTP drafter. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La cuantizacion a bfloat4_b en las proyecciones gate/up de los expertos puede degradar la calidad respecto al modelo base en bf16; no se han publicado metricas de degradacion.
- Los formatos bfloat4_b y bfloat8_b son especificos de Tensix; no son portables a GPU sin conversion.
- La licencia Apache 2.0 se complementa con la politica de uso aceptable de Thinking Machines Lab, que restringe ciertos usos derivados del modelo base.
- El modelo excluye el MTP drafter del base, por lo que no se beneficia de decodificacion especulativa basada en ese componente.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
