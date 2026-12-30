# Xylolabs/Qwen2.5-14B-MLX-4bit

## Resumen

Qwen2.5-14B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Qwen/Qwen2.5-14B, elaborada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un transformer decoder-only de 14.000 millones de parámetros de la familia Qwen2.5, diseñado para generación de texto y conversación, y esta versión comprimida reduce el peso del repositorio a 8,5 GB para que sea viable en equipos Mac con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que permite ejecutar localmente, sin GPU dedicada NVIDIA, un modelo de 14B de la serie Qwen2.5 con licencia Apache 2.0. La cuantización utiliza una combinación mixta de 4, 6 y 8 bits con quantización de solo un subconjunto de capas y normas en BF16, midiendo la deriva frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y texto de prosa reservado. Es una alternativa práctica para desarrollo en macOS y prototipado de agentes sobre Apple Silicon.

El modelo se publicó el 3 de diciembre de 2026 y se actualizó el 30 de diciembre del mismo año. Cuenta con 377 descargas y 0 likes en Hugging Face. La model card no detalla la longitud máxima de contexto nativa del modelo base ni los idiomas oficialmente soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, modelo base Qwen/Qwen2.5-14B) |
| Parametros totales | 14B (según el modelo base; recuento de parámetros del repo no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens máximo según la tabla de hardware del autor; 8K en equipos de 16 GB de memoria unificada |
| Tipos de cuantizacion | 4 bits MLX con quantización mixta 4-bit/6-bit/8-bit (grupos de 64, affine g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-14B, un transformer decoder-only con atención causal y mecanismo de atención estándar de la familia Qwen2. El checkpoint original fue entrenado por el equipo de Qwen; esta versión no aporta información sobre el corpus de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO. La model card de Xylolabs solo documenta el proceso de cuantización.

La innovación técnica de esta versión es el esquema de quantización mixta aplicado sobre MLX: se usan pesos de 4, 6 y 8 bits de forma combinada con grupos de 64 y affine g=64, manteniendo normas, escalas y sesgos en BF16. Frente a la referencia BF16, la model card reporta una divergencia KL media de 0,06884 y un acuerdo top-1 del 90,77 % sobre WikiText-2, y una KL de 0,01518 con acuerdo top-1 del 94,10 % sobre prosa reservada. El autor indica que la versión de 8 bits alcanza 0,00169 de KL y 97,65 % de top-1 en WikiText-2, lo que permite calibrar la pérdida de precisión de la variante de 4 bits.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen2.5-14B.
- Razonamiento y generación de código mediante el checkpoint base; la cuantización de 4 bits puede degradar la precisión en tareas de matemáticas y código de varios pasos.
- Soporte de tool calling y function calling, según las capacidades del modelo base Qwen2.5, aunque no se documenta explícitamente en la model card de esta cuantización.
- Razonamiento de varios pasos y uso en agentes, siempre que el contexto quede dentro de los 8K o 32K tokens disponibles según el hardware.
- Capacidades multilingües del modelo base, no verificadas ni listadas para esta versión.
- Ejecución local en Apple Silicon mediante MLX, con integración directa en `mlx-lm`.

## Casos de uso

- Asistente de texto local en Mac: con 16 GB de memoria unificada el modelo ocupa 8,54 GB y permite ventanas de 8K tokens, útil para asistentes personales y redacción con privacidad total, sin enviar datos a la nube.
- Prototipado de agentes en macOS: el modelo puede mantener conversaciones de varios turnos con tool calling si se valida la precisión tras la cuantización, reduciendo la dependencia de GPUs NVIDIA para pruebas iniciales.
- Generación de código en local: Qwen2.5 es competente en código; esta cuantización permite autocompletado y explicación de fragmentos en entornos de desarrollo con memoria unificada de 24 GB o más y contexto de 32K.
- Análisis de documentación con ventana larga: con 24 GB de memoria unificada se dispone de 32K tokens, suficiente para resumir informes o extraer información de contratos y artículos extensos.
- Chatbot de atención interna: puede desplegarse en un Mac mini o Mac Studio de la organización para responder consultas frecuentes sobre documentación interna sin coste de API.
- Evaluación comparativa de cuantizaciones: la disponibilidad de las variantes de 4 y 8 bits del mismo base permite medir en local el impacto de la compresión sobre tareas concretas antes de elegir el tamaño de despliegue.
- Traducción y transcripción textual asistida: el modelo base maneja múltiples idiomas y puede usarse para borradores de traducción y reescritura en entornos de oficina sobre macOS.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. Los únicos datos de rendimiento disponibles son métricas de fidelidad de la cuantización frente a BF16:

| Metrica | Xylolabs MLX 4-bit OBS | Xylolabs MLX 8-bit |
|---|---|---|
| Tamano | 8,54 GB | 15,69 GB |
| WikiText-2 KL | 0,06884 | 0,00169 |
| WikiText-2 top-1 | 90,77 % | 97,65 % |
| Held-out KL | 0,01518 | 0,00075 |
| Held-out top-1 | 94,10 % | 98,23 % |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 8,54 GB de pesos en 4 bits. Con 16 GB de memoria unificada se recomienda limitar el contexto a 8K; con 24 GB o más se puede usar contexto de 32K.
- Equipos recomendados: MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra con memoria unificada desde 16 GB. No requiere GPU NVIDIA; está diseñado para Apple Silicon.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon; no es compatible por entrenamiento con GPUs NVIDIA estándar, ya que usa el framework MLX.
- Opciones de despliegue: `mlx-lm` (biblioteca oficial), integración con scripts Python de MLX y el guía de Model Zoo de Xylolabs. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano aprox. | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-MLX-4bit | 14B | 4 bits MLX mixta | 8,54 GB | Hasta 32K según hardware | Apache 2.0 | mlx-lm en Apple Silicon |
| Xylolabs Qwen2.5-14B-MLX-8bit | 14B | 8 bits MLX | 15,69 GB | Hasta 32K según hardware | Apache 2.0 | mlx-lm en Apple Silicon |
| Qwen/Qwen2.5-14B | 14B | BF16 | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | NVIDIA GPU, vLLM, TGI |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una pérdida medible de precisión: frente a BF16, el acuerdo top-1 baja al 90,77 % en WikiText-2, lo que puede afectar a tareas sensibles como matemáticas o código de varios pasos.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación específicos; hay que asumir los del modelo base Qwen2.5-14B.
- El contexto queda limitado a 8K en equipos con 16 GB de memoria unificada, aunque el autor indique hasta 32K en configuraciones superiores.
- Dependencia de MLX y Apple Silicon: no es directamente ejecutable en Linux con CUDA sin convertir o cuantizar de nuevo.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño en VRAM a partir de él; el dato fiable es el tamaño del repo, 8,5 GB.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones estándar de atribución; conviene conservar el aviso de licencia y comprobar las condiciones del modelo base.
- No se han publicado resultados de benchmarks de calidad ni cifras de latencia o throughput, por lo que el rendimiento real en producción debe medirse localmente.
- El model card menciona etiquetas think solo en relación con el modelo base si se usa en modo razonamiento; esta cuantización no documenta configuración específica para ello.

## Enlaces

- [Hugging Face: Xylolabs/Qwen2.5-14B-MLX-4bit](https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-4bit)
- [Modelo base: Qwen/Qwen2.5-14B](https://huggingface.co/Qwen/Qwen2.5-14B)
- [Versión 8 bits: Xylolabs/Qwen2.5-14B-MLX-8bit](https://huggingface.co/Xylolabs/Qwen2.5-14B-MLX-8bit)
- [Guía de Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/qwen2.5-14b-mlx-4bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio de Xylolabs (repo referenciado en la model card)](https://github.com/XylolabsInc/tensix-bfp-gptq)
