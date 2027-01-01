# UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e

## Resumen

Uraion-2.0-35B-MLX-oQ2.7e es una cuantizacion de precision mixta (oQ2.7e, 4,01 BPW efectivos) del modelo Uraion-2.0-35B, un transformer de tipo Mixture of Experts (MoE) con arquitectura Qwen4 y mecanismo DeltaNet, desarrollado por UraionLabs. El paquete esta orientado exclusivamente a Apple Silicon mediante MLX y oMLX, con pesos en formato safetensors y un diseno de precision mixta basado en matrices de importancia (imatrix) y calibracion por capas en BF16.

El modelo resuelve el problema de ejecutar un MoE de 35.000 millones de parametros (con unos 3.000 millones activos, segun la nomenclatura 35b-a3b) en Macs con memoria unificada de 24 a 32 GB, gracias a una tabla PLE mapeada en SSD que reduce la residencia en memoria a 15,70 GB. Su ventana de contexto declarada es de 1 millon de tokens y esta enfocado en generacion de codigo, agentes de software, tool calling y razonamiento conciso con ahorro de tokens.

Es relevante ahora porque permite inferencia local y privada de un modelo de clase 35B en hardware de consumo Apple, con licencia Apache 2.0 y una familia de cuantizaciones con metricas de fidelidad publicadas (KLD, divergencia Top-1 y delta de perplejidad) frente al checkpoint BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con DeltaNet, transformer con mezcla de expertos |
| Parametros totales | 35.000 millones (nomenclatura 35b-a3b; recuento sin verificar) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura 35b-a3b) |
| Longitud de contexto | 1M tokens (1.000.000) |
| Tipos de cuantizacion | oQ2.7e (precision mixta, group_size=64, bfloat16, imatrix), 2 bits nominales, 4,01 BPW efectivos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe repo hermano en GGUF de 1 a 16 bits |

