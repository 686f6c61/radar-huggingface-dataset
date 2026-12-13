# yuu1ch13/Musasabi-27B-GGUF

## Resumen

Musasabi-27B es un modelo de lenguaje especializado en programación y en tareas de agente (coding-agent) desarrollado por yuu1ch13. Se obtiene mediante post-entrenamiento a partir de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 26.900 millones de parámetros, y se distribuye exclusivamente en formato GGUF cuantizado para su ejecución local en máquinas con 32 GB de RAM mediante Ollama o llama.cpp. Su licencia es Apache-2.0.

El modelo está orientado a un caso de uso muy concreto: servir de motor para MomongaCode, el arnés de agente de código del mismo autor, en equipos de consumo (Apple Silicon con memoria unificada de 32 GB o estaciones de trabajo equivalentes). Frente a su base, el ajuste busca mejorar la disciplina en el formato de llamadas a herramientas, la verificación mediante bash y el razonamiento sobre ejecución de código, a costa de un entrenamiento ligero: 3.422 muestras de SFT y 59 actualizaciones de política con GRPO.

Es relevante ahora porque demuestra que un ajuste pequeño y verificado (SFT con QLoRA más GRPO con recompensa verificable) puede mejorar de forma medible a un modelo base de 27B en tareas de agente, manteniendo el despliegue dentro de 32 GB de memoria. La ficha se basa únicamente en la model card y los metadatos publicados en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B); detalles internos no disponibles |
| Parámetros totales | 26.895.998.464 (~26,9 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (plantilla de 32k usada en evaluación y `num_ctx 32768` en el Modelfile) |
| Tipos de cuantización | Q4_K_M (15,59 GiB), IQ4_XS (14,27 GiB), Q5_K_M (18,00 GiB); calibración con imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo para el modelo base y los adaptadores LoRA publicados aparte) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.8-27B, un transformer denso de ~26,9 mil millones de parámetros; la model card no detalla aspectos internos como tipo de atención, tokenizador o composición del corpus original. El post-entrenamiento se realizó en dos etapas. La primera fue un SFT con QLoRA sobre 3.422 muestras verificadas y decontaminadas (251 muestras de validación, campos `visual.*` congelados, enmascaramiento de pérdida solo en turnos del asistente, 2 épocas). La segunda fue un GRPO con recompensa verificable (contrast-only), con rollouts online multi-turno en sandbox evaluados por oráculos ocultos de tests unitarios y de integración, anclaje KL respecto al SFT y 59 actualizaciones efectivas de política.

La exportación se hizo fusionando en BF16 sobre CPU, calibrando con `llama-imatrix` y cuantizando con `llama-quantize` a Q4_K_M, IQ4_XS y Q5_K_M. El repositorio incluye además `mmproj-BF16.gguf` (0,87 GiB), que son los pesos de proyección de visión heredados de Qwen3.8-27B, y un `Modelfile` para Ollama con contexto de 32.768 tokens y plantilla XML de tool-calling con etiquetas think. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención alternativa.

## Capacidades

- Generación de código en funciones individuales, con 92,7% en HumanEval+ según la model card.
- Razonamiento sobre ejecución de código: 90,9% en CRUXEval-I y 90,1% en CRUXEval-O.
- Uso de librerías del mundo real en tareas complejas (BigCodeBench-Hard: 20,9%).
- Tool calling y function calling con formato XML; la model card reporta 100,0% de precisión de formato en el holdout de MomongaCode.
- Comportamiento de agente multi-paso con verificación mediante bash (100,0% de tasa de verificación bash en el holdout).
- Modo de razonamiento con etiquetas think, según la plantilla del Modelfile.
- Capacidades de visión potenciales a través de `mmproj-BF16.gguf`, aunque la model card no documenta su uso ni su calidad.
- Capacidades multilingües: no disponibles en la información publicada.

## Casos de uso

