# oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF

## Resumen
Este repositorio contiene builds GGUF de un modelo borrador (*draft model*) para decodificación especulativa sobre Qwen3.8-27B. El modelo original es `RedHatAI/Qwen3.8-27B-speculator.dflash2`, y `oneiron-dev` lo empaqueta en formato GGUF compatible con `llama.cpp` upstream bajo licencia Apache 2.0. La innovación principal es el uso de atención de ventana deslizante acotada a 2048 tokens y una cabeza de borrador con vocabulario reducido (`d2t`) de 98.304 tokens, lo que permite acelerar la inferencia del modelo objetivo sin cambiar la distribución de salida.

En concreto, la variante v2 (cuerpo `Q4_0-mix` con cabeza `d2t` de 98K en `Q4_0`) alcanza 156,80 tok/s en un RTX 4090 sobre 80 prompts de MT-Bench, lo que supone 3,101x respecto a la decodificación plana de Qwen3.8-27B `UD-Q4_K_M` y 1,029x respecto a la variante v1 de vocabulario completo. El pico de VRAM medido es de 19.126 MiB, unos 510 MiB más que la variante `Q4_K_M` de vocabulario completo.

Con 1.976.834.560 parámetros en el borrador y un tamaño de repositorio de 6,0 GB, es una pieza de infraestructura de inferencia más que un modelo conversacional autónomo: se carga junto al modelo objetivo mediante `-md` y `--spec-type draft-dflash2` en `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa (dflash2) con atencion de ventana deslizante acotada a 2048 tokens |
| Parametros totales | 1.976.834.560 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (ventana deslizante del borrador); el contexto efectivo lo fija el modelo objetivo |
| Tipos de cuantizacion | Q4_0-mix (cuerpo con proyecciones selectoras y de convolucion causal en Q8_0), Q4_K_M (variante de vocabulario completo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El borrador es un modelo especulador de tipo dflash2 con atención de ventana deslizante limitada a 2048 tokens, pensado para proponer varios tokens por paso que el modelo objetivo verifica en una sola pasada. La variante v2 combina un cuerpo `Q4_0-mix` —con el selector y las proyecciones de convolución causal en `Q8_0`— y una cabeza de borrador `d2t` de 98.304 tokens cuantizada en `Q4_0`. Esta cabeza reducida solo propone tokens dentro de su tabla; los tokens raros fuera de ella se delegan a la verificación del objetivo, de modo que la distribución final de salida permanece exacta.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es precisamente el recorte de vocabulario de la cabeza de borrador (`d2t-98K`) combinado con la ventana deslizante de 2048 tokens, que mejora la tasa de aceptación en categorías como extracción (4,134x) y matemáticas (4,045x) frente a la decodificación plana.

## Capacidades
- Generación de texto como borrador especulativo para Qwen3.8-27B; no está pensado para usarse de forma autónoma.
- Decodificación especulativa multi-token con verificación exacta por parte del modelo objetivo.
- Compatible con muestreo greedy y no greedy (se soporta `--spec-draft-sampling probabilistic` y `greedy`).
- Integración directa con `llama-server` de `llama.cpp` upstream mediante `-md` y `--spec-type draft-dflash2`, sin parches del motor ni cambios en el cliente.
- Compatible con endpoints conversacionales (`endpoints_compatible`, `conversational` en los tags del Hub).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento propias del borrador; estas dependen del modelo objetivo Qwen3.8-27B.

## Casos de uso
- Servicio de chat interactivo de baja latencia: cargando el borrador junto a `Qwen3.8-27B-UD-Q4_K_M.gguf` con `--spec-type draft-dflash2`, se pasa de 50,56 a 156,80 tok/s en un RTX 4090, lo que mejora la experiencia de usuario en conversaciones multi-turno con `-c 4096` y `-np 1`.
- Extracción estructurada de datos: es la categoría con mayor aceleración medida (4,134x, longitud de aceptación 5,78), adecuada para pipelines que convierten texto libre en JSON o campos tabulares.
- Generación de código asistida: con 3,506x de aceleración en la categoría `coding`, es útil en asistentes de autocompletado o revisión de código donde la latencia por token es crítica.
- Resolución de problemas matemáticos y razonamiento paso a paso: 4,045x en `math` y 3,323x en `reasoning`, con longitudes de aceptación de 5,63 y 4,61 respectivamente.
- Despliegue en una única GPU de consumo: el pico de 19.126 MiB cabe en un RTX 4090 de 24 GB junto al objetivo cuantizado, sin necesidad de infraestructura de datacenter.
- Evaluación comparativa de motores de inferencia: sirve como banco de pruebas reproducible para medir el impacto de la decodificación especulativa con `llama.cpp` y distintos tipos de cuantización.
- Servicios con muestreo no greedy: con `T=1.0`, `top_p=0.95`, `top_k=20` y muestreo probabilístico del borrador se obtienen 144,98 tok/s (2,864x), útil en casos donde no se puede usar decodificación greedy.

## Benchmarks y rendimiento

Mediciones sobre `question.jsonl` (80 prompts de MT-Bench, 8 categorías balanceadas, decodificación greedy, usuario único, `--spec-draft-n-max 7`, caché KV `q8_0`, RTX 4090, `llama.cpp` upstream):

| Arm | Weighted tok/s | vs Plain | vs v1 Q4_K_M | Live acc. len | ms/step | Peak VRAM (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 50,56 | baseline | — | — | 19,78 | — |
| Full-vocab Q4_K_M (v1) | 152,39 | 3,014x | baseline | 4,32 | 28,37 | 18.616 |
| Q4_0-mix + d2t-64K Q4_0 head | 153,12 | 3,028x | 1,005x | 4,19 | 27,35 | 18.972 |
| Q4_0-mix + d2t-98K Q4_0 head (v2) | 156,80 | 3,101x | 1,029x | 4,30 | 27,40 | 19.126 |

Desglose por categoría de la variante v2:

| Categoria | vs Plain | Live acc. len | ms/step |
|---|---:|---:|---:|
| coding | 3,506x | 4,87 | 27,45 |
| extraction | 4,134x | 5,78 | 27,67 |
| humanities | 2,490x | 3,44 | 27,29 |
| math | 4,045x | 5,63 | 27,51 |
| reasoning | 3,323x | 4,61 | 27,44 |
| roleplay | 2,533x | 3,50 | 27,30 |
| stem | 3,077x | 4,26 | 27,37 |
| writing | 2,609x | 3,61 | 27,33 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=20`, 16 prompts): objetivo plano 50,62 tok/s; borrador probabilístico 144,98 tok/s (2,864x, aceptación 3,97); borrador greedy 141,01 tok/s (2,786x, aceptación 3,85).

