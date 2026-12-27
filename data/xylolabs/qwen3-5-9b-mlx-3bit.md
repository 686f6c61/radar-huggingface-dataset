# Xylolabs/Qwen3.5-9B-MLX-3bit

## Resumen

Xylolabs/Qwen3.5-9B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.5-9B, desarrollada por Xylolabs para su ejecucion en hardware de Apple Silicon mediante la libreria mlx-lm. El modelo base, de aproximadamente 9.000 millones de parametros, combina una arquitectura hibrida de Gated DeltaNet (atencion lineal) y atencion con puertas ("Gated Attention"), con torre de vision integrada y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia de esta version reside en que comprime los pesos BF16 a una media inferior a 4,5 bits por peso (4,98 GB en disco), con un mapa de precision mixto que mantiene en 6 bits las embeddings y la cabeza LM, en BF16 las RMSNorm y aplica cuantizacion OBS/GPTQ en grupos de 64 a las proyecciones. Segun la tabla de precision publicada por el autor, la variante de 3 bits conserva un 88,67 % de acuerdo top-1 en WikiText-2 y un 87,72 % en el conjunto held-out respecto al modelo BF16.

La ficha se basa unicamente en la informacion disponible del repositorio y de la model card del modelo base; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con torre de vision; 32 capas con layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 9B (modelo base; dimension oculta 4096, dimensión intermedia FFN 12288, embeddings 248.320 con padding) |
| Parametros activos | no disponible (la documentacion menciona MoE disperso en Qwen3.5, pero no se detalla para la variante de 9B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX 3-bit con asignacion de precision mixta: atencion y capas sensibles en 4/3 bits, proyecciones MLP en 3 bits, embeddings y LM head en 6 bits, RMSNorm en BF16; grupo de 64, OBS/GPTQ |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 5,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un modelo de lenguaje causal con codificador de vision, entrenado en dos fases (preentrenamiento y postentrenamiento). Su bloque de 32 capas alterna tres sub-bloques de Gated DeltaNet con un sub-bloque de Gated Attention en cada uno de los ocho grupos; el Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128, mientras que la Gated Attention emplea 16 cabezas de Q y 4 de KV con dimension 256 y RoPE de dimension 64. La model card del modelo base menciona entrenamiento con MTP (prediccion de multiples tokens), lo que permite decodificacion especulativa, y fusion temprana de tokens multimodales para alcanzar paridad con Qwen3 en texto e igualar o superar a Qwen3-VL en tareas de vision y agentes.

Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento de Qwen3.5-9B (revision `c20223623576`) generada por Xylolabs con su pipeline de cuantizacion OBS/GPTQ, reconstruida el 2026-12-06. El mapa de precision reduce a 3 bits las proyecciones gate/up/down del MLP y a 4/3 bits la atencion y las capas sensibles de inicio y fin, elevando a 6 bits los token embeddings y la LM head para mitigar la degradacion en esos bloques. No se documentan los datos de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO), aunque la model card menciona escalado de RL sobre entornos de millones de agentes como parte de Qwen3.5.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con etiquetas think para modo de pensamiento.
- Capacidades de vision segun el modelo base (codificador de vision con fusion temprana).
- Generacion de codigo y soporte de tool calling / function calling (heredado del modelo base, aunque no se detalla en la card de la cuantizacion).
- Capacidades multilingues amplias (201 idiomas y dialectos).
- Decodificacion especulativa MTP soportada en oMLX >= 0.8.6rc1 mediante la opcion `mtp_enabled = true`.
- Integracion directa con mlx-lm para ejecucion en Apple Silicon.

## Casos de uso

- Uso local en Mac con memoria unificada: con 4,98 GB de pesos, el modelo cabe en equipos Apple Silicon de 16 GB y permite generar texto sin depender de la nube.
- Analisis de documentos largos: la ventana nativa de 262.144 tokens permite ingerir libros, actas o repositorios completos en una sola pasada.
- Asistentes de codigo locales en portatiles: la cuantizacion 3-bit reduce el coste de memoria lo suficiente para integrarse en agentes de desarrollo que llaman a herramientas via MLX.
- Prototipado de pipelines multimodales en equipos de escritorio: el codificador de vision del modelo base permite describir imagenes y extraer informacion de capturas o documentos escaneados sin servicio externo.
- Traduccion y atencion multilingue en 201 idiomas: aplicable a chatbots regionales que requieren cobertura linguistica amplia.
- Agentes de razonamiento con MTP: la prediccion multi-token acelera la generacion en flujos de agentes con muchas llamadas cortas.
- Evaluacion academica reproducible: al estar cuantizado de forma determinista con OBS/GPTQ y documentarse las metricas KL, sirve para estudiar degradacion por cuantizacion en modelos hibridos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica tabla cuantitativa de la model card es la fidelidad respecto al modelo BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,805 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,566 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,990 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,98 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan 4,98 GB; con la cache KV para 262.144 tokens la memoria adicional no esta documentada en la informacion disponible.
- Hardware objetivo: Apple Silicon (serie M); la libreria MLX no se ejecuta en GPU NVIDIA o AMD.
- GPU consumer: cabe en Mac con 16 GB de memoria unificada o superior; no aplica a RTX 4090, A100 o H100 porque MLX no soporta esas arquitecturas.
- Despliegue: mlx-lm para CLI y API Python (`mlx_lm.generate`); oMLX >= 0.8.6rc1 para servidor local con decodificacion especulativa MTP.
- Latencia y throughput: no disponible (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-3bit | 9B | 262.144 (ext. 1.010.000) | MLX safetensors, 3-bit | Apache 2.0 | Hugging Face (1.095 descargas) |
| Xylolabs MLX 4-bit (Qwen3.5-9B) | 9B | 262.144 | MLX, 4-bit, 5,99 GB | Apache 2.0 | Segun la tabla de la card |
| Qwen/Qwen3.5-9B (BF16) | 9B | 262.144 | Transformers, BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B en vLLM/SGLang | 9B | 262.144 | Formatos Transformers | Apache 2.0 | Requiere GPU NVIDIA u otras |

La variante 4-bit de la misma familia ofrece un acuerdo top-1 de 92,22 % frente al 88,667 % de la 3-bit, a cambio de 1 GB adicional en disco; elegir la 3-bit solo tiene sentido si la memoria es limitada, como indica el propio autor.

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada la calidad: el acuerdo top-1 en WikiText-2 cae al 88,667 % (frente al 99,05 % en 8-bit), por lo que no es aconsejable para tareas con requisitos estrictos de precision.
- El answer check baja a 6/7 frente a 7/7 en 8-bit y 4-bit, señal de fallos esporadicos en preguntas de control.
- Los sesgos del modelo base no se documentan en la informacion disponible, pero persisten tras la cuantizacion.
- Riesgo de alucinacion propio de un LLM de 9B; no se menciona alineacion adicional mas alla del modelo base.
- Solo funciona en Apple Silicon: no es desplegable en infraestructura NVIDIA sin recurrir a la version original de Qwen.
- La licencia Apache 2.0 del modelo base se hereda, pero no hay declaracion explicita del autor sobre soporte o garantias.
- No se documenta la cantidad de datos de entrenamiento ni los idiomas cubiertos especificamente por esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks del cuantizador: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit/blob/main/BENCHMARKS.md
