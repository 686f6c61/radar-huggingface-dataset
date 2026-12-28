# superbolt-labs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF publicada por SuperBolt Labs sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer híbrido de tipo MoE con 35B de parámetros totales y 3B activos por token, orientado a tareas conversacionales e image-text-to-text. El repositorio ofrece siete niveles de cuantización con cuantización no uniforme guiada por un perfil de sensibilidad por capa ("Model X-Ray") y una importance matrix de 120 fragmentos calculada en GPU, junto con el proyector de visión en BF16 (`mmproj`) y la plantilla de chat.

La relevancia de esta publicación radica en que permite ejecutar un modelo multimodal de 35B con 1M de contexto nativo en hardware de consumo o estaciones de trabajo con GPU única, mediante una tabla de pesos PLE/Engram que reside en RAM de sistema o NVMe en lugar de VRAM. El tamaño del repositorio es de 283,8 GB y acumula 14.510 descargas desde su creación el 16 de diciembre de 2026.

El modelo está disponible bajo licencia Apache 2.0 y se distribuye exclusivamente en formato GGUF para llama.cpp, Ollama y LM Studio, con recetas de despliegue publicadas en el repositorio de GitHub de SuperBolt Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDN + MoE con atención dispersa (10 capas de atención completa GQA y 30 capas lineales/SSM), 40 capas |
| Parametros totales | 35B (56.376.690.560 en metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | GGUF: Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ3_S, SB-Q3_K_XL, SB-Q2_K_XL; KV cache Q8_0, BF16 o Q4_0; tabla PLE/Engram en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con proyector de visión BF16 `mmproj-Qwen4-35B-A3B-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base combina capas de atención completa con GQA (10 capas) y capas lineales/SSM con estado recurrente fijo (30 capas), sobre una estructura MoE de 40 capas con 3B de parámetros activos. El pipeline declarado es image-text-to-text, por lo que el repositorio incluye un proyector de visión independiente en BF16 para entrada multimodal. El contexto nativo es de 1M tokens, con un coste de KV de 10,62 KiB/token en Q8_0, 20,00 KiB/token en BF16 y 5,62 KiB/token en Q4_0 para las 10 capas de atención completa.

La cuantización de SuperBolt Labs aplica una estrategia no uniforme: un perfil de sensibilidad por capa ("Model X-Ray") para asignar bits de forma selectiva, más una importance matrix calculada en GPU sobre 120 fragmentos de datos. Los pesos de la tabla PLE/Engram (10,7 GiB en IQ4_NL para los niveles Q2–Q4 y 20,3 GiB en Q8_0 para Q5–Q8) se transmiten desde NVMe o RAM de sistema y no ocupan VRAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj en BF16.
- Razonamiento y seguimiento de instrucciones propias de la familia Qwen4; el detalle específico no está publicado en la información disponible.
- Compatible con endpoints estándar (etiqueta `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, modo de razonamiento extendido ni soporte de audio.

## Casos de uso

- Atención al cliente automatizada: con 1M de contexto nativo puede mantener conversaciones extensas con historial completo y documentos de referencia largos sin truncar, usando los niveles SB-Q4_K_XL o superiores para preservar calidad.
- Análisis de imágenes en flujo conversacional: el proyector mmproj en BF16 permite preguntas y respuestas sobre capturas, diagramas o documentos escaneados integrados en una conversación multi-turno.
- Asistentes de documentación técnica: procesar manuales o repositorios completos dentro de la ventana de contexto y responder consultas con citas; el KV en Q8_0 a 10,62 KiB/token permite gestionar sesiones largas en 48 GB de VRAM.
- Despliegue local en estación de trabajo: con SB-Q4_K_XL (21,22 GiB en GPU) cabe en una RTX 5090 de 32 GB o en un equipo con 48 GB de VRAM, útil para prototipado sin depender de la nube.
- Inferencia en GPU de consumo: SB-Q2_K_XL (13,32 GiB en GPU, 24,02 GiB en disco) permite ejecutar el modelo en RTX 3090 o 4090 de 24 GB, adecuado para pruebas y desarrollos con requisitos de calidad menores (KLD medio de 0,09341 nats).
- Procesamiento por lotes de bajo coste: el nivel SB-Q8_0 (35,60 GiB en GPU, KLD de 0,00873 nats y 96,52% de coincidencia top-p) es la opción para pipelines donde la fidelidad al BF16 es prioritaria y se dispone de 64–128 GB de memoria unificada o doble GPU de 48 GB.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización medidas como divergencia KL media frente al BF16 nativo:

| Nivel | KLD media (nats) | Coincidencia top-p | VRAM en GPU | Tamano en disco | Puerta de calidad |
|---|---:|---:|---:|---:|---|
| Q8_0 | 0,00873 | 96,52% | 35,60 GiB | 55,89 GiB | PLATINUM |
| SB-Q6_K_XL | 0,00962 | 95,98% | 30,58 GiB | 50,87 GiB | PLATINUM |
| SB-Q5_K_XL | 0,01142 | 96,18% | 25,40 GiB | 45,69 GiB | PLATINUM |
| SB-Q4_K_XL | 0,01846 | no disponible | 21,22 GiB | 31,92 GiB | PLATINUM |
| SB-IQ3_S | 0,04254 | no disponible | 16,45 GiB | 27,15 GiB | GOLD |
| SB-Q3_K_XL | 0,04444 | no disponible | 16,84 GiB | 27,54 GiB | GOLD |
| SB-Q2_K_XL | 0,09341 | 88,63% | 13,32 GiB | 24,02 GiB | SILVER |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM en GPU según nivel: desde 13,32 GiB (SB-Q2_K_XL) hasta 35,60 GiB (Q8_0); la tabla PLE/Engram se descarga a RAM de sistema o NVMe y no consume VRAM.
- GPU recomendadas por nivel: RTX 3090/4090 (24 GB) para SB-Q2_K_XL; RTX 5090 (32 GB) para SB-Q4_K_XL, SB-IQ3_S y SB-Q3_K_XL; doble GPU de 48 GB o memoria unificada de 64–128 GB para SB-Q5_K_XL, SB-Q6_K_XL y Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con SB-Q2_K_XL y en RTX 5090 con SB-Q4_K_XL.
- Despliegue: llama.cpp, Ollama y LM Studio (formato GGUF); recetas y scripts de arranque en `superbolt-labs/recipes` (archivo `llama-cpp-gguf.sh`).
- Capacidad de KV orientativa en Q8_0: con SB-Q4_K_XL, 1,3 GB de margen en 24 GB (unos 123K tokens) y 9,3 GB en 32 GB (unos 894K tokens); con SB-IQ3_S, 6,1 GB en 24 GB (583K) y 14,1 GB en 32 GB (1,39M).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (SuperBolt Labs) | 35B totales / 3B activos | 1M | GGUF, proyector mmproj BF16 | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Pesos originales | Apache 2.0 |
| Qwen4-35B-A3B-NVFP4 (SuperBolt Labs) | 35B totales / 3B activos | 1M | NVFP4 (Hyperflare, TensorRT-LLM, vLLM en Blackwell) | Apache 2.0 |
| Qwen4-35B-A3B-MXFP8 (SuperBolt Labs) | 35B totales / 3B activos | 1M | MXFP8-W8A16, 76 GiB | Apache 2.0 |
| Qwen4-35B-A3B-EXL3 (SuperBolt Labs) | 35B totales / 3B activos | 1M | EXL3/EXL3-SC, 2,00–6,00 bpw | Apache 2.0 |

Las alternativas de la misma familia se diferencian en el motor de destino: NVFP4 apunta a Blackwell y vLLM/TensorRT-LLM, MXFP8 a vLLM/SGLang y EXL3 a ExLlamaV3/TabbyAPI. El GGUF es la única variante orientada a llama.cpp, Ollama y LM Studio. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El nivel SB-Q2_K_XL tiene una KLD media de 0,09341 nats y una coincidencia top-p de 88,63%, la más baja de la colección; puede degradar el rendimiento en tareas sensibles.
- El contexto nativo máximo por petición es de 1M tokens: los totales superiores que aparecen en la tabla de KV corresponden a capacidad agregada entre flujos concurrentes.
- Los niveles con PLE/Engram en disco requieren NVMe rápido o RAM suficiente; el rendimiento depende del ancho de banda de carga de esa tabla.
- Los idiomas soportados no están documentados en la información disponible.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización; la verificación se limita a la divergencia KL respecto al BF16.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos originales antes de producción.
- Riesgo de alucinación inherente a la generación de texto y a las respuestas multimodales; no debe usarse sin validación humana en dominios críticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de formatos: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Recetas y scripts de despliegue (GitHub): https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script de arranque de llama.cpp: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/llama-cpp-gguf.sh
- Variante NVFP4: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Variante MXFP8: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Variante EXL3: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
