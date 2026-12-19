# PatriotOSS/Patriot-Qwen4-35B-A3B-GGUF

## Resumen

Patriot-Qwen4-35B-A3B-GGUF es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B publicada por PatriotOSS, orientada a ejecutar un modelo MoE de gran tamaño en GPUs de gama media con tan solo 6-8 GB de VRAM. El modelo base combina 35B parámetros MoE (3B activos por token) con una tabla de n-gramas por capa denominada Engram de 20,5B elementos, lo que da un total de 56,4B parámetros en los metadatos del Hub.

La propuesta de PatriotOSS es reducir la huella de VRAM de la ruta densa residente en GPU en 275,3 MiB respecto a la cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab, manteniendo los 120 tensores de expertos enrutados bit-exactos, y añadir un modelo borrador de decodificación especulativa DFlash2 cuantizado (246,3 MB). El autor reporta 58,2 tok/s a 64K de contexto en una RTX 4060 de 8 GB con llama.cpp sin modificar.

Es relevante porque demuestra una estrategia de cuantización selectiva por tipo de tensor para modelos MoE híbridos (Gated DeltaNet + atención dispersa), permitiendo contexto de 64K-128K en hardware de consumo con 32 GB de RAM de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrido: 40 capas (30 Gated DeltaNet + 10 atención completa dispersa), 256 expertos con 8 activos, más tabla Engram por capa |
| Parametros totales | 56.376.690.560 (35B MoE + 20,5B elementos Engram) |
| Parametros activos | 3B por token (según model card) |
| Longitud de contexto | 64K-128K (reportado por el autor en RTX 4060 8 GB) |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados), IQ4_NL (tabla Engram), Q6_K, Q8_0, Q4_K, Q5_K (ruta densa); DFlash2 draft en Q4_K/Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en 2 ficheros: 15,25 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna 30 capas Gated DeltaNet (atención lineal con estado recurrente) con 10 capas de atención completa dispersa, dentro de un esquema MoE de 256 expertos con 8 activos por token. Adicionalmente incorpora una tabla de n-gramas por capa llamada Engram (`per_layer_token_embd.weight`) de 20,5B elementos, que se almacena en RAM del sistema (11,52 GB en IQ4_NL) y no consume VRAM.

La cuantización de PatriotOSS parte de la GSQ-RCO IQ3_XXS de ISTA-DASLab y aplica una compresión selectiva únicamente sobre la ruta densa residente en GPU: shared experts y Hyper-Connections pasan de Q8_0 a Q6_K (280 tensores), proyecciones 2D en GPU de BF16 a Q8_0 (74 tensores), gates del router MoE de F32 a Q8_0 (40 tensores), proyecciones densas de atención de IQ4_XS a Q4_K (20 tensores) y el LM head de Q6_K a Q5_K. Los 120 tensores de expertos enrutados se mantienen bit-exactos. El modelo borrador DFlash2 opcional (246,3 MB) usa Q6_K en tensores críticos y Q4_K en el resto, con verificación completa contra el modelo objetivo, por lo que la decodificación especulativa es sin pérdida de calidad. No se dispone de información sobre el dataset de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Programación y tareas de código (tags coding).
- Flujos agénticos y razonamiento multi-paso (tags agentic; el autor reporta 10/10 en su Agentic Quality Gate).
- Decodificación especulativa mediante el modelo borrador DFlash2 incluido, con salida sin pérdida.
- Contexto largo de 64K-128K según las mediciones del autor.
- Ejecución con llama.cpp oficial sin modificar (versión ≥ b13435).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local para estaciones de trabajo con GPU de 8 GB: el modelo puede generar y revisar código en un IDE con contexto de 64K, manteniendo los expertos en RAM del sistema y cacheando los expertos calientes en VRAM mediante `--moe-cache-mib`, lo que permite trabajar con repositorios medianos sin servicios en la nube.
- Agentes autónomos de múltiples pasos en equipos de consumo: los tags agentic y el gate 10/10 reportado por el autor indican que el modelo está ajustado para planificación y ejecución de tareas encadenadas; puede desplegarse en una RTX 4060 con 32 GB de RAM para prototipar agentes con herramientas locales.
- Atención al cliente con contexto largo: la ventana de 64K-128K permite mantener conversaciones multi-turno con historial extenso y documentos de referencia inyectados, útil en despliegues on-premise donde no se puede enviar datos a la nube.
- Generación asistida con decodificación especulativa: el borrador DFlash2 incluido acelera la inferencia en GPUs pequeñas; adecuado para aplicaciones interactivas donde la latencia percibida importa, como autocompletado o chat en tiempo real.
- Procesamiento de documentos técnicos extensos: con 128K de contexto y una tabla Engram en RAM, el modelo puede resumir o extraer información de manuales y contratos largos en un equipo con 24-32 GB de RAM y 8 GB de VRAM.
- Investigación sobre cuantización selectiva de MoE: el repositorio documenta tensor a tensor los cambios respecto a GSQ-RCO IQ3_XXS, sirviendo como referencia reproducible para estudiar el impacto de comprimir la ruta densa frente a los expertos enrutados.

