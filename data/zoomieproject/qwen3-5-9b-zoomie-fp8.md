# ZoomieProject/Qwen3.5-9B-Zoomie-FP8

## Resumen

Qwen3.5-9B-Zoomie-FP8 es un empaquetado de pesos (weight pack) del modelo Qwen3.5-9B de Alibaba Qwen, cuantizado a FP8 y publicado por ZoomieProject. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del checkpoint original en BF16 (commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) a un formato propietario denominado `model.zoomie`, que solo puede cargarse con un binario de servicio construido específicamente por la herramienta Zoomie. El paquete ocupa 10,70 GiB y está pensado para servir el modelo con una huella de memoria reducida en GPUs concretas.

El modelo base Qwen3.5-9B es un transformer de 9.000 millones de parámetros con torre de visión (capacidad multimodal imagen-texto) y capas MTP (multi-token prediction), aunque estas últimas no se incluyen en el pack. La cuantización aplica FP8 a las capas lineales de MLP y atención, al lm_head y a la caché KV, mientras que la torre de visión y el resto de capas lineales permanecen en BF16. La licencia es Apache-2.0, heredada del modelo original.

Su relevancia es acotada pero clara: permite desplegar un modelo multimodal de 9B en GPUs de 24 GB o menos con una degradación numérica mínima respecto al original BF16 (top-1 del 99,26% en texto y 99,14% en imagen según la comprobación del autor). La contrapartida es la dependencia total del runtime Zoomie, que no es compatible con vLLM, llama.cpp ni otros motores estándar, y que debe compilarse para una familia de GPU concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de visión y capas MTP; el pack conserva la torre de visión y descarta las capas MTP |
| Parámetros totales | 9.000 millones (heredados de Qwen/Qwen3.5-9B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (weights y activaciones en MLP, q/k/v/o y lm_head; embedding FP8 por fila; KV cache FP8 con escalas estáticas calibradas); BF16 en torre de visión y demás capas lineales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.zoomie` (pack propietario, 10,70 GiB, SHA-256 `b669c0d1354a9c7eca011569c29277e4aa6cf2e6270803ee627247d3728f901b`); el repo incluye safetensors y `compressed-tensors` como dependencias de construcción |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer denso de 9B parámetros con capacidad multimodal (torre de visión) y capas de predicción multi-token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original dentro de la información proporcionada. El pack no introduce entrenamiento adicional: es una conversión de pesos.

La innovación técnica del pack reside en el esquema de cuantización definido en `recipe.toml` (`tools/publish/recipes/qwen3_5/fp8`), aplicado con llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2 y accelerate 1.16.0. Las capas MLP, atención (q/k/v/o) y lm_head usan pesos FP8 con una escala por canal de salida y activaciones FP8 con escala dinámica por token; el embedding usa FP8 con una escala por fila; la caché KV usa FP8 con escalas estáticas por tensor calibradas. La torre de visión y el resto de capas lineales se mantienen en BF16. El binario de servicio se compila para una familia de GPU concreta (`sm120f` para RTX PRO 6000 Blackwell; `sm90a` para H100 y H200) y no acepta otros packs.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5-9B.
- Procesamiento de imágenes: la torre de visión se conserva en el pack, por lo que mantiene capacidad multimodal imagen-texto.
- Salidas estructuradas: el autor verifica JSON schema, tool call obligatoria y gramáticas de guidance (4 de 4 pruebas superadas en ambas familias de GPU).
- Tool calling / function calling: soportado según las pruebas de salidas estructuradas del model check.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capas MTP: no incluidas en el pack, por lo que no se dispone de decodificación especulativa basada en MTP.

## Casos de uso

- Despliegue de un modelo multimodal de 9B en GPU de 24 GB: el pack necesita unos 14,7 GiB de memoria de GPU (10,70 GiB de pesos más ~4 GiB para contexto CUDA, buffers y caché KV mínima), lo que permite servir imagen y texto en una RTX PRO 6000 Blackwell o en una H100 sin recurrir a múltiples GPUs.
- Inferencia de texto en producción con FP8: al mantener el 99,26% de top-1 respecto al BF16 original en texto, es adecuado para pipelines de generación donde se prioriza el ahorro de memoria sobre la fidelidad absoluta.
- Procesamiento de documentos con imagen: la torre de visión conserva BF16, de modo que tareas de OCR, descripción de figuras o extracción de datos de capturas mantienen una calidad cercana al original (99,14% de top-1 en imagen).
- Integración en pipelines con salidas estructuradas: las pruebas de JSON schema y tool call obligatoria lo hacen apto para agentes que necesitan respuestas parseables y llamadas a funciones verificadas.
- Evaluación comparativa de cuantizaciones: el autor publica informes de FP8 frente a NVFP4 y BF16, lo que permite usar el pack como referencia en estudios de degradación por cuantización.
- Servicio en clústeres H100/H200 existentes: la familia `sm90a` cubre H100 y H200, por lo que puede desplegarse en infraestructura ya instalada sin cambiar de hardware.
- Benchmarking de motores de servicio: al estar validado contra vLLM 0.32.1rc1.dev438+g49d634bd6, sirve para comparar el rendimiento del runtime Zoomie frente a vLLM en las mismas condiciones.

## Benchmarks y rendimiento

Resultados del model check de Zoomie v0.1.0 (2026-12-01, commit `bd1f4e7d`), comparando el pack servido por Zoomie contra vLLM 0.32.1rc1.dev438+g49d634bd6 con los mismos pesos y contra el BF16 original. Top-1 es la fracción de posiciones donde coincide el token más probable; mean KL es la divergencia KL en nats sobre el top 20 del referente más un bucket de cola.

| Familia | GPU | Prompts | Mismos pesos: top-1 | Mismos pesos: KL media | BF16: top-1 | BF16: KL media | Resultado |
|---|---|---|---|---|---|---|---|
| `sm120f` | RTX PRO 6000 Blackwell SE, 188 SMs | texto | 99,18% | 0,0028 | 99,48% | 0,0029 | pass |
| `sm120f` | RTX PRO 6000 Blackwell SE, 188 SMs | imagen | 99,06% | 0,0044 | 98,20% | 0,0056 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | texto | 98,87% | 0,0036 | 99,09% | 0,0037 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | imagen | 98,52% | 0,0051 | 97,97% | 0,0061 | pass |

Brecha de cuantización (vLLM sirviendo este checkpoint frente a vLLM sirviendo el BF16 original):

| Prompts | Top-1 | KL media |
|---|---|---|
| texto | 99,26% | 0,0032 |
| imagen | 99,14% | 0,0043 |

Evaluaciones de tarea (commit `16a059ca`, RTX PRO 6000 Blackwell SE, `sm120f`, 2026-11-30; cada celda lista un valor por ejecución):

| Eval | Métrica | Ítems | vLLM BF16 | Zoomie FP8 | Zoomie NVFP4 |
|---|---|---|---|---|---|
| GSM8K | accuracy | 1319 | 93,25%, 92,95% | 93,48%, 94,24% | 92,57%, 92,12% |
| MRCR | match_ratio | 40 | 85,63%, 85,63% | 85,66% | 85,66% |

Salidas estructuradas (JSON schema, tool call requerida, gramáticas de guidance): `sm120f` 4 de 4 pass; `sm90a` 4 de 4 pass.

## Requisitos de hardware

- VRAM estimada: unos 14,7 GiB de memoria de GPU (10,70 GiB del pack más ~4 GiB para contexto CUDA, buffers de trabajo y caché KV mínima). Es una estimación del autor.
- GPUs soportadas: familia `sm120f` (RTX PRO 6000 Blackwell) y familia `sm90a` (H100, H200). Un binario se compila para una familia y corre en cualquier GPU de ella.
- GPU de consumo: no se documenta soporte para RTX 4090 ni otras GPUs consumer; la lista de familias soportadas no las incluye.
- Motores de despliegue: exclusivamente el runtime Zoomie, construido con `zoomie build` a partir del pack. No es compatible con vLLM, llama.cpp, Ollama ni TGI como motor de servicio; vLLM solo se usa como referente de comparación.
- Requisitos de construcción: host Linux x86_64 con CUDA toolkit, sin necesidad de GPU. El proceso descarga `model.zoomie` y el checkpoint asociado (config, tokenizer, cabeceras de safetensors, `facts.json`; nunca pesos), verifica el SHA-256 y compila el binario para una familia de GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Zoomie-FP8 | 9B | no disponible | `model.zoomie`, solo runtime Zoomie | Apache-2.0 | Hugging Face, 50 descargas |
| Qwen/Qwen3.5-9B (BF16) | 9B | no disponible | safetensors, compatible con vLLM y otros motores estándar | Apache-2.0 | Hugging Face |
| Qwen3.5-9B Zoomie NVFP4 | 9B | no disponible | `model.zoomie`, solo runtime Zoomie | Apache-2.0 | Referenciado en los informes de evaluación del autor |

La comparación principal es contra el modelo base BF16: el pack FP8 reduce la huella de 18 GB (9B en BF16) a 10,70 GiB con una pérdida de top-1 del 0,74% en texto y del 0,86% en imagen, a cambio de atarse al runtime Zoomie. La variante NVFP4 del mismo autor ofrece una cuantización más agresiva con una precisión ligeramente inferior en GSM8K (92,57% y 92,12% frente a 93,48% y 94,24% del FP8).

## Limitaciones y advertencias

- Dependencia total del runtime Zoomie: el pack solo lo carga un binario construido por `zoomie build` para una familia de GPU concreta; no funciona en vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Cobertura de hardware muy restringida: solo RTX PRO 6000 Blackwell, H100 y H200. No hay soporte documentado para GPUs consumer ni para A100.
- Las capas MTP no están incluidas en el pack, por lo que se pierde cualquier ventaja de decodificación especulativa que ofrezca el modelo original.
- La torre de visión se mantiene en BF16, de modo que el ahorro de memoria es menor en cargas multimodales que en texto puro.
- La verificación del autor usa 9 prompts de texto y 5 de imagen, y 40 muestras en MRCR; el propio autor advierte que esa cifra es insuficiente para resolver las diferencias que introduce la cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; se hereda el del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de usarlo en producción fuera del inglés.
- Licencia Apache-2.0: permite uso comercial, pero el autor remite a la model card del modelo base para los términos completos.
- El repositorio tiene 50 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-9B-Zoomie-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Model card del base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/README.md
- Repositorio Zoomie: https://github.com/dillon-blake/Zoomie
- Documentación de construcción: https://github.com/dillon-blake/Zoomie/blob/main/docs/build.md
- Informes de model check: https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe `sm120f` texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-9B/fp8/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe `sm90a` texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-9B/fp8/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Evaluación FP8: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/evals/Qwen3.5-9B/16a059ca282637ec854aaec9dee43c14c67ba7af/report-fp8.md
- Evaluación NVFP4: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/evals/Qwen3.5-9B/16a059ca282637ec854aaec9dee43c14c67ba7af/report-nvfp4.md
