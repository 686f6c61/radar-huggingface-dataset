# tt-hous/qwen3.8-flash-next-p300x2

## Resumen

`tt-hous/qwen3.8-flash-next-p300x2` es un paquete de despliegue publicado por el usuario tt-hous que sirve el modelo de lenguaje Qwen3.8-Flash-Next (revisión `f5d08274`) del equipo Qwen sobre hardware Tenstorrent p300x2. No es un modelo entrenado desde cero: es un empaquetado listo para producción con vLLM como plugin, orientado a ejecutar el modelo en aceleradores Tenstorrent Blackhole con una topología de malla (4, 1) y dos placas P300 (cuatro chips Blackhole).

El modelo subyacente es un mixture-of-experts de 125.000 millones de parámetros totales, con aproximadamente 6.000 millones activos por token, más una tabla de embeddings de n-gramas de 51.000 millones de parámetros. Los expertos enrutados se ejecutan en formato de bloque flotante de 4 bits (BFP4), derivado una sola vez del checkpoint original en BF16. El contexto máximo servido es de 262.144 tokens, con una concurrencia de hasta una secuencia simultánea.

Su relevancia radica en que demuestra la viabilidad de servir un MoE de gran tamaño en hardware no-GPU con cuantización agresiva de expertos, manteniendo una tasa de acuerdo de tokens top-1 del 96,3 % frente a la referencia BF16 en decodificación. La licencia es `qwen-community-1.0`, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, con tabla de embeddings de n-gramas adicional |
| Parametros totales | 125.000 millones (más 51.000 millones en la tabla de embeddings de n-gramas) |
| Parametros activos | Aproximadamente 6.000 millones por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos enrutados en BFP4 (block floating point de 4 bits); checkpoint base en BF16 |
| Idiomas soportados | No disponible (la model card menciona prompts en inglés, chino y japonés en la evaluación, pero no declara una lista oficial de idiomas) |
| Licencia | qwen-community-1.0 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | Checkpoint de Qwen/Qwen3.8-Flash-Next descargado aparte, más caché de expertos convertida en el primer arranque (aproximadamente 64 GiB) |

## Arquitectura y entrenamiento

Qwen3.8-Flash-Next es un modelo de mezcla de expertos con 125.000 millones de parámetros totales y unos 6.000 millones activos por token, al que se añade una tabla de embeddings de n-gramas de 51.000 millones de parámetros. El paquete de tt-hous no modifica la arquitectura: sirve el checkpoint original de Qwen en la revisión `f5d08274` mediante vLLM con un plugin para Tenstorrent. La única transformación relevante es la cuantización de los expertos enrutados a BFP4, derivada una sola vez del checkpoint BF16 y almacenada en una caché de expertos de aproximadamente 64 GiB que se escribe durante el primer arranque.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card remite a la ficha original de Qwen para los detalles de entrenamiento y evaluación. La innovación técnica destacable de este empaquetado es el propio despliegue: ejecutar un MoE de este tamaño en cuatro chips Blackhole con expertos a 4 bits y mantener una ventana de 262.144 tokens, con decodificación especulativa no mencionada y con la particularidad de que las peticiones con temperatura 0 se muestrean en el dispositivo mientras que las que usan temperatura positiva, penalizaciones, `logprobs`, `seed`, `min_p`, `logit_bias`, `bad_words`, `allowed_token_ids` o salida estructurada se muestrean en el host, con un coste añadido de unos 18 ms por token.

## Capacidades

