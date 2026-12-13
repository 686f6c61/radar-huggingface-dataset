# tomo-o/elyza-thinking-1.0-llm-jp-4-33b-p300x2-fast

## Resumen

ELYZA-Thinking-1.0-llm-jp-4-33b es un modelo de razonamiento de 33.000 millones de parámetros desarrollado por ELYZA mediante post-entrenamiento sobre la base llm-jp/llm-jp-4-33b-base. Se trata de un decoder-only denso de estilo Llama con 64 capas y un vocabulario de 196.608 tokens, orientado a chat y razonamiento en japonés e inglés. El repositorio descrito aquí no contiene los pesos originales, sino un bundle comunitario no oficial empaquetado por el usuario tomo-o para su despliegue sobre hardware Tenstorrent.

La pieza publicada es una build optimizada de un bundle anterior del mismo autor, con los mismos pesos y salidas idénticas a temperatura 0, pero con mejoras de velocidad de decodificación de entre 1,6 y 2,2 veces para prompts de hasta 4.096 tokens y de hasta 8 veces con el muestreo recomendado. Está empaquetada con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) y se sirve mediante vLLM y el plugin vLLM de Tenstorrent sobre un QuietBox 2 con dos placas p300c (cuatro chips Blackhole, malla P300x2).

Su relevancia es doble: por un lado, expone un modelo de razonamiento japonés de tamaño medio con separación entre traza de pensamiento y respuesta final, y soporte de tool calling; por otro, demuestra un flujo de despliegue reproducible sobre aceleradores Tenstorrent con API compatible con OpenAI, contexto de 65.536 tokens y hasta 32 secuencias concurrentes. Es un bring-up experimental, no verificado por Tenstorrent ni afiliado a ELYZA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, estilo Llama, 64 capas |
| Parametros totales | 33B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japones e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de elyza/ELYZA-Thinking-1.0-llm-jp-4-33b descargados aparte (repo del bundle: 3,9 GB, sin pesos incluidos en la imagen) |
| Vocabulario | 196.608 tokens |
| Hardware objetivo | p300x2 (QuietBox 2, dos placas p300c, cuatro chips Blackhole) |
| Servidor de inferencia | vLLM 0.26.0 + plugin vLLM de Tenstorrent |
| Concurrencia maxima | 32 secuencias |
| Empaquetado | tt-model-manager 0.1.0, manifiesto schema 5.1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 33.000 millones de parámetros con 64 capas y un vocabulario de 196.608 tokens, construido sobre llm-jp/llm-jp-4-33b-base. ELYZA realizó un post-entrenamiento orientado a razonamiento y chat, con separación explícita entre la traza de pensamiento y la respuesta final. La model card del bundle no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos corresponden a la model card original de ELYZA, no incluida en la información disponible.

La innovación de este repositorio no está en el modelo, sino en el empaquetado y el runtime. Se sirve con vLLM y el plugin de Tenstorrent sobre malla P300x2, con dos parsers específicos: un reasoning parser (vllm_plugins/llmjp4_reasoning_parser.py, con dos modificaciones de tomo-o en la ruta de streaming) que devuelve la traza de pensamiento en el campo `reasoning`, y un tool parser (vllm_plugins/llmjp_harmony_tool_parser.py, sin modificar) que devuelve las llamadas como `tool_calls`. El muestreo se ejecuta en el dispositivo, lo que reduce drásticamente la penalización de velocidad frente a decodificación greedy. Respecto al bundle anterior, esta build mejora la decodificación entre 1,6 y 2,2 veces a temperatura 0 y entre 2,5 y 8,0 veces con el muestreo recomendado.

## Capacidades

- Generación de texto y razonamiento en japonés e inglés, con traza de pensamiento separada de la respuesta final.
- Modo de razonamiento explícito: la salida de pensamiento se entrega en `choices[0].message.reasoning` y la respuesta en `content`.
- Tool calling / function calling: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Razonamiento multi-paso orientado a agentes, con contexto de hasta 65.536 tokens.
- Atención a conversaciones multi-turno con hasta 32 peticiones concurrentes.
- Capacidad multilingüe limitada a japonés e inglés.
- Sin soporte de visión ni de audio; el multimodal está explícitamente fuera de alcance.
- Sin soporte de llamadas a herramientas en paralelo (fuera de alcance declarado).

## Casos de uso

