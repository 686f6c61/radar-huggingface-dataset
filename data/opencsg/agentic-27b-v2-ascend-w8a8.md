# opencsg/Agentic-27B-V2-Ascend-W8A8

## Resumen

OpenCSG Agentic-27B-V2-Ascend-W8A8 es una versión cuantizada en W8A8 (8 bits en pesos y activaciones) del modelo OpenCSG Agentic-27B-V2, publicada por OpenCSG (开放传神), una comunidad china de modelos abiertos fundada en 2023. Esta variante está específicamente adaptada al hardware Huawei Ascend Atlas A2 y A3 (910B, 910C) y se ejecuta mediante el motor de inferencia vLLM-Ascend. El modelo base está orientado a tareas agénticas: uso de herramientas, function calling y razonamiento multi-paso con contexto largo.

El modelo deriva de la familia Qwen (etiquetado como qwen3_5 y qwen3.8 en los tags del repositorio) y tiene 27.000 millones de parámetros. Su pipeline es image-text-to-text, por lo que admite entradas multimodales de imagen y texto, y soporta chino e inglés. La publicación forma parte de una iniciativa más amplia de OpenCSG que distribuye 21 builds en 14 repositorios, cubriendo NVIDIA, Ascend, Apple Silicon y CPU, con el objetivo de que el mismo modelo agéntico pueda desplegarse en cualquier tipo de dispositivo.

