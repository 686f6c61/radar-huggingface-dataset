# Xylolabs/Qwen3-8B-Base-MLX-8bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base Qwen/Qwen3-8B-Base, desarrollado por el estudio Xylolabs. Se trata de una conversión de pesos pensada para ejecutarse con la librería `mlx-lm` sobre el framework MLX de Apple, lo que permite aprovechar la memoria unificada de los chips de la serie M para inferencia local en macOS. El modelo subyacente es un transformer denso de 8.190.735.360 parámetros (~8,19 mil millones) con licencia Apache-2.0.

La relevancia de esta ficha reside en que ofrece una vía de despliegue eficiente en hardware Apple sin renunciar apenas a calidad respecto al modelo original en BF16: según la model card, la cuantizacion de 8 bits mantiene una divergencia KL de 0,002972 sobre WikiText-2 y una coincidencia top-1 del 95,69%, frente a los 0,024076 y 92,373% de la variante de 4 bits. El repositorio ocupa 8,7 GB y está pensado para contextos de hasta 32K tokens.

Al ser una versión del modelo base (no instruct), no incorpora alineamiento por preferencias ni formato conversacional nativo; es material de partida para fine-tuning o para generación de texto pura. La model card no documenta idiomas soportados ni datos de entrenamiento, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), pesos cuantizados en MLX |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un transformer denso de aproximadamente 8,19 mil millones de parámetros. Esta publicacion no reentrena el modelo: aplica cuantizacion de 8 bits a los pesos originales en BF16 y los empaqueta en el formato que consume MLX. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, cabe esperar que no incluya alineamiento por preferencias, pero ese dato no se confirma en la información proporcionada.

La innovación técnica destacable de este repositorio es la propia cuantizacion y su evaluación de fidelidad: el autor publica métricas de divergencia KL y coincidencia top-1 frente a la referencia BF16, tanto en WikiText-2 como en un conjunto held-out, lo que permite cuantificar la pérdida de calidad de forma explícita. No se documentan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas SSM en esta model card.

## Capacidades

- Generación de texto autoregresiva a partir de un prompt, orientada a continuación y no a instrucciones (modelo base).
- Punto de partida para fine-tuning supervisado o ajuste por preferencias, dado que no está alineado.
- Inferencia local en Apple silicon mediante `mlx-lm`, con soporte de contexto de hasta 32K tokens según la tabla de hardware.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado; al ser un modelo base, no se garantiza formato de llamadas a herramientas.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no documentadas para esta variante base.

## Casos de uso

- Prototipado local en Mac: usar `mlx_lm.generate` con el modelo para experimentar con generación de texto sin depender de GPU dedicada, aprovechando la memoria unificada de los chips Apple.
- Base para fine-tuning en dominios verticales: al ser un modelo base de 8B con licencia Apache-2.0, sirve como punto de partida para ajustar sobre corpus jurídicos, médicos o técnicos antes de desplegar.
- Evaluación de cuantizaciones: comparar la variante 8-bit con la 4-bit del mismo autor usando las métricas KL y top-1 publicadas para decidir el compromiso entre tamaño (8,7 GB frente a ~5,0 GB) y fidelidad.
- Generación de texto en pipelines de investigación: continuación de documentos largos gracias a la ventana de 32K tokens, útil para resumen extractivo o generación de borradores.
- Desarrollo de asistentes de escritura offline: ejecutar el modelo en un portátil Apple para autocompletado o reescritura de texto sin enviar datos a la nube.
- Docencia y experimentación con MLX: servir como ejemplo práctico de cuantizacion y despliegue en el ecosistema MLX para cursos de IA.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,002972 | 95,69% | 0,001163 | 97,73% |
| Xylolabs MLX 4-bit | 4,996857 GB | 0,024076 | 92,373% | 0,015168 | 94,294% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 8,7 GB de pesos en 8 bits; se recomienda al menos 16 GB de memoria unificada para dejar margen a la KV cache con contextos largos.
- La model card indica explícitamente Apple silicon con 128 GB, 256 GB y 512 GB de memoria unificada, con contexto de 32K tokens.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por MLX; para esas plataformas habría que usar la versión original en safetensors o una conversión GGUF.
- Cabe en Mac con chip de la serie M; el tamaño de 8,7 GB permite ejecutarlo en equipos con 16 GB o más de memoria unificada, aunque el autor solo documenta configuraciones de 128 GB en adelante.
- Opciones de despliegue: `mlx-lm` (librería oficial para MLX). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,19B | 32K | MLX 8-bit | Apache-2.0 | Cuantizacion para Apple silicon |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,19B | 32K | MLX 4-bit | Apache-2.0 | Menor tamaño (~5,0 GB), mayor pérdida de fidelidad |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible en esta ficha | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias

- Es un modelo base: no está alineado para seguir instrucciones ni para conversación; puede producir continuaciones incoherentes si se usa como asistente.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin alineamiento por preferencias, el riesgo puede ser mayor en tareas de respuesta factual.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Restricción de plataforma: los pesos están en formato MLX y solo se ejecutan con `mlx-lm`; no son directamente utilizables en vLLM, llama.cpp o TGI sin conversión.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio por los cambios introducidos por el autor.
- Las métricas de fidelidad publicadas (KL, top-1) son del autor y no han sido verificadas de forma independiente en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
