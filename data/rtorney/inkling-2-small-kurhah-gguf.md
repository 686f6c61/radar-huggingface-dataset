# RTorney/Inkling-2-Small-Kurhah-GGUF

## Resumen

Inkling-2-Small-Kurhah-GGUF es una colección de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Small`, un transformer de tipo mezcla de expertos (MoE) con 594 mil millones de parámetros totales, 384 expertos y 48 capas, desarrollado por Thinking Machines. Esta release, publicada por RTorney bajo el nombre de técnica de cuantización "Kurhah", tiene como objetivo hacer viable la inferencia de un modelo de escala frontier íntegramente en VRAM de GPUs de consumo, concretamente en una o dos RTX 3090, sin recurrir a offloading a RAM o SSD.

La propuesta técnica se apoya en la poda selectiva de expertos por fichero (64 de 384 expertos en la variante de 24 GB, 120 de 384 en la de 48 GB) combinada con cuantización de pesos, junto con un proyector de visión en BF16 y un cabezal de decodificación especulativa denominado DSpark. El repositorio incluye además una variante "Pro" sin poda (384/384 expertos) en construcción, de aproximadamente 147,4 GiB.

El modelo resulta relevante porque demuestra una vía práctica para ejecutar arquitecturas MoE masivas en hardware asequible, con métricas de fidelidad publicadas frente al modelo profesor (PPL de referencia 4,7218) y benchmarks de velocidad medidos en condiciones reales con un límite de potencia de 280 W. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 48 capas, 384 expertos |
| Parámetros totales | 104.428.535.808 (según safetensors del modelo base); la model card indica 594B para el modelo base completo |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens en los ejemplos de despliegue (valor máximo no especificado) |
| Tipos de cuantización | GGUF Kurhah con poda de expertos: 24G-64E-PV, 48G-120E-PV, Pro-384E-PV; cabezal DSpark en Q8_0 y BF16; proyector de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas y 384 expertos, del que esta release redistribuye los pesos en formato GGUF. La técnica Kurhah combina poda de expertos (retención de 64 o 120 de los 384 por fichero) con cuantización, y se complementa con un proyector multimodal `mmproj` en BF16 para visión y un cabezal de borrador especulativo DSpark disponible en Q8_0 (1,76 GiB) y BF16 (3,30 GiB). Los pesos se cuantizan directamente desde los pesos oficiales del modelo base y se validan contra el profesor sobre un benchmark ciego de 100 fragmentos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada. La innovación destacable de esta release es la combinación de poda selectiva de expertos con decodificación especulativa DSpark para mantener un modelo de escala frontier dentro de 24 o 48 GB de VRAM.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento y matemáticas (los benchmarks de velocidad incluyen pruebas de Math y Python).
- Generación de código (pruebas de Python en los benchmarks de decodificación).
- Visión: soporte multimodal mediante el proyector `mmproj-Inkling-2-Small-bf16.gguf`.
- Decodificación especulativa mediante el cabezal DSpark, que acelera la generación.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un modelo MoE de gran escala en una única RTX 3090: la variante `24G-64E-PV` (22,51 GiB) cabe al 100% en 24 GB de VRAM y permite ejecutar un modelo de 384 expertos sin offloading, adecuado para prototipado e investigación en estación de trabajo.
- Despliegue de alta fidelidad en dos RTX 3090: la variante `48G-120E-PV` (43,33 GiB) con 120 expertos ofrece mejor fidelidad (KLD 0,6065, Top-1 72,24%) y es apropiada para tareas que requieren mayor calidad manteniendo todo en VRAM.
- Análisis de imágenes con LLM local: la combinación de `48G-120E-PV` con el proyector `mmproj` BF16 permite tareas de visión (descripción de imágenes, preguntas sobre contenido visual) sin depender de servicios en la nube.
- Generación de código asistida en local: los benchmarks de decodificación incluyen pruebas de Python con velocidades de 65–78 tok/s, lo que hace viable un asistente de código en estación de trabajo con privacidad total.
- Razonamiento matemático y resolución de problemas: las pruebas de Math alcanzan 61,53–75,51 tok/s con DSpark, adecuado para pipelines de verificación y cálculo simbólico asistido.
- Servicio conversacional con `llama-server`: el modelo expone una API compatible con endpoints (`endpoints_compatible`), lo que permite montar un servidor local para aplicaciones conversacionales multi-turno con contexto de 4096 tokens.
- Investigación sobre cuantización y poda de MoE: las métricas de fidelidad publicadas (KLD, Top-1, Top-5, PPL) permiten estudiar el impacto de la poda de expertos frente al modelo profesor.

## Benchmarks y rendimiento

Fidelidad frente al modelo profesor (benchmark ciego de 100 fragmentos, PPL del profesor 4,7218):

| Fichero | Tamaño | Expertos | KLD | Top-1 | Top-5 | PPL |
|---|---:|---:|---:|---:|---:|---:|
| `24G-64E-PV` | 22,51 GiB | 64/384 | 0,9328 | 64,48% | 87,38% | 11,28 |
| `48G-120E-PV` | 43,33 GiB | 120/384 | 0,6065 | 72,24% | 92,29% | 8,24 |
| `Pro-384E-PV` | ~147,4 GiB | 384/384 | en curso | en curso | en curso | en curso |

Velocidad verificada en RTX 3090 (límite de 280 W, CUDA 13.2, 100% VRAM):

| Configuración | Prefill (pp512) | Decode (tg) | VRAM usada |
|---|---:|---:|---:|
| `24G-64E-PV` en 1× RTX 3090 | 679,15 tok/s | 57,67 tok/s | 23,8/24,6 GiB |
| `24G-64E-PV` en 2× RTX 3090 | 888,88 tok/s | 60,18 tok/s | 24,5/49,2 GiB |
| `24G-64E-PV` + DSpark Q8_0 en 2× RTX 3090 | 118–142 tok/s | 61,5–99,81 tok/s | 29,2/49,2 GiB |
| `48G-120E-PV` en 2× RTX 3090 | 482,36 tok/s | 53,92 tok/s | 44,6/49,2 GiB |
| `48G-120E-PV` + Vision + DSpark Q8_0 | 98–119 tok/s | 65,4–77,82 tok/s | 47,6/49,2 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,51 GiB para `24G-64E-PV`; 43,33 GiB para `48G-120E-PV`; aproximadamente 147,4 GiB para `Pro-384E-PV`.
- GPU recomendadas: 1× RTX 3090 o RTX 4090 (24 GB) para la variante de 24 GB; 2× RTX 3090 (48 GB) para la variante de 48 GB; la variante Pro requiere 48 GB de VRAM más 128 GB de RAM o 192 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 para la variante de 24 GB.
- Opciones de despliegue: `llama-server` (llama.cpp) con soporte de `mmproj` y decodificación especulativa; los ejemplos usan `-ngl 99`, `-fa on`, caché KV `q4_0` o `q8_0`.
- Latencia y throughput: prefill de 679,15 tok/s y decodificación de 57,67 tok/s en 1× RTX 3090 con `24G-64E-PV`; con DSpark en 2× RTX 3090 se alcanzan 99,81 tok/s en tareas de conteo, 78,04 tok/s en Python y 61,53 tok/s en matemáticas.
- Nota: los benchmarks se midieron con límite de potencia de 280 W (TDP estándar de la RTX 3090: 350 W) y temperaturas de 45–52 °C.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Small Kurhah GGUF | 104,4B (según safetensors); 594B en model card | 4096 en ejemplos | Apache 2.0 | GGUF |
| Modelo base `thinkingmachines/Inkling-2-Small` | 594B (model card) | no disponible | no disponible | safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La poda de expertos reduce la fidelidad: la variante de 64 expertos tiene PPL 11,28 frente a 4,7218 del profesor, y KLD 0,9328; la de 120 expertos mejora a PPL 8,24 y KLD 0,6065, pero sigue por encima del profesor.
- La variante `Pro-384E-PV` está en construcción y sus métricas de fidelidad no están disponibles.
- El contexto usado en los ejemplos es de 4096 tokens; no se especifica la longitud máxima real del modelo.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Small` antes de producción.
- El rendimiento medido corresponde a RTX 3090 con límite de 280 W; en otras GPUs o configuraciones los valores pueden diferir.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es todavía escasa.

## Enlaces

- Hugging Face: https://huggingface.co/RTorney/Inkling-2-Small-Kurhah-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
