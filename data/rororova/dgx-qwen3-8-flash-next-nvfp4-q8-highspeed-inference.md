# rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference

## Resumen

DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference es un empaquetado de inferencia listo para ejecutar del modelo Qwen3.8-Flash-Next de NVIDIA, publicado por el usuario rororova. No se trata de un modelo entrenado desde cero, sino de una distribución cuantizada y optimizada del checkpoint nvidia/Qwen3.8-Flash-Next-NVFP4, acompañada del motor de inferencia propietario Infernix, ajustado específicamente para el hardware GB10 de NVIDIA (DGX Spark, ASUS Ascent GX10, Dell Pro Max GB10). El objetivo es claro: hacer viable un modelo de mezcla de expertos de gran tamano en una sola máquina de 128 GB de memoria unificada, manteniendo a la vez velocidad y calidad.

La estrategia de cuantización es mixta: los expertos enrutados conservan los pesos NVFP4 originales de NVIDIA sin modificar, mientras que las capas densas (atención, DeltaNet, expertos compartidos y cabeza de salida) se elevan a 8 bits. Esta separación responde a un hecho arquitectónico: cada token solo activa una fracción pequena de expertos, pero atraviesa todas las capas densas, por lo que la precisión en estas últimas es crítica. El motor Infernix anade decodificación especulativa DFlash2 para acelerar la generación.

El resultado declarado por el autor es de 84,9 tok/s en código y 55,3 tok/s en prosa para un usuario, frente a los 52,8 y 42,4 tok/s de vLLM 0.33 sobre el mismo hardware, con una perplejidad de 4,654 que apenas difiere de la versión con capas densas en BF16 (4,666). El repositorio ocupa 130,1 GB y se distribuye bajo la licencia open model de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas densas que incluyen atención y DeltaNet; transformer híbrido |
| Parametros totales | no disponible |
| Parametros activos | 10 de 512 expertos enrutados por token (dato del autor) |
| Longitud de contexto | 262 000 tokens (262K, según el autor) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (4 bits); capas densas y cabeza de salida en 8 bits con grupos de 32 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | Pesos del motor Infernix (repositorio de 130,1 GB); no se indica safetensors ni GGUF |
| Modelo base | nvidia/Qwen3.8-Flash-Next-NVFP4 |
| Libreria de inferencia | Infernix |
| Hardware objetivo | DGX Spark GB10, CUDA 13.0+, Ubuntu 24.04 / DGX OS |
| API | Compatible con OpenAI en http://127.0.0.1:8000/v1, nombre de modelo qwen3.8-flash-next |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next en su variante NVFP4 publicada por NVIDIA. Se trata de una arquitectura de mezcla de expertos de gran escala: el autor indica 512 expertos enrutados, de los cuales cada token activa 10. Las capas densas incluyen mecanismos de atención y DeltaNet, además de expertos compartidos y la cabeza de salida. La model card no detalla el número total de parámetros ni el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de NVIDIA y no se reproducen en esta distribución.

La innovación de este empaquetado no está en el entrenamiento sino en la receta de cuantización y en el motor. Los expertos enrutados se mantienen exactamente como los publicó NVIDIA en NVFP4, verificados tensor a tensor por el conversor, y solo las capas densas y la cabeza de salida pasan de BF16 a 8 bits en grupos de 32. Sobre esa base, Infernix implementa decodificación especulativa DFlash2: un modelo borrador pequeno propone varios tokens y el modelo principal los valida en una sola pasada. El autor senala que el borrador acierta con más frecuencia en código que en prosa, lo que explica la diferencia de velocidad entre ambos dominios. También se ofrece un modo alternativo de decodificación especulativa basado en MTP (multi-token prediction).

## Capacidades

- Generación de texto en prosa y en código, con velocidades diferenciadas según el dominio (84,9 tok/s en código frente a 55,3 tok/s en prosa para un usuario).
- Razonamiento con modo thinking activado por defecto, que emite el contenido en el campo reasoning_content de la API, y con niveles de esfuerzo configurables (low, medium, high, xhigh).
- Capacidades multimodales: la pipeline declarada es image-text-to-text, por lo que acepta entradas de imagen y texto.
- Soporte de herramientas y function calling, indicado explícitamente en los badges del repositorio ("vision + tools: yes").
- Integración con agentes de programación: OpenCode, Continue, Cline y Aider mediante API compatible con OpenAI.
- Conversaciones multi-turno con contexto largo de hasta 262K tokens.
- Decodificación especulativa configurable (DFlash2 por defecto, MTP como alternativa) para reducir latencia.
- Idiomas soportados no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a programación en local: el modelo se conecta a OpenCode, Continue, Cline o Aider apuntando al endpoint compatible con OpenAI; con 84,9 tok/s en código y contexto de 262K puede mantener conversaciones largas sobre un repositorio completo sin salir de la máquina.
- Servidor de inferencia para un equipo pequeno: con 4 usuarios simultáneos el autor reporta 141 tok/s agregados en código, suficiente para un grupo de desarrollo que comparte un único DGX Spark sin depender de la nube.
- Procesamiento de documentos extensos: la ventana de 262K tokens permite analizar contratos, informes o bases de código completas en una sola pasada; el autor mide 58,2 tok/s tras un documento de 8K tokens.
- Flujos agénticos con herramientas: el soporte de function calling y el modo thinking permiten construir agentes de varios pasos que consulten APIs, ejecuten código y verifiquen resultados, con el razonamiento expuesto en reasoning_content para auditoría.
- Análisis de imágenes con texto asociado: al ser un modelo image-text-to-text, puede describir capturas, extraer datos de diagramas o responder preguntas sobre documentación visual dentro de un pipeline interno.
- Entornos con requisitos de soberanía de datos: al ejecutarse íntegramente en hardware local (DGX Spark) y no requerir conexión externa, encaja en organizaciones que no pueden enviar código o documentos a servicios de terceros.
- Prototipado rápido de aplicaciones LLM: el arranque en tres comandos y la API compatible con OpenAI permiten levantar un backend de pruebas en unos 25 minutos sin configurar infraestructura adicional.

