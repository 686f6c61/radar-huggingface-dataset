# Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix

## Resumen

Surogate3.7-35B-A3B-Tenstorrent-Tensix es una versión cuantizada del modelo base surogate/Surogate3.7-35B-A3B, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent con arquitectura Tensix. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura "35B-A3B". Esta variante no modifica la arquitectura ni el entrenamiento original: su aportación es un conjunto de pesos cuantizados en formato block-floating-point que encajan de forma bit-exacta en las rejillas `ttnn.bfloat4_b` y `ttnn.bfloat8_b`, de modo que TT-NN los empaqueta sin pérdida adicional de cuantización.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de pesos optimizados para hardware no-GPU (en este caso, Tenstorrent) y en que documenta con transparencia la degradación introducida por la cuantización: un KL medio de 0,048714 frente a BF16 y un Top-1 del 90,69% en la carpeta `bfp4/`. El repositorio ocupa 69,3 GB, aunque el conjunto empaquetado de pesos BFP4/BFP8 en la carpeta `bfp4/` se reduce a 21,637 GB.

La información pública disponible es limitada: la model card no detalla idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks de tareas. Por tanto, esta ficha distingue explícitamente entre lo que consta en la documentación del autor y lo que no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), inferida de la nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 35 000 millones (35B, segun nomenclatura) |
| Parametros activos | 3 000 millones (3B, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: MLP/expertos en `bfloat4_b` (BFP4), atencion en `bfloat8_b` (BFP8), normas y embeddings en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales cuantizadas alineadas a la rejilla TT-NN) |
| Tamano del repo | 69,3 GB |
| Tamano empaquetado (carpeta `bfp4/`) | 21,637 GB |
| Modelo base | surogate/Surogate3.7-35B-A3B (revision `29246e71`) |
| Hardware objetivo | Tenstorrent Tensix (TT-Metal / TT-NN) |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, según la convención de nombres del autor. No se dispone de información pública en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo original; estos datos figuran como no disponibles.

Lo que sí documenta esta variante es el proceso de cuantización post-entrenamiento aplicado por Xylolabs: una combinación de calibración Hessian OBS (Optimal Brain Surgeon) con descenso por coordenadas, implementada en el repositorio tensix-bfp-gptq. El resultado son pesos BF16 cuyas matrices lineales cuantizadas caen exactamente sobre la rejilla de `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, lo que permite que TT-NN los empaquete sin una segunda cuantización y, por tanto, sin pérdida adicional. La asignación de precisión es selectiva: las capas MLP y de expertos usan BFP4, la atención usa BFP8 y las normas y embeddings permanecen en BF16.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation.
- Razonamiento y conocimiento general: se heredan del modelo base, aunque no hay benchmarks publicados en esta variante.
- Capacidades multilingües: no disponibles en la documentación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Ejecución en hardware Tenstorrent Tensix mediante TT-NN, con pesos alineados a la rejilla BFP4/BFP8.
- Fidelidad medida frente a BF16: KL medio de 0,048714 y Top-1 del 90,69% en la carpeta `bfp4/`.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un MoE de 35B en hardware Tensix aprovechando el empaquetado nativo BFP4/BFP8 de TT-NN, con un conjunto de pesos de 21,637 GB que cabe en memoria de tarjeta Tenstorrent de gama alta.
- Investigación en cuantización block-floating-point: sirve como referencia reproducible para estudiar el compromiso entre compresión (BFP4 en expertos) y calidad (KL de 0,0487 frente a BF16).
- Generación de texto self-hosted en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de esta variante facilita su uso comercial sin restricciones de atribución complejas.
- Prototipado de pipelines de inferencia alternativos a GPU: útil para equipos que evalúan TT-Metal/TT-NN como sustituto de CUDA en cargas de generación de texto.
- Benchmarking de infraestructura: al ser una variante cuantizada con métricas de fidelidad publicadas, permite comparar el rendimiento real de TT-NN frente a implementaciones en vLLM o llama.cpp sobre el mismo modelo base.
- Evaluación de degradación en producción: el Top-1 del 90,69% permite estimar de antemano la tasa de divergencia esperada respecto a la versión BF16 antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente proporciona métricas de fidelidad de la cuantización frente al modelo en BF16:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,048714 |
| Top-1 (coincidencia de token mas probable) | 90,69% |
| Tamano empaquetado | 21,637 GB |

## Requisitos de hardware

- VRAM/memoria estimada: el conjunto empaquetado de la carpeta `bfp4/` ocupa 21,637 GB; se necesita memoria de dispositivo Tenstorrent suficiente para alojarlo junto con el estado de inferencia (KV cache), cuyo tamaño depende del contexto configurado y no está documentado.
- GPU recomendadas: no aplica; el hardware objetivo es Tenstorrent Tensix (TT-Metal / TT-NN). No se documenta soporte para GPU NVIDIA/AMD en esta variante.
- Compatibilidad con GPU de consumo: no disponible; el formato BFP4/BFP8 está pensado para TT-NN y no para CUDA.
- Opciones de despliegue: TT-NN con los repositorios tensix-bfp-gptq y tensix-runner; la model card indica que también puede cargarse con `transformers`, aunque el rendimiento óptimo requiere TT-NN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B-Tenstorrent-Tensix | 35B totales / 3B activos | no disponible | BFP4/BFP8/BF16 mixta | Apache 2.0 | Tenstorrent Tensix |
| surogate/Surogate3.7-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | GPU/CPU generico |
| Alternativas MoE de ~35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre esta variante y el modelo base ni con otras alternativas, por lo que la comparación se limita a parámetros, licencia y hardware objetivo.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio de 0,048714 y Top-1 del 90,69% frente a BF16; aproximadamente 1 de cada 10 predicciones del token más probable difiere del modelo original.
- Sesgos conocidos: no documentados en la información disponible; se heredan del modelo base, cuyo proceso de entrenamiento y alineación no se detalla.
- Riesgo de alucinación: no cuantificado en la documentación; aplicable el riesgo habitual de los modelos de lenguaje, agravado por la cuantización BFP4 en las capas de expertos.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingüe.
- Longitud de contexto: no disponible; limita la planificación de cargas con contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Dependencia de hardware: los pesos están alineados a la rejilla TT-NN; su uso fuera de Tenstorrent requiere conversión y puede perder la ventaja de empaquetado bit-exacto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reciente, con escasa validación comunitaria.
- El repositorio completo ocupa 69,3 GB, muy por encima de los 21,637 GB del conjunto empaquetado, lo que exige planificar el almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de ejecución: https://github.com/XylolabsInc/tensix-runner
