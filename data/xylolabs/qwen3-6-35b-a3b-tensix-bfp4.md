# Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen3.6-35B-A3B (Qwen Team) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer de tipo mixture-of-experts con 35.951.822.704 parámetros totales y 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), orientado a generación de texto, razonamiento y codificación agéntica. La cuantización reduce el checkpoint a 23,586 GB en formato empaquetado, lo que permite desplegar un modelo de 35B en hardware de inferencia de bajo consumo.

El interés de esta ficha no reside en el modelo base, sino en la técnica de compresión: block floating point de 4 bits (bfloat4_b) aplicado a las capas de atención, DeltaNet y a los expertos enrutados y compartidos, manteniendo el resto en bf16. Según la model card, la divergencia media medida como KL respecto a bf16 es de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano, con un límite de tolerancia fijado en 1,5 veces la referencia Q4_K_M.

Es relevante ahora porque demuestra que es viable servir un MoE de 35B con calidad cercana a bf16 sobre NPUs Tenstorrent, un hardware alternativo a las GPU NVIDIA, y porque el pipeline de cuantización y el runtime (tensix-bfp-gptq y tensix-runner) son abiertos bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y DeltaNet, mixture-of-experts (MoE) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3.000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención, DeltaNet y expertos; bf16 en el resto; checkpoint empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (tensix_pack.json, quant4.json); conversión a bf16 vía tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B combina capas de atención con capas DeltaNet (atención lineal con estado recurrente) dentro de un esquema MoE, de forma que solo se activan aproximadamente 3.000 millones de parámetros por token. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad de un modelo denso de mayor tamaño. La model card del autor de la cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base y no está incluida en la información disponible.

La innovación técnica de esta ficha es el pipeline de cuantización de Xylolabs: los pesos se almacenan como block floating point de 4 bits con escala compartida por bloque, empaquetados directamente en el formato de tiles que consumen las NPUs Tensix. El proceso se implementa en el repositorio tensix-bfp-gptq y la inferencia se realiza con tensix-runner (requiere la revisión e4361257 o posterior). La carpeta `bfp4-packed/` contiene los bytes de tile TT-NN y puede desempaquetarse a un checkpoint bf16 para su uso con Transformers mediante el comando `python -m tensix_bfp.packed unpack`.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen3.6-35B-A3B.
- Codificación agéntica: el blog del modelo base lo presenta explícitamente como "Agentic Coding Power".
- Procesamiento image-text-to-text según el pipeline declarado en Hugging Face, aunque la model card de la cuantización no detalla el módulo de visión.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta cuantización.
- Capacidades multilingües: no disponibles; la única evidencia es que la evaluación KL incluye texto en inglés y coreano.
- Modo thinking con etiquetas think: no confirmado en la información disponible.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Desempaquetado a bf16 para inferencia estándar con Transformers.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un MoE de 35B en aceleradores Wormhole o Blackhole usando tensix-runner, evitando depender de GPU NVIDIA y aprovechando el formato de tile nativo.
- Servicio de generación de código en entornos con restricciones de suministro de GPU: el modelo base está orientado a codificación agéntica y la cuantización BFP4 reduce el espacio de almacenamiento a 23,6 GB.
- Evaluación de pipelines de cuantización: usar el checkpoint como referencia para medir la degradación KL de nuevas técnicas BFP4 frente a bf16, con el límite documentado de 1,5 veces Q4_K_M.
- Investigación en eficiencia de NPUs: comparar throughput y latencia de tensix-runner frente a vLLM o llama.cpp en el mismo modelo base.
- Prototipado de asistentes multilingües inglés-coreano: la calibración KL cubre WikiText-2 y Wikipedia en coreano, lo que da una indicación de calidad en ambos idiomas.
- Fine-tuning posterior sobre bf16: desempaquetar la carpeta `bfp4-packed/` a un checkpoint bf16 y continuar el entrenamiento con Transformers, usando la cuantización como inicialización comprimida.
- Archivado y distribución de modelos grandes: el formato empaquetado reduce el tamaño del repositorio y facilita la transferencia en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,05013 |
| Corpus de evaluacion KL | 8.188 posiciones (WikiText-2 test y Wikipedia en coreano) |
| Limite de tolerancia | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado | 23,586 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a BENCHMARKS.md del repositorio para la comparación completa con modelos rivales, pero esos datos no están incluidos en el material proporcionado.

## Requisitos de hardware

- Aceleradores soportados: NPUs Tenstorrent Tensix de las generaciones Wormhole y Blackhole.
- VRAM estimada: no aplica en el sentido tradicional; el checkpoint empaquetado ocupa 23,586 GB y debe residir en la memoria del acelerador Tensix.
- GPU: no se documenta soporte para GPU NVIDIA o AMD en esta cuantización; para GPU habría que desempaquetar a bf16 (aproximadamente 72 GB en bf16 para 35.951 millones de parámetros) o recuantizar.
- Consumer GPU: no cabe en GPU de consumo en bf16; solo sería viable tras una recuantización adicional (por ejemplo, GGUF Q4) del modelo base, no de este checkpoint.
- Despliegue: tensix-runner (revisión e4361257 o posterior) para el formato empaquetado; Transformers tras desempaquetar con tensix_bfp.packed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4 | 35,95B | ~3B | no disponible | Apache 2.0 | NPU Tenstorrent |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | ~3B | no disponible | Apache 2.0 | GPU / CPU |
| Cuantizaciones GGUF Q4_K_M del modelo base | 35,95B | ~3B | no disponible | Apache 2.0 | GPU / CPU (llama.cpp) |

La comparativa se limita al modelo base y a sus cuantizaciones estándar, ya que no se dispone de datos de rendimiento de esta variante frente a alternativas de otros fabricantes. La diferencia principal frente a Q4_K_M es el formato de destino: BFP4 empaquetado en tiles Tensix frente a bloques GGUF para CPU/GPU.

## Limitaciones y advertencias

- La cuantización introduce una divergencia media de KL de 0,05013 respecto a bf16; en tareas sensibles a la precisión numérica (matemáticas, código) puede haber degradación adicional no medida en la model card.
- El checkpoint solo es ejecutable de forma nativa en NPUs Tenstorrent; no es un artefacto plug-and-play para GPU.
- Requiere tensix-runner e4361257 o posterior; versiones anteriores no cargan el formato empaquetado.
- La carpeta `bfp4/` desempaquetada fue eliminada el 2026-12-12; solo queda `bfp4-packed/`, lo que obliga a desempaquetar para usar Transformers.
- El modelo fue renombrado el 2026-11-27 desde Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4; scripts antiguos con la ruta anterior pueden fallar.
- Los valores empaquetados son idénticos a la rejilla desempaquetada salvo el signo del cero (-0.0 se carga como +0.0), una diferencia menor pero relevante en comparaciones bit a bit.
- La evaluación de calidad cubre solo inglés y coreano; el comportamiento en castellano no está verificado.
- No se documentan sesgos, riesgo de alucinación ni restricciones adicionales más allá de la licencia Apache 2.0 del modelo base.
- El pipeline declarado es image-text-to-text, pero la model card no describe el codificador de visión ni su tratamiento en la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/LICENSE
