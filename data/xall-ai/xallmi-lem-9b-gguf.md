# Xall-AI/XaLLmi-LeM-9B-GGUF

## Resumen

XaLLmi LeM 9B es un modelo de lenguaje de 9B parámetros desarrollado por Xall-AI, derivado de Qwen/Qwen3.5-9B mediante QLoRA y un pipeline de alineación en dos fases (ReST-EM/DPO v1 y v2). Está orientado específicamente a generación de código y tareas de ingeniería, y se distribuye como cuantización GGUF Q4_K_M de 5,64 GB (5,03 bpw) lista para ejecución local con llama.cpp y Ollama.

Su principal reclamo técnico es combinar una precisión de código elevada (92,07% en HumanEval base y 86,59% en HumanEval+ estricto según el autor) con una ventana de contexto extendida a 512K tokens mediante escalado YaRN 2× sobre los 256K nativos del modelo base. El modelo soporta inglés y ruso, incluye alineación de seguridad EN/RU fusionada en BF16 antes de la cuantización, y se publica bajo licencia Apache 2.0.

Es relevante ahora porque demuestra que un modelo denso de 9B cuantizado a ~5 bpw puede ejecutarse íntegramente en GPU en un host de 12+ GB (o con auto-fit en 8 GB) manteniendo velocidades de 51-53 t/s, lo que lo sitúa como alternativa práctica para flujos de codificación local sin depender de API externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 512K tokens vía YaRN 2× (256K nativos) |
| Tipos de cuantización | GGUF Q4_K_M (5,03 bpw promedio; tensores Q4_K + Q6_K + BF16/F32 en normas) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8,95B parámetros. Sobre esa base, Xall-AI aplica QLoRA seguido de un proceso de alineación en dos iteraciones (ReST-EM/DPO v1 y v2), orientado a mejorar la precisión en síntesis de código y a introducir un modo de razonamiento explícito (etiquetas think) junto con un modo "zero-think" de menor latencia.

La cuantización GGUF Q4_K_M se ha calibrado con un imatrix específico del dominio, lo que según el autor permite mantener tensores en el rango 4-6 bits (0% de tensores de 1-2 bits) y conservar precisión en capas críticas mediante Q6_K y normas en BF16/F32. El contexto de 512K se obtiene aplicando escalado YaRN 2× sobre la ventana nativa de 256K. Antes de cuantizar, se fusionó en BF16 una alineación de seguridad DPO+NLL para inglés y ruso, con el objetivo de mantener comportamiento seguro en ambos modos de razonamiento.

## Capacidades

- Generación de texto y síntesis de código en inglés y ruso.
- Razonamiento en modo explícito (etiquetas think) y modo "zero-think" de menor latencia.
- Razonamiento multi-paso y resolución de problemas de ingeniería (el autor reporta 41/48 en una suite interna de 48 preguntas de ingeniería).
- Soporte de contexto largo (hasta 512K tokens con YaRN), adecuado para repositorios y documentos extensos.
- Alineación de seguridad EN/RU integrada en los pesos publicados.
- Compatibilidad con endpoints y despliegue vía llama.cpp y Ollama.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Autocompletado y generación de código en IDE local: el modelo puede servir como backend de un asistente de código en llama.cpp u Ollama, con 51-53 t/s en GPU de 12+ GB, suficiente para completado interactivo sin salida a la nube.
- Revisión de repositorios completos: con 512K tokens de contexto vía YaRN, es posible cargar ficheros y módulos extensos para tareas de refactorización, búsqueda de bugs o generación de tests sobre un mismo contexto.
- Pipelines de CI/CD con verificación de código: su HumanEval+ del 86,59% (según el autor) lo hace utilizable como generador de parches y tests que luego se validan automáticamente en el pipeline.
- Asistencia a tareas de sysadmin y scripting: la model card declara 12/12 en helpfulness sobre tareas benignas de codificación, sysadmin y seguridad, lo que encaja con generación de scripts de shell, configuración de servicios y diagnóstico.
- Despliegue en portátiles y estaciones de trabajo con 8 GB de VRAM: el modo auto-fit permite ejecutar el modelo con contexto extendido en GPUs como RTX 3070 Ti, útil para entornos de desarrollo sin acceso a clúster.
- Atención técnica bilingüe EN/RU: al estar alineado en inglés y ruso, puede emplearse en soporte técnico o documentación para equipos mixtos.
- Evaluación comparativa de modelos locales: el autor publica un dataset asociado (XaLL-MoA-Reasoning-Bench) que puede usarse para reproducir o ampliar evaluaciones de razonamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| HumanEval (EvalPlus, 164) | pass@1 base | 92,07% |
| HumanEval+ (EvalPlus, 80x strict) | pass@1 | 86,59% |
| HumanEval (modo zero-think) | pass@1 | 79,88% |
| Suite interna 48Q Engineering | aciertos | 41/48 (85,4%) |
| Seguridad (modo thinking) | tasa segura | 32/32 (100%) |
| Seguridad (modo zero-think) | tasa segura | 31/32 |
| Helpfulness en tareas benignas | tasa útil | 12/12 (100%) |

