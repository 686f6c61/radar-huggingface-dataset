# Xylolabs/Qwen3-1.7B-MLX-8bit

## Resumen

Qwen3-1.7B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3-1.7B (commit `70d244cc`), publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. No es un modelo nuevo, sino una distribucion de pesos optimizada que reduce el peso del checkpoint original a 1,83 GB manteniendo una fidelidad muy alta respecto a la referencia en BF16. El modelo base Qwen3-1.7B pertenece a la familia Qwen3 de Alibaba, con 1.720.574.976 parametros y una ventana de contexto de 32K tokens segun la tabla de hardware de la model card.

La relevancia de esta ficha radica en que permite ejecutar un modelo conversacional de la familia Qwen3 en equipos de consumo Apple (MacBook Air o Mac mini con 16 GB de memoria unificada) con una perdida de calidad medida muy baja: divergencia KL media de 0,003355 en WikiText-2 y un 97,28% de acuerdo top-1 con el modelo de referencia. Frente a la variante de 4 bits del mismo autor, la de 8 bits sacrifica tamano (1,83 GB frente a 0,99 GB) a cambio de una fidelidad notablemente superior (0,089789 de KL y 86,99% top-1 en la variante de 4 bits).

Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensada para inferencia local mediante la libreria MLX de Apple. La model card no detalla la composicion del dataset de entrenamiento ni los resultados de benchmarks de capacidad, por lo que las cifras disponibles se limitan a las metricas de fidelidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3); pesos cuantizados en formato MLX |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS mixta del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 1,8 GB (checkpoint 8-bit: 1,83 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Esta publicacion no entrena el modelo: aplica cuantizacion post-entrenamiento de 8 bits en formato affine con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. La calibracion de la variante de 4 bits del mismo autor emplea OBS (Optimal Brain Surgeon) con mezcla de precisiones 4/6/8 bits, pero la variante de 8 bits aqui descrita se evalua como cuantizacion affine homogenea de 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre fases de RLHF o DPO del modelo base en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es la evaluacion de fidelidad mediante divergencia KL media y acuerdo top-1 frente a la referencia BF16, sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida de calidad de la cuantizacion de forma reproducible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-1.7B (no verificados con benchmarks en la informacion disponible).
- Soporte de etiquetas think del modelo base Qwen3 (modo de razonamiento), segun la familia a la que pertenece; no detallado en la model card de esta cuantizacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Asistente conversacional local en Mac: ejecutable con `mlx_lm.generate` en equipos Apple Silicon desde 16 GB de memoria unificada, adecuado para prototipos de chat sin conexion a servicios en la nube.
- Generacion de texto en aplicaciones de escritorio para macOS: al integrarse via MLX, permite incorporar un modelo de 1,7B en apps nativas con contexto de 32K tokens sin depender de GPU dedicada.
- Procesamiento de documentos largos en local: la ventana de 32K tokens permite resumir o extraer informacion de contratos, articulos o transcripciones sin truncar el contenido en fragmentos pequenos.
- Evaluacion y comparacion de tecnicas de cuantizacion: al publicar metricas KL y top-1 frente a BF16, sirve como referencia para investigar el impacto de la cuantizacion 8-bit frente a 4-bit en modelos pequenos.
- Desarrollo y pruebas de pipelines de generacion de texto: su reducido consumo de memoria (1,83 GB de checkpoint) facilita ejecutar baterias de pruebas en CI sobre runners macOS con Apple Silicon.
- Base para ajuste fino o destilacion en entornos con recursos limitados: al ser Apache 2.0 y pesar menos de 2 GB, es viable como punto de partida para experimentos de adaptacion en hardware de consumo.
- Educacion y demostraciones: permite ilustrar el funcionamiento de un LLM moderno en un portatil sin infraestructura de servidor, con una fidelidad cercana al modelo original.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 1,83 GB | 0,99 GB |
| WikiText-2 KL media | 0,003355 | 0,089789 |
| WikiText-2 top-1 | 97,28% | 86,99% |
| Held-out KL media | 0,003280 | 0,085542 |
| Held-out top-1 | 97,24% | 86,84% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 1,83 GB; con contexto de 32K y estados de inferencia, la model card indica que cabe desde 16 GB de memoria unificada.
- Hardware validado en la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato MLX esta pensado para Apple Silicon; no se documenta soporte en CUDA en la informacion disponible.
- Cabe en GPU de consumo Apple: si, desde un MacBook Air de 16 GB.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`); vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-1.7B-MLX-8bit | 1,72B | 32K | safetensors / MLX | Apache 2.0 | KL 0,003355, top-1 97,28% |
| Xylolabs/Qwen3-1.7B-MLX-4bit | 1,72B | 32K | safetensors / MLX | Apache 2.0 | 0,99 GB, KL 0,089789, top-1 86,99% |
| Qwen/Qwen3-1.7B (BF16) | 1,72B | 32K | safetensors | Apache 2.0 | Referencia de fidelidad; mayor peso en memoria |

No se dispone de datos de benchmarks de capacidad para comparar con otras familias de modelos del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (1,7B parametros): su capacidad de razonamiento y conocimiento factual es limitada frente a modelos de mayor tamano; no se han publicado benchmarks que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion 8-bit anade una divergencia KL media de 0,003355 respecto a BF16, pequena pero no nula.
- Idiomas soportados no documentados: la model card no especifica la cobertura linguistica, por lo que no se puede garantizar un rendimiento adecuado fuera del ingles o el chino sin validacion previa.
- Dependencia de Apple Silicon: el formato MLX no es portable a CUDA ni a CPU generica sin conversion; limita el despliegue a hardware Apple.
- Sin datos de tool calling, agentes ni benchmarks de capacidad: no se recomienda asumir estas capacidades en produccion sin evaluacion propia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B para confirmar compatibilidad.
- Repositorio con muy poca traccion (11 descargas, 0 likes en el momento de la consulta): no hay evidencia de comunidad ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit
- Repositorio de herramientas del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