- Asistencia conversacional en japonés: el modelo gestiona diálogos multi-turno con hasta 65.536 tokens de contexto, adecuado para atención al cliente o asistentes internos en empresas con operaciones en Japón.
- Razonamiento con traza auditable: al separar `reasoning` y `content`, permite registrar y revisar el proceso de pensamiento en aplicaciones donde la explicabilidad es un requisito, como análisis de normativa o soporte técnico.
- Agentes con tool calling: integrado en un servidor compatible con OpenAI, puede conectarse a funciones externas (consultas a bases de datos, APIs internas) y encadenar varios pasos de razonamiento antes de responder.
- Procesamiento de documentos largos en japonés: con 65.536 tokens de contexto puede resumir o extraer información de contratos, informes o expedientes extensos sin troceado agresivo.
- Evaluación de hardware alternativo: sirve como banco de pruebas para medir latencia y throughput de un modelo de 33B sobre aceleradores Tenstorrent Blackhole frente a GPUs convencionales.
- Despliegue multiusuario en local: con hasta 32 secuencias concurrentes y una velocidad por usuario estable de 37,7 a 43,9 tokens/s (prompts de hasta 1.024 tokens, temperatura 0), es viable para equipos pequeños con requisitos de soberanía de datos.
- Generación de código y matemáticas en contextos japoneses: aunque no se documentan benchmarks específicos, el modelo puede emplearse para asistencia de programación en entornos donde la documentación y los requisitos están en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card del bundle únicamente reporta métricas de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Decodificacion a temperatura 0, prompts hasta 4.096 tokens | 1,6-2,2x mas rapida que el bundle anterior |
| Decodificacion a temperatura 0, prompts hasta 1.024 tokens | 2,0-2,2x mas rapida |
| Decodificacion a temperatura 0, prompts de 16.384-64.000 tokens | 1,3-1,4x mas rapida |
| Decodificacion con muestreo recomendado | 2,5-8,0x mas rapida |
| Velocidad por usuario, 1 a 32 usuarios, temp. 0, prompts hasta 1.024 tokens | 37,7-43,9 tokens/s |
| Velocidad por usuario con muestreo recomendado (prompts de 128 tokens) | 42,4-44,0 tokens/s |
| Penalizacion del muestreo frente a temp. 0 (esta build) | dentro del 0,2 % de 1 a 32 usuarios |
| Penalizacion del muestreo frente a temp. 0 (bundle anterior) | 1,17 a 3,63 veces mas lento |

## Requisitos de hardware

- Hardware objetivo: QuietBox 2 con malla P300x2 (dos placas p300c, cuatro chips Blackhole). No es un modelo desplegable en GPU convencional mediante este bundle.
- VRAM estimada en GPU: no disponible; el bundle está empaquetado exclusivamente para Tenstorrent.
- GPU recomendadas: no aplica para este bundle; para los pesos originales de 33B se requeriría hardware de alta gama (no especificado en la información disponible).
- Cabe en GPU de consumo: no disponible para este bundle; un modelo denso de 33B en cuantización de 4 bits requeriría del orden de 17-20 GB, pero no se documenta soporte de cuantización.
- Opciones de despliegue: `tt serve` o `tt-model serve` (servidor compatible con OpenAI en el puerto 20000), previa descarga con `tt model pull` o `tt-model pull --with-weights`. La primera ejecución compila kernels y tarda varios minutos.
- Throughput: hasta 32 secuencias concurrentes con velocidad por usuario estable (37,7-43,9 tokens/s a temperatura 0).
- Latencia: no se reportan valores de time-to-first-token en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| ELYZA-Thinking-1.0-llm-jp-4-33b (este bundle) | 33B denso | 65.536 | Apache 2.0 | Tenstorrent P300x2 | Razonamiento JP/EN, tool calling, traza separada |
| tomo-o/elyza-thinking-1.0-llm-jp-4-33b-p300x2 (bundle anterior) | 33B denso | 65.536 | Apache 2.0 | Tenstorrent P300x2 | Mismos pesos; 1,6-8x mas lento segun configuracion |
| elyza/ELYZA-Thinking-1.0-llm-jp-4-33b (pesos originales) | 33B denso | no disponible | Apache 2.0 | GPU convencional | Modelo base del bundle; sin empaquetado Tenstorrent |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cognitivo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Bundle comunitario no oficial: no está afiliado ni respaldado por ELYZA, Inc., y Tenstorrent no lo ha verificado; `tt serve` solicita confirmación explícita antes de servirlo.
- Estado experimental: se trata de un bring-up comunitario, no de un producto listo para producción sin validación adicional.
- Sin soporte de tool calling en paralelo ni de entrada multimodal.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de razonamiento; la traza de pensamiento no garantiza la corrección de la respuesta final.
- Reproducibilidad: para obtener la misma salida en días distintos es necesario fijar `conversation_start_date` en `chat_template_kwargs` además de usar temperatura 0.
- Dependencia de hardware específico: requiere Tenstorrent Blackhole y el stack tt-model-manager; no es portable a GPU sin reempaquetado.
- La primera puesta en marcha compila kernels y tarda varios minutos, lo que complica despliegues efímeros.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks publicados impide evaluar su idoneidad frente a alternativas sin pruebas propias.

## Enlaces

- Repositorio del bundle: https://huggingface.co/tomo-o/elyza-thinking-1.0-llm-jp-4-33b-p300x2-fast
- Bundle anterior: https://huggingface.co/tomo-o/elyza-thinking-1.0-llm-jp-4-33b-p300x2
- Pesos originales de ELYZA: https://huggingface.co/elyza/ELYZA-Thinking-1.0-llm-jp-4-33b
- Modelo base llm-jp: https://huggingface.co/llm-jp/llm-jp-4-33b-base
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
