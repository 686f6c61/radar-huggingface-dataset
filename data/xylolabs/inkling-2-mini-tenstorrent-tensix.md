# Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix

## Resumen

Inkling-2-Mini-Tenstorrent-Tensix es una cuantizacion del modelo thinkingmachines/Inkling-2-Mini realizada por Xylolabs, orientada especificamente a la ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, con bloques de computo Tensix). El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por Thinking Machines Lab, y esta version reempaqueta sus pesos en formatos de coma flotante en bloque propietarios del hardware: bfloat4_b y bfloat8_b, ademas de bf16 y fp32 para capas sensibles.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de portado de un MoE de gran tamano a un acelerador no convencional (no GPU) mediante cuantizacion GPTQ adaptada a la malla block-floating-point de Tensix. Por otro, permite a desarrolladores e investigadores evaluar si el ecosistema Tenstorrent es viable para desplegar modelos abiertos de razonamiento con requisitos de memoria moderados: el paquete `bfp4/` ocupa 20,041 GB empaquetados, frente a los 19,59 GB de la version nativa NVFP4/MXFP8.

La model card es escueta en cuanto a capacidades, entrenamiento y benchmarks: se limita a describir el empaquetado de pesos, la correspondencia de precisiones por tensor y un ejemplo de carga con `ttnn`. Todo dato no documentado en la informacion disponible se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); el nombre del tag `inkling2-loop` sugiere un esquema de capas recurrentes o en bucle, no confirmado en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se publica el ratio de activacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos enrutados gate/up), bfloat8_b (expertos down, proyecciones de atencion, LM head), bf16 (embeddings, normas, convoluciones, pesos del router), fp32 (sesgos del router y consultas de bucle); el modelo base ofrece NVFP4 en capas 0-19 y MXFP8 en capas 20-23 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0, sujeta ademas a la Thinking Machines Lab Model Acceptable Use Policy |
| Formato de pesos | safetensors con valores bf16 sobre malla Tensix bfloat4_b/bfloat8_b, indexados en `export.json`; ficheros `top.safetensors` y `layers-00.safetensors` a `layers-23.safetensors` (24 capas) |
| Tamano del repo | 52,2 GB (carpeta `bfp4/` empaquetada: 20,041 GB) |
| Hardware objetivo | NPU Tenstorrent Wormhole y Blackhole (Tensix) |
| Revision del modelo base | `1fb4134b9a74f9681054f4ef82e4bf1f458a2337`, sin el drafter MTP |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 24 capas (se deducen del rango `layers-00` a `layers-23`). La distribucion de precisiones revela la estructura interna: hay pesos de router (con sesgos en fp32), expertos enrutados con proyecciones gate/up y down, proyecciones de atencion (incluida `attn.wq_du.weight`), embeddings, normas y convoluciones, ademas de "consultas de bucle" (loop queries) en fp32, lo que apunta a un mecanismo de reutilizacion de capas o estado recurrente caracteristico de la familia Inkling-2. El modelo base incorpora un drafter MTP (multi-token prediction) para decodificacion especulativa, que esta version excluye explicitamente.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original. La innovacion tecnica documentada en esta ficha es el proceso de cuantizacion: Xylolabs aplica GPTQ adaptado a las mallas block-floating-point de Tensix (herramienta `tensix-bfp-gptq`), de modo que cada tensor se almacena como valores bf16 proyectados sobre la rejilla bfloat4_b o bfloat8_b de su bloque, con verificacion de identidad numerica tras la conversion a `ttnn` en el ejemplo de la model card.

## Capacidades

