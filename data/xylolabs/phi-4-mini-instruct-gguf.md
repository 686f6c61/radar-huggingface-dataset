# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es una colección de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs. El modelo base es un transformer denso de aproximadamente 3.836 millones de parámetros (3,84 mil millones) desarrollado por Microsoft, y esta versión lo empaqueta para su uso con llama.cpp en una escala de cuantizaciones que va desde Q2_K (1,73 GB) hasta Q8_0 (4,08 GB). El objetivo es facilitar el despliegue local del modelo en hardware de consumo y estaciones de trabajo sin necesidad de infraestructura de GPU de datacenter.

La relevancia de esta publicación radica en que ofrece una escala completa de cuantizaciones calibradas con imatrix, acompañadas de una evaluación de divergencia KL frente a la referencia BF16 en WikiText-2 y en prosa reservada. Esto permite al desarrollador elegir el punto de compromiso entre tamaño y fidelidad con datos medidos, en lugar de estimaciones. La ficha del repositorio documenta además el contexto de 32K tokens soportado en el hardware listado.

El modelo base Phi-4-mini-instruct está orientado a generación de texto conversacional e instrucciones, con licencia MIT. Esta versión GGUF conserva esa licencia y añade compatibilidad con endpoints, lo que la hace apta tanto para prototipado local como para servir a través de herramientas compatibles con la API de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 (3,84 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4-mini-instruct de Microsoft, un transformer denso de 3,84 mil millones de parámetros. Esta publicación no entrena un modelo nuevo: realiza la conversión y cuantización del checkpoint `cfbefacb` de microsoft/Phi-4-mini-instruct a formato GGUF para llama.cpp. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se reproducen aquí.

La innovación técnica de esta publicación es la calibración con imatrix de todas las cuantizaciones de la escala, junto con una evaluación de fidelidad frente a la referencia BF16. Se reportan la divergencia KL media y la concordancia top-1 tanto en WikiText-2 como en prosa reservada, lo que permite cuantificar la degradación introducida por cada nivel de compresión. La escala cubre desde Q2_K, pensado para entornos con memoria muy limitada, hasta Q8_0, prácticamente indistinguible de la referencia (KL de 0,003492 en WikiText-2 y 96,28% de top-1).

## Capacidades

- Generación de texto conversacional e instrucciones, al ser una cuantización de un modelo instruct.
- Razonamiento y matemáticas, heredados de las capacidades del modelo base Phi-4-mini-instruct.
- Generación de código, según las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatibilidad con endpoints, según los tags del repositorio.

## Casos de uso

- Despliegue local en estación de trabajo: con la cuantización Q8_0 (4,08 GB) el modelo cabe holgadamente en una RTX 4090 o 3090 de 24 GB y permite trabajar con el contexto completo de 32K tokens, útil para asistentes de código o análisis de documentos largos en local.
- Prototipado rápido en portátil con GPU de consumo: la cuantización Q4_K_M (2,49 GB) permite ejecutar el modelo en tarjetas con 8 GB o menos, adecuada para validar prompts y flujos conversacionales antes de escalar.
- Servicio de inferencia ligero con llama.cpp: gracias a la compatibilidad con endpoints, puede servirse detrás de una API compatible para aplicaciones internas de generación de texto con latencia baja y sin dependencia de la nube.
- Evaluación comparativa de cuantizaciones: la tabla de divergencia KL y top-1 permite elegir de forma justificada el nivel de cuantización según la tolerancia a la degradación, por ejemplo Q5_K_M para un equilibrio entre 2,81 GB y 90,80% de top-1 en prosa reservada.
- Entornos con memoria muy restringida: Q2_K (1,73 GB) permite ejecutar el modelo en dispositivos con poca VRAM o RAM, asumiendo la pérdida de fidelidad documentada (62,98% de top-1 en WikiText-2).
- Integración en pipelines de CI/CD para tareas de texto: al ser un binario GGUF autocontenido y con licencia MIT, puede incorporarse en flujos automatizados de resumen, clasificación o generación de documentación sin coste de licencia.
- Asistentes conversacionales multi-turno: el contexto de 32K tokens permite mantener conversaciones largas con historial extenso en despliegues locales sobre RTX 4090, RTX 6000 Ada o H100.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 0,570776 | 62,98% | 0,597561 | 63,81% |
| Q3_K_M | 2,12 GB | 0,115534 | 82,12% | 0,117640 | 81,85% |
| IQ4_XS | 2,22 GB | 0,069512 | 85,77% | 0,061689 | 86,31% |
| Q4_K_S | 2,35 GB | 0,062877 | 86,02% | 0,051198 | 87,52% |
| Q4_K_M | 2,49 GB | 0,078244 | 83,07% | 0,052753 | 87,79% |
| Q5_K_M | 2,81 GB | 0,051758 | 86,00% | 0,028567 | 90,80% |
| Q6_K | 3,16 GB | 0,045901 | 86,35% | 0,021302 | 92,35% |
| Q8_0 | 4,08 GB | 0,003492 | 96,28% | 0,002365 | 97,02% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,73 GB (Q2_K) y 4,08 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la caché KV para el contexto de 32K tokens.
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí; Q4_K_M (2,49 GB) es apta para tarjetas de 8 GB o menos, y Q8_0 (4,08 GB) para tarjetas de 8-12 GB en adelante.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y herramientas compatibles con GGUF; la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF | 3,84 mil millones | 32K | MIT | GGUF | Cuantizaciones calibradas con imatrix y evaluación KL publicada |
| microsoft/Phi-4-mini-instruct | 3,84 mil millones | no disponible | MIT | safetensors | Modelo base original en BF16 |
| Otros modelos de ~3-4 mil millones | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: Q2_K baja a 62,98% de concordancia top-1 en WikiText-2, por lo que no es adecuada para tareas que exijan alta fidelidad.
- Q4_K_M muestra una top-1 en WikiText-2 (83,07%) inferior a Q4_K_S (86,02%) pese a ser algo mayor; conviene revisar la tabla antes de elegir.
- El modelo base puede alucinar y presenta los sesgos propios de sus datos de entrenamiento; la model card no documenta sesgos específicos.
- Idiomas soportados no documentados en esta publicación; verificar el comportamiento multilingüe antes de usarlo en producción.
- El contexto de 32K requiere memoria adicional para la caché KV; en GPU de 24 GB con Q8_0 el margen es limitado.
- Licencia MIT, lo que permite uso comercial, pero se recomienda revisar los términos del modelo base microsoft/Phi-4-mini-instruct.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput en esta publicación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