La relevancia de esta variante concreta reside en que permite ejecutar un modelo agéntico de 27B en aceleradores Ascend con 39 GB de memoria estimada para 32K de contexto y 45 GB para 128K, con un peso de 32,1 GB. Según la model card, la cuantización W8A8 mantiene una fidelidad alta respecto al modelo original (la familia de cuantizaciones reporta entre un 97,5 % y un 99,3 % de coincidencia top-1), lo que es crítico en tareas agénticas donde los errores se acumulan a lo largo de decenas de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen (tags qwen3_5 / qwen3.8); detalles internos no disponibles |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (128K recomendado con 45 GB de memoria; 32K con 39 GB) |
| Tipos de cuantizacion | W8A8 (8 bits pesos y activaciones) mediante msModelSlim; la familia completa incluye FP8, INT8, NVFP4, W4A16, W4AFP8, EXL3 (2,5 y 3,0 bpw), GGUF (Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | OpenCSG Model and Dataset License (license: other); uso comercial requiere autorización |
| Formato de pesos | Safetensors cuantizados W8A8 (repo de 32,2 GB); la familia incluye GGUF y otros formatos |
| Hardware objetivo | Huawei Ascend Atlas A2 / A3 (910B, 910C) |
| Motor de inferencia | vLLM-Ascend |
| Tamano de pesos | 32,1 GB |
| Memoria estimada | 39 GB (32K contexto) / 45 GB (128K contexto) |
| Fecha de publicacion | 30 de noviembre de 2026 (actualizado el 2 de diciembre de 2026) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer multimodal con soporte de entrada de imagen y texto (pipeline image-text-to-text) y su filiación a la familia Qwen. El modelo base Agentic-27B-V2 está etiquetado con qwen3_5 y qwen3.8, lo que sugiere una arquitectura de la línea Qwen 3.x de 27B parámetros, aunque no se confirman detalles como número de capas, atención lineal, decodificación especulativa nativa o composición del dataset de entrenamiento.

Lo que sí documenta la model card es el proceso de cuantización: esta variante emplea msModelSlim W8A8, una técnica de cuantización de 8 bits en pesos y activaciones, y se ejecuta sobre vLLM-Ascend. La familia completa de cuantizaciones se distribuye en 21 builds, con fidelidades reportadas de coincidencia top-1 frente al modelo original que van del 97,5 % (FP8) al 99,3 % (Q8_0), y con la afirmación de que W4A16 se aproxima a BF16 en AutomationBench y SWE-bench Pro. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Razonamiento multi-paso y planificación para tareas agénticas de larga duración (decenas a cientos de llamadas a herramientas por tarea).
- Uso de herramientas y function calling, con soporte de parser de tool calls qwen3_xml en vLLM.
- Razonamiento con modo de pensamiento (reasoning parser qwen3), con etiquetas think gestionadas por el motor de inferencia.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Capacidad de ejecución de tareas de automatización (AutomationBench) e ingeniería de software (SWE-bench Pro), según las referencias de la model card.
- Despliegue en entornos privados y locales, incluyendo hardware Ascend, NVIDIA, Apple Silicon y CPU.

## Casos de uso

- Agentes de automatización de flujos de trabajo: el modelo puede encadenar decenas de llamadas a herramientas por tarea (la model card cita unas 40 llamadas y 400.000 tokens leídos por problema en AutomationBench), lo que lo hace adecuado para orquestar procesos empresariales complejos con contexto largo de hasta 128K tokens.
- Ingeniería de software asistida: con soporte de SWE-bench Pro y generación de aproximadamente 35.000 tokens por problema, puede emplearse en pipelines de revisión de código, generación de parches y resolución de incidencias en repositorios.
- Asistentes de atención al cliente multi-turno: la ventana de contexto de hasta 262.144 tokens permite mantener conversaciones extensas con historial completo y documentos adjuntos, en chino e inglés.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, formularios o diagramas y combinarla con texto para responder consultas o rellenar registros.
- Despliegue privado en infraestructura Ascend: organizaciones con clústeres Atlas 910B/910C pueden ejecutar el modelo on-premise con vLLM-Ascend (39 GB para 32K de contexto), manteniendo los datos de las herramientas dentro de la red corporativa.
- Automatización de consultas a bases de datos y sistemas internos: el function calling permite que el modelo traduzca peticiones en lenguaje natural a llamadas a APIs internas, con el beneficio de que los resultados de las herramientas no salen del entorno local.
- Investigación sobre cuantización agéntica: útil para estudiar cómo afecta la cuantización W8A8 a la tasa de éxito en tareas de múltiples pasos, dado que la model card subraya que la fidelidad por paso se acumula de forma exponencial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización y referencias cualitativas a pruebas agénticas:

| Metrica | Valor reportado |
|---|---|
| Coincidencia top-1 FP8 | 97,5 % |
| Coincidencia top-1 Q8_0 | 99,3 % |
| W4A16 en AutomationBench y SWE-bench Pro | Aproximadamente equivalente a BF16 (según la model card) |
| Llamadas a herramientas por tarea (AutomationBench) | ~40 llamadas, ~400.000 tokens leídos |
| Tokens generados por problema (SWE-bench Pro) | ~35.000 tokens |

No se proporcionan cifras absolutas de precisión en estas tareas, solo comparativas relativas frente al modelo original.

## Requisitos de hardware

- VRAM estimada para esta variante W8A8: 39 GB con 32K de contexto y 45 GB con 128K de contexto.
- GPU compatibles: Huawei Ascend Atlas A2 / A3 (910B, 910C) mediante vLLM-Ascend. No está pensada para GPU NVIDIA directamente; para esas plataformas existen otras variantes de la familia (FP8, INT8, NVFP4, W4A16, W4AFP8).
- No cabe en GPU de consumo convencionales en esta variante; para RTX 4090 (24 GB) la familia ofrece alternativas GGUF (Q5_K_M con 21,5 GB, Q4_K_M con 19,1 GB) y EXL3 (3,0 bpw con 15,6 GB).
- Opciones de despliegue: vLLM-Ascend para esta variante; la familia completa soporta vLLM, llama.cpp, Ollama, LM Studio, ExLlamaV3/TabbyAPI y Apple Silicon (M1–M5).
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio incluye un script `select_quant.py` que detecta el hardware y recomienda la variante adecuada según la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| OpenCSG Agentic-27B-V2-Ascend-W8A8 | 27B | Hasta 262.144 tokens | OpenCSG Model and Dataset License | Ascend 910B/910C | Variante W8A8 para vLLM-Ascend |
| OpenCSG Agentic-27B-V2 (base) | 27B | No disponible | OpenCSG Model and Dataset License | NVIDIA (BF16, 80 GB) | Modelo original sin cuantizar |
| Otras variantes de la familia (FP8, GGUF, EXL3) | 27B | Hasta 262.144 tokens | OpenCSG Model and Dataset License | NVIDIA, Apple, CPU | Misma base, distinta cuantización y motor |

No se dispone de información suficiente para comparar con modelos de terceros de la misma categoría (por ejemplo, otros agentes de 27B) en términos de rendimiento, ya que no se han publicado cifras absolutas de benchmarks.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos generativos, agravado en tareas agénticas donde un error en una llamada a herramienta puede invalidar toda la tarea.
- La cuantización W8A8 introduce una pérdida de fidelidad (97,5 %–99,3 % de coincidencia top-1 según la variante), que en tareas de decenas de pasos puede reducir la tasa de éxito de forma acumulativa.
- Licencia OpenCSG Model and Dataset License: el uso comercial requiere solicitud de autorización al correo indicado por el autor; no es una licencia permisiva estándar.
- Dependencia de hardware Ascend y del motor vLLM-Ascend; no es portable directamente a GPU NVIDIA sin usar otra variante de la familia.
- No se han publicado resultados de benchmarks absolutos, por lo que la evaluación de capacidades reales requiere pruebas propias.
- El modelo está etiquetado como derivado de Qwen 3.x, pero no se detallan los datos de entrenamiento ni los posibles sesgos heredados.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/opencsg/Agentic-27B-V2-Ascend-W8A8
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos de OpenCSG: https://huggingface.co/opencsg
- Licencia: https://huggingface.co/opencsg/Agentic-27B-V2-Ascend-W8A8/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: lorraineg@opencsg.com
- Colección en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Colección en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Colección en OpenCSG: https://opencsg.com/collections/599
- Plataforma OpenCSG: https://opencsg.com/
- GitHub de OpenCSG: https://github.com/OpenCSGs
- Paper referenciado en los tags: arxiv:2609.04098 (no verificado en la información disponible)