Datos adicionales del repositorio: tamano en disco de 28,50 GB, residencia en memoria de 15,70 GB con tabla PLE mapeada en SSD, tamano del repo en Hugging Face de 28,5 GB, libreria `mlx` y pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con atencion DeltaNet y ventana de contexto de 1 millon de tokens. La nomenclatura 35b-a3b indica 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Esta variante concreta se ha generado directamente desde el checkpoint BF16 sin cuantizar mediante la cuantizacion mejorada `oQe` de oMLX 0.8.10.dev2, con `group_size=64`, precision bfloat16 y calibracion por streaming de capas en BF16. Incluye una tabla PLE (probablemente embeddings posicionales o de lookup) que puede mapearse desde SSD (`qwen4_ple_ssd_offload`), lo que reduce la memoria residente. El autor publica metricas de fidelidad frente a logits de referencia en float32 (perplejidad de referencia 4,872) sobre un conjunto fijo de 64 secuencias de 512 tokens (32.704 posiciones): para esta build, KLD medio de 0,2636, divergencia Top-1 del 17,30 % y un incremento de perplejidad del 9,58 %. Tambien se publican ficheros de procedencia y checksums (`quantization_info.json`, `oq_imatrix_report.json`, `smoke_test.json`, `SHA256SUMS`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento conciso y orientado al ahorro de tokens (concise-reasoning, token-efficient).
- Generacion y edicion de codigo, con enfasis en ingenieria de software (SWE).
- Uso como agente de codigo en tareas multipaso (agentic, coding-agent).
- Soporte de tool calling y function calling.
- Razonamiento matematico y cientifico (tags math y gpqa).
- Evaluaciones asociadas a HumanEval y GPQA en el modelo base.
- Contexto largo de hasta 1 millon de tokens.
- Ejecucion local y privada en Apple Silicon mediante MLX, con soporte de memoria unificada y Metal.
- No se declara soporte de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Agente de codigo local en Mac: el modelo puede resolver tareas de edicion y refactorizacion multipaso usando tool calling, con la ventaja de que todos los datos permanecen en el equipo; la ventana de 1M tokens permite cargar repositorios completos o historiales largos de conversacion.
- Asistente de programacion en IDE para desarrolladores con Apple Silicon: al residir en 15,70 GB con la tabla PLE mapeada en SSD, cabe en equipos de 24-32 GB y ofrece generacion de codigo y explicaciones sin conexion a la nube.
- Automatizacion de CI/CD con revision de codigo: el soporte de function calling y el razonamiento conciso permiten integrar el modelo en pipelines para generar parches, resumir diffs o comprobar cambios, reduciendo el consumo de tokens respecto al modelo base.
- Atencion al cliente tecnica en ingles: las conversaciones multi-turno con contexto muy largo se benefician de la ventana de 1M tokens, aunque la cuantizacion de 2,7 bits introduce un aumento de perplejidad del 9,58 % que debe valorarse en respuestas sensibles.
- Analisis de documentacion tecnica extensa: el contexto de 1M tokens permite resumir o consultar manuales, especificaciones y bases de codigo completas en local, sin enviar informacion a servicios externos.
- Prototipado de agentes de investigacion matematica o cientifica: los tags gpqa y math indican capacidad para razonamiento cientifico, util en entornos de investigacion con requisitos de privacidad.
- Despliegue en entornos aislados o air-gapped: al ser Apache 2.0 y ejecutarse en MLX, puede distribuirse en equipos Mac sin acceso a Internet para tareas de asistencia de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. El autor publica resultados de referencia del modelo padre, medidos con `llama.cpp b13733` (UD-IQ4_XS + delta float32 exacto, NVIDIA L4 de 24 GB, temperature 0,0, seed 42, reasoning_effort high), que no se han vuelto a ejecutar en esta build MLX:

| Benchmark (referencia del padre) | Items | Uraion 2.0 35B | Qwen4-35B-A3B | Delta de tokens de pensamiento |
|---|---:|---:|---:|---:|
| Overall multi-dominio held-out | 500 | 85,2 % (426/500) | 80,8 % (404/500) | -39,5 % |

Metricas de fidelidad de la cuantizacion (frente a BF16, conjunto de 32.704 posiciones):

| Metrica | Valor |
|---|---|
| KLD media | 0,2636 |
| Divergencia Top-1 | 17,30 % |
| Incremento de perplejidad | +9,58 % |
| BPW efectivos | 4,01 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24-32 GB recomendados por el autor, con 15,70 GB residentes si se usa el mapeo de la tabla PLE en SSD y 28,50 GB de pesos en disco.
- Plataforma: exclusivamente Apple Silicon (MLX, Metal, memoria unificada); no hay soporte para GPU NVIDIA ni AMD en este repositorio.
- GPU recomendadas: no aplica; se ejecuta en chips Apple M-series con 24 GB o mas de memoria unificada. No cabe en consumer GPU convencionales de NVIDIA.
- Opciones de despliegue: runtime oMLX / MLX (`mlx-lm`, `mlx-vlm`); para otros entornos existe el repo hermano `Uraion-2.0-35B-GGUF` (1-16 bits).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion-2.0-35B-MLX-oQ2.7e | 35B MoE (A3B) | 1M | KLD 0,2636; delta PPL +9,58 % | Apache 2.0 | Hugging Face (MLX) |
| Uraion-2.0-35B-MLX-oQ4e | 35B MoE (A3B) | 1M | KLD 0,0563; delta PPL +0,53 % | Apache 2.0 | Hugging Face (MLX) |
| Uraion-2.0-35B-MLX-oQ3e | 35B MoE (A3B) | 1M | KLD 0,1224; delta PPL +1,80 % | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B | 35B MoE (A3B) | no disponible | 80,8 % en 500 tareas held-out | no disponible | no disponible |

La comparativa de calidad se limita a las builds de la misma familia, ya que no se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,7 bits (4,01 BPW) degrada la fidelidad de forma apreciable: divergencia Top-1 del 17,30 % y aumento de perplejidad del 9,58 %, muy superiores a oQ4e (0,0563 KLD, +0,53 % PPL). El propio autor recomienda oQ4e como punto de partida.
- Riesgo de alucinacion incrementado por la cuantizacion agresiva, especialmente en tareas de razonamiento, matematicas y generacion de codigo.
- El modelo solo declara soporte de ingles; no hay datos de rendimiento en otros idiomas.
- Los resultados de benchmarks del modelo padre no se han reproducido en esta build MLX.
- La ejecucion depende de una version de desarrollo de oMLX (0.8.10.dev2) y del mapeo de la tabla PLE en SSD, lo que anade dependencia de disco y del ecosistema Apple.
- No hay soporte para GPU NVIDIA; para esos entornos hay que recurrir al repo GGUF.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion exigidos por la licencia.
- Es una build experimental (tag experimental) con 0 descargas y 0 likes en el momento de la ficha; no se recomienda en produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Coleccion Uraion-2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Web de Uraion Labs: https://uraionlabs.com/
- Ficheros de fidelidad y procedencia (en el repo): `quantization_info.json`, `quant_fidelity.json`, `oq_imatrix_report.json`, `smoke_test.json`, `SHA256SUMS`
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ2.7e/blob/main/LICENSE
