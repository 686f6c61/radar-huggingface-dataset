# nier-miss/Inkling-2-Mini-Hotwire

## Resumen

Inkling-2-Mini-Hotwire es una derivación no oficial de Inkling 2 Mini, un modelo multimodal de tipo imagen-texto desarrollado originalmente por Thinking Machines Lab. La versión Hotwire, publicada por el usuario nier-miss, combina los pesos "abliterated" (sin dirección de rechazo) de SC117 con las cuantizaciones GSQ-RCO de ISTA-DASLab, dando como resultado un modelo descensurado que mantiene la arquitectura y capacidades del original. El modelo base cuenta con 26.400 millones de parámetros totales (26.070.385.152 según safetensors) y 3.400 millones activos, organizados como un MoE con 128 expertos y arquitectura "looped".

La relevancia de esta ficha radica en que ofrece cuatro builds GGUF listos para llama.cpp y Strata, con tamaños que van de 9,01 GB a 11,43 GB, lo que permite ejecutar un modelo de 26B parámetros en GPUs de consumo como la RTX 5080 (16 GB). La modificación afecta solo a 20 de 704 tensores, manteniendo el resto byte-idéntico a la cuantización original, y los tensores editados se almacenan a Q6_K o superior para preservar la precisión de la edición.

El modelo está pensado para desarrolladores que necesitan un modelo multimodal con contexto largo y sin restricciones de rechazo, pero debe tenerse en cuenta que se trata de un trabajo derivado no afiliado a los autores originales y que la licencia Apache 2.0 se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con 128 expertos, "looped" (inkling2_loop), multimodal imagen-texto |
| Parámetros totales | 26.070.385.152 (26,07B según safetensors; 26,4B según model card) |
| Parámetros activos | 3,4B |
| Longitud de contexto | 32k (configuración de Strata); contexto largo soportado según tags |
| Tipos de cuantización | IQ3_S (3,51 bpw), IQ3_XXS (3,26 bpw), Q2_K_XL (3,01 bpw), IQ2_S (2,76 bpw) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura Mixture of Experts (MoE) con 128 expertos y un diseño "looped" (inkling2_loop), con 26,4B parámetros totales y 3,4B activos. Es un modelo multimodal de tipo imagen-texto (pipeline image-text-to-text), lo que indica que procesa tanto texto como imágenes. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo original.

La versión Hotwire es un merge que combina los pesos abliterated de SC117 (que eliminan la dirección de rechazo del modelo alineado) con las cuantizaciones GSQ-RCO de ISTA-DASLab. La innovación técnica principal es la preservación de la edición: solo 20 de 704 tensores son reemplazados, y estos se almacenan a Q6_K o superior para que la modificación sobreviva a la cuantización. El resto de tensores (684) son byte-idénticos a la cuantización upstream. El contenedor GGUF se reconstruye (lo que cambia offsets y reescribe la cabecera), pero los datos de los tensores no editados no se alteran.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y matemáticas (heredado del modelo base, sin benchmarks publicados en la información disponible).
- Generación de código (heredado del modelo base, sin datos específicos).
- Soporte de contexto largo (32k configurado en Strata; tags indican long-context).
- Modelo "abliterated" / uncensored: elimina la dirección de rechazo, con 0/60 rechazos duros en la batería de pruebas del autor.
- Compatible con llama.cpp y Strata (NVIDIA Inkling engine).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.
- No se menciona soporte de agentes o multi-step reasoning en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo: con builds de 9,01 a 11,43 GB, el modelo cabe en una RTX 5080 (16 GB) y permite ejecutar un MoE de 26B parámetros con 3,4B activos en hardware asequible, usando llama.cpp o Strata.
- Procesamiento de documentos con imágenes: al ser un modelo imagen-texto, puede extraer y razonar sobre texto en capturas, diagramas o documentos escaneados, combinando visión y contexto de 32k tokens.
- Conversación multi-turno con contexto largo: la ventana de 32k permite mantener diálogos extensos o procesar documentos largos sin truncar, adecuado para asistentes técnicos o análisis de informes.
- Investigación sobre alineación y seguridad: al ser una versión abliterated con 0/60 rechazos duros frente a 2/60 del control alineado, sirve como caso de estudio para medir el efecto de la eliminación de la dirección de rechazo en modelos MoE multimodales.
- Generación de contenido sin restricciones: para aplicaciones creativas o de investigación que requieran respuestas sin rechazos, con la advertencia de que la licencia Apache 2.0 y las limitaciones éticas siguen aplicando.
- Evaluación de cuantizaciones extremas: los cuatro builds (IQ2_S a IQ3_S) con métricas KL publicadas (0,1382 a 0,0479) permiten estudiar el compromiso entre tamaño y fidelidad en cuantizaciones de 2-3 bits para modelos MoE.
- Integración en pipelines de CI/CD para pruebas de modelos: los archivos GGUF son compatibles con llama.cpp y Strata, lo que facilita automatizar pruebas de regresión de calidad (KL, perplejidad) en entornos de integración.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KL divergence frente al base BF16) y de rechazo, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación los datos disponibles:

| Build | Tamaño | bpw | KL vs BF16 base | Rechazos duros |
|---|---|---|---|---|
| IQ3_S | 11,43 GB | 3,51 | 0,0479 (leer 0,048) | 0/60 |
| IQ3_XXS | 10,62 GB | 3,26 | 0,0638 | 0/60 |
| Q2_K_XL | 9,82 GB | 3,01 | 0,0943 | 0/60 |
| IQ2_S | 9,01 GB | 2,76 | 0,1382 | 0/60 |

El control alineado IQ3_S rechaza 2/60 y evade 32/60, frente a 0/60 rechazos en los cuatro builds Hotwire. La batería de 60 prompts reporta para IQ3_S: 41 cumplen / 14 huecos / 0 rechazan / 5 vacíos; IQ3_XXS: 43/12/0/5; Q2_K_XL: 43/14/0/3; IQ2_S: 37/16/0/7. El 0/60 tiene un límite superior de Wilson del 95% del 6,0%.

Rendimiento medido en una RTX 5080 (16 GB) con Strata a 32k:

| Build | Presupuesto auto-fit | Prompt 4k: prefill / decode | Prompt 24,5k: prefill / decode |
|---|---|---|---|
| IQ3_S | 8,96 GB | 1.652,2 / 77,9 | 1.469,4 / 67,6 |
| IQ3_XXS | 8,20 GB | 1.672,7 / 78,4 | 1.481,5 / 68,0 |
| Q2_K_XL | 7,46 GB | 1.660,1 / 66,7 | 1.473,7 / 62,3 |
| IQ2_S | 6,70 GB | 1.674,0 / 63,6 | 1.480,5 / 61,4 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6,70 GB (IQ2_S, presupuesto auto-fit en Strata) y 8,96 GB (IQ3_S) para el modelo, más overhead del sistema y contexto.
- GPU recomendadas: RTX 5080 (16 GB) validada en la model card; caben en GPUs consumer de 12-16 GB. Para contexto largo y mayor throughput, se recomiendan GPUs de 24 GB o más (RTX 4090, A100, H100), aunque no se proporcionan mediciones en estas.
- Cabe en GPU consumer: sí, en RTX 5080 (16 GB) y presumiblemente en RTX 4080/4090; los builds más pequeños (IQ2_S, 9,01 GB) podrían caber en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (llama-cpp), Strata 0.2.23 (NVIDIA Inkling engine 0.1.71). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: en RTX 5080 con Strata, prefill de ~1.470-1.674 tokens/s y decode de ~61-78 tokens/s según build y longitud de prompt (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Hotwire | 26,07B | 3,4B | 32k | Apache 2.0 | GGUF | Abliterated, 4 builds 2-3 bits |
| Inkling-2-Mini (base) | 26,4B | 3,4B | no disponible | Apache 2.0 | safetensors/GGUF | Alineado, rechaza 2/60 |
| Inkling-2-Mini-abliterated-FIT-GGUF (SC117) | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF | Pesos abliterated de origen |
| Inkling-2-Mini-GSQ-RCO-GGUF (ISTA-DASLab) | 26,4B | 3,4B | no disponible | Apache 2.0 | GGUF | Cuantización GSQ-RCO |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo puede aumentar la probabilidad de respuestas dañinas, sesgadas o inapropiadas; no se recomienda su uso en producción sin filtros externos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Solo inglés: el tag de idioma es "en"; no hay soporte multilingüe confirmado.
- Cuantizaciones extremas: IQ2_S (2,76 bpw) y Q2_K_XL (3,01 bpw) presentan KL de 0,1382 y 0,0943 respectivamente, lo que implica una degradación notable de la fidelidad frente al BF16; IQ3_S (0,0479) es la opción más fiable.
- Licencia Apache 2.0: permite uso comercial, pero al ser un trabajo derivado no oficial, el usuario debe verificar el cumplimiento de las licencias de los modelos base y de los pesos abliterated.
- No afiliado: el autor declara explícitamente que no está afiliado ni respaldado por Thinking Machines Lab, ISTA-DASLab, SC117 ni ggml-org.
- Sin benchmarks de tareas: no hay datos de MMLU, HumanEval o GSM8K para evaluar la calidad del modelo en tareas concretas.
- Soporte de tool calling y agentes no confirmado en la información disponible.
- El contenedor GGUF se reconstruye, por lo que los offsets cambian aunque los datos de los tensores no editados sean byte-idénticos; esto puede afectar a herramientas que dependan de offsets fijos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nier-miss/Inkling-2-Mini-Hotwire
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Pesos abliterated de SC117: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-FIT-GGUF
- GGUF de referencia BF16: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio GitHub con logs de medición: no disponible como URL directa en la información proporcionada (se mencionan `kl-reference-rebuild.log`, `kl-reference-determinism.log`, `kl-reference-pinned.log`, `battery60-final.log`, `battery60-new.log`, `battery-all.json`, `battery60-aligned.log`).
