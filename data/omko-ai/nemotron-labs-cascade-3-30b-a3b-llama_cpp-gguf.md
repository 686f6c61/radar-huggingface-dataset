# omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) con arquitectura hibrida Mamba-2, desarrollado por NVIDIA Labs, orientado a programacion agentica y uso de herramientas. El modelo base cuenta con 31.577.940.288 parametros totales y una ventana de contexto que, segun la model card, alcanza hasta 1.048.576 tokens, lo que lo situa en la categoria de contexto ultralargo.

La ficha corresponde a una cuantizacion GGUF publicada por el usuario omko-ai (Omko), disenada para ejecutarse en llama.cpp. El repositorio ofrece tres variantes cuantizadas (Q2_0 de 9,7 GB, Q2_0 de 12,8 GB y Q4_0 de 19,2 GB) que permiten ejecutar el modelo en GPUs de consumo de 12, 16 y 24 GB respectivamente, manteniendo el contexto completo de 131.072 o 262.144 tokens segun la variante.

La relevancia de esta publicacion radica en que demuestra que un modelo MoE de 30B con arquitectura hibrida Mamba-2 puede desplegarse en hardware de consumo con cuantizacion agresiva de 2 bits, conservando una fidelidad alta respecto al modelo original en BF16 (89,4% de coincidencia en el siguiente token para la variante de 12,8 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 / MoE / atencion (mixture-of-experts) |
| Parametros totales | 31.577.940.288 (aproximadamente 31,6B) |
| Parametros activos | No disponible (denominacion A3B sugiere aproximadamente 3B activos, sin confirmar en la informacion) |
| Longitud de contexto | Hasta 1.048.576 tokens (segun la model card); configuraciones practicas de 131.072 y 262.144 tokens |
| Tipos de cuantizacion | Q2_0 (9,7 GB y 12,8 GB), Q4_0 (19,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | OOML (Other Open Model License) |
| Formato de pesos | GGUF |
| Runtime | llama.cpp build b13489 o superior |
| Entrada | Solo texto |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas Mamba-2 (modelos de espacio de estados) con capas de atencion y una estructura de mezcla de expertos (MoE). La denominacion "Cascade-3" y el sufijo "A3B" indican que se trata de un MoE con aproximadamente 3.000 millones de parametros activos por token sobre un total de 31,6B. La combinacion de Mamba-2 con atencion busca reducir el coste computacional del contexto largo, permitiendo ventanas de hasta 1.048.576 tokens sin el crecimiento cuadratico tipico de la atencion completa.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo esta orientado a "agentic coding and tool use", lo que sugiere un ajuste especifico para tareas de programacion y llamada a herramientas. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o MTP (multi-token prediction); de hecho, la model card indica explicitamente "no MTP" y "no vision" en las configuraciones soportadas.

## Capacidades

- Generacion de texto en modalidad conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolucion de problemas, segun los datasets de evaluacion citados (chat, coding, tool-use, math y multilingual).
- Generacion de codigo y asistencia a la programacion en contexto agentico.
- Soporte de tool calling / function calling, segun la orientacion declarada del modelo.
- Razonamiento multi-paso y uso en agentes, segun la model card.
- Capacidades multilingues, inferidas de la presencia de datasets multilingues en la evaluacion de cuantizacion.
- Contexto ultralargo de hasta 1.048.576 tokens, adecuado para repositorios completos o documentos extensos.
- Entrada solo texto: no soporta vision ni audio en estas builds.
- No incluye MTP (multi-token prediction) en las configuraciones soportadas.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede mantener conversaciones multi-turno con contexto de 131.072 o 262.144 tokens, lo que permite cargar archivos completos o varios modulos de un repositorio y responder consultas de refactorizacion o depuracion sin perder el hilo.
- Agentes autonomos de uso de herramientas: gracias al soporte de tool calling y razonamiento multi-paso, puede integrarse en flujos donde el modelo decide que funcion invocar, interpreta el resultado y continua la tarea, con la ventaja de ejecutarse en una GPU de 16 GB.
- Generacion de codigo en pipelines de CI/CD: la variante Q4_0 de 19,2 GB cabe en una GPU de 24 GB y puede servir como servicio local OpenAI-compatible (llama-server) para generar parches, tests o revisiones de codigo en entornos con requisitos de privacidad.
- Analisis de documentacion tecnica extensa: con 262.144 tokens de contexto en 16 GB, el modelo puede procesar manuales, especificaciones o bases de codigo completas y responder preguntas sobre ellas sin fragmentacion.
- Atencion al cliente tecnica automatizada: el contexto largo permite arrastrar el historial completo de una incidencia, tickets previos y documentacion asociada en una sola conversacion multi-turno.
- Evaluacion y prototipado en investigacion: la disponibilidad de cuantizaciones Q2_0 y Q4_0 con metricas de fidelidad (same top token y mean KLD) permite a investigadores comparar el impacto de la cuantizacion en tareas reales sin necesidad de GPUs de datacenter.
- Despliegue en entornos con GPU de consumo: la variante Q2_0 de 9,7 GB cabe en una GPU de 12 GB con 131.072 tokens de contexto, habilitando inferencia local de un MoE de 31,6B en estaciones de trabajo modestas.
- Servicio local compatible con OpenAI: llama-server expone una API en `http://localhost:8080/v1`, lo que facilita sustituir llamadas a APIs externas por inferencia local en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion frente al modelo original en BF16, medidas sobre 316.291 tokens procedentes de 200 prompts de datasets publicos de chat, codigo, tool-use, matematicas y multilingue:

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| Omko Q2_0 9.7GB | 9,70 | 87,7% | 0,162 |
| netprojects LayerFit-Q2_0 | 9,72 | 82,7% | 0,301 |
| Omko Q2_0 12.8GB | 12,80 | 89,4% | 0,123 |
| netprojects LayerFit-Q2_0_M | 13,85 | 87,6% | 0,160 |
| Omko Q4_0 | 19,20 | 95,8% | 0,020 |
| netprojects LayerFit-IQ4_NL | 17,98 | 93,8% | 0,042 |
| 0xref FiskQ-IQ4_NL | 18,53 | 94,2% | 0,037 |
| Jpluethe cascade-3-Q4_0-experts-Q8_0 | 18,90 | 95,4% | 0,024 |

Segun la model card, "same top token" mide la frecuencia con la que la build elige el mismo siguiente token que el modelo original, y "mean KLD" mide la divergencia de las probabilidades del siguiente token respecto al original sobre los 1.024 tokens mas probables (menor es mejor). Todas las builds se ejecutaron con el mismo texto, la misma version de llama.cpp y los mismos ajustes.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,7 GB (Q2_0 9.7GB), 12,8 GB (Q2_0 12.8GB) y 19,2 GB (Q4_0), segun la model card.
- GPU recomendadas: cualquier GPU o CPU soportada por llama.cpp; la model card cita explicitamente configuraciones con GPU de 12 GB, 16 GB y 24 GB.
- Cabe en GPU de consumo: si. Q2_0 9.7GB en 12 GB con 131.072 tokens de contexto; Q2_0 12.8GB en 16 GB con 262.144 tokens; Q4_0 en 24 GB con 262.144 tokens.
- Opciones de despliegue: llama.cpp (build b13489 o superior) mediante `llama-server`, con API compatible con OpenAI en `http://localhost:8080/v1`. La model card menciona builds para Linux y Windows con Vulkan (`ubuntu-vulkan-x64`, `win-vulkan-x64`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados por la model card: `--temp 1.0 --top-p 0.95 --top-k 0`.

## Comparativa con modelos similares

La informacion disponible solo permite comparar las builds cuantizadas entre si frente al modelo original en BF16, no frente a otros modelos de la misma categoria. La model card indica que las builds se compararon con "cinco otras builds publicas" de similar tamano, pero no se identifican modelos alternativos de otros autores.

| Aspecto | Omko Q2_0 12.8GB | netprojects LayerFit-Q2_0_M | Omko Q4_0 | netprojects LayerFit-IQ4_NL |
|---|---|---|---|---|
| Tamano (GB) | 12,80 | 13,85 | 19,20 | 17,98 |
| Same top token | 89,4% | 87,6% | 95,8% | 93,8% |
| Mean KLD | 0,123 | 0,160 | 0,020 | 0,042 |
| Contexto practico | 262.144 tokens en 16 GB | No disponible | 262.144 tokens en 24 GB | No disponible |

No se dispone de comparativa con modelos de otros autores (por ejemplo, otros MoE de 30B) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrada solo texto: estas builds no soportan vision ni audio.
- No incluye MTP (multi-token prediction) en las configuraciones soportadas, lo que puede limitar el throughput frente a variantes con decodificacion especulativa.
- La cuantizacion Q2_0 introduce una divergencia medible respecto al original (mean KLD de 0,123 en la variante de 12,8 GB y 0,162 en la de 9,7 GB); para tareas sensibles a la precision conviene usar Q4_0 (mean KLD de 0,020).
- La model card no documenta sesgos conocidos ni tasas de alucinacion.
- No se especifican los idiomas soportados; la evaluacion incluye datasets multilingues, pero no hay lista oficial de idiomas.
- Licencia OOML (Other Open Model License): es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion reciente y sin validacion comunitaria amplia.
- Requiere llama.cpp build b13489 o superior; versiones anteriores pueden no soportar la arquitectura hibrida Mamba-2/MoE.
- El contexto maximo de 1.048.576 tokens es una capacidad declarada del modelo base; las configuraciones practicas documentadas en GPU de consumo se limitan a 131.072 o 262.144 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Nemotron-Labs-Cascade-3-30B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina de releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Receta de cuantizacion (Omko Fit v1): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
