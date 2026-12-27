# Xylolabs/Llama-3.1-8B-MLX-3bit

## Resumen

Llama-3.1-8B-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato MLX para ejecucion en hardware de Apple (chips de la serie M). Se trata de un modelo autoregresivo de tipo transformer decoder-only con 8.000 millones de parametros, disenado originalmente por Meta para generacion de texto multilingue y conversacion asistida, con una ventana de contexto de 128.000 tokens en su version original.

Esta variante reduce el peso de los pesos a aproximadamente 4,16 GB en disco (frente a los ~16 GB de la version BF16), lo que permite ejecutar un modelo de 8B en Macs con memoria unificada modesta mediante la libreria ml-explore/mlx-lm. Es relevante para desarrolladores que trabajan en entornos macOS y necesitan un modelo de calidad razonable con huella de memoria muy reducida.

El repo de Hugging Face tiene 444 descargas y 0 likes, fue creado el 8 de diciembre de 2026 y actualizado el 26 de diciembre de 2026. La cuantizacion a 3 bits tiene un coste de calidad medible frente a la referencia BF16, documentado por el autor en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Llama 3.1), decoder-only con GQA (Grouped-Query Attention) |
| Parametros totales | 8.030 millones (modelo base Llama-3.1-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | MLX 3 bits (esta publicacion); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (segun la model card del modelo base) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repo | 4,2 GB |
| Modelo base | meta-llama/Llama-3.1-8B (revision d04e592bb4f6) |
| Fecha de publicacion del modelo base | 23 de julio de 2024 |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo decoder-only de 8B parametros con Grouped-Query Attention, entrenado por Meta sobre mas de 15 billones (15T+) de tokens de texto multilingue procedentes de una nueva mezcla de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. Las versiones instruction-tuned se alinearon mediante supervised fine-tuning (SFT) y RLHF para mejorar utilidad y seguridad. La ventana de contexto nativa es de 128.000 tokens.

Sobre ese modelo, Xylolabs ha aplicado cuantizacion a 3 bits en formato MLX, orientada a la ejecucion en Apple Silicon con memoria unificada. El autor documenta la perdida de calidad frente a la referencia BF16 con metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out: 0,129544 KL (85,14% top-1) en WikiText-2, 0,075244 KL (88,33% top-1) en chat y 0,102968 KL (83,92% top-1) en held-out, con un resultado de 6/7 en la comprobacion de respuestas ("answer check"). El propio autor recomienda esta variante tan solo para entornos con memoria limitada, al quedar por debajo de 4,5 bits por peso.

No se detallan en la informacion disponible la composicion exacta del dataset de cuantizacion, la tecnica concreta de cuantizacion (GPTQ, AWQ, calibracion propia u otra) mas alla de la referencia al repositorio `tensix-bfp-gptq` del autor, ni el numero de tokens de calibracion empleados.

## Capacidades

- Generacion de texto multilingue (ocho idiomas documentados: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Razonamiento, matemati-cas basicas y generacion de codigo, heredados del modelo base Llama 3.1 8B.
- Conversacion asistida multi-turno (la model card del modelo base describe el uso previsto como asistente tipo chat).
- Soporte de tool calling y function calling en el modelo base Llama 3.1 (documentado por Meta para la version instruction-tuned; la model card de esta cuantizacion no detalla si las capacidades de tool calling se conservan integras tras la cuantizacion a 3 bits).
- Capacidad de manejo de contexto largo, hasta 128.000 tokens en el modelo base, con la salvedad del deterioro de calidad esperado por la cuantizacion.
- No es multimodal: solo entrada y salida de texto (y codigo).
- No dispone de "modo thinking" ni capacidades de vision o audio.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo se ejecuta con `mlx_lm.generate` o mediante `mlx-lm` en Python sobre Apple Silicon, lo que permite desplegar un asistente de chat completamente local sin conexion a la nube y con 4,16 GB de huella de memoria.
- Generacion de codigo en entornos de desarrollo sobre Mac: para autocompletado o generacion de fragmentos de codigo en herramientas locales, aprovechando que el modelo base esta entrenado en codigo y que la cuantizacion 3-bit reduce el consumo de memoria a una fraccion del modelo BF16.
- Procesamiento de documentos largos en local: la ventana de contexto de 128.000 tokens permite resumir o analizar documentos extensos, aunque la cuantizacion a 3 bits reduce la fidelidad en tareas de recuperacion de informacion, por lo que conviene validar resultados.
- Prototipado rapido de aplicaciones de texto en portatiles Apple: para prototipos de clasificacion, extraccion de entidades o reformulacion de texto sin coste de API y con privacidad de datos local.
- Evaluacion comparativa de cuantizaciones: util como punto de partida para medir el impacto de la cuantizacion a 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor, usando las metricas de KL y top-1 publicadas.
- Base para fine-tuning ligero local (LoRA/QLoRA en MLX) en entornos con memoria unificada limitada, donde el modelo BF16 no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,16 GB | 0,129544 | 85,14% | 0,075244 | 88,33% | 0,102968 | 83,92% | 6/7 |
| Xylolabs MLX 4-bit | 4,64 GB | 0,038611 | 90,68% | 0,024559 | 92,86% | 0,027745 | 90,04% | no disponible |
| Xylolabs MLX 6-bit | 6,90 GB | 0,002927 | 97,12% | 0,001657 | 97,94% | 0,002140 | 97,20% | 6/7 |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000621 | 98,10% | 0,000415 | 98,69% | 0,000571 | 98,10% | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 4,2 GB, por lo que se necesita al menos unos 5 GB de memoria unificada para cargar los pesos, mas margen para el contexto KV; con la ventana de 128.000 tokens el consumo de KV cache puede crecer significativamente.
- Hardware recomendado: Apple Silicon (serie M1/M2/M3/M4) con 8 GB o mas de memoria unificada; el formato MLX no esta pensado para GPU NVIDIA, a diferencia de GGUF o safetensors en PyTorch.
- Cabe en equipos de consumo: si, en Macs con 8 GB o 16 GB de memoria unificada, incluidas las configuraciones base de portatiles.
- Opciones de despliegue: `mlx-lm` (generacion desde linea de comandos o API Python), servidor `mlx_lm.server`, y la guia de ejecucion publicada en modelzoo.xylolabs.com. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI, que requieren formatos o runtimes distintos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B MLX 3-bit | 8B | 128k | MLX safetensors (~4,16 GB) | Llama 3.1 Community | Cuantizacion 3 bits, calidad reducida (85,14% top-1 en WikiText-2) |
| Xylolabs Llama-3.1-8B MLX 4-bit | 8B | 128k | MLX safetensors (~4,64 GB) | Llama 3.1 Community | Mejor equilibrio calidad/tamano (90,68% top-1) |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128k | safetensors (~16 GB) | Llama 3.1 Community | Referencia sin cuantizar |
| Llama-3.1-8B en GGUF (p.ej. Q4_K_M) | 8B | 128k | GGUF (~4,9 GB) | Llama 3.1 Community | Compatible con llama.cpp, Ollama y GPU NVIDIA/AMD, no con MLX |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida de calidad notable: la divergencia KL en WikiText-2 es 0,129544 y el acuerdo top-1 del 85,14%; el propio autor la recomienda solo para entornos con memoria limitada.
- La perdida de calidad es especialmente relevante en tareas de razonamiento y codigo, donde errores de generacion pueden acumularse; conviene validar en produccion.
- El modelo base Llama 3.1 8B puede alucinar y presenta sesgos de los datos de entrenamiento; la cuantizacion puede amplificar estos errores.
- El soporte de idiomas documentado es limitado a ocho idiomas; la cuantizacion no mejora este aspecto y el espanol, aunque incluido, puede mostrar calidad inferior al ingles.
- La licencia Llama 3.1 Community impone restricciones: uso comercial permitido con condiciones (umbral de 700 millones de usuarios mensuales activos y obligaciones de atribucion), y la Acceptable Use Policy debe respetarse; no es una licencia Apache o MIT.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA sin reconvertir los pesos.
- No se han publicado benchmarks estandar de rendimiento del modelo cuantizado frente a alternativas.
- La model card no detalla el método exacto de cuantizacion ni si las capacidades de tool calling y contexto largo se conservan integras.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Recetas Llama: https://github.com/meta-llama/llama-recipes
- Repo Llama: https://github.com/meta-llama/llama3
