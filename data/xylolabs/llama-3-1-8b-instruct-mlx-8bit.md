# Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit

## Resumen

Llama-3.1-8B-Instruct-MLX-8bit es una conversión y cuantización a 8 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs para su ejecución sobre MLX, el framework de Apple para cómputo en silicio unificado (Apple Silicon). No se trata de un modelo nuevo: el autor no ha modificado los pesos en cuanto a entrenamiento, sino que ha aplicado una cuantización de 8 bits al checkpoint original en BF16 y lo ha empaquetado en formato MLX para que pueda ejecutarse de forma nativa en Macs con chips de la familia M.

El modelo base es un transformer decoder-only de 8.030.261.248 parámetros con una ventana de contexto de 128K tokens, entrenado por Meta con instrucciones y alineado mediante RLHF y DPO. La relevancia de esta ficha concreta es práctica: permite ejecutar un modelo de 8B con una fidelidad muy alta respecto al BF16 original (KL de 0,000373 en WikiText-2 y 99,15% de coincidencia top-1) ocupando 8,53 GB, lo que lo hace viable en equipos con 16-36 GB de memoria unificada sin necesidad de GPU dedicada.

El interés para desarrolladores es doble: por un lado, ofrece una alternativa de despliegue local en macOS con `mlx-lm`; por otro, la model card publica una comparativa de cuantizaciones a 3, 4, 6 y 8 bits con métricas de divergencia KL y acuerdo top-1 frente a BF16, lo que facilita elegir el compromiso entre tamaño y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado a 8 bits para MLX |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (122K en configuraciones de 36 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits (esta ficha); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El entrenamiento original de Meta incluyó preentrenamiento sobre un corpus multilingüe de gran escala, seguido de ajuste supervisado y alineación mediante RLHF y DPO. Xylolabs no aporta información sobre el proceso de cuantización más allá de que convirtió los pesos a MLX y los cuantizó; la model card remite a `NOTICE` para los detalles de la conversión.

La innovación técnica relevante de esta ficha no está en el modelo sino en el pipeline de cuantización: la model card documenta métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) sobre tres conjuntos (WikiText-2, Chat y held-out), lo que permite cuantificar la pérdida de calidad de forma objetiva. Para 8 bits, la divergencia KL es de 0,000373 en WikiText-2 y 0,000483 en held-out, con acuerdos top-1 del 99,15% y 98,59% respectivamente, valores que indican una degradación prácticamente despreciable.

## Capacidades

- Generación de texto conversacional multi-turno con instrucciones en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento general y respuesta a preguntas sobre contextos largos gracias a la ventana de 128K tokens.
- Generación de código y asistencia de programación, heredada del modelo base Llama 3.1 Instruct.
- Capacidades matemáticas y de razonamiento paso a paso propias del ajuste instructivo de Llama 3.1.
- Soporte de tool calling y function calling, según las capacidades del modelo base.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- No incluye visión, audio ni modo de razonamiento explícito (thinking mode); estas capacidades no están documentadas en la información disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar diálogos multi-turno con contexto largo (hasta 128K tokens) ejecutándose íntegramente en un Mac con memoria unificada, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones LLM en Apple Silicon: con `pip install mlx-lm==0.32.2` y un único comando se puede lanzar el modelo, lo que acelera la iteración durante el desarrollo de prompts y pipelines.
- Procesamiento de documentos largos: la ventana de 128K permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Generación y revisión de código en local: adecuado para autocompletado, explicación de fragmentos y refactorización en flujos de trabajo de desarrollo que requieren confidencialidad del código.
- Atención al cliente automatizada en despliegues de pequeña escala: el modelo puede mantener conversaciones multi-turno con contexto amplio y responder en varios idiomas, con la ventaja de ejecutarse en hardware de sobremesa.
- Traducción y adaptación multilingüe entre los ocho idiomas soportados, especialmente útil para equipos que trabajan con contenido en español, portugués, francés, italiano, alemán, hindi o tailandés.
- Evaluación comparativa de cuantizaciones: investigadores que necesiten medir el impacto de la cuantización en la calidad pueden usar esta ficha junto con las variantes de 3, 4 y 6 bits del mismo autor para reproducir los experimentos de KL y top-1.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta conversión. Sí incluye métricas de fidelidad de la cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,53 GB | 0,000373 | 99,15% | 0,000300 | 99,02% | 0,000483 | 98,59% |
| MLX 6-bit | 6,52 GB | 0,002071 | 97,995% | no disponible | no disponible | 0,002190 | 97,569% |
| MLX 4-bit | 4,64 GB | 0,049026 | 88,529% | 0,045901 | 91,608% | 0,046646 | 89,284% |
| MLX 3-bit | 4,22 GB | 0,098257 | 86,025% | no disponible | no disponible | 0,103999 | 84,873% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada necesaria: 8,53 GB para los pesos en 8 bits; la model card recomienda equipos con 36 GB o más para aprovechar la ventana completa de 128K tokens (122K en la configuración de 36 GB).
- Hardware objetivo: Apple Silicon. La model card lista Mac Studio con M5 Max (32 o 40 núcleos GPU) y M5 Ultra (80 núcleos GPU) con 36, 48, 64, 96, 128, 256 y 512 GB de memoria unificada.
- GPU dedicadas (NVIDIA, AMD): no soportadas por esta conversión, que depende de MLX; para esos entornos habría que usar el checkpoint original o cuantizaciones GGUF/AWQ.
- Despliegue: `mlx-lm` versión 0.32.2, con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8,03B | 128K | MLX safetensors, 8 bits | Llama 3.1 Community | Hugging Face (239 descargas) |
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8,03B | 128K | MLX safetensors, 4 bits | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct (original) | 8,03B | 128K | safetensors BF16 | Llama 3.1 Community | Hugging Face |
| Otras cuantizaciones GGUF de Llama 3.1 8B | 8,03B | 128K | GGUF (Q4, Q5, Q8, etc.) | Llama 3.1 Community | Hugging Face, Ollama |

La comparación más directa es con las otras cuantizaciones del mismo autor: la variante de 8 bits ofrece una fidelidad muy superior a la de 4 bits (KL de 0,000373 frente a 0,049026) a cambio de casi el doble de tamaño (8,53 GB frente a 4,64 GB). Frente al checkpoint original en BF16, la pérdida de calidad es marginal.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos, riesgos de alucinación y limitaciones del Llama 3.1 8B Instruct original.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales) y obliga a cumplir la Acceptable Use Policy incluida en `USE_POLICY.md`.
- Solo se ejecuta con MLX en Apple Silicon; no es portable a CUDA, ROCm ni CPU genérica sin reconversión.
- La cobertura idiomática se limita a los ocho idiomas declarados; el rendimiento en idiomas no listados puede degradarse notablemente.
- El rendimiento en contextos cercanos a 128K depende de la memoria disponible: en equipos de 36 GB la model card reduce la ventana a 122K.
- No se publican benchmarks de tarea, por lo que las afirmaciones sobre calidad en código o matemáticas deben validarse con evaluaciones propias.
- El número de descargas (239) y la ausencia de likes sugieren una adopción todavía muy limitada; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de cuantizaciones: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit/blob/main/BENCHMARKS.md
