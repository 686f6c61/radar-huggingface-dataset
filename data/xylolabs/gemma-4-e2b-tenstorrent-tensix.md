# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

Gemma 4 E2B es un modelo multimodal any-to-any desarrollado por el equipo Gemma de Google, publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a la versión cuantizada por Xylolabs para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), distribuida en dos variantes de precisión de bloque en coma flotante: BFP4 y BFP8. El objetivo del artefacto es permitir la ejecución del modelo base sobre hardware de aceleración de Tenstorrent mediante las pilas tt-metal, ttnn y tt-forge, en lugar de GPUs convencionales.

La cuantización se realiza con la herramienta tensix-bfp-gptq de Xylolabs, que aplica formatos nativos de Tensix (`bfloat4_b` y `bfloat8_b`) a las capas de atención y MLP. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) que permiten comprobar la equivalencia bit a bit de los pesos empaquetados frente a los originales. El tamaño del repositorio es de 14,8 GB e incluye ambas carpetas de formato.

Es relevante para equipos que despliegan inferencia en aceleradores Tensix y necesitan una alternativa cuantizada con pérdida controlada (KL media de 0,03708 para BFP4 y 0,00151 para BFP8 frente a BF16). No se dispone de información sobre la arquitectura interna, el tamaño de parámetros ni la longitud de contexto del modelo base en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B, multimodal any-to-any) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (MLP `bfloat4_b`, atención `bfloat8_b`, resto bf16) y BFP8 (atención y MLP `bfloat8_b`, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexado con `model.safetensors.index.json`) y metadatos `quant4.json` |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, un modelo multimodal de tipo any-to-any según el `pipeline_tag` del repositorio. No se detalla en la información disponible la arquitectura interna (transformer, MoE, híbrida u otra), el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

La contribución de Xylolabs es una cuantización post-entrenamiento con formatos de bloque en coma flotante propios de Tensix. En BFP4, las capas MLP usan `bfloat4_b` y las de atención `bfloat8_b`, manteniendo el resto en bf16; en BFP8, atención y MLP usan `bfloat8_b`. El proceso se documenta con métricas de divergencia KL sobre 8.176 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar matrices y validar la reconstrucción exacta de los valores.

## Capacidades

- Generación de texto autoregresiva: el modelo es la versión preentrenada, continúa texto y no incluye plantilla de chat.
- Modalidad any-to-any según el `pipeline_tag` del repositorio (no se detallan las modalidades concretas de entrada y salida).
- Cuantización orientada a inferencia en NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Empaquetado y verificación de pesos con utilidades incluidas en el repositorio.
- Soporte de tool calling, agentes, razonamiento multi-paso, thinking mode, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación KL cubre inglés y coreano.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: permite ejecutar Gemma 4 E2B sobre NPU Wormhole o Blackhole usando ttnn, evitando depender de GPUs NVIDIA o AMD en entornos con hardware Tensix.
- Inferencia de bajo consumo en edge y servidores con NPU: la variante BFP4 reduce el peso empaquetado a 6,778 GB, lo que facilita su alojamiento en memoria DRAM de la NPU.
- Validación de pipelines de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar la integridad de los pesos empaquetados antes de desplegar en producción.
- Investigación en cuantización de bloque: las métricas KL publicadas (0,03708 en BFP4 y 0,00151 en BFP8) sirven como referencia para comparar otras técnicas de cuantización sobre el mismo modelo base.
- Prototipado de aplicaciones any-to-any: al conservar el `pipeline_tag` del modelo base, puede emplearse como punto de partida para experimentar con tareas multimodales, siempre que se validen las modalidades concretas.
- Evaluación comparativa de precisión: la carpeta BFP8 ofrece una pérdida mínima (KL 0,00151) y puede usarse como referencia cuando se necesita fidelidad alta respecto a BF16.
- Integración en flujos con tt-forge: el repositorio está etiquetado con tt-forge, lo que sugiere su uso dentro de pipelines de compilación y despliegue de Tenstorrent.

## Benchmarks y rendimiento

| Formato | Carpeta | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | `bfp4/` | 6,778 | 0,03708 |
| Xylolabs BFP8 | `bfp8/` | 7,556 | 0,00151 |

La KL se calcula sobre 8.176 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), en texto plano, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- VRAM: no aplica; el modelo se ejecuta sobre DRAM de la NPU Tensix. El tamaño empaquetado es de 6,778 GB (BFP4) y 7,556 GB (BFP8), más el resto de pesos en bf16.
- GPU: no es el hardware objetivo. La model card muestra un ejemplo con `device_map="auto"` y `dtype="bfloat16"` en transformers, pero no se especifican GPUs recomendadas ni compatibilidad con CUDA.
- Consumer GPU: no disponible.
- Opciones de despliegue: ttnn y tt-metal para Tensix; transformers para carga en formato safetensors; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix (BFP4/BFP8) | no disponible | no disponible | BFP4, BFP8 | Apache 2.0 | Tenstorrent Tensix |
| google/gemma-4-E2B (base) | no disponible | no disponible | bf16 | Apache 2.0 | GPU/CPU genéricas |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría. La comparación se limita a los formatos de cuantización y al hardware objetivo.

## Limitaciones y advertencias

- El modelo es la versión preentrenada: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin un post-entrenamiento adicional.
- La cuantización BFP4 introduce una divergencia KL media de 0,03708 frente a BF16; puede degradar tareas sensibles a la precisión numérica.
- La evaluación KL se limita a inglés y coreano; el comportamiento en otros idiomas no está documentado.
- El hardware objetivo es exclusivamente Tensix (Wormhole, Blackhole); no se garantiza el funcionamiento en GPU o CPU más allá de la carga en transformers.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo `NOTICE` para conocer los cambios introducidos por Xylolabs.
- Las utilidades `pack_tensix.py` y `verify_grid.py` están bajo la misma licencia Apache 2.0 según la model card.
- El repositorio agrupa dos formatos en carpetas separadas; es necesario descargar la carpeta correspondiente al formato deseado para evitar consumir 14,8 GB completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4 Technical Report: https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
