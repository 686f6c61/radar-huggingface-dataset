# Xylolabs/Qwen3.5-9B-MLX-6bit

## Resumen

Qwen3.5-9B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un modelo de lenguaje causal con codificador de vision de 9.000 millones de parametros, desarrollado por Alibaba Qwen, que combina una arquitectura hibrida de Gated Delta Networks (atencion lineal) y atencion con compuertas, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000.

La cuantizacion se ha realizado con OBS/GPTQ y ocupa 7,276 GB (6,50 bits por peso), lo que permite ejecutar un modelo de 9B con contexto muy largo en equipos con memoria unificada limitada, como portatiles y equipos de sobremesa con chip Apple M-series. Frente a la version BF16, la cuantizacion de 6 bits mantiene una divergencia KL de 0,003068 en WikiText-2 y un 97,27 % de acuerdo top-1, lo que la sitúa como un compromiso razonable entre fidelidad y huella de memoria.

La relevancia actual reside en que Qwen3.5 incorpora entrenamiento multimodal por fusion temprana, soporte declarado de 201 idiomas y dialectos, y un modo de razonamiento por pasos (etiquetas think en el modelo base), capacidades que en un modelo de 9B son poco habituales. Esta version cuantizada es la via practica para aprovechar esas capacidades en hardware Apple sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, transformer causal con codificador de vision |
| Parametros totales | 9B (segun model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine 6 bits (grupo 64) con OBS/GPTQ; embeddings y LM head en 8 bits; RMSNorm en BF16 |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 7,276 GB |
| Dimension oculta | 4096 |
| Capas | 32, con layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Cabezas de atencion | Gated DeltaNet: 32 (V) y 16 (QK), dim 128; Gated Attention: 16 (Q) y 4 (KV), dim 256 |
| FFN intermedio | 12288 |
| Vocabulario | 248.320 (con padding) |
| MTP | Entrenado con multi-steps (multi-token prediction) |
| Libreria | mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que alterna bloques de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y bloques de Gated Attention clasica. El layout concreto es de 8 repeticiones de tres capas de Gated DeltaNet seguidas de una capa de Gated Attention, cada una acompanada de su FFN. Esta combinacion reduce el coste de atencion en contextos muy largos (hasta 1.010.000 tokens declarados) manteniendo la capacidad expresiva de la atencion completa en capas intercaladas.

El entrenamiento del modelo base se realizo en dos fases, preentrenamiento y postentrenamiento, con fusion temprana de tokens multimodales (texto e imagen) y un esquema de RL escalado a entornos con millones de agentes. La model card del modelo base menciona ademas el uso de multi-token prediction (MTP) durante el entrenamiento. No se dispone de datos sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni los metodos concretos de alineacion (RLHF, DPO) en la informacion proporcionada.

La capa de cuantizacion anadida por Xylolabs aplica OBS/GPTQ con grupo de 64 elementos: las proyecciones de atencion, recurrencia y MLP se cuantizan a 6 bits, mientras que los embeddings de tokens y la LM head se mantienen en 8 bits para preservar la fidelidad de la distribucion de salida. Las RMSNorm permanecen en BF16.

## Capacidades

- Generacion de texto en modo conversacional y completado de contexto largo.
- Razonamiento por pasos mediante etiquetas think en el modelo base (modo de pensamiento).
- Capacidades de codigo, matematicas y agentes, segun los benchmarks declarados por Qwen para la familia Qwen3.5.
- Comprension visual: el modelo base incorpora codificador de vision con fusion temprana (la cuantizacion MLX cubre los pesos del modelo de lenguaje; el soporte efectivo de vision en esta variante no esta detallado en la model card).
- Soporte multilingue amplio: 201 idiomas y dialectos declarados.
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la ficha de cuantizacion).
- Razonamiento multi-paso y uso en entornos de agentes.
- Contexto extensible hasta 1.010.000 tokens con tecnicas de extension de longitud.

## Casos de uso