## Benchmarks y rendimiento

El autor reporta las siguientes mediciones en una RTX 4060 de 8 GB (Windows 11, 32 GB DDR4, Intel Core i5-13400F) con llama.cpp b13435 sin modificar:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput | 58,2 tok/s | Contexto 64K, RTX 4060 8 GB |
| Huella GPU ruta densa | 1.550 MiB | Modelo principal |
| Huella GPU borrador DFlash2 | 224,5 MiB | Draft Q4_K/Q6_K |
| Ahorro VRAM ruta densa | 275,3 MiB | Frente a GSQ-RCO IQ3_XXS |
| Ahorro VRAM borrador | 185 MiB | Frente a Q8_0 (431,1 MB) |
| Agentic Quality Gate | 10/10 PASS | Gate propio del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 1.550 MiB para la ruta densa del modelo principal más 224,5 MiB para el borrador DFlash2; los expertos enrutados (11,55 GB) y la tabla Engram (11,52 GB) se mapean en RAM del sistema.
- GPU recomendadas: RTX 4060 8 GB (verificada por el autor); cualquier GPU con 6-8 GB de VRAM y soporte CUDA.
- Cabe en GPU de consumo: sí, en GPUs de 6-8 GB (tags small-vram, 8gb-vram, 6gb-vram).
- RAM del sistema: 32 GB recomendados, 24 GB mínimo con mmap sobre NVMe rápido.
- Opciones de despliegue: llama.cpp oficial ≥ b13435 (verificado), compatible con endpoints; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 58,2 tok/s a 64K de contexto en RTX 4060 8 GB según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Patriot-Qwen4-35B-A3B-GGUF | 56,4B totales (3B activos) | 64K-128K | Apache-2.0 | Cuantización selectiva para 6-8 GB VRAM, incluye draft DFlash2 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales (3B activos) | no disponible | Apache-2.0 | Cuantización GSQ-RCO IQ3_XXS de referencia; ruta densa sin optimizar para VRAM pequeña |
| Qwen/Qwen4-35B-A3B | 56,4B totales (3B activos) | no disponible | Apache-2.0 | Modelo base original en pesos completos |

## Limitaciones y advertencias

- El modelo base Qwen4-35B-A3B y los datos de entrenamiento del mismo no están documentados en la información disponible; los sesgos heredados no pueden evaluarse.
- La cuantización IQ3_XXS de los expertos enrutados introduce pérdida de precisión frente al modelo en BF16, aunque se mantiene bit-exacta respecto a la referencia GSQ-RCO.
- Requiere 24-32 GB de RAM de sistema además de la VRAM; no es apto para equipos con poca memoria principal.
- El rendimiento de 58,2 tok/s está medido en una configuración concreta (RTX 4060 8 GB, Windows 11, i5-13400F); en otras GPUs o sistemas operativos puede variar.
- Los benchmarks de calidad (Agentic Quality Gate 10/10) son propios del autor y no están contrastados con evaluaciones independientes.
- Riesgo de alucinación: no disponible en la información proporcionada; aplican las advertencias habituales de modelos de lenguaje.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el NOTICE del repositorio incluye atribuciones a Qwen, ISTA-DASLab, Unsloth AI y RadixArk que deben conservarse.
- La decodificación especulativa con DFlash2 requiere cargar el borrador adicional; sin él, el throughput será menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PatriotOSS/Patriot-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- llama.cpp b13435: https://github.com/ggml-org/llama.cpp/releases/tag/b13435
- Papers citados en tags: arxiv:2604.18556, arxiv:2605.00649
