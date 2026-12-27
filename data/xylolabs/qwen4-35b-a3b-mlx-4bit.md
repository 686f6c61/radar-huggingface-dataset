# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por Xylolabs el 4 de diciembre de 2026 y actualizada el 26 de diciembre del mismo ano. El modelo base, desarrollado por Qwen, emplea una arquitectura MoE (mixture of experts) hibrida de atencion lineal y atencion dispersa, con 35.000 millones de parametros totales y 3.000 millones activos por token, disenada para inferencia eficiente en macOS mediante el framework MLX de Apple.

Esta cuantizacion reduce el peso completo a 35,7 GB, lo que permite ejecutar un modelo de 35B en equipos Mac con memoria unificada de 48 a 256 GB, algo inviable con los pesos BF16 de referencia. Ademas, Xylolabs incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB) para decodificacion especulativa en `oMLX`, una herramienta que puede acelerar notablemente la generacion en hardware Apple Silicon.

La relevancia del modelo radica en que trae a un equipo de sobremesa una arquitectura de generacion frontier con contexto nativo de hasta 1.000.000 de tokens (aunque en esta cuantizacion practica el limite depende de la memoria disponible: 32K en 64 GB, 128K en 128 GB y 256K en 256 GB), con capacidades de agente y tool calling heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: atencion lineal + atencion dispersa, con embeddings n-gram |
| Parametros totales | 35B (denominacion del repo: Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion del repo: A3B; no confirmado por la model card) |
| Longitud de contexto | 1M nativo en el base; practico en esta cuantizacion: 32K (64 GB), 128K (128 GB), 256K (256 GB) |
| Tipos de cuantizacion | Solo MLX 4-bit (variantes 8-bit, 6-bit y 3-bit publicadas en la comparativa de accuracy) |
| Idiomas soportados | No disponible (la model card base menciona datos held-out en coreano, codigo y prosa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` (drafter MTP 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Qwen4 que combina atencion lineal y atencion dispersa, optimizada para secuencias largas (ventana nativa de 1.000.000 de tokens) con un cache reducido que acelera la inferencia. Incluye embeddings n-gram que, segun la model card base, mejoran la calidad sin coste computacional ni de memoria del acelerador. La familia Qwen4 proviene de Qwen4-Max, el modelo flagship de Qwen para aplicaciones agenticas de largo alcance, y esta variante open-weight hereda sus tecnicas de entrenamiento.

La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO; el fragmento visible solo menciona "post-trained model". La cuantizacion de Xylolabs es una conversion a MLX del checkpoint `e45bb9529f` seguida de quantizacion a 4 bits, y se acompana de un drafter MTP (multi-token prediction) de 8 bits con 76 tensores `mtp.*` para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion (pipeline: text-generation, conversacional).
- Razonamiento y capacidades agenticas de largo horizonte, segun la model card base.
- Soporte de tool calling y funcion calling (heredado del base y de la API oficial Qwen Cloud).
- Ejecucion multi-paso de agentes y tareas encadenadas.
- Contexto largo nativo de hasta 1M tokens en el modelo sin cuantizar; en la practica, 32K a 256K segun memoria.
- Capacidad de decodificacion especulativa mediante el drafter MTP incluido.
- Capacidades multilingues: no disponible en detalle; se mencionan datos held-out en coreano junto a codigo y prosa.

## Casos de uso

- Agente de programacion local en macOS: el modelo puede integrarse en editores como Cursor, Continue o agentes CLI mediante `oMLX` y la decodificacion especulativa del MTP drafter, reduciendo la latencia en tareas de autocompletado y refactorizacion.
- Asistentes conversacionales on-device: con 32K-128K tokens de contexto y un modelo 35B, es adecuado para asistentes privados que procesan documentos y conversaciones largas sin salir del portatil.
- Procesamiento de documentos extensos: contratos, codigos legales o libros tecnicos pueden caber en la ventana de contexto para resumen, extraccion y Q&A en un Mac Studio de 128 GB.
- Generacion de codigo en pipelines de desarrollo: su soporte de tool calling permite conectarlo a herramientas externas (git, test runners, linters) dentro de flujos de CI/CD o desarrollo asistido.
- Investigacion y prototipado de agentes: investigadores que necesitan evaluar un modelo agentico de 35B en local pueden reproducir conversaciones multi-turno sin coste de API ni salida de datos.
- Analisis de repositorios grandes: la combinacion de atencion dispersa y ventana larga permite revisar vulnerabilidades o generar documentacion sobre un repositorio completo.
- Despliegue con GPU de Apple en equipos de sobremesa: Mac Studio M5 Ultra (256 GB) puede servir el modelo con contexto 256K en aplicaciones de analisis de series temporales, logs largos o analisis de trazas.

## Benchmarks y rendimiento

La model card publica una comparativa de fidelidad de la cuantizacion frente al modelo BF16 de referencia en `mlx-lm`, medida en KL divergence y top-1 agreement sobre WikiText-2 (80 chunks), Chat (40 chunks) y hold-out de coreano/codigo/prosa (40 chunks). No son benchmarks de tareas (MMLU, HumanEval, GSM8K), sino de degradacion por cuantizacion.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Held-out Top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 35,7 GB para el modelo 4-bit; el drafter MTP anade 913 MB. En configuracion practica, 48 GB permiten ejecutarlo con el limite de memoria GPU de macOS elevado; 64 GB con 32K de contexto; 128 GB con 128K; 256 GB con 256K.
- GPU recomendadas: exclusivamente Apple Silicon (M4/M5 Max y M5 Ultra segun la tabla del autor). No es compatible con CUDA.
- Portatiles compatibles: MacBook Pro M4/M5 Max con 48 o 64 GB; Mac Studio M4/M5 Max con 64-128 GB; Mac Studio M5 Ultra con 256 GB.
- Despliegue: `mlx-lm` (requisito `mlx >= 0.32.5` y PR #2140 de mlx-lm) mediante `mlx_lm.generate` o `mlx_lm.server`, y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` en la configuracion del modelo.
- Latencia y throughput: no disponibles. La model card menciona que el drafter MTP permite decodificacion especulativa, pero sin cifras publicadas.

## Comparativa con modelos similares

La model card incluye comparativa solo dentro de la familia de cuantizaciones de Xylolabs; no se han encontrado comparaciones con modelos de terceros en la informacion disponible.

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-4bit (este) | 35B (3B activos) | 32K-256K segun memoria | 35,7 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-MLX-6bit | 35B (3B activos) | Similar | 47,1 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 35B (3B activos) | Similar | 60,3 GB | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-MLX-3bit | 35B (3B activos) | Similar | 28,7 GB | Apache 2.0 | Hugging Face |

Modelos comparables de otros autores o de la misma categoria (MoE de ~30B activos con contexto largo): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion 4-bit: la KL divergence aumenta significativamente respecto a 8-bit (0,054 frente a 0,027 en WikiText-2; 0,032 frente a 0,012 en Chat), con top-1 del 90,36 % frente al 93,37 %. El 7-Q check es 6/7 en 4-bit frente a 7/7 en 8-bit, lo que sugiere un riesgo mayor de respuestas incorrectas en tareas sensibles.
- Compatibilidad muy restringida: solo funciona en Apple Silicon via MLX, no en GPU NVIDIA, AMD ni TPU, lo que limita su uso a hardware de escritorio Apple.
- Requisito de version: `mlx >= 0.32.5` y una PR especifica de mlx-lm (#2140) para soporte de Qwen4; la version de `oMLX` debe ser `>= 0.8.6rc1`. El ecosistema de inferencia fuera de MLX no tiene soporte directo para estos pesos.
- Contexto practico reducido: aunque el modelo base admite 1M de tokens, esta cuantizacion solo alcanza 32K-256K segun la memoria disponible.
- Sesgos conocidos: no hay informacion publicada en la model card.
- Riesgo de alucinacion: no hay datos de evaluacion de alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla clausulas adicionales del modelo base que puedan aplicar.
- El almacenamiento (`35.7 GB`) no se desglosa por archivo en la model card; se asume que coincide con el peso 4-bit mas el drafter.
- Idiomas soportados no documentados formalmente: aunque hay datos de coreano en las evaluaciones, no se garantiza calidad multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- API oficial Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/accuracy-by-size.csv
