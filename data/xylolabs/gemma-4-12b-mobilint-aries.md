# Xylolabs/gemma-4-12B-Mobilint-ARIES

## Resumen
`gemma-4-12B-Mobilint-ARIES` es un paquete de pesos cuantizados del modelo base `google/gemma-4-12B`, preparado por Xylolabs mediante el formato propietario `.mxqpack` para ejecutarse en aceleradores NPU Mobilint ARIES (MLA100). El modelo subyacente es un decoder de texto de 12.000 millones de parámetros, aquí empaquetado en dos precisiones: W8A16 y W4A16.

El objetivo es doble: por un lado, ofrecer una ruta de despliegue optimizada para hardware NPU; por otro, demostrar que la cuantización mantiene la calidad (MMLU 72.4 % en W8 y 70.5 % en W4, frente al 72.4 % del BF16 en la misma porción de 1.000 preguntas zero-shot). Es relevante en el contexto de 2026 porque los NPUs están entrando en estaciones de trabajo y portátiles, y este paquete permite correr un modelo de 12B en un MLA100 con un consumo en torno a los 25 W.

El paquete se distribuye bajo Apache 2.0, es una derivación comunitaria no oficial de Mobilint, y se limita a decodificación de texto (no incluye la cabecera multimodal del base, si la hubiera).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de google/gemma-4-12B) |
| Parametros totales | 12B (según nomenclatura del base model) |
| Parametros activos | No disponible (no MoE según los datos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (Global8) y W4A16 mixed (Global8); formatos `.mxqpack` |
| Idiomas soportados | en, ko, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | `.mxqpack` (formato propietario Mobilint ARIES, para NPU MLA100) |
| Tamano del repo | 23.5 GB (incluye ambos bundles y metadatos) |
| Tamano de cada bundle | 13.07 GB (W8A16) / 10.48 GB (W4A16 mixed) |
| Compilador / runtime | `aries-open-compiler` v0.1.0, `aries-open-runtime` v0.1.5+ , `aries-open-driver` v0.1.0 |
| Hardware objetivo | NPU Mobilint ARIES MLA100 (PCIe 4.0 x8, firmware 1.2.8) |

## Arquitectura y entrenamiento
Este paquete no entrena ningún modelo nuevo: cuantiza `google/gemma-4-12B` (commit `1a2c772939`) y lo empaqueta para el NPU MLA100 mediante la cadena de herramientas de Xylolabs `aries-open-compiler`. La cuantización se aplica en dos configuraciones "Global8", con activaciones en 16 bits y pesos en 8 o 4 bits (la versión W4 utiliza pesos mixtos en 8 bits para aproximar globalmente). El modelo subyacente mantiene la arquitectura transformer decoder original de Gemma 4 de 12B, sin que la model card documente detalles adicionales sobre datos de entrenamiento, RLHF, DPO o innovaciones como decodificación especulativa.

La principal aportación técnica del repositorio es el empaquetado `.mxqpack` y los benchmarks de paridad: se reportan KL de salida frente a FP32 (0.0020 en WikiText-2 para W8 y 0.0521 para W4), y top-1 de coincidencia (98.8 % / 94.9 %). El seudo-prefill utiliza batching con `M=128` en un core `Global8` de 8 núcleos.

## Capacidades
- Generación de texto en inglés, coreano y otros idiomas multilingües (heredada del base).
- Decodificación autoregresiva con ventana de contexto definida por el modelo base (no especificada aquí).
- Razonamiento y respuesta a preguntas de tipo MMLU (se reporta 70.5–72.4 % en subconjunto zero-shot de 1.000 preguntas).
- Generación en formato chat: el bundle reporta métricas de KL sobre "Chat" (98.4 % top-1 en W8 y 88.3 % en W4), por lo que el base soporta un formato conversacional, aunque la plantilla exacta no se detalla.
- Inferencia local en NPU MLA100 vía `aries-rt` (comando `pack-llm`).
- No se documenta tool calling, function calling, uso de agentes, visión, audio ni etiquetas think en la información proporcionada.

## Casos de uso
- Asistente de chat local en estaciones con NPU MLA100: el bundle W8A16 mantiene 98.4 % de coincidencia top-1 en tareas de chat, apto para asistentes personales que no quieran salir de la estación.
- Generación de código en IDE para equipos con NPU dedicada: el modelo hereda el rendimiento de Gemma 4 12B y se puede invocar mediante `aries-rt pack-llm` con prompts de código, sacrificando algo de precisión en W4 (88.3 % de coincidencia) por ganar velocidad (6.13 tok/s frente a 4.89).
- Procesamiento de textos en coreano: es uno de los idiomas incluidos explícitamente; útil para resumen, extracción o traducción en mercados KR con hardware NPU.
- Prototipado de aplicaciones de IA en borde con presupuesto energético ajustado: 25 W de consumo y 4.08–5.16 J/token permiten integrar el modelo en dispositivos o sistemas embebidos con NPU.
- Evaluación comparativa de cuantización W8 vs W4: el repositorio incluye scripts y valores de KL/top-1, útil para decidir el compromiso calidad/latencia antes de producción.
- Investigación sobre formatos `.mxqpack` y compiladores para NPU: el paquete viene acompañado de `aries-open-compiler` y `aries-open-runtime`, que permiten reproducir y extender el pipeline a otros modelos.

## Benchmarks y rendimiento
La model card incluye resultados medidos en vivo sobre MLA100 (PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, 8-core Global8, prefill con batching M=128, decodificación greedy):

| Metrica | W8A16 Global8 | W4A16 mixed Global8 |
|---|---|---|
| Tamano del archivo | 13.07 GB | 10.48 GB |
| DRAM NPU | 11.18 GiB | 8.77 GiB |
| WikiText-2 KL vs FP32 (256 tokens) | 0.0020 | 0.0521 |
| Top-1 WikiText-2 | 98.8 % | 94.9 % |
| Chat KL vs FP32 | 0.0019 | 0.0831 |
| Top-1 Chat | 98.4 % | 88.3 % |
| MMLU (subconjunto 1.000 zero-shot) | 72.4 % | 70.5 % |
| Throughput | 4.89 tok/s | 6.13 tok/s |
| TTFT @ 512 tokens | 4.74 s | 4.58 s |
| Consumo | 25.2 W | 25.0 W |
| Energia por token | 5.16 J/tok | 4.08 J/tok |
| Referencia BF16 (MMLU) | 72.4 % | — |

## Requisitos de hardware
- Hardware objetivo exclusivo: NPU Mobilint ARIES MLA100 (PCIe 4.0 x8, firmware 1.2.8). No es ejecutable directamente en GPUs convencionales porque el formato `.mxqpack` es propietario.
- DRAM en la NPU: 11.18 GiB (W8A16) o 8.77 GiB (W4A16 mixed).
- Sistema de referencia usado para las cifras: CPU Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- GPU recomendadas: no aplica; alternativas con los pesos originales de `google/gemma-4-12B` en BF16 requerirían un entorno con memoria suficiente para 12B parámetros (no documentado aquí).
- Despliegue: cadena `aries-open-compiler` v0.1.0, `aries-open-runtime` v0.1.5+ y `aries-open-driver` v0.1.0; comando `aries-rt pack-llm`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 4.89 tok/s (W8) y 6.13 tok/s (W4), con TTFT ≈ 4.6–4.7 s para 512 tokens de prefill.

## Comparativa con modelos similares
| Modelo | Parametros | Formato | Hardware | MMLU (subconj. 1.000) | Licencia |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-Mobilint-ARIES` (W8) | 12B | `.mxqpack` W8A16 | NPU MLA100 | 72.4 % | Apache 2.0 |
| `Xylolabs/gemma-4-12B-Mobilint-ARIES` (W4) | 12B | `.mxqpack` W4A16 mixed | NPU MLA100 | 70.5 % | Apache 2.0 |
| `google/gemma-4-12B` (BF16) | 12B | safetensors (no confirmado) | GPU/CPU | 72.4 % (referencia) | Apache 2.0 (según el paquete derivado) |

No se dispone de otros modelos comparables (por ejemplo, compilaciones para otros NPUs) en la información proporcionada; indicar "no disponible" para el resto de categorías.

## Limitaciones y advertencias
- Paquete atado a un único acelerador (Mobilint ARIES MLA100) y a versiones concretas de `aries-open-compiler`/`aries-open-runtime`/`aries-open-driver`; no es portable a GPU ni CPU sin recompilar.
- El formato `.mxqpack` es propietario; el código de inferencia no es estándar y depende del soporte del fabricante.
- La cuantización W4 degrada la calidad (top-1 chat 88.3 % frente a 98.4 % en W8); no recomendable para tareas sensibles a la precisión.
- El repositorio corresponde a un modelo base (text decoder only) según la model card; puede no comportarse como un modelo instruct afinado, aunque la card cita métricas en modo chat.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint; "Mobilint" y "ARIES" son marca del fabricante.
- Sesgos: no se documentan sesgos específicos en la información disponible; hereda los del modelo original `google/gemma-4-12B`.
- Riesgo de alucinación: inherente a un modelo generativo de 12B; no hay datos de tasas medidas.
- Idiomas: inglés y coreano soportados explícitamente; el resto del multilingüe no está detallado.
- Licencia Apache 2.0, pero conviene refrendar el término del modelo base `google/gemma-4-12B` antes de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de compilador/cuantización (Tensix BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos adicionales referenciados: `BENCHMARKS.md` y `MANIFEST` dentro del propio repositorio de Hugging Face.
