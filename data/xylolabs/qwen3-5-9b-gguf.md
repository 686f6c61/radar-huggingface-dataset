# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la versión cuantizada en formato GGUF del modelo de lenguaje Qwen3.5-9B, desarrollado originalmente por el equipo Qwen de Alibaba y convertido a GGUF por Xylolabs. Se trata de un modelo transformer denso de aproximadamente 8.950 millones de parámetros (8,953.803.264 según los pesos en safetensors del modelo base), pensado para generación de texto e inferencia local mediante llama.cpp. La versión publicada incluye un único archivo de cuantización Q4_K_M de 5,580 GB.

La relevancia de esta ficha radica en que empaqueta un modelo de casi 9B parámetros en un archivo de menos de 6 GB, lo que permite ejecutarlo en GPUs de consumo como una RTX 4090 o RTX 3090 con 24 GB de VRAM, y anuncia soporte de hasta 256K tokens de contexto en esos mismos entornos. El autor reporta métricas de fidelidad de cuantización (KL de 0,015133 en WikiText-2 y 94,603% de acuerdo top-1) frente a los pesos de referencia en BF16.

La model card es muy escueta en cuanto a arquitectura, datos de entrenamiento y capacidades: se limita a describir el proceso de conversión, el archivo disponible, instrucciones de ejecución con llama.cpp y una tabla de asignación de hardware. No se documentan benchmarks de tareas (MMLU, HumanEval, GSM8K) ni detalles del entrenamiento del modelo base. Esta ficha refleja únicamente lo que la información proporcionada permite afirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (según modelo base Qwen3.5-9B; detalles no disponibles en la model card) |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (según tabla de hardware de la model card) |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-9B-Q4_K_M.gguf`, 5,580 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B más allá de que se trata de un transformer denso de unos 8,95B parámetros. La model card de la versión GGUF no describe el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de atención o decodificación más allá de la mención de que el archivo GGUF incluye el módulo de predicción multi-token (multi-token prediction).

El trabajo de Xylolabs se centra en la conversión y cuantización de los pesos de referencia en BF16 a GGUF Q4_K_M. Según las notas de actualización, la versión del 6 de diciembre de 2026 se generó con Full-Hessian Block-OBS + Intra-Block GPTQ, y el autor reporta métricas de fidelidad frente a los pesos BF16: KL de 0,015133 en WikiText-2 con 94,603% de acuerdo top-1, y KL de 0,014435 en un conjunto held-out con 95,069% de acuerdo top-1. El repositorio incluye gráficas de divergencia KL media y acuerdo top-1 por tamaño de archivo, así como un archivo BENCHMARKS.md con la comparación completa frente a otras cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés y coreano, según los idiomas declarados.
- Inferencia local mediante llama.cpp; la model card indica el uso de `llama-cli` con la opción `--jinja`.
- Soporte del módulo de predicción multi-token incluido en el archivo GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los metadatos de Hugging Face).
- No se documentan en la model card capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito. Cualquier capacidad de este tipo dependería del modelo base Qwen3.5-9B, cuya documentación no forma parte de la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en una estación de trabajo con una RTX 4090 o RTX 3090 (24 GB) y mantener conversaciones multi-turno con un contexto anunciado de 256K tokens, sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: con 256K tokens de contexto, es adecuado para resumir o extraer información de contratos, informes o bases de código extensas en entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones de texto: el archivo Q4_K_M de 5,6 GB se carga con llama.cpp en minutos, lo que permite iterar sobre prompts y flujos conversacionales antes de pasar a infraestructura mayor.
- Despliegue en hardware unificado: la model card contempla Mac Studio M5 Max/Ultra y DGX Spark, por lo que encaja en equipos de desarrollo con memoria unificada de 128 GB o más para servir el modelo con contexto completo.
- Evaluación de cuantizaciones: las métricas de KL y acuerdo top-1 publicadas permiten usar este archivo como referencia para comparar otras cuantizaciones del mismo modelo base en tareas de compresión.
- Inferencia por lotes en servidores con una sola GPU: con una H100 (80 GB) o B200 (192 GB) se puede servir el modelo con contexto de 256K y margen para concurrencia, según la tabla de hardware del autor.
- Aplicaciones en coreano e inglés: los idiomas declarados permiten usarlo en atención al cliente o generación de contenido para esos dos mercados, siempre que se valide la calidad real en coreano.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se reportan métricas de fidelidad de la cuantización frente a los pesos BF16:

| Métrica | Valor |
|---|---|
| WikiText-2 KL | 0,015133 |
| WikiText-2 acuerdo top-1 | 94,603% |
| Held-out KL | 0,014435 |
| Held-out acuerdo top-1 | 95,069% |
| Tamaño del archivo | 5,580 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,580 GB; con overhead de contexto y caché KV, la model card asigna 24 GB para contexto de 256K en una RTX 4090/3090.
- GPU recomendadas según el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 Blackwell, B200, B300.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB) con contexto de 256K según la tabla del autor; también en RTX 5090 (32 GB).
- Hardware con memoria unificada: Mac Studio M5 Max y M5 Ultra, DGX Spark (128 GB unificada).
- Opciones de despliegue: llama.cpp (build enlazado en la model card o superior), con `llama-cli -m Qwen3.5-9B-Q4_K_M.gguf --jinja`. No se mencionan vLLM, TGI, Ollama ni otras herramientas en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La información proporcionada no incluye datos de otros modelos comparables ni resultados de benchmarks que permitan una comparación cuantitativa. La model card menciona un archivo BENCHMARKS.md con comparaciones frente a otras cuantizaciones del mismo modelo (de AtomicChat, SoAIHQ, Unsloth, bartowski y otros), pero no se aportan sus cifras en el material disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF | ~8,95B | 256K | Apache 2.0 | GGUF Q4_K_M | KL 0,015 en WikiText-2 |
| Otras cuantizaciones del mismo base | ~8,95B | 256K | Apache 2.0 | GGUF | No disponibles en esta ficha |
| Modelos alternativos de ~9B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni evaluaciones de seguridad; deben asumirse los riesgos habituales de un modelo de lenguaje sin filtros adicionales.
- Riesgo de alucinación inherente a la generación de texto; no se aportan evaluaciones de veracidad.
- Idiomas declarados limitados a inglés y coreano; el rendimiento en castellano no está documentado y no debería asumirse.
- Solo se publica una cuantización (Q4_K_M); no hay opciones de mayor precisión (Q5, Q6, Q8) ni de menor tamaño en este repositorio.
- El contexto de 256K se anuncia para hardware de 24 GB o más; en configuraciones menores habrá que reducir la ventana de contexto, y no se documenta el impacto en calidad a longitudes extremas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; conviene revisar el archivo LICENSE del repositorio.
- La model card no detalla el proceso de entrenamiento del modelo base, por lo que no se puede verificar la composición de datos ni posibles restricciones adicionales del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF/blob/main/LICENSE
