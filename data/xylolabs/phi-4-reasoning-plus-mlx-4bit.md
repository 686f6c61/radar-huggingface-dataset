# Xylolabs/Phi-4-reasoning-plus-MLX-4bit

## Resumen

Phi-4-reasoning-plus-MLX-4bit es una cuantización a 4 bits del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs para el framework MLX de Apple, orientada a ejecución local en chips Apple Silicon. El modelo original es un derivado de la familia Phi-4 de Microsoft especializado en razonamiento de cadena larga (modelo "reasoning"), y esta versión cuantizada reduce el peso del repositorio a 8,6 GB para que pueda cargarse en equipos con memoria unificada de 16 GB o superior.

La cuantización emplea un esquema mixto 4-bit/6-bit/8-bit con quantización affine de grupo 64 (g=64), manteniendo normas, escalas y sesgos en BF16, y se generó mediante una técnica de optimización basada en observaciones (OBS) frente a la referencia BF16. Según la model card, conserva un 93,26 % de coincidencia top-1 y una divergencia KL de 0,019656 en WikiText-2 respecto al BF16 original, lo que lo hace adecuado para prototipado y despliegue local en macOS sin GPU dedicada.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de gran tamaño relativo (el Phi-4-reasoning-plus original) en portátiles y equipos de sobremesa Apple sin depender de servidores externos, con licencia MIT y un flujo de uso directo con `mlx_lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Phi-4; tag `phi3` en Hugging Face) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32K por defecto en configuraciones con 24 GB o más de memoria unificada; 8K en equipos de 16 GB |
| Tipos de cuantizacion | 4-bit, con mezcla 4-bit/6-bit/8-bit (affine, grupo 64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización del original microsoft/Phi-4-reasoning-plus (commit de referencia `69baf852`). La arquitectura subyacente corresponde a la familia Phi-4, un transformer decoder-only especializado en tareas de razonamiento. Xylolabs no modifica la arquitectura, sino que cuantiza los pesos para el runtime MLX de Apple. La cuantización se aplica con precisión mixta: bloques de 4 bits junto con capas seleccionadas en 6 y 8 bits, con cuantización affine por grupos de 64 elementos y mantenimiento de parámetros críticos (normas, escalas y sesgos) en BF16.

El proceso de cuantización utiliza una aproximación basada en observaciones (OBS), que ajusta los errores de redondeo compensando entre capas, lo que se traduce en la calidad medida en la model card (KL y acuerdo top-1 frente al BF16). No se dispone de información sobre el dataset original de entrenamiento de Phi-4-reasoning-plus, número de tokens, técnicas de RLHF/DPO ni innovaciones de decodificación, al no estar incluidos en la información proporcionada.

## Capacidades

- Generación de texto en inglés y otros idiomas (los idiomas concretos no están declarados; no disponible).
- Razonamiento de cadena larga, orientado a problemas complejos de matemáticas y lógica, propia del modelo de origen Phi-4-reasoning-plus.
- Generación de código y asistencia a la programación, gracias a la especialización del modelo base.
- Soporte de conversación multiturno (pipeline `text-generation`, tag `conversational`).
- Integración con el runtime MLX (`mlx_lm.generate`) para inferencia local en Apple Silicon.
- Posibilidad de emparejarse con la variante 8 bits (Xylolabs/Phi-4-reasoning-plus-MLX-8bit) para flujos conmutables según memoria disponible.
- Capacidad de funcionar como agente cuando se guía mediante prompts estructurados ("Slowstart for humans" en la model card indica ejecución directa con `mlx_lm`).

## Casos de uso

- Asistencia de razonamiento local en macOS: el modelo se ejecuta directamente con `mlx_lm generate` en un MacBook Pro con 24 GB o más, ofreciendo respuestas con cadena de razonamiento sin enviar datos a la nube.
- Prototipado de agentes de código en portátiles: con 32K de contexto, el modelo puede gestionar conversaciones largas con fragmentos de código y mantener instrucciones complejas, útil para desarrollo fuera de línea.
- Resolución de problemas matemáticos y lógicos en local: la especialización de Phi-4-reasoning-plus en razonamiento permite usar el modelo para tutorización o comprobación de problemas paso a paso.
- Evaluación de modelos en Apple Silicon: la cuantización OBS permite comparar el impacto de precisión mixta (4-bit vs 8-bit) en tareas reales usando el runtime MLX como banco de pruebas.
- Generación de borradores técnicos en entornos sin conectividad: el modelo funciona completamente offline una vez descargado, útil en contextos de seguridad o investigación confidencial.
- Integración en pipelines de MLX para macOS: mediante `mlx_lm` y los scripts de la model card, se puede incorporar como motor de texto en aplicaciones Swift o Python en Apple Silicon.
- Uso educativo de modelos de razonamiento: al tener licencia MIT y ejecución local accesible, sirve para docencia y experimentación con cuantización y razonamiento en universidades.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización frente al modelo BF16 de referencia (no benchmarks estándar de tareas como MMLU o HumanEval):

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,019656 | 93,26 % | 0,011268 | 95,00 % |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000669 | 98,35 % | 0,000452 | 98,73 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,6 GB; en Apple Silicon se necesita aproximadamente 10–12 GB de memoria unificada para la inferencia con contexto reducido, según la tabla de la model card.
- GPU compatibles: exclusivamente Apple Silicon (M1/M2/M3/M4) mediante MLX; no soportado en CUDA.
- Memoria unificada por configuración según la model card:
  - 16 GB (MacBook Air / Mac mini): contexto efectivo 8K.
  - 24 GB (MacBook Pro / Mac mini): contexto 32K.
  - 36, 48, 64, 128 y 256 GB (MacBook Pro, Mac Studio, Mac Studio Ultra): contexto 32K.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm` server; no aplicable a vLLM, llama.cpp, Ollama o TGI porque el formato es MLX y no GGUF.
- Latencia y throughput estimados: no disponible.
- Emparejamiento con la versión MLX 8-bit para equipos con 16 GB o más de memoria libre si la precisión es prioritaria.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Phi-4-reasoning-plus-MLX-4bit | 4-bit mixto (4/6/8) | 8,57 GB | Hasta 32K | MIT | Hugging Face, MLX |
| Xylolabs/Phi-4-reasoning-plus-MLX-8bit | 8-bit | 15,58 GB | Hasta 32K | MIT | Hugging Face, MLX |
| microsoft/Phi-4-reasoning-plus | BF16 | No disponible | 32K (según documentos de Microsoft, no confirmado en esta ficha) | MIT | Hugging Face |

No se dispone de otros modelos comparables en MLX 4-bit en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantización 4-bit; la model card reporta pérdida de fidelidad respecto al BF16 (KL de 0,019656), por lo que no es adecuado como referencia de máxima precisión.
- No se dispone de lista de idiomas declarados; el soporte multilingüe es incierto fuera del inglés.
- Solo funciona en Apple Silicon mediante MLX; no es portable a GPUs NVIDIA/AMD ni a runtimes como vLLM o llama.cpp sin reconversión.
- El contexto efectivo baja a 8K en equipos con 16 GB de memoria unificada.
- Puede alucinar en tareas abiertas, como ocurre con modelos de razonamiento de este tipo; se recomienda validación en producción.
- La licencia MIT del repositorio se hereda/compatibiliza con la del modelo base (MIT), pero conviene revisar los términos del modelo original de Microsoft antes de uso comercial.
- No se han publicado resultados de benchmarks estándar de tareas; la evaluación se limita a métricas de fidelidad de cuantización.
- El número de descargas (306) y la ausencia de likes indican un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio asociado de la cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