- Analisis de documentos extensos en local: con 262.144 tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sobre un Mac con memoria unificada de 16-32 GB, sin enviar datos a la nube.
- Asistentes de programacion en Apple Silicon: integrado via mlx-lm en editores y terminales, permite autocompletado, explicacion de codigo y refactorizacion con contexto de repositorio amplio, manteniendo los datos en el equipo.
- Atencion al cliente multilingue: los 201 idiomas declarados y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso y clientes de distintas regiones.
- Procesamiento de imagenes y documentos escaneados: la base multimodal del modelo permite extraer informacion de capturas, diagramas o PDF renderizados combinada con razonamiento textual (sujeto a que la variante MLX exponga el codificador de vision).
- Agentes autonomos en entornos de desarrollo: el soporte de tool calling y razonamiento multi-paso del modelo base lo hace apto para orquestar llamadas a APIs, ejecutar comandos y encadenar tareas en pipelines locales.
- Generacion aumentada por recuperacion (RAG) en local: la ventana de contexto permite insertar decenas de fragmentos recuperados sin truncar, util en entornos con requisitos de privacidad o sin conectividad.
- Evaluacion e investigacion en hardware de consumo: al ocupar 7,276 GB, sirve como banco de pruebas para experimentos de razonamiento y agentes en equipos Apple sin GPU dedicada.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al modelo base en BF16 (divergencia KL y acuerdo top-1, step=1024):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,515 | 0,000573 | 99,05 | 0,000343 | 98,65 | 7/7 |
| Xylolabs MLX 6-bit | 7,276 | 0,003068 | 97,27 | 0,002201 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 5,700 | 0,024386 | 92,22 | 0,027930 | 92,30 | 7/7 |
| Xylolabs MLX 3-bit | 4,69 | 0,062546 | 88,667 | 0,082314 | 87,720 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion concreta. La model card del modelo base enlaza graficas de benchmarks de la familia Qwen3.5, pero los valores numericos no aparecen en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,276 GB solo para pesos; con overhead de mlx-lm y cache KV, se recomienda un minimo de 10-12 GB de memoria unificada para contextos cortos y 16-32 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). El formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en equipos de consumo: si, en Mac con 16 GB o mas de memoria unificada; en configuraciones de 8 GB solo con contextos muy reducidos.
- Opciones de despliegue: mlx-lm (libreria oficial de Apple para MLX); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que esperan formatos GGUF o safetensors de Transformers. El modelo base Qwen3.5-9B si es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-MLX-6bit | 9B | 262.144 (ext. 1.010.000) | MLX 6-bit, 7,276 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-8bit | 9B | 262.144 (ext. 1.010.000) | MLX 8-bit, 9,515 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-4bit | 9B | 262.144 (ext. 1.010.000) | MLX 4-bit, 5,700 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 (ext. 1.010.000) | BF16 safetensors Transformers | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes del mismo tamano (por ejemplo, familias de 8-9B de otros proveedores) no esta disponible en la informacion proporcionada. Dentro de la propia familia de cuantizaciones, la version de 6 bits ofrece un equilibrio: frente a 8 bits reduce el tamano un 23,5 % con un acuerdo top-1 de 97,27 % frente a 99,05 %; frente a 4 bits aumenta el tamano un 27,6 % pero mejora el acuerdo top-1 en 5 puntos porcentuales.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL de 0,003068 en WikiText-2 y 6/7 en el answer check, frente a 7/7 de las versiones de 8 y 4 bits. Para tareas sensibles a la precision exacta, conviene validar con la version de 8 bits o el modelo base.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web masivos, es esperable sesgo de dominio y cultural.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el modo de razonamiento con etiquetas think puede mitigarlo parcialmente, pero no lo elimina.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, el rendimiento en ventanas muy largas depende del hardware y de la memoria disponible; con 7,276 GB de pesos, la cache KV limita el contexto efectivo en equipos de 16 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay clausulas de uso aceptable adicionales documentadas en esta ficha.
- Caveat de plataforma: el formato MLX solo funciona en Apple Silicon; no se puede desplegar en servidores x86 con GPU NVIDIA sin reconvertir al modelo base o a GGUF.
- La model card no detalla el comportamiento de la torre de vision tras la cuantizacion; si se necesita vision, conviene verificar empiricamente.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; el dato de 9B procede de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizacion 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Cuantizacion 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Cuantizacion 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks de la cuantizacion: BENCHMARKS.md (referenciado en la model card del repositorio)