## Requisitos de hardware
- VRAM estimada: 19.126 MiB de pico para la variante v2 (`Q4_0-mix` + `d2t-98K` `Q4_0`) y 18.616 MiB para la variante `Q4_K_M` de vocabulario completo, en ambos casos junto al objetivo `Qwen3.8-27B-UD-Q4_K_M.gguf`.
- GPU recomendada: RTX 4090 (24 GB) es la plataforma de referencia medida; no se han publicado mediciones en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 con `-ngl 99 -ngld 99` y caché KV `q8_0`. No hay datos para GPU de 16 GB o menos.
- Opciones de despliegue: `llama.cpp` upstream con `llama-server` (requiere soporte de `--spec-type draft-dflash2`). No se mencionan vLLM, Ollama ni TGI.
- Throughput y latencia: 156,80 tok/s y 27,40 ms por paso en la variante v2 sobre RTX 4090; 50,56 tok/s y 19,78 ms por paso en decodificación plana.
- Tamaño de los ficheros: 1.504.736.160 bytes (`Q4_0-mix` + `d2t-98K`) y 1.172.501.312 bytes (`Q4_K_M`).

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-RedHatAI-GGUF v2 (este) | Borrador especulativo GGUF | 1.976.834.560 | 2048 (ventana deslizante) | 156,80 tok/s (3,101x vs plano en RTX 4090) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.8-27B-DFlash2-RedHatAI-GGUF v1 (`Q4_K_M`) | Borrador especulativo GGUF | no disponible | 2048 | 152,39 tok/s (3,014x) | Apache 2.0 | Hugging Face, GGUF |
| RedHatAI/Qwen3.8-27B-speculator.dflash2 | Borrador especulativo original | no disponible | 2048 | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (objetivo, `UD-Q4_K_M`) | Modelo objetivo | no disponible | no disponible | 50,56 tok/s en decodificación plana | no disponible | Hugging Face |

## Limitaciones y advertencias
- Cabeza `d2t` de vocabulario reducido: el borrador solo propone tokens de su tabla de 98.304; los tokens raros fuera de ella se delegan a la verificación del objetivo, lo que puede reducir la aceleración en dominios con vocabulario poco frecuente.
- Compromiso de memoria: la cabeza `Q4_0` embebida añade unos 510 MiB de VRAM frente a la variante `Q4_K_M` compartida con el objetivo (19.126 frente a 18.616 MiB); si la VRAM es ajustada, debe elegirse el fichero `Q4_K_M`.
- Concurrencia alta: la model card advierte de que, bajo batching paralelo intenso, la decodificación plana por lotes es más rápida; las mediciones son de usuario único (`-np 1`).
- Dependencia de versión: requiere una versión de `llama.cpp` que soporte `--spec-type draft-dflash2`; no funciona en motores sin ese soporte.
- Idioma: el borrador está etiquetado únicamente en inglés; el comportamiento multilingüe depende del modelo objetivo.
- No es un modelo autónomo: no debe usarse sin el modelo objetivo Qwen3.8-27B, y no se han publicado datos de sesgos ni de tasas de alucinación propios.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen3.8-27B, no detallada en la información disponible.
- No hay resultados de benchmarks en tareas de calidad (MMLU, HumanEval, GSM8K); las cifras publicadas son exclusivamente de rendimiento de inferencia.

## Enlaces
- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-RedHatAI-GGUF
- Modelo borrador original: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- Modelo objetivo (GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