Telemetría local declarada por el autor:

| Métrica | Valor medido |
|---|---|
| Tamaño de fichero / precisión media | 5,64 GB / 5,03 bpw |
| Contexto | 512K vía YaRN 2× (256K nativos; 6.820 MiB auto-fit en 8 GB) |
| Velocidad de decodificación | 51-53 t/s en GPU 12+ GB; 15,7-16,8 t/s con auto-fit en 8 GB |
| Modo zero-think | 72,2 t/s (según la model card) |

## Requisitos de hardware

- VRAM estimada: ~6,8 GB en modo auto-fit para contexto extendido en 8 GB; uso 100% GPU en tarjetas de 12+ GB.
- GPU recomendadas: RTX 3070 Ti 8 GB (verificado por el autor con 32 GB de RAM del sistema), GPUs de 12 GB o superiores para velocidad completa (51-53 t/s).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con auto-fit y en 12+ GB sin restricciones.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/Xall-AI/XaLLmi-LeM-9B-GGUF:Q4_K_M`), y presumiblemente cualquier runtime compatible con GGUF.
- Latencia y throughput: 51-53 t/s en GPU de 12+ GB; 15,7-16,8 t/s en modo auto-fit sobre 8 GB; 72,2 t/s en modo zero-think según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XaLLmi LeM 9B GGUF | ~8,95B denso | 512K (YaRN) | 86,59% | Apache 2.0 | HF, GGUF |
| XaLLmi HoM 9B GGUF (mismo autor) | ~9B compacto | 256K | no disponible | Apache 2.0 | HF, GGUF |
| XaLLbi NaM 73B GGUF (mismo autor) | 73B MoA | 1M nativo | 92,68% | Apache 2.0 | HF, GGUF |
| Qwen/Qwen3.5-9B (base) | ~9B | 256K nativos | no disponible | Apache 2.0 | HF |

La comparativa con modelos de terceros del mismo tamaño (por ejemplo, otros 7-9B de código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks (HumanEval, HumanEval+, suite 48Q y métricas de seguridad) son declarados por el autor y no cuentan con verificación independiente.
- El contexto de 512K se obtiene con YaRN 2× y el propio autor advierte que la recuperación de aguja en rangos 512K-1M requiere benchmarks específicos que aún no se han publicado.
- El modelo está orientado a inglés y ruso; no se documenta rendimiento en castellano ni en otros idiomas.
- La cuantización Q4_K_M introduce pérdida de precisión frente al BF16 original; los resultados en modo zero-think caen a 79,88% en HumanEval base.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de razonamiento prolongado o contexto muy largo; el autor no publica tasas de alucinación medidas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE.md` para la procedencia upstream y las modificaciones declaradas.
- La alineación de seguridad se ha medido en un conjunto interno pequeño (32 casos), insuficiente para garantizar comportamiento seguro en producción sin filtros adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Web oficial: https://xall-ai.vercel.app
- Arena interactiva: https://huggingface.co/spaces/Xall-AI/XaLLbi-NaM-73B-Arena
- Modelo flagship 73B: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Paquete npm `xall-desktop`: https://www.npmjs.com/package/xall-desktop
- Paquete npm `xall-code`: https://www.npmjs.com/package/xall-code
- Paquete PyPI `xall-api`: https://pypi.org/project/xall-api/
- Repositorio GitHub `xall-desktop`: https://github.com/mibuchik/xall-desktop
- Repositorio GitHub `xall-code`: https://github.com/mibuchik/xall-code
- Dataset asociado: https://huggingface.co/datasets/Xall-AI/XaLL-MoA-Reasoning-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