- Agente de código local en portátiles Apple Silicon: con Q4_K_M (15,59 GiB) y caché KV q8_0 cabe en 32 GB de memoria unificada; medido en un M1 Pro con 32 GiB, el consumo pico con 32k de contexto fue de 17,3 GiB, dejando ~14,7 GiB libres para el IDE y el arnés.
- Automatización de auditorías de repositorio: el modelo puede recorrer directorios, leer ficheros y verificar hallazgos ejecutando comandos bash, como en la tarea de auditoría de `packages/context/src/` usada en las mediciones.
- Integración en pipelines de CI/CD como revisor de parches: su disciplina de formato en tool calling (100,0%) permite conectarlo a herramientas externas con un esquema XML estable y temperatura 0,0 para resultados deterministas.
- Asistente de refactorización guiada por tests: el entrenamiento con GRPO sobre oráculos de tests unitarios e integración lo hace adecuado para proponer cambios y validarlos ejecutando la suite en un sandbox.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con Ollama o llama.cpp y licencia Apache-2.0, no requiere enviar código a servicios externos.
- Enseñanza y evaluación de razonamiento sobre ejecución: sus resultados en CRUXEval permiten usarlo como tutor que predice salidas de fragmentos de código y explica el razonamiento paso a paso.
- Prototipado de agentes con contexto largo: la ventana de 32k tokens permite mantener en contexto varios ficheros y el historial de herramientas en una sola sesión, aunque con latencia de prefill alta en hardware de gama consumer.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con el mismo arnés (`temperature=0.0`, `top_p=0.95`, plantilla de 32k) y cuantización Q4_K_M / UD-Q4_K_M:

| Modelo | Momonga holdout | Fmt Acc | HumanEval+ | MBPP+ | CRUXEval-I | CRUXEval-O | BigCodeBench-Hard |
|---|---|---|---|---|---|---|---|
| Musasabi-27B | 66,7% (8/12) | 100,0% | 92,7% (152/164) | 76,7% (290/378) | 90,9% (727/800) | 90,1% (721/800) | 20,9% (31/148) |
| DaisyRose-27B | 33,3% (4/12) | 75,0% | 87,2% (143/164) | 78,6% (297/378) | 66,9% (535/800) | 81,9% (655/800) | 19,6% (29/148) |
| Qwen3.8-27B (base) | 50,0% (6/12) | 91,7% | 87,8% (144/164) | 77,5% (293/378) | 70,2% (562/800) | 83,5% (668/800) | 18,9% (28/148) |
| Qwen4-35B-A3B (referencia, 35,2 GB) | 83,3% (10/12) | 100,0% | 89,0% (146/164) | 77,5% (293/378) | 89,4% (715/800) | 90,8% (726/800) | 23,0% (34/148) |

Rendimiento medido en un Apple M1 Pro (32 GiB de memoria unificada, ~200 GB/s), macOS 27.0, Ollama 0.40.21, con Q4_K_M al 100% en VRAM Metal, sobre la misma tarea de auditoría:

| Contexto | Tokens de prompt | Memoria pico Ollama | Libre de 32 GiB | TTFT en caliente | Decodificación |
|---|---|---|---|---|---|
| 8K | 6.183 | 15,8 GiB | ~16,2 GiB | 110,5 s (56,0 tok/s de prefill) | 6,8 tok/s |
| 32K | 23.129 | 17,3 GiB | ~14,7 GiB | 431,5 s (53,6 tok/s de prefill) | 6,5 tok/s |

La carga en frío del modelo tarda ~168 s. Pasar de 8K a 32K de contexto añade ~1,6 GiB de caché KV.

## Requisitos de hardware

