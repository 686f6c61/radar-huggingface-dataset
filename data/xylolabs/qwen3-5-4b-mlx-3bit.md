# Xylolabs/Qwen3.5-4B-MLX-3bit

## Resumen

Qwen3.5-4B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs (revision del modelo base: `851bf6e806ef`) para ejecucion en Apple Silicon mediante la libreria `mlx-lm`. Se distribuye como pesos safetensors afin a 3 bits con grupos de 64, cuantizados con metodos OBS/GPTQ, y ocupa 2,389 GB en disco segun la tabla de precision del autor.

El modelo subyacente Qwen3.5-4B es un modelo de lenguaje causal con codificador de vision, de 4.000 millones de parametros, arquitectura hibrida de Gated DeltaNet mas atencion con puerta, y 32 capas. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000 tokens, con soporte declarado de 201 idiomas y dialectos.

La relevancia de esta ficha concreta es de tipo practico: permite ejecutar un modelo de 4B con contexto muy largo en equipos Mac con memoria unificada limitada, aceptando la perdida de fidelidad que implica bajar de 4 a 3 bits. El autor documenta explicitamente esa perdida: frente a 90,05 % de top-1 en held-out del 4-bit, el 3-bit cae al 85,25 %. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) combinado con Gated Attention; 32 capas en patron 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); incluye codificador de vision |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | No disponible (no se declara Mixture-of-Experts en la model card del base; la seccion de elecciones del README alude a MoE de forma generica, pero la configuracion de 4B que se detalla es densa) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3 bits affine con group size 64 (OBS/GPTQ) en MLP y capas sensitivas mixtas 4-bit/3-bit; embeddings y LM head en 6 bits; RMSNorms en BF16; tambien disponibles 8-bit, 6-bit y 4-bit del mismo autor |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del base |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Dimensiones declaradas del base: hidden size 2560, 32 capas, FFN intermedio de 9216, embeddings y salida de 248320 (con pesos atados), Gated DeltaNet con 32 cabezas para V y 16 para QK (dimension 128) y Gated Attention con 16 cabezas Q y 4 KV (dimension 256).

## Arquitectura y entrenamiento

La arquitectura es un hibrido entre atencion lineal y atencion completa con puerta. Los bloques de Gated DeltaNet, una familia de State Space Models/secuencias lineales con compuertas, se intercalan en proporcion 3:1 con bloques de Gated Attention, de forma que la mayoria de capas evita el coste cuadratico de la atencion completa. El contexto nativo de 262.144 tokens y la extension hasta 1.010.000 tokens son coherentes con ese diseno. Ademas, el base se entreno con prediccion multi-token (MTP), lo que la model card del cuantizado aprovecha habilitando decodificacion especulativa MTP en `oMLX >= 0.8.6rc1` con el ajuste `mtp_enabled = true`.

En cuanto a entrenamiento, la model card del base indica preentrenamiento y postentrenamiento con fusion temprana de tokens multimodales (es decir, vision integrada en el preentrenamiento, no anadida despues), y un escalado de aprendizaje por refuerzo en entornos de tipo agente con distribuciones de tareas progresivamente mas complejas. No se especifican en la informacion disponible el numero de tokens totales, la composicion del dataset ni el uso concreto de RLHF o DPO.

Esta variante concreta es solo una cuantizacion: no hay reentrenamiento. Se aplico cuantizacion afin hacia 3 bits con OBS/GPTQ con un mapa de precision por capas: atencion y capas tempranas/tardias sensibles en mixto 4/3 bits, proyecciones MLP gate/up/down en 3 bits, embeddings y LM head en 6 bits para preservar el vocabulario, y RMSNorms sin cuantizar en BF16.

## Capacidades

- Generacion de texto y razonamiento en conversacion multi-turno.
- Codigo y matematicas: el base Qwen3.5 se posiciona como paridad con linea Qwen3 en razonamiento, codigo y agentes.
- Vision: el base es un modelo causal de lenguaje con codificador de vision por fusion temprana; capacidad de comprension visual heredada, aunque la cuantizacion a 3 bits afecta a la fidelidad de esas representaciones.
- Contexto largo: 262.144 tokens nativos, con extension documentada hasta 1.010.000.
- Multilingue: 201 idiomas y dialectos declarados en el base.
- Decodificacion especulativa MTP: soportada en `oMLX >= 0.8.6rc1` mediante el ajuste `mtp_enabled`.
- Entrenamiento orientado a agentes: el base se entreno con RL sobre entornos multiagente; no obstante, la model card de esta cuantizacion no documenta de forma especifica el soporte de tool calling o function calling tras cuantizar.
- Modo de razonamiento extendido: no disponible como detalle en la informacion proporcionada (la model card del base esta truncada antes de esa seccion).

## Casos de uso