## Benchmarks y rendimiento

| Metrica | Este repo (1 usuario) | vLLM 0.33 (1 usuario) |
|---|---:|---:|
| Tokens/s en código | 84,9 | 52,8 |
| Tokens/s en prosa | 55,3 | 42,4 |
| Tokens/s tras documento de 8K | 58,2 | 43,2 |
| Tokens/s con 4 usuarios (código) | 141 (total agregado) | no disponible |

| Metrica adicional | Valor |
|---|---|
| Perplejidad con capas densas en 8 bits | 4,654 |
| Perplejidad con capas densas en BF16 | 4,666 |
| LiveCodeBench v6 con thinking xhigh | 87,8 % (82 de 175 problemas, ejecución parcial) |
| LiveCodeBench v6 sin thinking | 75,3 % (89 problemas, ejecución parcial) |

Las cifras de velocidad se midieron con respuestas de 768 tokens, temperatura 0, thinking desactivado y servidor caliente, y se revalidaron el 2026-11-28 con una descarga limpia del repositorio (83,1 / 55,5 / 60,8 tok/s). Los resultados de LiveCodeBench corresponden a una build hermana con expertos idénticos y capas densas en FP8, no a esta build exacta; el autor indica que anadirá ejecuciones completas. No se han publicado resultados de MMLU, GSM8K ni HumanEval en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 130,1 GB y requiere aproximadamente 135 GB libres en el NVMe interno; parte del modelo se lee de disco durante la ejecución, por lo que debe residir en NVMe y no en almacenamiento lento.
- GPU compatibles: exclusivamente hardware GB10 de NVIDIA (DGX Spark, ASUS Ascent GX10, Dell Pro Max GB10). No se contempla su ejecución en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional; el modelo depende de la memoria unificada de 128 GB del GB10.
- Sistema operativo y drivers: DGX OS o Ubuntu 24.04 con driver CUDA 13.0 o superior; el usuario debe pertenecer al grupo docker.
- Despliegue: motor Infernix empaquetado en Docker mediante install.sh y gestionado con serve.sh (start, stop, restart, status, logs); expone una API compatible con OpenAI. No se distribuye en formato GGUF para llama.cpp ni como checkpoint para vLLM o TGI.
- Latencia y throughput: 84,9 tok/s en código y 55,3 tok/s en prosa con un usuario; 141 tok/s agregados con 4 usuarios en código; arranque del servidor en 1-2 minutos tras la instalación inicial de unos 20 minutos.
- Espacio en disco: descarga de 130 GB con reanudación automática si se interrumpe.

## Comparativa con modelos similares

| Criterio | Este repo (Infernix + DFlash2) | vLLM 0.33 (NVFP4 expertos + FP8 densas, MTP) | GGUF Q8_0 en llama.cpp | Pesos BF16/FP8 originales |
|---|---|---|---|---|
| Hardware | 1 DGX Spark GB10 | 1 DGX Spark GB10 | 1 DGX Spark GB10 | No caben en un Spark (FP8: 173 GiB) |
| Tokens/s código (1 usuario) | 84,9 | 52,8 | 2-3 (streaming desde SSD) | no aplica |
| Tokens/s prosa (1 usuario) | 55,3 | 42,4 | no disponible | no aplica |
| Precisión expertos | NVFP4 sin cambios | NVFP4 | 8 bits | BF16 / FP8 |
| Precisión capas densas | 8 bits | FP8 | 8 bits | BF16 / FP8 |
| Contexto | 262K | 262K (mismo modelo base) | 262K (mismo modelo base) | 262K (mismo modelo base) |
| Licencia | NVIDIA Open Model License | NVIDIA Open Model License | NVIDIA Open Model License | NVIDIA Open Model License |

La comparación se limita a las alternativas de despliegue del mismo modelo base sobre el mismo hardware, que es lo que documenta el autor. No se dispone de datos frente a otros modelos de la misma categoría (por ejemplo, otras familias MoE de gran tamano) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en máquinas GB10 con CUDA 13.0+; no es portable a GPU convencionales ni a otros aceleradores.
- Dependencia de almacenamiento: parte del modelo se lee del NVMe durante la inferencia, por lo que un disco lento degrada gravemente el rendimiento.
- Motor propietario: la inferencia se realiza con Infernix, no con vLLM, llama.cpp ni TGI, lo que limita la integración con ecosistemas estándar y la inspección del código.
- Benchmarks incompletos: las cifras de LiveCodeBench provienen de una build hermana y de ejecuciones parciales (82 de 175 y 89 problemas), no de esta build exacta.
- Idiomas no documentados: la model card no especifica la cobertura lingüística, por lo que no puede asumirse un rendimiento multilingüe homogéneo.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de sesgos; como todo modelo generativo, puede producir contenido incorrecto con apariencia de veracidad, especialmente con thinking desactivado.
- Licencia: NVIDIA Open Model License impone condiciones para uso comercial y redistribución; debe revisarse antes de desplegar en producción.
- Contexto largo: aunque se declaran 262K tokens, no se aportan mediciones de calidad en ventanas extremas más allá de la prueba tras un documento de 8K.
- Madurez: el repositorio tiene 163 descargas y 1 like, creado y actualizado el mismo día (2026-11-28), sin historial de mantenimiento ni comunidad consolidada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Documentación de descarga con huggingface_hub: https://huggingface.co/docs/huggingface_hub/guides/cli
