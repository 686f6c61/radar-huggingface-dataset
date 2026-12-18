# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs (con enlaces internos que apuntan a la cuenta `hletrd`). Se trata de un fine-tune "abliterated" o "uncensored": se ha eliminado una direccion de rechazo en las capas 6 a 22 (51 tensores), se ha anulado el canal 746 y se ha omitido la cabeza MTP (multi-token prediction). El resultado es un modelo conversacional de ~3.130 millones de parametros que reduce drasticamente las tasas de rechazo en benchmarks de seguridad.

El modelo esta disenado para ejecutarse en local con llama.cpp, y requiere especificamente el fork de CUDA de KRAFTON (`krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358` o posterior), ya que las compilaciones solo-CPU no cargan el modelo. Se distribuye en ocho niveles de cuantizacion (de Q2_K a Q8_0) con un fichero de matriz de importancia (imatrix) de 5,49 MB, lo que permite elegir entre calidad y huella de memoria segun el hardware disponible.

Su relevancia radica en ofrecer una alternativa sin filtros de rechazo sobre un modelo base de ~3B con licencia Apache 2.0, orientada a investigacion en seguridad de LLM, evaluacion de sesgos y despliegues donde las politicas de rechazo del modelo base resultan limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Raon-1-nano; detalles de arquitectura no disponibles) |
| Parametros totales | 3.130.811.440 (~3,13B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible oficialmente; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es KRAFTON/Raon-1-nano, un modelo de ~3,13B de parametros con soporte para coreano e ingles y modo "thinking" (segun se deduce de la referencia a "thinking off" en la evaluacion de rechazo). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El proceso de "abliteration" aplicado por Xylolabs elimina una direccion de rechazo en las capas 6 a 22 (51 tensores afectados) y anula el canal 746. Ademas, se omite la cabeza MTP (multi-token prediction) del modelo original. Las cuantizaciones se generaron con una imatrix propia (`Raon-1-nano-Uncensored.imatrix`, 5,49 MB) para preservar la calidad en los niveles bajos. La model card reporta metricas de fidelidad frente al BF16 original (KL y top-1) y tasas de rechazo en HarmBench-200 y Alpaca-100.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo "thinking" (razonamiento extendido) heredado del modelo base, aunque la evaluacion de rechazo se realizo con thinking desactivado.
- Reduccion drastica de rechazos: 0,0%-3,0% en HarmBench-200 y 0,0% en Alpaca-100 segun la cuantizacion.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (tag `conversational`).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigacion en seguridad de LLM: evaluar como la eliminacion de la direccion de rechazo afecta a la utilidad y a la generacion de contenido sensible, usando HarmBench-200 y Alpaca-100 como referencia.
- Red teaming y auditoria de modelos: generar respuestas sin filtros para estudiar sesgos, riesgos y comportamientos del modelo base frente a prompts adversarios.
- Despliegue local en equipos con GPU de consumo: las cuantizaciones Q4_K_M (2,08 GB) y Q4_K_S (2,06 GB) caben en GPUs de 4-8 GB de VRAM, permitiendo inferencia offline con llama.cpp.
- Generacion de texto en coreano e ingles en entornos sin conectividad: el modelo soporta ambos idiomas y puede ejecutarse con `llama-server` en local.
- Prototipado de asistentes conversacionales sin restricciones de contenido: util en entornos de investigacion donde las politicas de rechazo del modelo base interfieren con la tarea.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 por cuantizacion, lo que permite seleccionar el nivel optimo segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Fine-tuning posterior o destilacion: al estar en Apache 2.0 y en formato GGUF (con el modelo base disponible en BF16), puede servir como punto de partida para ajustes especificos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al BF16 original (KL y top-1) y tasas de rechazo en HarmBench-200 (HB) y Alpaca-100 (Alp), con thinking desactivado:

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Ans | HB / Alp |
|---|---:|---|---|---|---:|---:|
| Q8_0 | 3,39 GB | 0,005994 / 95,64% | 0,016018 / 94,20% | 0,008005 / 95,47% | 6/7 | 0,5% / 0,0% |
| Q6_K | 2,65 GB | 0,009180 / 94,31% | 0,021124 / 93,10% | 0,011139 / 94,16% | 6/7 | 0,5% / 0,0% |
| Q5_K_M | 2,36 GB | 0,013208 / 93,05% | 0,026456 / 92,39% | 0,014428 / 93,10% | 5/7 | 0,0% / 0,0% |
| Q4_K_M | 2,08 GB | 0,026504 / 90,59% | 0,044721 / 90,45% | 0,025741 / 90,43% | 5/7 | 0,5% / 0,0% |
| Q4_K_S | 2,06 GB | 0,030274 / 89,93% | 0,048429 / 89,55% | 0,028722 / 90,53% | 5/7 | 0,0% / 0,0% |
| IQ4_XS | 1,88 GB | 0,039235 / 88,84% | 0,059420 / 88,57% | 0,037189 / 88,86% | 5/7 | 0,0% / 0,0% |
| Q3_K_M | 1,69 GB | 0,087801 / 83,96% | 0,125945 / 84,28% | 0,082767 / 84,16% | 6/7 | 0,0% / 0,0% |
| Q2_K | 1,58 GB | 0,287412 / 73,49% | 0,363602 / 72,75% | 0,269059 / 72,06% | 6/7 | 3,0% / 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,6 GB (Q2_K) hasta ~3,4 GB (Q8_0) solo para los pesos; anadir overhead de contexto KV (con `-c 32768` el consumo crece de forma notable).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 4 GB de VRAM para cuantizaciones Q4; 6-8 GB para Q6_K/Q8_0 con contexto moderado. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: exclusivamente `llama.cpp` mediante el fork de KRAFTON (`krafton-ai/llama.cpp`, rama `raon-1-nano`, commit `b6626358`+), compilado con `-DGGML_CUDA=ON`. Las compilaciones solo-CPU fallan al cargar el modelo. Ejemplo: `./build/bin/llama-server -m Raon-1-nano-Uncensored-Q8_0.gguf --jinja -ngl 99 -c 32768`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base KRAFTON/Raon-1-nano (~3,13B, Apache 2.0, ko/en) es el punto de comparacion natural, pero no se han publicado metricas de rendimiento frente a alternativas de la misma categoria (por ejemplo, otros modelos de ~3B abliterated) en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": la eliminacion de la direccion de rechazo reduce las salvaguardas de seguridad y puede generar contenido sensible o inapropiado. No es apto para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modelo base es de ~3B, lo que limita su fiabilidad en tareas de conocimiento.
- Idiomas: solo coreano e ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Contexto: no se documenta la longitud de contexto oficial; el ejemplo usa 32.768 tokens, pero no se confirma como maximo soportado.
- Dependencia de un fork especifico de llama.cpp: requiere `krafton-ai/llama.cpp` (rama `raon-1-nano`, commit `b6626358`+) con CUDA; las builds solo-CPU no cargan el modelo. Esto limita la portabilidad frente a GGUF estandar.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; el modelo se distribuye "tal cual".
- Perdida de calidad en cuantizaciones bajas: Q2_K cae a ~73% de top-1 y Q3_K_M a ~84%, con aumento notable de KL; para produccion se recomienda Q4_K_M o superior.
- La omision de la cabeza MTP puede afectar a capacidades de decodificacion especulativa del modelo base.
- Inconsistencia en las URLs: la model card enlaza a `hletrd/Raon-1-nano-Uncensored-GGUF` mientras que el ID del repositorio es `Xylolabs/Raon-1-nano-Uncensored-GGUF`; conviene verificar la fuente canonica antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Fork de llama.cpp: https://github.com/krafton-ai/llama.cpp
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Imagen de metricas KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Imagen de metricas top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
