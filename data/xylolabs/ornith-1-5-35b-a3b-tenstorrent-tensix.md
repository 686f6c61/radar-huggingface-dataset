# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix es una cuantización del modelo base ornith-ai/Ornith-1.5-35B-A3B realizada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (NPU), empleando el formato de bloque de coma flotante (block-floating-point) y las herramientas tt-metal/ttnn. El paquete publicado contiene únicamente los pesos del decodificador de texto en `text-bfp4-packed/`, con los expertos enrutados en bfloat4_b, la atención, expertos compartidos y LM head en bfloat8_b, y el resto en bf16, almacenados como tiles Tensix.

El modelo base es un MoE de 35B parámetros totales con 3B activos (según la nomenclatura A3B del identificador), derivado de componentes Qwen3.5 de Alibaba Cloud según la licencia heredada. Esta versión elimina los pesos de visión y de MTP (multi-token prediction) y deshabilita el drafting, por lo que es un checkpoint estrictamente de texto. Su relevancia radica en ser una de las pocas alternativas publicadas para inferencia de un MoE grande sobre hardware Tenstorrent, con una degradación medida de 0.058006 de KL media frente a BF16 sobre 8.188 posiciones de texto en inglés y coreano.

El repositorio ocupa 21,2 GB empaquetados, se distribuye bajo licencia MIT (con componentes Qwen3.5 bajo Apache 2.0) y requiere tensix-runner e4361257 o posterior para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen3.5, decodificador de texto |
| Parametros totales | 35B (según identificador del modelo base) |
| Parametros activos | 3B (según identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos enrutados), bfloat8_b (atención, expertos compartidos, LM head), bf16 (resto); empaquetado en tiles Tensix |
| Idiomas soportados | en, ko |
| Licencia | MIT (componentes Qwen3.5 heredados bajo Apache 2.0, Copyright 2026 Alibaba Cloud) |
| Formato de pesos | Tensix tile bytes (tensix_pack.json, quant4.json); convertible a bf16 para Transformers mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del modelo ornith-ai/Ornith-1.5-35B-A3B, que a su vez hereda componentes de Qwen3.5. La arquitectura es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, lo que permite un coste de inferencia cercano a un modelo de 3B manteniendo la capacidad de uno de 35B. La cuantización aplicada por Xylolabs usa block-floating-point con precisión mixta: los expertos enrutados se almacenan en bfloat4_b, mientras que las capas de atención, los expertos compartidos y la LM head se mantienen en bfloat8_b, y el resto en bf16.

Los pesos se empaquetan como tiles Tensix nativos (archivos `tensix_pack.json` y `quant4.json`), lo que permite cargarlos directamente en NPUs Tenstorrent mediante tt-metal/ttnn sin conversión intermedia. La degradación de calidad medida es de 0.058006 de KL media frente al modelo en BF16 sobre 8.188 posiciones de texto en inglés y coreano. Los pesos de visión y de multi-token prediction (MTP) se han omitido y el drafting está deshabilitado, por lo que no hay decodificación especulativa disponible en esta versión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y generación de código (heredados del modelo base Qwen3.5, aunque no se detallan capacidades específicas en la información disponible).
- Inferencia sobre hardware Tenstorrent Tensix mediante tensix-runner (e4361257 o posterior).
- Conversión a bf16 para su uso en Transformers 5.23.0 y PyTorch mediante `tensix_bfp.packed unpack`.
- No incluye visión (pesos omitidos).
- No incluye multi-token prediction ni drafting (deshabilitado).
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: el checkpoint está empaquetado en tiles Tensix y se carga directamente con tensix-runner, lo que permite desplegar un MoE de 35B en aceleradores Blackhole o Wormhole sin conversión manual de pesos.
- Servicio de generación de texto en inglés y coreano: el modelo soporta ambos idiomas y puede usarse para tareas de generación, resumen o traducción entre ellos, aunque no se documentan capacidades multilingües adicionales.
- Evaluación de cuantización bfloat4_b/bfloat8_b: el paquete incluye la métrica de KL media (0.058006) frente a BF16, lo que lo convierte en una referencia para estudiar el impacto de la cuantización block-floating-point en MoEs grandes.
- Integración en pipelines de Transformers: tras desempaquetar a bf16 con `tensix_bfp.packed`, el modelo puede cargarse en Transformers 5.23.0 y PyTorch para prototipado o fine-tuning ligero.
- Investigación sobre arquitecturas MoE eficientes: al ser un MoE de 35B con 3B activos, es adecuado para experimentos de enrutamiento de expertos y análisis de eficiencia computacional.
- Despliegue en entornos con hardware Tenstorrent: para equipos que ya operan NPUs Tensix, este checkpoint ofrece una alternativa a las pilas CUDA/ROCm con un modelo de tamaño medio-grande.
- Baseline para comparativas de cuantización: permite medir la pérdida de calidad de bfloat4_b frente a bf16 en un MoE real, usando la métrica KL publicada como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es la divergencia KL media frente a BF16:

| Metrica | Valor |
|---|---|
| KL media vs BF16 (text-bfp4-packed) | 0.058006 |
| Posiciones evaluadas | 8.188 (texto en inglés y coreano) |
| Tamano empaquetado | 21,242 GB |

## Requisitos de hardware

- VRAM/VRAM equivalente: el repositorio empaquetado ocupa 21,2 GB; el checkpoint desempaquetado a bf16 ocuparía aproximadamente el doble (en torno a 70 GB para 35B parámetros en bf16, aunque no se proporciona el dato exacto).
- GPU recomendadas: no aplica; el checkpoint está diseñado para NPUs Tenstorrent Tensix (Blackhole, Wormhole según las marcas citadas en la model card).
- Compatibilidad con GPU consumer: no disponible; el formato Tensix tile no es directamente cargable en GPUs NVIDIA/AMD sin desempaquetar a bf16.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para ejecución nativa en Tensix; `tensix_bfp.packed unpack` para convertir a bf16 y cargar en Transformers 5.23.0 con PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix (este) | 35B totales / 3B activos | no disponible | MIT (con Apache 2.0 heredado) | Tenstorrent Tensix |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | MIT | GPU (bf16) |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | Apache 2.0 | GPU |

La comparativa se limita al modelo base y a los componentes Qwen3.5 citados en la model card; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo texto: los pesos de visión y de multi-token prediction se han omitido, y el drafting está deshabilitado; no hay decodificación especulativa.
- Idiomas limitados: únicamente inglés y coreano según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos de este tipo.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia: MIT para el checkpoint, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y Copyright 2026 Alibaba Cloud; es necesario revisar `UPSTREAM_QWEN_LICENSE` y `NOTICE` antes de uso comercial.
- Dependencia de hardware específico: requiere tensix-runner e4361257 o posterior y NPUs Tenstorrent; no es directamente ejecutable en GPUs sin desempaquetar a bf16.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Longitud de contexto no disponible: no se puede evaluar su idoneidad para tareas de contexto largo.
- Pérdida de calidad por cuantización: la KL media de 0.058006 frente a BF16 implica una degradación no nula que puede afectar a tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: ./BENCHMARKS.md (referenciado en la model card)