- Generacion de texto en ingles (`pipeline_tag: text-generation`).
- Razonamiento de tipo "thinking mode": el tag `inkling` y el origen en Thinking Machines Lab apuntan a un modelo con modo de razonamiento explicito; la model card no detalla el formato, pero por convencion se manejaria con etiquetas think.
- Ejecucion de un MoE con expertos enrutados cuantizados a 4 bits en las proyecciones de mayor coste (gate/up), lo que reduce el ancho de banda de memoria en la NPU.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Vision o audio: no disponible; el pipeline declarado es solo de texto.
- Despliegue en hardware Tenstorrent mediante `ttnn`, con carga tensor a tensor y control explicito de layout (`TILE_LAYOUT`) y memoria (`DRAM_MEMORY_CONFIG`).

## Casos de uso

- Inferencia en infraestructura Tenstorrent: equipos que ya operan NPU Wormhole o Blackhole pueden servir el modelo sin GPU, usando la carpeta `bfp4/` y el ejemplo de carga con `ttnn` de la model card.
- Evaluacion de cuantizacion block-floating-point: investigadores que estudien el impacto de bfloat4_b en las proyecciones gate/up de un MoE pueden comparar esta version con la NVFP4/MXFP8 nativa del modelo base, ya que ambas ocupan tamanos similares (20,041 GB frente a 19,59 GB).
- Prototipado de razonamiento en ingles: al ser un modelo Mini con modo de razonamiento, encaja en cuadernos y pipelines de generacion de texto donde se prioriza coste de memoria sobre latencia absoluta.
- Investigacion de decodificacion especulativa: aunque esta version excluye el drafter MTP, sirve como referencia del modelo objetivo (target model) para experimentos que anadan su propio drafter.
- Despliegue en entornos con restricciones de memoria: los 20 GB empaquetados permiten alojar el modelo en un unico dispositivo Tensix de gama alta, simplificando la topologia frente a alternativas multi-GPU.
- Base para fine-tuning o destilacion sobre hardware no NVIDIA: el formato safetensors con precision declarada por tensor en `export.json` facilita auditorias y conversiones a otros backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones de latencia o throughput en Wormhole o Blackhole.

## Requisitos de hardware

- VRAM/NPU: la carpeta `bfp4/` ocupa 20,041 GB empaquetados; se necesita un dispositivo Tensix con al menos esa capacidad en DRAM mas el espacio de trabajo de inferencia (no cuantificado en la model card).
- GPU: no aplica; el modelo esta cuantizado para NPU Tenstorrent y no se declara compatible con CUDA.
- Consumer GPU: no disponible; no se documenta ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: `ttnn` (API de Tenstorrent) con descarga via `hf download --include "bfp4/*"`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini-Tenstorrent-Tensix (esta ficha) | no disponible (MoE, 24 capas) | no disponible | bfloat4_b / bfloat8_b / bf16 / fp32 | NPU Tenstorrent Wormhole y Blackhole | Apache 2.0 + politica de uso aceptable |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE, 24 capas) | no disponible | NVFP4 (capas 0-19) y MXFP8 (capas 20-23) | GPU (formato nativo) | Apache 2.0 + politica de uso aceptable |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con otros MoE de tamano similar.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara unicamente `en`; el rendimiento en castellano no esta garantizado ni documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la perdida de calidad introducida por bfloat4_b en los expertos gate/up frente al modelo base.
- Dependencia de hardware: el modelo solo es utilizable en NPU Tenstorrent; no hay ruta documentada para GPU o CPU.
- Drafter MTP excluido: se pierde la decodificacion especulativa del modelo base, lo que puede reducir el throughput frente a la version nativa.
- Licencia compuesta: aunque los pesos son Apache 2.0, el uso derivado queda sujeto a la Thinking Machines Lab Model Acceptable Use Policy, con posibles restricciones adicionales para uso comercial.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos: no disponibles; la model card no incluye analisis de sesgo.
- Madurez: repo creado y actualizado el 2026-12-01, con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Verificacion numerica limitada: el ejemplo de la model card comprueba identidad exacta tras la conversion a `ttnn`, pero no se documenta la fidelidad respecto al modelo base en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision concreta del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/1fb4134b9a74f9681054f4ef82e4bf1f458a2337
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
