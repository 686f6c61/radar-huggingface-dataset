# Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix

## Resumen

Gemma 4 26B A4B IT es un modelo multimodal de Google (familia Gemma 4) con arquitectura de mezcla de expertos (MoE) y 26 mil millones de parametros totales, de los cuales 4 mil millones estan activos por token. Esta ficha concreta, publicada por Xylolabs, no es el modelo original sino una cuantizacion especifica para las NPU Tensix de Tenstorrent, distribuida en dos formatos de bloque de coma flotante (BFP4 y BFP8) que aprovechan el soporte nativo de `ttnn`/`tt-metal` para `bfloat4_b` y `bfloat8_b`.

El repositorio empaqueta los pesos en carpetas separadas por formato, con tamanos de 15,3 GB (bfp4) y 27,5 GB (bfp8) frente a los 50,5 GB del checkpoint BF16 original. La model card reporta metricas de fidelidad frente a BF16 (KL medio y top-1) sobre 8.048 posiciones de texto en ingles y coreano, lo que permite evaluar la perdida de calidad de cada cuantizacion antes de desplegar.

Es relevante para quienes trabajan con hardware de aceleracion no-GPU (Tenstorrent) y necesitan ejecutar un modelo multimodal grande con requisitos de memoria reducidos, manteniendo el pipeline `image-text-to-text` y compatibilidad con `transformers` en CPU/GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal (image-text-to-text) |
| Parametros totales | 26 mil millones (26B) |
| Parametros activos | 4 mil millones (4B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); resto de tensores en bf16 |
| Idiomas soportados | no disponible (evaluacion de fidelidad en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos `quant4.json`, `model.safetensors.index.json` y scripts `pack_tensix.py` / `verify_grid.py` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Gemma 4, con enrutadores que seleccionan expertos por token (4B activos de 26B totales). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al informe tecnico de Gemma 4 (arXiv:2607.02770), que no se reproduce aqui.

Esta version de Xylolabs aplica una cuantizacion de bloque de coma flotante (block floating point) sobre las proyecciones de atencion, MLP y expertos enrutados, manteniendo en bf16 los enrutadores, la cabeza LM, los embeddings, las normalizaciones y el codificador de vision. El repositorio incluye utilidades para empaquetar matrices en tensores Tensix (`ttnn.as_tensor` con `ttnn.bfloat4_b`/`ttnn.bfloat8_b`, layout `TILE_LAYOUT`, memoria DRAM) y para verificar el round-trip de los valores empaquetados. Los helpers cubren las proyecciones de atencion y MLP compartido, y omiten los expertos enrutados.

## Capacidades

- Generacion de texto y razonamiento conversacional en modo instruct (sufijo `-it`).
- Procesamiento de imagen y texto (`image-text-to-text`), con el codificador de vision preservado en bf16.
- Codigo y matematicas: capacidades propias del modelo base Gemma 4, no verificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion de fidelidad cubre ingles y coreano.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar la carpeta `bfp4/` o `bfp8/` para cargar el modelo en NPU Tensix con `tt-metal`/`ttnn`, reduciendo la huella de memoria de 50,5 GB a 15,3 GB o 27,5 GB respectivamente.
- Investigacion en cuantizacion de bajo nivel: comparar la fidelidad BFP4 (KL 0,14638, top-1 87,24 %) frente a BFP8 (KL 0,00804, top-1 96,97 %) y Q4_K_M (KL 0,1249, top-1 88,16 %) para elegir el compromiso calidad/memoria.
- Prototipado multimodal en entornos con VRAM limitada: cargar la variante `bfp4` con `transformers` y `device_map="auto"` para tareas de imagen-texto sin disponer de 50 GB de memoria.
- Validacion de pipelines de empaquetado: usar `pack_tensix.py` y `verify_grid.py` para comprobar la integridad de los tensores empaquetados antes de desplegar en produccion.
- Evaluacion de modelos MoE multimodales: servir como referencia para medir el impacto de la cuantizacion por bloques en un MoE de 26B con 4B activos.
- Integracion en flujos de investigacion con licencia permisiva: al ser Apache 2.0, permite uso comercial y modificacion con atribucion, adecuado para experimentos internos y publicaciones.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 (%) |
|---|---|---|---|
| bfp4 | 15,271 | 0,14638 | 87,24 |
| bfp8 | 27,513 | 0,00804 | 96,97 |
| BF16 (original) | 50,47 | 0 | 100 |
| Q4_K_M (llama.cpp) | 16,796 | 0,1249 | 88,16 |

Las metricas KL y top-1 se calculan sobre 8.048 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) usando la plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,3 GB para `bfp4` y 27,5 GB para `bfp8` (pesos empaquetados), mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas; el modelo esta pensado para NPU Tensix de Tenstorrent. En GPU convencional, una RTX 4090 (24 GB) puede alojar `bfp4` con cuantizacion adicional o `bfp8` con `device_map` parcial.
- Cabe en GPU de consumo: `bfp4` es viable en GPUs de 24 GB; `bfp8` requiere 32 GB o mas.
- Opciones de despliegue: `transformers` (con `device_map="auto"`), `ttnn`/`tt-metal` para Tensix, y llama.cpp para la variante Q4_K_M de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 26B A4B IT (BF16) | 26B (4B activos) | no disponible | Apache 2.0 | Hugging Face (Google) |
| Esta version (BFP4/BFP8) | 26B (4B activos) | no disponible | Apache 2.0 | Hugging Face (Xylolabs) |
| Q4_K_M de llama.cpp | 26B (4B activos) | no disponible | Apache 2.0 | Derivado del mismo checkpoint |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de la misma categoria; la comparativa se limita a formato, tamano y fidelidad de cuantizacion.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida medible de calidad (top-1 87,24 % frente a 100 % en BF16); no recomendable para tareas que requieran alta fidelidad.
- Los enrutadores, la cabeza LM, los embeddings, las normalizaciones y el codificador de vision se mantienen en bf16, por lo que el ahorro de memoria no es proporcional al factor de cuantizacion.
- Los scripts `pack_tensix.py` y `verify_grid.py` no cubren los expertos enrutados; el empaquetado completo en Tensix requiere trabajo adicional.
- No se han publicado datos de sesgos, alucinacion ni rendimiento multilingue para esta version cuantizada.
- El repositorio base de Google no incluye archivo LICENSE; el texto Apache 2.0 se aporta en este repositorio, lo que conviene verificar antes de uso comercial.
- El modelo esta optimizado para hardware Tenstorrent; en GPU convencional el rendimiento puede no ser el esperado.
- No se dispone de informacion sobre tool calling, agentes ni modo thinking en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
