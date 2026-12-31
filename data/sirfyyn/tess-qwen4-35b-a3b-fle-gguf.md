# sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF

## Resumen

Tess-Qwen4-35B-A3B-FLE-GGUF es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario sirfyyn con el objetivo de ejecutar un modelo MoE de 35.896.231.808 parámetros en tarjetas gráficas de consumo de 32, 24 o 16 GB. El modelo base es de arquitectura Mixture of Experts (MoE) con capacidades de visión (pipeline `image-text-to-text`) y soporte de decodificación especulativa mediante cabezas MTP (Multi-Token Prediction). La cuantización incorpora además una modificación de tipo "abliterated": se ha eliminado la dirección de rechazo de los pesos, por lo que el modelo deja de negarse a peticiones que el original rechazaba por motivos de seguridad.

La relevancia de esta ficha radica en dos aspectos técnicos: por un lado, el autor afirma obtener entre un 10 y un 16 % más de fidelidad respecto al modelo original en BF16 que las cuantizaciones de Unsloth del mismo tamaño en tarjeta, gracias a una tabla n-gram (PLE) en BF16 de 38,1 GiB que se lee desde disco mediante mmap; por otro, incluye cabezas draft MTP entrenadas sobre las propias salidas de Tess, con una mejora declarada de entre el 15 y el 26 % en velocidad de decodificación frente a la cabeza MTP original de Qwen. El modelo se distribuye bajo licencia Apache-2.0 y requiere el motor FLE (FastLocalExperts) para aprovechar las optimizaciones de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) del modelo base Qwen4-35B-A3B; cuantización GGUF con soporte de decodificación especulativa MTP y visión |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 64k tokens en las pruebas de rendimiento publicadas (32 GB y 24 GB); 40k en el escenario de 16 GB |
| Tipos de cuantizacion | `mix-ramp-g23-hc16` (archivo de 32 GB), `mix-iq4xs-hc16` (archivo de 24/16 GB); cabezas MTP en Q8_0; tabla PLE en BF16; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture of Experts, con 35.896.231.808 parámetros totales según los metadatos del Hub. La cuantización de sirfyyn se apoya en el soporte upstream de Qwen4 en llama.cpp (PRs #33380 y #33626) y añade optimizaciones propias implementadas en el motor FLE (FastLocalExperts), lanzado en su versión v1.5.0. Entre las innovaciones destacables figura una tabla n-gram (PLE) de 38,1 GiB en BF16 que el autor describe como "full-precision n-gram table", cargada con `--ple` y leída desde disco mediante mmap, lo que según la model card permite acercarse entre un 10 y un 16 % más al modelo original que las cuantizaciones de Unsloth del mismo tamaño en tarjeta (aunque con una tabla de 4 bits el rendimiento sería equivalente).

La decodificación especulativa se implementa mediante cabezas MTP (Multi-Token Prediction) propias, entrenadas sobre las salidas de Tess: la versión MTP v2 (Q8_0) para Tess v1, MTP v3 (Q8_0) para Tess v2 con FLE 2.1.0 o superior, y MTP v4 (Q8_0) para el archivo rápido de 32 GB de Tess v2 con FLE 2.2.0 o superior. El autor declara que estas cabezas son entre un 15 y un 26 % más rápidas que la cabeza MTP original de Qwen. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El proceso de "abliteration" (eliminación de la dirección de rechazo de los pesos) se aplicó antes de la cuantización, lo que constituye una modificación deliberada respecto al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a tareas de agente (el autor la describe como "trained for agents" en la versión v2).
- Razonamiento y ejecución de tareas de agente en varios pasos, con prompts de entre 8k y 33k tokens en las pruebas publicadas.
- Capacidades de visión: el pipeline es `image-text-to-text` y se distribuye un proyector de visión (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,8 GiB) que funciona en todos los tamaños de cuantización.
- Decodificación especulativa mediante cabezas MTP propias entrenadas sobre las salidas del modelo.
- Soporte de tool calling / function calling: no se menciona explícitamente en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo "abliterated": el modelo no rechaza peticiones que el original rechazaría por motivos de seguridad.

## Casos de uso

- Agentes autónomos locales en una sola GPU: el modelo está optimizado para ejecutar tareas de agente con prompts de 8k a 33k tokens, alcanzando 239,5 tok/s en una tarjeta de 32 GB (RTX PRO 4500) y 244,0 tok/s en el equivalente a una RTX 4090 de 24 GB, lo que lo hace adecuado para bucles de razonamiento multi-paso con baja latencia.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: con los expertos enrutados en memoria del sistema y una caché de 9,5 GB en tarjeta, el autor reporta 76,1 tok/s en una RTX PRO 2000 con contexto de 40k, permitiendo uso local en hardware de gama media.
- Análisis de imágenes y documentos con texto: gracias al proyector de visión BF16 incluido, el modelo puede procesar entradas de imagen y texto en todos los tamaños de cuantización, útil para tareas de descripción de imágenes o extracción de información de capturas y diagramas.
- Sustitución de cuantizaciones estándar cuando se prioriza fidelidad: la tabla PLE en BF16 leída desde disco mediante mmap permite acercarse entre un 10 y un 16 % más al modelo original que cuantizaciones de Unsloth del mismo tamaño en tarjeta, un caso relevante para pipelines donde la calidad de generación prima sobre el espacio en disco.
- Investigación sobre decodificación especulativa: las cabezas MTP v2, v3 y v4 entrenadas sobre las salidas de Tess, junto con el vocabulario de 32.768 tokens más frecuentes (`tess-mtp-vocab.txt`), sirven como banco de pruebas para estudiar el impacto de cabezas draft especializadas en el rendimiento de llama.cpp.
- Evaluación de modelos sin restricciones de rechazo: para investigadores que necesitan estudiar el comportamiento de modelos abliterated en entornos controlados, esta cuantización ofrece una versión ejecutable en hardware de consumo del modelo Qwen4-35B-A3B con la dirección de rechazo eliminada.

## Benchmarks y rendimiento

El autor publica datos de velocidad de decodificación en tareas de agente (24 tareas reales con prompts de 8k a 33k tokens, temperatura 1.0, ejecuciones emparejadas A-B-B-A, FLE v1.5.0), comparando con la misma cuantización usando la cabeza MTP original de Qwen con un token draft:

| Tarjeta | Decodificación | Frente a la cabeza MTP de Qwen |
|---|---|---|
| 32 GB, RTX PRO 4500, todo en tarjeta, contexto 64k | 239,5 tok/s | 189,5 → 239,5, +26,4 % (IC 95 %: +20,1 a +32,2) |
| 24 GB, límite de RTX 4090 simulado en la tarjeta de 32 GB, 64k, proyector de visión en CPU | 244,0 tok/s | 194,5 → 244,0, +25,4 % (+19,0 a +33,0) |
| 16 GB, RTX PRO 2000, expertos enrutados en memoria del sistema con caché de 9,5 GB en tarjeta, 40k | 76,1 tok/s | 66,0 → 76,1, +15,4 % (+10,5 a +20,2) |

El autor advierte que la cifra de 24 GB no proviene de una RTX 4090 real: se ocuparon 8 GB de la tarjeta de 32 GB para simular el límite de memoria de una 4090, con un pico de 23,7 GB. Cuatro tokens draft en lugar de tres resultaron aproximadamente un 1,4 % más rápidos en 32 GB en tres ejecuciones, pero sin significación estadística (IC 95 %: -0,6 a +3,6), por lo que las recetas usan tres. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor menciona mediciones de divergencia KL frente a Qwen4-35B-A3B en BF16 sobre cuatro tipos de texto, pero los datos completos no aparecen en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: archivo de 22,9 GiB (`mix-ramp-g23-hc16`) para tarjetas de 32 GB; archivo de 19,6 GiB (`mix-iq4xs-hc16`) para tarjetas de 24 y 16 GB. En el escenario de 16 GB, los expertos enrutados residen en memoria del sistema con una caché de 9,5 GB en tarjeta.
- GPU recomendadas: RTX PRO 4500 (32 GB) para el archivo grande; RTX 4090 (24 GB) o equivalente para el archivo de 24 GB; RTX PRO 2000 (16 GB) para el archivo pequeño con expertos en RAM del sistema.
- Caben en GPU de consumo: sí, en tarjetas de 16, 24 y 32 GB según el archivo elegido.
- Opciones de despliegue: motor FLE (FastLocalExperts) a través de FLE Link (`flelink run tess-35b-a3b`, con variantes `-24gb` y `-16gb`), compatible con llama.cpp (soporte upstream de Qwen4 en PRs #33380 y #33626). La tabla PLE se carga con `--ple` y se lee desde disco mediante mmap, por lo que se recomienda un NVMe rápido.
- Latencia y throughput estimados: 239,5 tok/s en 32 GB, 244,0 tok/s en 24 GB y 76,1 tok/s en 16 GB en tareas de agente con contexto de 64k, 64k y 40k respectivamente.
- Almacenamiento: el repositorio ocupa 93,5 GB, incluyendo la tabla PLE de 38,1 GiB, las cabezas MTP de 1,9 GiB cada una y el proyector de visión de 0,8 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-Qwen4-35B-A3B-FLE-GGUF (esta ficha) | 35.896.231.808 (MoE) | Hasta 64k en pruebas | 239,5 tok/s en 32 GB; 244,0 tok/s en 24 GB; 76,1 tok/s en 16 GB | apache-2.0 | Hugging Face, requiere FLE para las optimizaciones |
| Qwen/Qwen4-35B-A3B (original BF16) | 35.896.231.808 (MoE) | no disponible | Referencia de calidad (BF16) | no disponible en la información | Hugging Face |
| Cuantizaciones de Unsloth del mismo tamaño | no disponible | no disponible | El autor declara que Tess es un 10-16 % más fiel con la tabla PLE BF16 y equivalente con tabla de 4 bits | no disponible | no disponible |
| bartowski/Qwen4-35B-A3B-GGUF | no disponible | no disponible | Origen del proyector de visión BF16 reutilizado | Apache-2.0 (según la model card) | Hugging Face |

## Limitaciones y advertencias

- Es una cuantización con pérdida de un modelo abliterated: la dirección de rechazo se eliminó de los pesos antes de cuantizar, por lo que el modelo no se niega a peticiones que el original rechazaría por motivos de seguridad. El usuario es responsable del uso que haga de él.
- El modelo no es el BF16 original: la cuantización introduce degradación de calidad, aunque el autor afirma que con la tabla PLE BF16 queda entre un 10 y un 16 % más cerca del original que las cuantizaciones de Unsloth del mismo tamaño en tarjeta.
- Las optimizaciones de velocidad dependen del motor FLE (FastLocalExperts) y de FLE Link; sin ellos, el modelo funciona en llama.cpp pero sin las ganancias de rendimiento declaradas.
- Las cabezas MTP tienen compatibilidad estricta por versión: MTP v2 para Tess v1, MTP v3 para Tess v2 con FLE 2.1.0 o superior, y MTP v4 solo para el archivo rápido de 32 GB de Tess v2 con FLE 2.2.0 o superior. Usar una cabeza incorrecta puede impedir el funcionamiento.
- La tabla PLE de 38,1 GiB debe residir en un NVMe rápido para evitar cuellos de botella de lectura; el repositorio completo ocupa 93,5 GB.
- La cifra de rendimiento en 24 GB se obtuvo simulando el límite de memoria de una RTX 4090 sobre una tarjeta de 32 GB, no en una 4090 real.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero la modificación abliterated puede implicar riesgos de contenido no apto para entornos de producción sin filtros adicionales.
- No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tess v2 SpedUp: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v2 SpedUp Abliterated: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Motor FLE (FastLocalExperts): https://github.com/sirfyyn/FastLocalExperts
- Release de FLE v2.2.0: https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.2.0
- Instalador FLE Link: https://flelink.run
- Vídeo explicativo (8 min): https://youtu.be/ebNRToIBq8o
- Proyector de visión original: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- PRs de soporte Qwen4 en llama.cpp: #33380 y #33626
