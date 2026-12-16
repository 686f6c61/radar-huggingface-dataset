# Xylolabs/granite-4.2-30b-Tensix-BFP4

## Resumen

`Xylolabs/granite-4.2-30b-Tensix-BFP4` es una cuantización de precisión reducida del modelo base `ibm-granite/granite-4.2-30b` de IBM, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (líneas Wormhole y Blackhole). El modelo conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors con pesos empaquetados en una cuadrícula de tiles propietaria (`bfp4-packed/`), lista para su despliegue mediante el stack `tt-metal`/`ttnn` y el servidor oTensix.

La cuantización emplea el formato de bloque flotante `bfloat4_b` en las capas de atención y MLP, mientras que el resto de tensores permanece en `bf16`. El tamaño empaquetado del repositorio es de 17,7 GB, lo que reduce drásticamente la huella respecto a una versión BF16 completa del modelo de 30B. La fidelidad de la cuantización se mide con una KL media de 0,09391 frente a BF16 sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano, en formato plano y con plantilla de chat), con un límite de tolerancia de 1,5 veces la referencia Q4_K_M.

Es relevante ahora porque amplía el ecosistema de modelos abiertos de gran tamaño ejecutables sobre aceleradores no-GPU (NPU Tensix), un nicho en crecimiento para inferencia de bajo consumo energético, y porque mantiene el soporte multilingüe de 12 idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `ibm-granite/granite-4.2-30b`; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (atención y MLP) + `bf16` en el resto |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles (`bfp4-packed/`); conversión a cuadrícula BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del modelo `ibm-granite/granite-4.2-30b` de IBM. No se ha reentrenado: los pesos se derivan del checkpoint original y se transforman al formato de bloque flotante `bfloat4_b` en las capas de atención y MLP, manteniendo el resto en `bf16`. El empaquetado se realiza en una cuadrícula de tiles específica para las NPU Tensix de Tenstorrent, gestionada por las herramientas `pack_tensix.py` y `verify_grid.py` (publicadas por Xylolabs bajo Apache 2.0) y el módulo `tensix_bfp`.

La información proporcionada no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, tipo de atención, mecanismos MoE, etc.), ni los datos de entrenamiento originales (tokens, composición del dataset, uso de RLHF/DPO). Tampoco se documentan innovaciones técnicas propias más allá de la cuantización BFP4 y el empaquetado para Tensix. La métrica de fidelidad publicada es una KL media de 0,09391 frente a BF16, evaluada sobre 16.216 posiciones de inglés y coreano, con un umbral de aceptación de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Razonamiento y generación de código heredados del modelo base Granite 4.2 de IBM (capacidades específicas no detalladas en la información proporcionada).
- Soporte de plantilla de chat (la evaluación KL incluye posiciones con plantilla de chat).
- Inferencia sobre NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante `tt-metal`/`ttnn` y el servidor oTensix.
- Conversión a cuadrícula BF16 para su uso en Transformers mediante la herramienta `tensix_bfp.packed unpack`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Inferencia en NPU Tensix de bajo consumo: despliegue del modelo en Wormhole o Blackhole mediante oTensix (`granite4.2:30b`) para servir generación de texto en entornos donde no hay GPU disponible o se prioriza eficiencia energética.
- Servicio multilingüe en producción: el soporte de 12 idiomas permite atender consultas en español, alemán, francés, árabe, coreano, etc., desde un único checkpoint cuantizado de 17,7 GB.
- Evaluación de cuantización BFP4: uso del modelo como referencia para medir el impacto de `bfloat4_b` frente a BF16 y Q4_K_M en tareas de generación, gracias a la métrica KL publicada y a las herramientas de verificación (`verify_grid.py`).
- Investigación en aceleradores no-GPU: banco de pruebas para estudiar el rendimiento de modelos de 30B sobre Tensix y comparar con despliegues en GPU.
- Generación de texto en entornos con memoria limitada: el tamaño empaquetado de 17,7 GB facilita el despliegue en nodos con presupuesto de memoria reducido frente a una versión BF16 completa.
- Integración en pipelines de Transformers tras desempaquetado: el comando `tensix_bfp.packed unpack` permite reconstruir una cuadrícula BF16 y cargar el modelo con la librería `transformers` para tareas de evaluación o fine-tuning ligero.
- Prototipado de asistentes conversacionales multilingües: la evaluación con plantilla de chat sugiere uso en diálogo, aunque no se documentan capacidades de tool calling ni de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la KL media frente a BF16:

| Metrica | Valor |
|---|---|
| KL media vs BF16 (16.216 posiciones, inglés y coreano) | 0,09391 |
| Umbral de aceptación | 1,5 × referencia Q4_K_M |
| Tamano empaquetado | 17,658 GB |

No hay resultados publicados en Blackhole (TT-QuietBox 2) según la model card.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio empaquetado ocupa 17,7 GB; el despliegue requiere al menos esa cantidad de memoria en la NPU Tensix o en el host para cargar los pesos. La versión desempaquetada a BF16 ocuparía considerablemente más (no se proporciona cifra exacta).
- GPU recomendadas: no aplica; el modelo está optimizado para NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se documenta soporte para GPU NVIDIA/AMD.
- ¿Cabe en GPU consumer? No disponible; el formato `bfp4-packed/` está pensado para Tensix, no para GPU. Tras desempaquetar a BF16, el tamaño sería propio de un modelo de 30B y no cabría en GPU consumer típicas.
- Opciones de despliegue: oTensix (servidor que expone el modelo como `granite4.2:30b` en Blackhole), stack `tt-metal`/`ttnn`, y `transformers` tras desempaquetado con `tensix_bfp.packed unpack`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tensix-BFP4 | 30B (base) | No disponible | BFP4 (`bfloat4_b`) + BF16 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| ibm-granite/granite-4.2-30b | 30B | No disponible | BF16 (original) | Apache 2.0 | GPU/CPU genéricos |
| Referencia Q4_K_M (mencionada en la model card) | 30B (base) | No disponible | Q4_K_M | No disponible | GPU/CPU genéricos |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la documentación; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible frente a BF16 (KL media de 0,09391); puede afectar a tareas sensibles a precisión numérica.
- No hay resultados publicados en Blackhole (TT-QuietBox 2); el rendimiento en esa plataforma no está verificado.
- El formato `bfp4-packed/` es específico de Tensix y no es directamente cargable en Transformers sin desempaquetar a BF16.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- El recuento de parámetros de 30B proviene del nombre del modelo base y no está verificado en la ficha; no debe inferirse VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repo)
