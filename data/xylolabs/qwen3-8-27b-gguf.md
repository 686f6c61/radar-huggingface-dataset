# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen3.8-27B, preparada por Xylolabs para su uso con llama.cpp en CUDA, Metal y CPU. El modelo base es un modelo multimodal de tipo image-text-to-text con 26.895.998.464 parametros en pesos completos (aproximadamente 26,9 mil millones), orientado a conversacion y razonamiento con soporte de entrada de imagen mediante un proyector de vision separado (`mmproj`).

El repositorio publica 15 variantes de cuantizacion desde Q8_0 (29,047 GB) hasta IQ1_S (6,192 GB), con metricas de divergencia KL frente a los pesos BF16 de referencia sobre WikiText-2, un conjunto held-out y un conjunto de chat. Incluye ademas un recuento de respuestas correctas sobre 33 preguntas directas y 7 de razonamiento (etiquetas think), lo que permite elegir el nivel de compresion segun la memoria disponible sin perder de vista la degradacion de calidad.

Su relevancia practica reside en que permite ejecutar un modelo de ~27B con capacidad de vision en hardware de consumo mediante cuantizaciones de 4 bits (Q4_K_M, 16,564 GB) o inferiores, manteniendo licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp y `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; este repositorio solo contiene cuantizaciones GGUF) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en GGUF (`mmproj-Qwen3.8-27B-Q8_0.gguf`, `mmproj-Qwen3.8-27B-F16.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la documentacion proporcionada: no se detalla si emplea transformer denso, MoE o una arquitectura hibrida, ni el numero de capas, dimensiones o mecanismo de atencion. Tampoco se indican datos de entrenamiento (tokens, composicion del dataset, RLHF, DPO u otras etapas de alineamiento).

Lo que si documenta el repositorio es el proceso de cuantizacion: los pesos se convirtieron a GGUF y se cuantizaron con distintas tecnicas segun la variante. Las versiones Q5_K_M y Q6_K se reconstruyeron el 2026-12-06 con OBS y GPTQ; IQ3_S se reemplazo el 2026-12-02; e IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S se reconstruyeron el 2026-12-20 usando una nueva importance matrix junto con GPTQ para los pesos del MLP y de la atencion completa. El repositorio incluye tambien cuantizaciones con sufijo `imat` (importance matrix), como IQ4_XS-imat.

La evaluacion de precision se realiza contra los pesos BF16 como referencia, midiendo divergencia KL en WikiText-2, en un conjunto held-out y en un conjunto de chat, ademas de un recuento de aciertos sobre 33 preguntas directas y 7 de razonamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento activable o desactivable mediante `--chat-template-kwargs '{"enable_thinking":false}'` (etiquetas think).
- Entrada de imagen (pipeline image-text-to-text) mediante el proyector de vision `mmproj`, en variantes Q8_0 (0,629 GB) y F16 (0,928 GB).
- Razonamiento multi-paso en modo thinking, evaluado en el conjunto de 7 preguntas de razonamiento del propio repositorio.
- Soporte multilingue limitado a ingles y coreano segun los metadatos del modelo.
- Compatibilidad con `llama-cli` y `llama-server` de llama.cpp (build b12343 o posterior), incluyendo `--jinja` para plantillas de chat.
- Ejecucion en CUDA, Metal y CPU.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con entrada de imagen: usando `llama-server` con `--mmproj mmproj-Qwen3.8-27B-Q8_0.gguf`, el modelo puede responder preguntas sobre imagenes en un entorno sin dependencia de la nube, con cuantizaciones Q4_K_M (16,564 GB) o Q5_K_M (19,869 GB) que caben en GPUs de consumo de 24 GB.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes IQ2_S (8,423 GB) e IQ1_M (6,729 GB) permiten ejecutar el modelo en CPU o en GPUs con poca VRAM; IQ2_S mantiene 33/33 + 7/7 respuestas correctas segun la tabla del autor, aunque con KL mas alta.
- Razonamiento por lotes con modo thinking: activando el modo de pensamiento por defecto, el modelo puede resolver problemas que requieren cadenas de razonamiento; el repositorio mide explicitamente 7 preguntas de razonamiento para validar que las cuantizaciones bajas no degraden esta capacidad.
- Integracion en pipelines de desarrollo con llama.cpp: al ser GGUF y funcionar con `llama-cli` y `llama-server`, puede incrustarse en scripts de automatizacion o servicios HTTP internos con `--jinja` y control de contexto (`-c`).
- Evaluacion comparativa de cuantizaciones: los datos de KL (WikiText-2, held-out, chat) y el recuento de respuestas permiten a un equipo elegir el punto de equilibrio entre tamano (de 6,192 GB a 29,047 GB) y fidelidad respecto a BF16 para su caso concreto.
- Prototipado multimodal en investigacion: con los proyectores `mmproj` Q8_0 y F16, se puede experimentar con tareas image-text-to-text en ingles y coreano sin infraestructura de servidor dedicada.
- Servicio de chat en coreano e ingles: los idiomas declarados (en, ko) lo hacen adecuado para atencion en esos dos idiomas, siempre que el contexto se mantenga dentro de la ventana configurada en `-c`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Held-out KL | Chat KL | Respuestas correctas |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 0,001067 | 0,002304 | no disponible |
| Q6_K | 24,168 GB | 0,001277 | 0,002040 | 0,002421 | no disponible |
| Q5_K_M | 19,869 GB | 0,003144 | 0,006067 | 0,006818 | no disponible |
| Q4_K_M | 16,564 GB | 0,007451 | 0,018714 | 0,014151 | 33/33 + 7/7 |
| Q4_K_S | 15,342 GB | 0,011513 | 0,027577 | 0,017392 | no disponible |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 0,032699 | 0,032862 | no disponible |
| Q3_K_M | 13,142 GB | 0,024496 | 0,061258 | 0,035113 | no disponible |
| IQ3_M | 12,595 GB | 0,027598 | 0,066934 | 0,039330 | no disponible |
| IQ3_S | 12,041 GB | 0,034623 | 0,080145 | 0,049603 | no disponible |
| Q2_K | 9,949 GB | 0,083321 | 0,182746 | 0,106677 | no disponible |
| IQ2_S | 8,423 GB | 0,149495 | 0,265675 | 0,219568 | 33/33 + 7/7 |
| IQ2_XS | 7,626 GB | 0,208699 | 0,356363 | 0,341042 | 31/33 + 7/7 |
| IQ2_XXS | 7,206 GB | 0,252642 | 0,422744 | 0,416447 | 29/33 + 6/7 |
| IQ1_M | 6,729 GB | 0,347792 | 0,524734 | 0,459252 | 31/33 + 7/7 |
| IQ1_S | 6,192 GB | 0,507723 | 0,706863 | 0,752243 | 22/33 + 5/7 |

