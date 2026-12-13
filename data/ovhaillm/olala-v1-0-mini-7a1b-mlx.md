# OVHaiLLM/Olala-v1.0-mini-7A1B-MLX

## Resumen

Olala-v1.0-mini-7A1B-MLX es la version cuantizada en formato MLX del modelo Olala-v1.0-mini-7A1B, desarrollado por OVHaiLLM (OVHcloud). Se trata de un modelo de generacion de texto de arquitectura hibrida que combina capas Mamba-3 con atencion y mezcla de expertos (MoE), disenado especificamente para inferencia local en Macs con Apple Silicon. El modelo base tiene 7.000 millones de parametros totales y 1.000 millones de parametros activos por token, de ahi la denominacion 7A1B.

La relevancia de esta publicacion radica en que OVHcloud ofrece una implementacion optimizada con kernels Metal personalizados para las capas Mamba-3, atencion y MoE, lo que permite ejecutar el modelo en un MacBook Air de 16 GB con la cuantizacion mixta de 5/6 bits (5,4 GB) a aproximadamente 86 tokens por segundo. Ademas, soporta razonamiento con cuatro niveles de esfuerzo y tool calling a traves de un servidor compatible con la API de OpenAI.

El modelo cubre 38 idiomas, incluyendo castellano, catalan y euskera, y se distribuye bajo licencia Apache 2.0. Es importante senalar que estos pesos requieren un fork propio de mlx-engine: ni mlx-lm upstream ni LM Studio soportan aun la arquitectura `olala`, por lo que no se pueden cargar con las herramientas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 + atencion + MoE (arquitectura `olala`) |
| Parametros totales | 7.000 millones (7A) |
| Parametros activos | 1.000 millones (1B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, 8-bit (grupo 64), mixta 5/6-bit (expertos enrutados 5-bit, resto 6-bit, grupo 64), mixta 4/8-bit (expertos enrutados 4-bit grupo 32, resto 8-bit grupo 64) |
| Idiomas soportados | 38 idiomas: en, zh, fr, de, it, ja, ru, es, pl, pt, nl, el, tr, cs, uk, hu, ro, ko, ar, fi, sv, no, da, bg, sk, hr, lt, sl, bs, he, et, ca, lv, ka, sr, sq, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (carpetas bf16, q8, q5e6, q4e8) |

## Arquitectura y entrenamiento

La arquitectura `olala` es hibrida: combina capas de espacio de estados Mamba-3 con capas de atencion y capas de mezcla de expertos (MoE). El modelo totaliza 7.000 millones de parametros pero solo activa 1.000 millones por token gracias al enrutamiento de expertos, lo que reduce el coste computacional de la inferencia. Esta combinacion busca aprovechar la eficiencia de Mamba-3 en secuencias largas, la precision de la atencion en tareas de recuperacion y la capacidad de los expertos para especializarse.

La version MLX incorpora kernels Metal personalizados para las capas Mamba-3, atencion y MoE, lo que explica que supere a llama.cpp en velocidad sobre Mac. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo soporta razonamiento con cuatro niveles de esfuerzo configurables.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con cuatro niveles de esfuerzo configurables.
- Tool calling / function calling a traves de un servidor compatible con la API de OpenAI.
- Capacidades multilingues en 38 idiomas, con soporte de castellano, catalan y euskera.
- Inferencia local optimizada en Apple Silicon mediante kernels Metal personalizados.
- Integracion con pipelines de agentes y razonamiento multi-paso (segun los tags del modelo).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno directamente en un MacBook Air de 16 GB con la cuantizacion q5e6 (5,4 GB), sin necesidad de conexion a la nube ni GPU dedicada.
- Automatizacion de agentes con tool calling: al exponer un servidor compatible con OpenAI, se puede integrar en frameworks de agentes que invoquen funciones externas (APIs, bases de datos, calculadoras) en flujos multi-paso.
- Razonamiento con esfuerzo ajustable: los cuatro niveles de esfuerzo permiten equilibrar latencia y profundidad de razonamiento segun la tarea, desde respuestas rapidas hasta analisis detallados.
- Procesamiento multilingue en produccion: con 38 idiomas soportados, es adecuado para aplicaciones de atencion al cliente o traduccion que requieran cobertura linguistica amplia, incluyendo lenguas minoritarias europeas.
- Prototipado y desarrollo offline: desarrolladores que trabajen en entornos sin acceso a la nube pueden desplegar el modelo localmente para pruebas de concepto y desarrollo de aplicaciones.
- Generacion de codigo asistida: aunque no se detalla un benchmark especifico, el soporte de tool calling y razonamiento permite integrarlo en asistentes de programacion que consulten documentacion o ejecuten herramientas.
- Investigacion en arquitecturas hibridas: al ser un modelo abierto con arquitectura Mamba-3+MoE, sirve como base para estudiar el comportamiento de modelos hibridos en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de rendimiento en inferencia local: aproximadamente 86 tokens por segundo en un MacBook Air M5 de 16 GB con la cuantizacion mixta 5/6-bit (5,4 GB), y una velocidad superior a llama.cpp en Mac gracias a los kernels Metal personalizados.

## Requisitos de hardware

- VRAM/memoria unificada estimada segun cuantizacion: bf16 13,6 GB; q8 7,2 GB; q5e6 4,9 GB; q4e8 5,75 bits por peso (tamano no especificado en la informacion disponible).
- GPU recomendadas: Apple Silicon (M-series). El modelo esta disenado para Macs; no se mencionan GPUs NVIDIA en la informacion disponible.
- Cabe en consumer hardware: si, en un MacBook Air M5 de 16 GB con la cuantizacion q5e6.
- Opciones de despliegue: fork propio de mlx-engine (obligatorio); mlx-lm upstream y LM Studio no soportan la arquitectura `olala`. Servidor compatible con la API de OpenAI incluido en el fork.
- Latencia y throughput: aproximadamente 86 tokens/s en MacBook Air M5 de 16 GB con q5e6.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B-MLX | 7B | 1B | no disponible | Apache 2.0 | MLX (fork mlx-engine) |
| Olala-v1.0-mini-7A1B (base) | 7B | 1B | no disponible | Apache 2.0 | Pesos originales |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork propio de mlx-engine: los pesos no se pueden cargar con mlx-lm upstream ni con LM Studio, lo que limita la portabilidad y complica el despliegue en produccion.
- Solo para Apple Silicon: la version MLX esta pensada exclusivamente para Macs; no hay soporte documentado para GPUs NVIDIA u otras plataformas en esta publicacion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta o inventada; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada; aunque se listan 38 idiomas, no se detalla la calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el requisito del fork de mlx-engine debe tenerse en cuenta para la cadena de dependencias.
- Madurez: el modelo tiene muy pocas descargas (0) y pocos likes (8), lo que sugiere una adopcion temprana y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (version MLX): https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B-MLX
- Hugging Face (modelo base): https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- AI Endpoints (catalogo OVHcloud): https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/olala-v1-0-mini-7a1b/
- Playground: https://olala.ovh.com
- Informe tecnico (PDF): https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B/blob/main/Olala-v1.0-mini.pdf
