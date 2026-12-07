# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la coleccion de cuantizaciones GGUF del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo original cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y esta disenado para generacion de texto conversacional. Esta publicacion no es un modelo nuevo, sino una escalera de cuantizaciones calibradas con imatrix que va desde Q2_K (3,91 GB) hasta Q8_0 (9,79 GB), pensada para facilitar el despliegue en hardware de consumo y estaciones de trabajo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B en GPUs consumer con perdidas de calidad medibles y documentadas. El autor proporciona metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir la cuantizacion adecuada segun el presupuesto de VRAM y la tolerancia a la degradacion. La licencia MIT del modelo base facilita el uso comercial sin restricciones adicionales.

La informacion disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, idiomas, benchmarks de tareas) es limitada en la model card proporcionada. Esta ficha se centra en lo que si esta documentado: las cuantizaciones, sus metricas de fidelidad y los requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 9B, no confirmado) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el base model en safetensors |
| Tamano del repo | 49,2 GB |
| Calibracion | imatrix |
| Commit del modelo base | 489cb979 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ornith-ai/Ornith-1.5-9B en la documentacion proporcionada. El recuento de parametros (9,2B) y la etiqueta de pipeline (text-generation) son los unicos datos confirmados. No se especifica si emplea atencion estandar, atencion lineal, mezcla de expertos (MoE) u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion: Xylolabs ha generado la escalera GGUF con calibracion imatrix y ha evaluado cada variante frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out). Este es un detalle tecnico relevante porque la calibracion imatrix suele mejorar la fidelidad de las cuantizaciones de baja tasa de bits (Q2_K, Q3_K_M, IQ4_XS) respecto a metodos sin calibracion.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation, tag: conversational).
- Compatible con endpoints (tag: endpoints_compatible), lo que sugiere integracion con infraestructura de inferencia tipo API.
- Ejecutable en llama.cpp mediante `llama-cli -hf Xylolabs/Ornith-1.5-9B-GGUF:Q4_K_M`.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue: no disponibles en la informacion proporcionada.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la variante Q8_0 (9,79 GB) el modelo cabe en una RTX 4090 o 3090 de 24 GB con contexto de 32K, lo que permite ejecutar un modelo de 9B con calidad casi identica a BF16 (98,06% de acuerdo top-1 en WikiText-2) sin depender de la nube.
- Prototipado rapido en portatiles con GPU consumer: la variante Q4_K_M (5,78 GB) mantiene un 89,07% de acuerdo top-1 en WikiText-2 y cabe en GPUs de 8-12 GB, adecuada para desarrollo de aplicaciones conversacionales.
- Evaluacion de fidelidad de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo de investigacion comparar el impacto de la cuantizacion en tareas de generacion antes de comprometerse con un despliegue en produccion.
- Servicio de chat con contexto largo: el contexto de 32K documentado permite gestionar conversaciones multi-turno o documentos extensos en una sola ventana, util para asistentes de documentacion interna.
- Inferencia en Apple Silicon: la tabla de hardware incluye Mac Studio M5 Max con 128 GB, lo que permite ejecutar Q8_0 con contexto completo en hardware de escritorio de Apple.
- Integracion en pipelines llama.cpp existentes: al ser GGUF nativo, se puede incorporar en herramientas que ya consumen este formato (llama.cpp server, interfaces compatibles) sin conversion adicional.
- Uso comercial sin restricciones: la licencia MIT del modelo base permite integrar el modelo en productos propietarios, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,91 GB | 0,369735 | 75,10% | 0,332749 | 76,33% |
| Q3_K_M | 4,74 GB | 0,140596 | 84,87% | 0,129023 | 85,13% |
| IQ4_XS | 5,33 GB | 0,057865 | 90,86% | 0,047032 | 90,88% |
| Q4_K_S | 5,49 GB | 0,090474 | 88,75% | 0,060145 | 89,75% |
| Q4_K_M | 5,78 GB | 0,086419 | 89,07% | 0,055736 | 90,20% |
| Q5_K_M | 6,64 GB | 0,071174 | 90,65% | 0,035467 | 92,34% |
| Q6_K | 7,56 GB | 0,011562 | 96,26% | 0,005605 | 96,79% |
| Q8_0 | 9,79 GB | 0,004728 | 98,06% | 0,002012 | 98,22% |

Observacion: IQ4_XS ofrece mejor fidelidad que Q4_K_S y Q4_K_M a menor tamano, lo que sugiere que la calibracion imatrix favorece especialmente a las cuantizaciones de 4 bits con mezcla de precision. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~4 GB (Q2_K) hasta ~10 GB (Q8_0) solo para pesos; anadir espacio para KV cache segun contexto (32K incrementa el uso de memoria de forma notable).
- GPUs recomendadas por el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto 32K.
- Cabe en GPU consumer: si, Q4_K_M (5,78 GB) y Q5_K_M (6,64 GB) caben en GPUs de 8-12 GB; Q8_0 requiere 12-16 GB o mas para contexto completo.
- Opciones de despliegue: llama.cpp (documentado), y por extension cualquier frontend compatible con GGUF (llama.cpp server, interfaces que acepten GGUF). vLLM, TGI u Ollama no se mencionan explicitamente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, ni de benchmarks de tareas que permitan una comparacion rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se recomienda evaluar el modelo en el dominio de aplicacion antes de produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; inherente a modelos generativos de esta escala.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La cuantizacion Q2_K presenta una degradacion notable (75,10% de acuerdo top-1 en WikiText-2); no se recomienda para tareas sensibles a la fidelidad.
- Las metricas KL y top-1 son medidas de fidelidad respecto al BF16, no de calidad absoluta en tareas; un acuerdo alto no garantiza buen rendimiento en razonamiento o codigo.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base original (ornith-ai/Ornith-1.5-9B) por si impone condiciones adicionales.
- El contexto de 32K aparece en la tabla de hardware; no se confirma si es el maximo nativo del modelo base.
- No se documentan capacidades de tool calling, agentes o vision; no asumirlas en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio del autor (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
