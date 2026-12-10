# prabanta-dev/Qwen4-35B-A3B-LookAtMyQuant-JNS

## Resumen

Este repositorio contiene dos conversiones al formato JNS del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Cloud (Qwen). Las conversiones parten de las cuantizaciones publicadas por Shin Megami Boson con su herramienta LookAtMyQuant, que preserva cada peso en su formato original (códigos trellis de 2 a 4 bits, niveles Lloyd-Max de 4 a 8, NVFP4 y tensores de 16 bits). Prabanta-dev ha reempaquetado ambos packs para que sean legibles exclusivamente por Janas-LLM, un motor de inferencia escrito en C.

El interés de esta ficha es acotado: no se trata de un modelo nuevo ni de un ajuste fino, sino de un artefacto de despliegue para un motor concreto. Los dos ficheros (14.7 GB y 19.1 GB) permiten ejecutar un modelo de 35B parámetros totales y 3B activos en CPU de portátil, con velocidades de generación de 9 a 13 tokens por segundo según se use o no el bloque de predicción multi-token (MTP) de Qwen. La memoria necesaria para mantener el modelo completo es de 14.9 GB y 19.3 GB respectivamente, con las tablas de n-gramas (6.9 GB) en disco.

La relevancia práctica es la inferencia local de un MoE grande en hardware de consumo sin GPU dedicada, a costa de renunciar a la compatibilidad con el ecosistema estándar (llama.cpp, vLLM, Ollama) y de una velocidad inferior a la de cuantizaciones enteras como Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Codigos trellis de 2 a 4 bits, niveles Lloyd-Max de 4 a 8, NVFP4 y tensores de 16 bits; dos packs (14.7 GB y 19.1 GB) |
| Idiomas soportados | no disponible (la model card menciona pruebas en inglés y prosa italiana, no una lista oficial) |
| Licencia | Apache 2.0 (pesos originales de Alibaba Cloud); conversión LookAtMyQuant bajo MIT; repositorio no avalado por los autores originales |
| Formato de pesos | JNS (exclusivo de Janas-LLM); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. La model card de este repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO), por lo que esos datos deben consultarse en la documentación oficial de Qwen. Sí se menciona la existencia de un bloque de predicción multi-token (MTP) propio de Qwen, que Janas-LLM explota para decodificación especulativa y que se distribuye como fichero aparte en Q8_0.

La innovación técnica de este artefacto no está en el modelo sino en el pipeline de cuantización y conversión: LookAtMyQuant aplica cuantización de trellis con niveles Lloyd-Max por fila, asignando a cada experto su propio tamaño, y lamq2jns reordena los tensores al formato JNS conservando hiperparámetros y tokenizador de los metadatos de Qwen4. Janas-LLM decodifica estos códigos con implementación propia en C, con soporte de CPU, GPU (Vulkan y Metal) y NPU, seleccionando el backend más rápido mediante un sintonizador automático.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen4-35B-A3B.
- Decodificación especulativa mediante el bloque MTP de Qwen, que eleva la velocidad de respuesta de 9.2-9.4 a 12.0-13.0 tokens/s en el hardware de referencia.
- Ejecución en CPU sin GPU, con soporte adicional de Vulkan y Metal (Metal no probado por el autor).
- Soporte de NPU a través del sintonizador de Janas-LLM.
- Capacidades multilingües del modelo base: la model card reporta pruebas de fidelidad en inglés y prosa italiana, sin lista oficial de idiomas.
- No se documentan en esta ficha capacidades de tool calling, agentes, visión ni audio; deben verificarse en la documentación de Qwen4-35B-A3B.

## Casos de uso

- Inferencia local en portátil sin GPU: con 32 GB de RAM DDR5 se puede ejecutar el pack de 14.7 GB a 12-13 tokens/s con MTP, suficiente para asistentes de escritura o resumen en entornos sin acelerador dedicado.
- Despliegue en equipos con restricciones de memoria: el pack de 14.7 GB mantiene el modelo completo en 14.9 GB de RAM, lo que permite convivir con otras aplicaciones en máquinas de 32 GB.
- Prototipado y evaluación de motores de inferencia: útil para comparar la fidelidad de cuantizaciones trellis frente a Q8_0 de llama.cpp usando las métricas de acuerdo de token más probable y diferencia media de logits.
- Investigación sobre decodificación especulativa: el bloque MTP separado permite medir el impacto del draft multi-token en velocidad sin alterar los pesos principales.
- Procesamiento de texto en italiano o inglés con requisitos de calidad media: los datos publicados muestran mayor degradación en italiano (407-434 de 512 posiciones) que en inglés (455-472), por lo que conviene validar la salida en el idioma objetivo.
- Experimentación con backends heterogéneos: Janas-LLM puede ejecutar el mismo fichero en CPU, GPU Vulkan o NPU, lo que facilita comparativas de rendimiento por hardware.
- Archivado reproducible: los SHA-256 publicados permiten verificar la integridad de los ficheros en pipelines de distribución interna.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos el 10 de diciembre de 2026 en CPU Core Ultra 9 185H con 32 GB DDR5-5600 y Linux, frente a Q8_0 de llama.cpp sobre 512 tokens:

