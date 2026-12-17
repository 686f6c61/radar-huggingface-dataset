# Xylolabs/flint-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/flint-Tenstorrent-Tensix-BFP4 es una cuantización de los pesos del modelo base RecursiveSI/flint, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn/tt-forge. El modelo se distribuye en el directorio `bfp4-packed/`, donde las capas de atención, MLP y los expertos enrutados y compartidos se almacenan en formato block floating point bfloat4_b, mientras que el resto de pesos permanece en bf16. El artefacto empaquetado ocupa 23,330 GB.

La relevancia de esta ficha radica en que se trata de una cuantización específica de hardware, no de un modelo nuevo: reproduce el comportamiento del modelo base con una divergencia media de 0,374 en KL respecto a BF16 sobre 16.320 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano, en plantilla de chat y texto plano). El límite de calidad declarado por el autor es 1,5 veces la referencia Q4_K_M.

El modelo se publica bajo licencia Apache 2.0, heredada del modelo base, y está pensado para despliegue en NPU Tenstorrent; para ejecutarlo en GPUs convencionales es necesario desempaquetar los tiles a una rejilla de safetensors en BF16 mediante la herramienta `tensix_bfp.packed unpack`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base RecursiveSI/flint); pesos cuantizados en block floating point bfloat4_b para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base referencia expertos enrutados y compartidos, pero no se publica el desglose) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención, MLP y expertos enrutados/compartidos; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetables a rejilla BF16 |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantización post-entrenamiento (el campo `base_model_relation` es `quantized`) del modelo RecursiveSI/flint. El proceso aplica block floating point bfloat4_b a las capas de atención, a las MLP y a los expertos enrutados y compartidos, dejando el resto de tensores en bf16. El empaquetado se realiza en tiles adaptados al formato de datos que consumen los núcleos Tensix de Tenstorrent, de modo que los pesos pueden cargarse directamente en Wormhole o Blackhole a través de tt-metal, ttnn y tt-forge.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base más allá de la presencia de expertos enrutados y compartidos, lo que sugiere un diseño de mezcla de expertos (MoE), aunque el número de parámetros totales y activos no está publicado en la información disponible. La innovación técnica principal de esta publicación es el formato de cuantización BFP4 orientado a Tensix y la herramienta de desempaquetado que permite volver a una rejilla BF16 compatible con Transformers.

## Capacidades

- Generación de texto en modo base y en plantilla de chat (la evaluación KL incluye ambos formatos).
- Razonamiento y generación de código: no disponible como capacidad verificada en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la evaluación de calidad cubre inglés y coreano; no se declara la lista completa de idiomas.
- Capacidad especial: cuantización BFP4 optimizada para NPU Tenstorrent Tensix, con desempaquetado a BF16 para ejecución en Transformers 5.22.2 o superior.

## Casos de uso

- Despliegue en NPU Tenstorrent Wormhole o Blackhole: el formato `bfp4-packed/` está diseñado para cargarse directamente en los núcleos Tensix mediante tt-metal/ttnn, reduciendo el espacio de pesos a 23,330 GB empaquetados frente a una rejilla BF16 completa.
- Evaluación de calidad de cuantización: el autor publica la divergencia KL media (0,374) frente a BF16 sobre 16.320 posiciones de inglés y coreano, lo que permite usar el artefacto como referencia para validar pipelines de cuantización BFP4 en nuevos modelos.
- Investigación en block floating point: el formato bfloat4_b y las herramientas `pack_tensix.py` y `verify_grid.py` sirven para estudiar el impacto de la cuantización BFP4 en atención, MLP y expertos de forma aislada.
- Ejecución en GPUs convencionales tras desempaquetado: el comando `tensix_bfp.packed unpack` convierte los tiles a una rejilla BF16 de safetensors que puede cargarse en Transformers 5.22.2 o superior para pruebas de generación de texto.
- Integración en pipelines de inferencia con tt-forge: el modelo puede formar parte de flujos compilados con tt-forge para despliegue en hardware Tenstorrent en entornos de desarrollo.
- Comparación de formatos de cuantización: al publicarse junto a `BENCHMARKS.md` con rivales, permite contrastar BFP4 frente a Q4_K_M y otras alternativas en términos de KL y tamaño empaquetado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado | 23,330 GB |
| KL media frente a BF16 | 0,374 |
| Conjunto de evaluacion | 16.320 posiciones de WikiText-2 test e Wikipedia en coreano, en texto plano y plantilla de chat |
| Limite de calidad declarado | 1,5 veces la referencia Q4_K_M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a `BENCHMARKS.md` para el detalle completo y los modelos rivales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 23,3 GB en formato empaquetado BFP4 y el modelo base no publica su número de parámetros.
- GPU recomendadas: el artefacto está orientado a NPU Tenstorrent Wormhole y Blackhole; para GPUs convencionales es necesario desempaquetar a BF16, lo que incrementa el requisito de memoria respecto al tamaño empaquetado.
- Cabe en consumer GPU: no disponible; depende del tamaño real del modelo base tras desempaquetar, que no se publica.
- Opciones de despliegue: tt-metal, ttnn y tt-forge para Tensix; Transformers 5.22.2 o superior tras desempaquetar con `tensix_bfp.packed unpack`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | BFP4 empaquetado Tensix (23,330 GB) | Apache 2.0 | Hugging Face, 165 descargas |
| RecursiveSI/flint (modelo base) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M citada por el autor | no disponible | no disponible | GGUF Q4_K_M | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas; la única referencia cuantitativa es la KL media de 0,374 frente a BF16 y el límite de 1,5 veces la referencia Q4_K_M.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no evaluado en la información proporcionada; la métrica publicada es divergencia KL, no exactitud factual.
- Limitaciones de contexto o idioma: la longitud de contexto no está publicada; la evaluación de calidad solo cubre inglés y coreano.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; los cambios se listan en `NOTICE` y las herramientas `pack_tensix.py` y `verify_grid.py` son de Xylolabs bajo la misma licencia.
- Caveat de producción: el formato `bfp4-packed/` está acoplado a Tenstorrent Tensix (Wormhole, Blackhole); fuera de ese hardware requiere desempaquetado a BF16, lo que cambia el tamaño y el rendimiento.
- Requiere Transformers 5.22.2 o superior para el quickstart.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parámetros de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