- Asistente local en Mac con memoria limitada: ejecucion de Qwen3.5-4B cuantizado ocupando 2,389 GB en disco, lo que deja margen en equipos de 8 GB o 16 GB de memoria unificada donde las variantes 6-bit (3,718 GB) y 8-bit (4,610 GB) resultan mas justas una vez cargado el contexto KV.
- Analisis de documentos largos: con 262.144 tokens de contexto nativo, el modelo permite ingestas de manuales, contratos o expedientes completos sin troceado agresivo, aunque el coste de atencion crece y la fidelidad del 3-bit penaliza la recuperacion fina de detalles.
- Generacion de codigo en entorno de desarrollo de macOS: integracion en flujos de edicion local con `mlx-lm`, sin envio de codigo a la nube, usando el modelo como autocompletado o generador de explicaciones sobre el repositorio.
- Prototipado de agentes con decodificacion especulativa: activar MTP en oMLX para reducir el coste por token en interacciones multi-paso de un agente, aunque la calidad del 3-bit limita el uso en produccion con herramientas criticas.
- Clasificacion y resumen multilingue en lote: aprovechar los 201 idiomas declarados del base para tareas de enrutado, clasificacion y extraccion sobre texto en varios idiomas, donde errores de 3 bits tienen menos impacto que en generacion abierta.
- Evaluacion comparativa de cuantizaciones: el propio autor publica cifras de KL y top-1 frente a BF16, lo que permite usar este checkpoint como referencia para medir el impacto de la cuantizacion en un pipeline propio de preguntas y respuestas.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente a Qwen3.5-4B en BF16 (step=1024), publicados por el autor:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,610 | 0,001834 | 97,71 | 0,000964 | 98,19 |
| MLX 6-bit | 3,718 | 0,002671 | 97,22 | 0,002062 | 97,76 |
| MLX 4-bit | 2,556 | 0,036317 | 89,99 | 0,041188 | 90,05 |
| MLX 3-bit (esta ficha) | 2,389 | 0,095749 | 85,72 | 0,097673 | 85,25 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El bloque de resultados de lenguaje del base aparece truncado en la model card proporcionada.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon exclusivamente; la libreria es `mlx` y los pesos no son compatibles con CUDA ni ROCm sin conversion.
- Tamano en disco: 2,389 GB segun la tabla del autor (el repo ocupa 2,4 GB).
- VRAM/memoria unificada estimada: no disponible como cifra oficial. El autor etiqueta esta variante como "below 4.5 bits per weight: for memory-limited use". A partir del tamano en disco y del contexto KV, es razonable una holgura de varios GB por encima de los 2,389 GB de pesos, pero no hay medicion publicada.
- GPU recomendadas: no disponible; en Apple Silicon se ejecuta sobre GPU por mental y CPU en M1/M2/M3/M4 (incluso en variantes Pro/Max/Ultra para contextos largos).
- Caben en GPU de consumo: si, en Mac de consumo con memoria unificada de 8 GB o superior, condicionado al tamano de contexto elegido. No aplica a GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), servidor `oMLX >= 0.8.6rc1` con `omlx serve --model-dir`, descarga con `hf download`. No es compatible con vLLM, TGI o llama.cpp en su formato actual; para esas rutas habria que usar los pesos originales del base.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se menciona la opcion de decodificacion especulativa MTP para reducir el coste por token, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-3bit | 4B (3-bit, 2,389 GB) | 262.144 (extensible a 1.010.000) | MLX safetensors | Apache 2.0 | top-1 held-out 85,25 % frente a BF16 |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B (4-bit, 2,556 GB) | 262.144 | MLX safetensors | Apache 2.0 | top-1 held-out 90,05 % (+4,8 puntos frente al 3-bit, +0,167 GB) |
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B (6-bit, 3,718 GB) | 262.144 | MLX safetensors | Apache 2.0 | top-1 held-out 97,76 % (+12,5 puntos, +1,329 GB) |
| Qwen/Qwen3.5-4B | 4B BF16 | 262.144 | safetensors (Transformers) | Apache 2.0 | Referencia BF16; compatible con vLLM, SGLang y KTransformers |

La comparacion relevante es interna a la familia: el 4-bit ofrece +4,8 puntos de top-1 por solo 0,167 GB mas, por lo que el 3-bit solo se justifica si el espacio de memoria es realmente critico. No se dispone en la informacion de modelos comparables de otros autores con la misma arquitectura hibrida y el mismo tamano.

## Limitaciones y advertencias

- Perdida de fidelidad sustancial: top-1 en held-out del 85,25 % y KL de 0,0977 frente a valores de 0,002 en 6-bit. El propio autor la recomienda solo para casos con memoria muy restringida.
- Riesgo de alucinacion incrementado por la cuantizacion en proyecciones MLP a 3 bits, especialmente en tareas de razonamiento, matematicas y codigo donde los errores de token se acumulan.
- Sesgos: no se documenta el dataset de entrenamiento del base; los sesgos linguisticos y culturales de 201 idiomas no se detallan en la informacion disponible.
- Restriccion de plataforma: uso dependiente de Apple Silicon; el despliegue en servidor NVIDIA exige acudir a los pesos originales.
- Licencia Apache 2.0: uso comercial permitido con atribucion, pero tanto `mlx-lm` como `oMLX` (no verificados en esta informacion) pueden tener sus propias condiciones.
- Enrutado de preguntas: el 3-bit puede fallar en tareas sensibles a tokens especificos (nombres propios, cifras, identificadores de codigo).
- Contexto largo: no se especifica en la informacion el metodo de extension mas alla de 262.144 tokens ni el coste de memoria de KV en contexto extenso.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Run guide: https://modelzoo.xylolabs.com/m/qwen3.5-4b-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat Qwen: https://chat.qwen.ai
- Repo de metodos: https://github.com/XylolabsInc/tensix-bfp-gptq