Notas del autor: las variantes marcadas con asterisco estan por debajo de 4,5 bpw y estan destinadas a entornos con memoria limitada; los valores de Chat KL marcados con daga tienen solapamiento entre el texto de calibracion y el texto de prueba de chat, por lo que deben compararse en WikiText-2 y held-out. El BF16 de referencia obtiene 33 + 7 respuestas correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el proyector de vision y la cache KV. Desde 6,192 GB (IQ1_S) hasta 29,047 GB (Q8_0) solo para los pesos; el `mmproj` anade 0,629 GB (Q8_0) o 0,928 GB (F16).
- GPU recomendadas: no disponible en la informacion proporcionada (el autor no lista modelos concretos de GPU).
- Encaje en GPU de consumo: Q4_K_M (16,564 GB) y Q4_K_S (15,342 GB) caben en GPUs de 24 GB; IQ4_XS-imat (15,309 GB), Q3_K_M (13,142 GB), IQ3_M (12,595 GB) e IQ3_S (12,041 GB) caben en GPUs de 16 GB; Q2_K (9,949 GB) e IQ2_S (8,423 GB) caben en GPUs de 12 GB; las variantes IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S (de 7,626 GB a 6,192 GB) pueden caber en GPUs de 8 GB, siempre dejando margen para la cache KV.
- Opciones de despliegue: llama.cpp (build b12343 o posterior) con `llama-cli` y `llama-server`, en CUDA, Metal o CPU; el comando de ejemplo usa `-ngl 99` para descargar todas las capas en GPU y `-c 8192` de contexto.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica referencia interna es el propio modelo base Qwen/Qwen3.8-27B en BF16, frente al cual se miden las divergencias KL de la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-GGUF | ~26,9B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~26,9B | no disponible | Apache 2.0 (segun el repositorio derivado) | pesos originales en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en el repositorio; las metricas publicadas miden fidelidad frente a BF16, no veracidad.
- Limitaciones de idioma: solo se declaran ingles y coreano; no hay soporte declarado de castellano.
- Limitaciones de contexto: la longitud de contexto del modelo base no se especifica; el ejemplo de ejecucion usa 8192 tokens, por lo que ventanas mayores requeriran mas memoria para la cache KV.
- Degradacion por cuantizacion: por debajo de 4,5 bpw la divergencia KL crece de forma marcada; IQ1_S (6,192 GB) baja a 22/33 + 5/7 respuestas correctas frente a 33/33 + 7/7 de Q4_K_M y BF16.
- Advertencia de calibracion: los valores de Chat KL marcados con daga tienen solapamiento entre calibracion y prueba, por lo que no son directamente comparables.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el autor indica que solo convirtio y cuantizo los pesos, por lo que las condiciones del modelo base Qwen/Qwen3.8-27B deben verificarse en su repositorio original.
- Requisito de version: se necesita llama.cpp b12343 o posterior; versiones anteriores pueden no cargar correctamente las plantillas de chat (`--jinja`) o el proyector de vision.
- Modo thinking: si no se desactiva explicitamente, el modelo realiza una pasada de razonamiento (etiquetas think) que aumenta la latencia y el consumo de tokens.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release b12343 de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Repositorio de herramientas de cuantizacion (referenciado en los assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/BENCHMARKS.md