- VRAM/memoria estimada: 14,27 GiB con IQ4_XS, 15,59 GiB con Q4_K_M y 18,00 GiB con Q5_K_M, más la caché KV (q8_0) que crece con el contexto (~1,6 GiB al pasar de 8K a 32K en las mediciones).
- GPU recomendadas: cualquier GPU con al menos ~16-18 GB de VRAM para Q4_K_M con contexto moderado; en CUDA, tarjetas de gama alta tipo RTX 4090 (24 GB) o superiores (A100, H100) ejecutarán con mayor velocidad que el hardware medido.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB de VRAM (RTX 3090/4090) usando Q4_K_M o IQ4_XS y contexto contenido; en 16 GB solo con cuantizaciones más agresivas no publicadas o contexto muy reducido.
- Apple Silicon: diseñado para Macs de 32 GB de memoria unificada; el autor recomienda IQ4_XS si se ejecutan IDEs y compilaciones pesadas junto a contextos de 32K, ya que en un sistema con 12-15 GiB de uso base la memoria total llegó a ~29,8 GiB.
- Opciones de despliegue: Ollama (`ollama run yuu1ch13/musasabi` o `ollama run hf.co/yuu1ch13/Musasabi-27B-GGUF:Q4_K_M`) y llama.cpp; la model card no menciona vLLM ni TGI, y al ser GGUF el soporte en esos motores no está documentado.
- Latencia y throughput: en M1 Pro, 6,5-6,8 tok/s de decodificación y prefill de ~54-56 tok/s; en GPUs discretas de mayor ancho de banda se espera una mejora significativa, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Momonga holdout | HumanEval+ | CRUXEval-I | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Musasabi-27B | ~26,9B denso | 32k | 66,7% | 92,7% | 90,9% | Apache-2.0 | GGUF en HF y Ollama |
| Qwen3.8-27B (base) | ~26,9B denso | 32k (según plantilla usada) | 50,0% | 87,8% | 70,2% | No disponible en esta ficha | GGUF UD-Q4_K_M en HF |
| DaisyRose-27B | 27B (no detallado) | No disponible | 33,3% | 87,2% | 66,9% | No disponible | GGUF Q4_K_M |
| Qwen4-35B-A3B | 35B totales, MoE (activos no disponibles) | No disponible | 83,3% | 89,0% | 89,4% | No disponible | GGUF UD-Q4_K_M en dos partes (35,2 GB) |

Musasabi mejora a su base en todas las métricas reportadas salvo MBPP+ (76,7% frente a 77,5%), y supera a DaisyRose-27B en la mayoría de pruebas. Qwen4-35B-A3B, mostrado como referencia de mayor tamaño, queda por delante en el holdout de agente y BigCodeBench-Hard, pero Musasabi lo supera en HumanEval+ y CRUXEval-I, y además cabe en 32 GB de RAM.

## Limitaciones y advertencias

- El entrenamiento es muy ligero (3.422 muestras de SFT y 59 actualizaciones de GRPO); el riesgo de sobreajuste al arnés MomongaCode y de degradación en tareas fuera de distribución es real.
- El holdout de agente tiene solo 12 tareas, por lo que las diferencias de pass rate (8/12 frente a 6/12 del base) tienen un intervalo de confianza amplio.
- BigCodeBench-Hard se sitúa en 20,9%, un valor bajo en términos absolutos: el modelo falla en la mayoría de tareas de código con librerías del mundo real.
- MBPP+ no mejora respecto al base (76,7% frente a 77,5%), lo que sugiere que el ajuste no es uniforme en todas las familias de benchmarks.
- No se publican datos sobre sesgos, idiomas soportados ni tasas de alucinación; la model card no incluye evaluación de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.8-27B, cuyos términos no se detallan en la información disponible.
- El soporte de visión mediante `mmproj-BF16.gguf` no está documentado ni evaluado; no debe asumirse su calidad.
- En hardware de consumo la latencia es alta: 431,5 s de TTFT con 23.129 tokens de prompt en un M1 Pro, lo que limita su uso interactivo con contextos largos.
- El repositorio tiene 103,7 GB y solo 1 like, con 3.422 descargas; es un proyecto de un único autor sin validación externa conocida.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/yuu1ch13/Musasabi-27B-GGUF
- Adaptadores LoRA y datos de entrenamiento: https://huggingface.co/yuu1ch13/Musasabi-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de MomongaCode: https://github.com/yuuichieguchi/MomongaCode
- Registro de Ollama: https://ollama.com/yuu1ch13/musasabi