- Generación de texto en modo chat y completion mediante una API compatible con OpenAI en `http://127.0.0.1:20000/v1`, incluyendo `/v1/models`.
- Razonamiento separado: el texto de pensamiento llega en el campo `reasoning`, aparte de `content`, gracias al parser `qwen3`.
- Tool calling habilitado con el parser `qwen3_xml`: las peticiones que incluyen `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Capacidad de razonamiento matemático verificada en GSM8K con un 92 % de acierto en coincidencia exacta del número final (92 de 100, greedy, `max_tokens` 512, razonamiento desactivado).
- Soporte multilingüe parcial: los prompts de evaluación cubren matemáticas, código, extracción de JSON, texto en chino y japonés, chat, resumen, formato de llamadas a herramientas y documentos largos.
- Contexto largo de hasta 262.144 tokens, con rendimiento medido hasta 131.072 tokens de entrada.
- Concurrencia limitada a una secuencia simultánea.
- No admite entrada de imagen ni vídeo: el paquete es solo texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens de ventana, manteniendo el historial completo de la interacción sin truncar. La concurrencia de una sola secuencia lo hace adecuado para despliegues de baja concurrencia o para pruebas de concepto, no para centros de contacto de alto volumen.
- Generación de código con integración en pipelines: el soporte de tool calling con parser `qwen3_xml` permite que el modelo invoque funciones definidas por el usuario y devuelva `tool_calls` estructurados, integrándose en flujos de CI/CD o asistentes de revisión de código.
- Análisis de documentos extensos: con 131.072 tokens de entrada medidos a 388 tokens por segundo de prefill y 13,8 tokens por segundo de decodificación, el modelo puede resumir o extraer información de contratos, informes o expedientes de decenas de miles de palabras en una sola pasada.
- Razonamiento matemático asistido: el 92 % en GSM8K con razonamiento desactivado lo hace útil para calculadoras conversacionales, verificación de operaciones y tutoría de problemas aritméticos.
- Extracción estructurada de datos: la evaluación de acuerdo de tokens incluye extracción de JSON, y la API admite salida estructurada (aunque con muestreo en host, unos 18 ms por token más lento), lo que permite convertir texto libre en registros JSON validados.
- Asistente de razonamiento con traza separada: el campo `reasoning` separado de `content` facilita auditorías y depuración de cadenas de pensamiento en aplicaciones donde se necesita mostrar u ocultar el razonamiento al usuario final.
- Evaluación y benchmarking en hardware Tenstorrent: el paquete sirve como referencia reproducible para medir latencia y throughput de un MoE de 125.000 millones en dos placas P300, con perfiles de longitud de entrada y salida documentados.

## Benchmarks y rendimiento

Evaluaciones de tarea:

| Eval | Este paquete | Referencia | Prompts | Notas |
|---|---:|---:|---|---|
| GSM8K, coincidencia exacta del número final, razonamiento desactivado | 92 % (92 de 100) | — | 100 | Greedy, `max_tokens` 512; 8 respuestas cortadas en el límite |

GSM8K se ejecutó a través del endpoint servido. La model card de Qwen no reporta cifra de GSM8K, y ninguno de los benchmarks de texto que sí reporta (GPQA Diamond, LiveCodeBench v6, IFBench, HLE, SWE-bench Pro, SWE-bench Multilingual, DeepSWE 1.1, NL2Repo-Bench, Toolathlon Verified, Agents' Last Exam, CoWorkBench, JobBench) se ha ejecutado contra este paquete.

Acuerdo de tokens con una referencia BF16 del mismo checkpoint (comparación teacher-forced de predicciones del siguiente token, no un benchmark de tarea):

| Medida | Este paquete | Referencia | Prompts | Notas |
|---|---:|---:|---|---|
| Acuerdo top-1 de token, decodificación | 96,3 % | — | 14 prompts, 1.386 posiciones | Token de referencia en el top-5 de este paquete: 100,0 % |
| Acuerdo top-1 de token, decodificación, prompts de hasta 2.048 tokens | 97,0 % | — | 11 prompts | |
| Acuerdo top-1 de token, decodificación, documentos de 3k a 12k tokens | 93,9 % | — | 3 prompts, 297 posiciones | |
| Acuerdo top-1 de token, prefill | 88,8 % | — | 12 prompts, 4.594 posiciones | Top-1 de referencia en el top-5 de este paquete: 98,8 % |

La referencia es una ejecución BF16 de Hugging Face (Transformers 5.16) del mismo checkpoint en CPU.

Perfiles de rendimiento medidos el 17 de septiembre de 2026 en dos placas P300 (cuatro chips Blackhole), con cliente de latencia en bucle cerrado, prompts de tokens aleatorios de longitud exacta ISL, salida fijada a OSL tokens con `ignore_eos`, greedy, una petición de calentamiento no registrada por longitud de entrada, 4 peticiones por fila hasta 4.096 tokens de entrada, 2 a 16.384 y 1 por encima:

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| long-context | 128 | 128 | 1 | 1 | 340 | 379 | 24,3 | 5,60 |
| long-context | 1.024 | 256 | 1 | 1 | 1.590 | 642 | 24,2 | 12,10 |
| long-context | 4.096 | 256 | 1 | 1 | 7.990 | 513 | 13,9 | 26,40 |
| long-context | 16.384 | 256 | 1 | 1 | 38.270 | 428 | 13,8 | 56,70 |
| long-context | 32.768 | 256 | 1 | 1 | 79.250 | 413 | 13,8 | 97,70 |
| long-context | 65.536 | 256 | 1 | 1 | 163.000 | 402 | 13,8 | 182,00 |
| long-context | 131.072 | 256 | 1 | 1 | 338.000 | 388 | 13,8 | 357,00 |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p300x2, con malla `(4, 1)`, es decir, dos placas P300 con cuatro chips Blackhole. No se documenta soporte para GPU convencionales ni para otras configuraciones de Tenstorrent.
- Almacenamiento: aproximadamente 360 GB para el checkpoint y unos 64 GiB adicionales para la caché de expertos convertida que se escribe en el primer arranque.
- VRAM: no aplica en el sentido habitual, al no ejecutarse sobre GPU; no se dispone de cifra de memoria por chip.
- Despliegue: mediante la CLI de Tenstorrent (`tt serve tt-hous/qwen3.8-flash-next`) o `tt-model serve tt-hous/qwen3.8-flash-next`, con Docker como requisito. El servidor expone una API compatible con OpenAI en el puerto 20000 o el siguiente libre.
- Arranque: la primera ejecución compila kernels para el dispositivo, lo que tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput: según la tabla de perfiles anterior, el TTFT va de 340 ms con 128 tokens de entrada a 338.000 ms con 131.072 tokens; la decodificación se sitúa en 24,3 tokens por segundo con entradas cortas y baja a 13,8 tokens por segundo a partir de 4.096 tokens de entrada. La concurrencia máxima es de una secuencia.
- vLLM, llama.cpp, Ollama y TGI no están soportados para este paquete; el despliegue es específico de Tenstorrent mediante su plugin de vLLM.

## Comparativa con modelos similares

No se dispone de datos de comparación directa con otros paquetes de despliegue del mismo modelo en hardware alternativo, ni de cifras de rendimiento de Qwen3.8-Flash-Next en GPU publicadas en la información proporcionada. La model card de Qwen reporta resultados en GPQA Diamond, LiveCodeBench v6, IFBench, HLE, SWE-bench Pro, SWE-bench Multilingual, DeepSWE 1.1, NL2Repo-Bench, Toolathlon Verified, Agents' Last Exam, CoWorkBench y JobBench, pero ninguno de esos benchmarks se ha ejecutado contra este paquete, por lo que no es posible establecer una comparativa numérica fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tt-hous/qwen3.8-flash-next-p300x2 | 125.000 millones totales, aproximadamente 6.000 millones activos | 262.144 tokens | qwen-community-1.0 | Solo Tenstorrent p300x2 |
| Qwen/Qwen3.8-Flash-Next (checkpoint base) | 125.000 millones totales, aproximadamente 6.000 millones activos | No disponible en la información proporcionada | qwen-community-1.0 | Pesos en Hugging Face, revisión `f5d08274` |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo texto: las peticiones con imagen o vídeo no están soportadas.
- Concurrencia de una única secuencia: no es adecuado para cargas de producción con múltiples usuarios simultáneos.
- Cuantización BFP4 en los expertos enrutados: implica una pérdida de fidelidad frente a BF16, con un acuerdo top-1 del 96,3 % en decodificación y del 88,8 % en prefill. Los errores pueden acumularse en tareas sensibles a la precisión numérica.
- Muestreo en host para peticiones con temperatura positiva, penalizaciones, `logprobs`, `seed`, `min_p`, `logit_bias`, `bad_words`, `allowed_token_ids` o salida estructurada, con un coste de unos 18 ms adicionales por token.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de tasas de alucinación para este paquete; el único benchmark de tarea ejecutado es GSM8K.
- Idiomas: la model card no declara una lista oficial de idiomas soportados; la evaluación cubre inglés, chino y japonés, pero no hay garantía de cobertura para otros.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con condiciones específicas, no una licencia permisiva estándar; debe revisarse el texto completo antes de cualquier uso comercial.
- Dependencia de hardware propietario: requiere Tenstorrent p300x2 y la CLI `tt` o `tt-model`, además de Docker y unos 360 GB de disco más 64 GiB de caché.
- Tiempo de arranque elevado en el primer despliegue por la compilación de kernels y la conversión de la caché de expertos.
- La model card original está truncada en la sección de limitaciones, por lo que pueden existir advertencias adicionales no recogidas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/tt-hous/qwen3.8-flash-next-p300x2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