| Prueba (CPU, 512 tokens) | 19.1 GB | 14.7 GB | Q4_K_M de Janas |
|---|---:|---:|---:|
| Inglés: posiciones con acuerdo de token más probable | 472 | 455 | 480 |
| Inglés: diferencia media de logits | 0.611 | 0.744 | 0.531 |
| Italiano: posiciones con acuerdo de token más probable | 434 | 407 | 428 |
| Italiano: diferencia media de logits | 0.539 | 0.649 | 0.438 |
| janas-bench: prompt / respuesta (tokens/s) | 30.8 / 9.4 | 30.1 / 9.2 | no disponible |
| Respuesta con drafts MTP, greedy / muestreado (tokens/s) | 12.0 / 12.1 | 12.2 / 13.0 | no disponible |
| Memoria para el modelo completo | 19.3 GB | 14.9 GB | no disponible |
| Tamaño de fichero | 26.2 GB | 21.7 GB | 32.9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: 14.9 GB para el pack de 14.7 GB y 19.3 GB para el de 19.1 GB, más 6.9 GB de tablas de n-gramas en disco.
- Almacenamiento: 21.7 GB y 26.2 GB para los ficheros JNS, respectivamente.
- CPU de referencia: Intel Core Ultra 9 185H con 32 GB DDR5-5600; no se documentan otros procesadores.
- GPU: soporte Vulkan y Metal mediante shaders propios; el autor no ha probado Metal. No se especifican modelos de GPU recomendados ni VRAM necesaria.
- NPU: soportada por el motor, sin datos de rendimiento.
- Despliegue: exclusivamente Janas-LLM (Linux, Windows, macOS). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: prompt a 30.1-30.8 tokens/s y respuesta a 9.2-9.4 tokens/s sin MTP, 12.0-13.0 tokens/s con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Este artefacto (Qwen4-35B-A3B JNS) | 35B totales / 3B activos | no disponible | JNS | Apache 2.0 + MIT (conversión) | Janas-LLM |
| Qwen4-35B-A3B Q4_K_M (Janas) | 35B totales / 3B activos | no disponible | JNS | Apache 2.0 | Janas-LLM |
| Qwen4-35B-A3B Q8_0 (llama.cpp) | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | llama.cpp |
| Packs LookAtMyQuant originales | 35B totales / 3B activos | no disponible | LookAtMyQuant | Apache 2.0 + MIT | LookAtMyQuant |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no identifica alternativas de otros autores con parámetros y contexto comparables.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros JNS solo los lee Janas-LLM; no se pueden usar con herramientas estándar del ecosistema.
- Menor fidelidad que Q4_K_M en las pruebas publicadas: el pack de 14.7 GB acierta el token más probable en 455/512 posiciones en inglés frente a 480/512 de Q4_K_M.
- Degradación mayor en italiano que en inglés, con 407-434 posiciones de acuerdo frente a 455-472.
- Velocidad inferior a cuantizaciones enteras: los códigos trellis son más lentos de leer en CPU que los productos enteros de Q4_K.
- Sin datos sobre sesgos, tasa de alucinación ni comportamiento en contextos largos; la model card no los documenta.
- Longitud de contexto no especificada en la información disponible.
- Licencia: los pesos son Apache 2.0 de Alibaba Cloud y la conversión es MIT, pero el repositorio no está avalado por Alibaba Cloud ni por Shin Megami Boson; conviene revisar los términos antes de uso comercial.
- Fecha de creación futura (diciembre de 2026) y ausencia de descargas o valoraciones: el artefacto no tiene validación comunitaria.
- El soporte Metal no ha sido probado por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-LookAtMyQuant-JNS
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack LookAtMyQuant 14.7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Pack LookAtMyQuant 19.1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Conversión Q4_K_M de Janas: https://huggingface.co/prabanta-dev/Qwen4-35B-A3B-JNS
- Herramienta LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Motor Janas-LLM: https://github.com/prabanta-dev/janas
- Releases de Janas-LLM: https://github.com/prabanta-dev/janas/releases/latest
- Licencia Apache 2.0 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
