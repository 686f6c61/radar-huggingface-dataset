# opencsg/Agentic-27B-V2-MLX-4bit

## Resumen

OpenCSG Agentic-27B-V2-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Agentic-27B-V2, desarrollado por OpenCSG (Open Source Generalist Community), una iniciativa china nacida en 2023 centrada en infraestructura y modelos abiertos para el ecosistema de agentes. El modelo original es un transformer multimodal de tipo image-text-to-text orientado a tareas agénticas: uso de herramientas, function calling y razonamiento multi-paso sobre entornos reales (ficheros, repositorios de código, APIs internas y consultas a bases de datos).

Esta variante concreta está pensada para ejecutarse en Apple Silicon (M1–M5) mediante mlx-lm, mlx-vlm o LM Studio, con un peso en disco de 16,1 GB y un requisito estimado de 18 GB de memoria unificada para 32K tokens de contexto y 24 GB para 128K. El modelo base cuenta con 27.356.728.560 parámetros (unos 27,36 mil millones), lo que lo sitúa en la franja de modelos densos de tamaño medio-grande, y soporta únicamente chino e inglés.

La relevancia de esta ficha radica en que el autor justifica la cuantización agresiva desde la naturaleza del uso agéntico: un agente realiza decenas o cientos de llamadas a herramientas por tarea y cualquier desviación de un solo paso se propaga. Según la model card, la calibración se ha diseñado para preservar las decisiones críticas y el resultado end-to-end en 4 bits se declara equivalente al BF16 en AutomationBench y SWE-bench Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia declarada qwen3_5 / qwen3.8 en los tags, sin detalle arquitectónico adicional en la información disponible |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo base según la model card; esta build MLX-4bit se documenta con 32K y 128K (18 GB y 24 GB de memoria estimada respectivamente) |
| Tipos de cuantizacion | MLX 4-bit con group size 64 (esta build); la familia completa incluye FP8, INT8, NVFP4, W4A16, W4AFP8, EXL3 (3.0bpw y 2.5bpw) y GGUF (Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | opencsg-model-and-dataset-license (license: other); requiere licencia comercial para uso empresarial, contacto lorraineg@opencsg.com |
| Formato de pesos | safetensors en formato MLX (librería mlx); el repo ocupa 16,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su naturaleza de transformer multimodal para image-text-to-text, con pipeline declarado image-text-to-text y tags que apuntan a la familia Qwen 3.5/3.8. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o RL específico para agentes.

El elemento diferencial documentado no es el entrenamiento del modelo base, sino el proceso de cuantización de esta build: OpenCSG declara haber calibrado y validado la cuantización atendiendo a los puntos de decisión críticos del agente (llamadas a herramientas, parámetros de función, ediciones de código) en lugar de optimizar únicamente la perplejidad. La model card reporta una fidelidad top-1 del 97,5 % para FP8 y del 99,3 % para Q8_0 respecto al modelo de referencia, y afirma que la build W4A16 es aproximadamente equivalente a BF16 en AutomationBench y SWE-bench Pro. El modelo base admite decodificación especulativa mediante MTP (multi-token prediction) con `num_speculative_tokens` configurable en vLLM, y expone parsers específicos `qwen3` (reasoning) y `qwen3_xml` (tool calling).

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes.
- Function calling y tool use: la model card documenta parsers dedicados en vLLM (`--tool-call-parser qwen3_xml`) y soporte de `--enable-auto-tool-choice`.
- Razonamiento explícito con parser de reasoning (`--reasoning-parser qwen3`), lo que sugiere modo thinking.
- Procesamiento de imágenes y texto (pipeline image-text-to-text); en llama.cpp se carga el proyector multimodal `mmproj-Agentic-27B-V2-F16.gguf`.
- Ejecución de tareas agénticas end-to-end: la documentación cita AutomationBench (unas 40 llamadas a herramientas y ~400.000 tokens leídos por tarea) y SWE-bench Pro (~35.000 tokens generados por tarea).
- Capacidades multilingües limitadas a chino e inglés.
- Despliegue con salida compatible con la API de OpenAI (servicio en el puerto 8000 mediante el script `select_quant.py`).

## Casos de uso

- Automatización de tareas ofimáticas y de escritorio: el modelo está evaluado en AutomationBench, un benchmark de automatización con decenas de llamadas a herramientas por tarea; encaja en flujos donde el agente debe abrir ficheros, consultar correos y ejecutar acciones encadenadas sobre datos privados que no pueden salir del dispositivo.
- Agente de código en local: con SWE-bench Pro como referencia y un consumo medio de ~35.000 tokens generados por tarea, es adecuado para resolver issues en repositorios privados dentro de una Mac, sin enviar el código a un proveedor externo.
- Asistente sobre repositorios y documentación interna: la ventana de hasta 128K tokens en esta build (24 GB) y hasta 262.144 en el modelo base permite cargar varios ficheros y resultados de búsqueda en una sola sesión de agente.
- Copiloto con acceso a herramientas corporativas: el soporte de function calling con parser `qwen3_xml` en vLLM permite conectarlo a APIs internas (CRM, ERP, bases de datos) manteniendo el modelo en la máquina del usuario o en la intranet.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer información de capturas, PDFs escaneados o interfaces gráficas y encadenar esa información con llamadas a herramientas.
- Desarrollo y depuración de agentes en estación de trabajo: al ejecutarse con mlx-lm, mlx-vlm o LM Studio sobre Apple Silicon, sirve como entorno de pruebas local para validar prompts, esquemas de herramientas y flujos multi-paso antes de desplegar la versión FP8 o W4A16 en servidor.
- Atención al cliente en inglés o chino con contexto largo: la ventana extendida y el soporte de razonamiento permiten gestionar conversaciones multi-turno con historial extenso, aunque el alcance idiomático queda restringido a esos dos idiomas.

## Benchmarks y rendimiento

La model card no publica cifras absolutas de MMLU, HumanEval o GSM8K. Los únicos datos numéricos disponibles son métricas de fidelidad de la cuantización y de tareas agénticas:

| Metrica | Valor declarado |
|---|---|
| Fidelidad top-1 FP8 vs. referencia | 97,5 % |
| Fidelidad top-1 Q8_0 vs. referencia | 99,3 % |
| W4A16 en AutomationBench | Aproximadamente equivalente a BF16 (sin cifra concreta) |
| W4A16 en SWE-bench Pro | Aproximadamente equivalente a BF16 (sin cifra concreta) |
| Fidelidad top-1 EXL3-3.0bpw (RTX 4090, 32K) | 95,9 % |
| Fidelidad top-1 GGUF Q5_K_M | 98,4 % |
| Fidelidad top-1 GGUF Q4_K_M | 97,3 % |
| Fidelidad top-1 GGUF IQ4_XS | 97,0 % |
| Fidelidad top-1 GGUF Q3_K_M | 94,5 % |
| Fidelidad top-1 GGUF IQ3_XXS | 93,0 % |
| Fidelidad top-1 GGUF IQ2_M | 90,3 % |

No se han publicado resultados de benchmarks absolutos (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco se proporciona la fidelidad top-1 específica de esta build MLX-4bit.

## Requisitos de hardware

- Memoria estimada para esta build MLX-4bit: 18 GB para 32K tokens de contexto y 24 GB para 128K, según la model card.
- Peso en disco: 16,1 GB.
- Hardware objetivo: Apple Silicon M1–M5 con memoria unificada; encaja en configuraciones de 24 GB o más para contexto largo y de 18 GB para 32K.
- Motor de inferencia: mlx-lm, mlx-vlm o LM Studio; comando de ejemplo `python -m mlx_vlm generate --model Agentic-27B-V2-MLX-4bit --prompt "你好"`.
- Para otras plataformas, la familia ofrece builds alternativas: vLLM con FP8, INT8, NVFP4, W4A16 y W4AFP8 en NVIDIA Ampere/Hopper/Blackwell y RTX 30/40/50; vLLM-Ascend en Atlas A2/A3 (910B, 910C); GGUF en llama.cpp, Ollama y LM Studio para AMD, Intel y CPU.
- El modelo BF16 original requiere al menos una GPU de 80 GB según la model card; la build más pequeña de la familia (GGUF IQ2_M) ocupa 10,8 GB y se estima en 13,1 GB de memoria en una RTX 4090.
- Latencia y throughput concretos para esta build MLX-4bit: no disponibles en la información proporcionada.
- Utilidad incluida: `python select_quant.py` detecta el hardware (o se le puede indicar con `--device apple --mem 36`) y lista las builds que caben, con estimación de memoria y motor recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenCSG Agentic-27B-V2-MLX-4bit | 27,36 B | 32K/128K documentados en esta build; hasta 262.144 en el base | Agente multimodal image-text-to-text, zh/en | opencsg-model-and-dataset-license (comercial sujeta a acuerdo) | Hugging Face, ModelScope, OpenCSG |
| OpenCSG Agentic-27B-V2 (BF16) | 27,36 B | Hasta 262.144 | Mismo modelo sin cuantizar | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |
| Builds GGUF de la misma familia (Q4_K_M, IQ4_XS, etc.) | 27,36 B | Configurable en llama.cpp | Mismo modelo para llama.cpp/Ollama/LM Studio | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |

No se dispone en la información proporcionada de datos de modelos de terceros comparables (por ejemplo, otros agentes multimodales de ~27B) con los que establecer una comparación de rendimiento, contexto y licencia. No disponible.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés; no hay soporte declarado de castellano, lo que limita su uso directo en producción en España sin traducción intermedia.
- Licencia: `opencsg-model-and-dataset-license` (license: other). El uso comercial requiere acuerdo específico con OpenCSG; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Riesgo de alucinación: no se documentan tasas específicas ni evaluaciones de factualidad; en tareas agénticas, un error de un solo paso puede invalidar la cadena completa, como ilustra la propia model card con la tabla de propagación de errores.
- Cuantización: esta build es de 4 bits; aunque el autor declara paridad con BF16 en AutomationBench y SWE-bench Pro, no se publica la fidelidad top-1 de la variante MLX-4bit, solo la de FP8, Q8_0 y varias builds GGUF/EXL3.
- Contexto: la ventana efectiva en esta build depende de la memoria disponible; 128K exige 24 GB de memoria unificada, y no se documenta el comportamiento en 262.144 tokens para la versión MLX.
- Sesgos: no se publica información sobre sesgos demográficos, culturales o lingüísticos del modelo base.
- Producción: el modelo está optimizado para agentes; conviene validar los esquemas de herramientas y el parser `qwen3_xml` en el stack elegido, y no se ofrecen garantías de latencia ni throughput para la build MLX.
- Fecha de creación del repositorio: 30 de noviembre de 2026, con actualización el 2 de diciembre de 2026; el ecosistema de builds asociado es reciente y puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-MLX-4bit
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos de OpenCSG en Hugging Face: https://huggingface.co/opencsg
- Licencia (texto completo): https://huggingface.co/opencsg/Agentic-27B-V2-MLX-4bit/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: lorraineg@opencsg.com
- Colección en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Colección en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Colección en OpenCSG: https://opencsg.com/collections/599
- Plataforma OpenCSG: https://opencsg.com/
- Organización OpenCSG en GitHub: https://github.com/OpenCSGs
- Referencia arXiv citada en los tags: arxiv:2609.04098 (no se dispone del título ni del contenido en la información proporcionada)
