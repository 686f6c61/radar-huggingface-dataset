# Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix

## Resumen

TML-d24-varloop-research-Tenstorrent-Tensix es una exportación cuantizada del modelo base `thinkingmachines/TML-d24-varloop-research` (revisión `657b53ba5da7baefe9ff15dca5cd25f5bd3dbaa2`, sin el drafter MTP) preparada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con una arquitectura denominada `inkling2-loop` en las etiquetas del repositorio, orientado a generación de texto en inglés.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de una cuantización de precisión mixta en formato block-floating-point (BFP) específicamente empaquetada para NPUs de Tenstorrent, un hardware alternativo a las GPU de NVIDIA. El repositorio ocupa 52,2 GB en total, pero la carpeta `bfp4/` empaquetada pesa 20,041 GB, lo que reduce considerablemente el espacio necesario frente a los pesos en punto flotante completo.

La cuantización emplea `bfloat4_b` para las proyecciones gate/up de los expertos enrutados y `bfloat8_b` para las proyecciones down de los expertos, las proyecciones de atención y el LM head, manteniendo embeddings, normalizaciones, convoluciones y pesos del router en `bf16`, y los sesgos del router y las consultas de bucle en `fp32`. La licencia es Apache 2.0 y el proyecto se declara independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), variante `inkling2-loop` según etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (expertos enrutados gate/up), `bfloat8_b` (expertos enrutados down, proyecciones de atención, LM head), `bf16` (embeddings, norms, convoluciones, pesos del router), `fp32` (sesgos del router, consultas de bucle) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`top.safetensors`, `layers-00.safetensors` a `layers-23.safetensors`), con índices en `export.json`; valores almacenados como `bf16` sobre la rejilla BFP objetivo de Tensix |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 24 capas, inferido a partir de la nomenclatura de los ficheros de pesos (`layers-00` a `layers-23`). La etiqueta `inkling2-loop` sugiere un mecanismo de ejecución en bucle (loop) con consultas específicas almacenadas en `fp32`, y la model card menciona explícitamente "3 loop passes" en la evaluación KL, lo que confirma que el modelo ejecuta tres pasadas de bucle durante la inferencia. El modelo base original incluía un drafter MTP (multi-token prediction) que ha sido excluido de esta exportación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta exportación no los detalla y el repositorio base no ha sido consultado en la información proporcionada. La innovación técnica destacable de esta ficha es la cuantización en block-floating-point para Tensix: cada tensor se almacena como valores `bf16` proyectados sobre la rejilla BFP del bloque objetivo (`bfloat4_b` o `bfloat8_b`), lo que permite ejecutar el modelo en NPUs de Tenstorrent con pérdida de calidad medida mediante divergencia KL frente a la referencia F32 descomprimida.

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation`.
- Razonamiento multi-paso mediante el mecanismo de bucle (`inkling2-loop`) con tres pasadas de ejecución.
- Ejecución de Mixture-of-Experts con enrutamiento por token (pesos del router en `bf16`, sesgos en `fp32`).
- Cuantización de precisión mixta optimizada para NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tt-metal` y `ttnn`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent Wormhole: el modelo está empaquetado específicamente para ejecutarse en aceleradores Tensix mediante `tt-metal`/`ttnn`, lo que permite desplegar generación de texto en hardware alternativo a GPU sin recompilar los pesos.
- Evaluación de cuantización BFP en investigación: los ficheros `bfp4/` y el informe `BENCHMARKS.md` permiten reproducir la evaluación de divergencia KL (WikiText-2, Chat, Held-out) frente a la referencia F32, útil para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en modelos MoE.
- Servicio de generación de texto en inglés con huella de memoria reducida: la carpeta empaquetada de 20,041 GB frente a los 52,2 GB del repositorio completo facilita el despliegue en nodos con memoria limitada.
- Prototipado de arquitecturas MoE con bucle iterativo: el mecanismo `inkling2-loop` de tres pasadas permite experimentar con razonamiento iterativo en un modelo base abierto bajo Apache 2.0.
- Integración en pipelines de investigación reproducibles: la exportación incluye `export.json` con el índice de tensores y su rejilla BFP objetivo, lo que facilita la verificación de la cuantización en entornos de CI.
- Base para destilación o fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, el modelo puede servir como punto de partida para ajuste en tareas en inglés, siempre que se respete la rejilla BFP o se descomprima a `bf16`/`fp32`.

## Benchmarks y rendimiento

La model card proporciona métricas de divergencia KL de la cuantización frente a la referencia F32 descomprimida, evaluadas en el host con 3 pasadas de bucle sobre fragmentos de 512 tokens (posiciones 256-510):

| Suite | KL | Retención |
|---|---|---|
| WikiText-2 | 0,011966 | 95,29 % |
| Chat | 0,033081 | 90,33 % |
| Held-out | 0,009906 | 96,60 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El informe completo de comparativas se encuentra en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: la carpeta `bfp4/` empaquetada ocupa 20,041 GB; el repositorio completo ocupa 52,2 GB. La memoria de inferencia real depende del runtime de Tensix y no está detallada.
- GPU recomendadas: el modelo está orientado a NPUs Tenstorrent Tensix (Wormhole y Blackhole), no a GPU de NVIDIA o AMD. No se proporcionan requisitos para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato BFP de Tensix no es directamente ejecutable en GPU sin conversión.
- Opciones de despliegue: descarga mediante `hf download` con el patrón `bfp4/*`, variable de entorno `WEIGHTS_DIR` apuntando a la carpeta `bfp4/`, y ejecución a través del stack `tt-metal`/`ttnn` de Tenstorrent. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix | no disponible (24 capas MoE) | no disponible | KL WikiText-2 0,011966; Chat 0,033081; Held-out 0,009906 | Apache 2.0 | Hugging Face, formato Tensix BFP |
| thinkingmachines/TML-d24-varloop-research | no disponible | no disponible | Referencia F32 del anterior | no disponible en la información | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros MoE cuantizados para NPUs o modelos de tamaño similar), por lo que la comparativa se limita al modelo base del que deriva esta exportación.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la etiqueta `language: en`; no hay evidencia de capacidades multilingües.
- La cuantización introduce pérdida de calidad medible: la retención de KL en el conjunto Chat cae al 90,33 %, frente al 95,29 % en WikiText-2 y el 96,60 % en Held-out, lo que indica mayor degradación en dominios conversacionales.
- El formato de pesos es específico de Tenstorrent Tensix (`bfloat4_b`/`bfloat8_b` sobre rejilla BFP); no es portable a GPU sin de-cuantización previa.
- El modelo base incluía un drafter MTP que ha sido excluido de esta exportación, por lo que no se dispone de decodificación especulativa asociada.
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo base de generación de texto sin datos de alineación publicados, debe asumirse riesgo estándar.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto se declara independiente y no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), solo métricas de fidelidad de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe de benchmarks: https://huggingface.co/Xylolabs/TML-d24-varloop-research-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Resultado de búsqueda web (no relacionado con el modelo): https://openai.com/
