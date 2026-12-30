# Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit

## Resumen

Llama-3.2-3B-Instruct-MLX-3bit es una versión cuantizada a 3 bits del modelo instructivo de 3,21B parámetros de Meta, publicada por Xylolabs en formato MLX (la librería de Apple Silicon) y pensada para ejecución en memoria muy limitada. Emplea una arquitectura transformer autorregresiva con Grouped-Query Attention (GQA) y embeddings compartidos, y reduce el peso del repositorio a 1,68 GB frente a los ~6,4 GB que ocuparía el checkpoint en BF16. La cuantización se mide explícitamente contra la referencia BF16 con divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out: 0,097/85,86 %, 0,104/86,78 % y 0,112/81,71 %, respectivamente.

El modelo base es Llama 3.2 3B Instruct, entrenado por Meta sobre hasta 9T tokens y afinado con SFT y RLHF para conversación multilingüe, recuperación agéntica y resumen. La versión de Xylolabs es, por tanto, un derivado de inferencia: conserva el comportamiento instructivo del original y añade una opción de despliegue de bajo consumo para Mac con Apple Silicon mediante `mlx-lm`. Con 621 descargas y un repositorio de 1,7 GB, es relevante para desarrolladores que necesitan un asistente conversacional local en portátiles con poca memoria unificada y que aceptan una pérdida de fidelidad notable a cambio de reducir el tamaño a menos de 4,5 bits por peso.

Es importante tener en cuenta que el contexto efectivo de la familia cuantizada de Llama 3.2 se declara en 8k tokens, frente a los 128k del modelo original sin cuantizar, y que el modelo es de solo texto (entrada y salida textual, con código). La licencia aplicable es la Llama 3.2 Community License, con su política de uso aceptable adjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos (base Llama 3.2 Instruct) |
| Parametros totales | 3,21B (modelo base); el recuento del repo cuantizado no está verificado |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 8k tokens en las versiones cuantizadas de Llama 3.2 (128k en el modelo base sin cuantizar) |
| Tipos de cuantizacion | 3 bits por peso (MLX); la serie de Xylolabs también ofrece 4, 6 y 8 bits |
| Idiomas soportados | Oficialmente: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) con Acceptable Use Policy |
| Formato de pesos | MLX safetensors (librería `mlx`); tamaño de repo 1,7 GB, cuantizado 1,68 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 3B: transformer autorregresivo con GQA para mejorar la escalabilidad en inferencia y embeddings compartidos entre entrada y salida. Meta entrenó el base sobre una mezcla nueva de datos públicos en línea con hasta 9T tokens, con fecha de corte de conocimiento en diciembre de 2023, y lo alineó mediante supervisión fina (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF) para utilidad y seguridad.

Sobre esa base, Xylolabs aplica una cuantización de 3 bits en formato MLX, con un presupuesto inferior a 4,5 bits por peso y orientada explícitamente a usos con memoria restringida. La conversión usa como referencia exacta el checkpoint `0cb88a4f764b` de `meta-llama/Llama-3.2-3B-Instruct` y publica métricas de degradación frente a BF16 en tres conjuntos (WikiText-2, chat y held-out), además de gráficas de KL media y acuerdo top-1 por tamaño de fichero. No se documentan cambios en los datos de entrenamiento ni etapas adicionales de ajuste por encima del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en modo instructivo, optimización declarada para diálogo multilingüe.
- Recuperación agéntica y resumen, según la descripción de casos de uso de Llama 3.2 Instruct.
- Generación de código y texto multilingüe (ocho idiomas oficialmente soportados).
- Razonamiento y matemáticas básicas propias de un modelo de 3B instruct.
- Alineación a preferencias humanas mediante SFT y RLHF (utilidad y seguridad).
- Ejecución local en Apple Silicon a través de `mlx-lm` con un solo comando de línea de comandos.
- No dispone de visión, audio ni modalidades distintas del texto.

## Casos de uso

- Asistente conversacional local en portátil Mac: con 1,68 GB de pesos, el modelo cabe en memoria unificada junto al resto del sistema y se invoca con `mlx_lm.generate`, lo que permite prototipar un chatbot sin GPU dedicada ni conexión.
- Redacción y resumen de documentos en español o inglés: el modelo está entrenado para resumen y diálogo multilingüe, y su ventana de 8k tokens cubre artículos, correos e informes breves.
- Enrutado y clasificación de consultas en un pipeline mayor: por su tamaño reducido, puede actuarse como primer filtro (intención, idioma, urgencia) antes de derivar a un modelo mayor.
- Generación de borradores de código y explicaciones técnicas: el base incluye código en sus salidas y admite instrucciones en conversación, útil para autocompletado asistido o documentación en local.
- Prototipado de agentes simples con recuperación: la familia está optimizada para tareas agénticas de recuperación y resumen; a 8k tokens permite flujos de una o dos llamadas encadenadas.
- Inferencia de bajo presupuesto en entornos de desarrollo o CI con hardware de Apple: sirve para pruebas de integración de `mlx-lm` y validación de prompts antes de desplegar en un modelo mayor.
- Anonimización o preprocesado textual por lotes en local: por su baja huella de memoria, puede ejecutarse en paralelo con otros procesos en una máquina de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente a la referencia BF16 del mismo modelo:

| Variante | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,68 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % |
| Xylolabs MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % |
| Xylolabs MLX 6-bit | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % |
| Xylolabs MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % |

La variante de 3 bits es la que más se aleja de BF16: pierde entre 4 y 13 puntos de acuerdo top-1 según el conjunto y multiplica por 26–60 la divergencia KL respecto a la variante de 8 bits. El propio autor la etiqueta como opción "para uso con memoria limitada".

## Requisitos de hardware

- VRAM/memoria: 1,68 GB de pesos en 3 bits; el consumo real añade la caché KV y el overhead del runtime, por lo que conviene reservar del orden de 3–4 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada (M1, M2, M3 y M4 y sus variantes Pro/Max) al ser el formato MLX; no está pensado para GPUs NVIDIA/AMD, que requieren otro formato de pesos (GGUF u otro).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon, incluidos modelos de gama base de 8 GB de memoria unificada.
- Despliegue: `mlx-lm` (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit --prompt "Hello"`). No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp para este repositorio concreto.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de tiempo hasta el primer token.
- Alternativa si el presupuesto de memoria lo permite: la variante de 4 bits ocupa 1,85 GB con métricas claramente mejores y sería preferible en la mayoría de despliegues.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Tamaño | Licencia | Fidelidad frente a BF16 (held-out top-1) |
|---|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-MLX-3bit (este) | 3,21B | 8k (cuantizado) | MLX safetensors | 1,68 GB | Llama 3.2 Community | 81,71 % |
| Llama-3.2-3B-Instruct-MLX-4bit (Xylolabs) | 3,21B | 8k (cuantizado) | MLX safetensors | 1,85 GB | Llama 3.2 Community | 87,10 % |
| Llama-3.2-3B-Instruct-MLX-6bit (Xylolabs) | 3,21B | 8k (cuantizado) | MLX safetensors | 2,77 GB | Llama 3.2 Community | 96,71 % |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | safetensors | ~6,4 GB (no indicado en la información) | Llama 3.2 Community | referencia |

No se dispone en la información proporcionada de datos de otros modelos de 3B comparables (Qwen, Gemma, Phi) ni de sus benchmarks, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce una degradación medible: KL de 0,112 y acuerdo top-1 del 81,71 % en held-out, lo que implica errores de tokenización o elección de palabra en aproximadamente una de cada cinco posiciones evaluadas frente a BF16.
- El contexto declarado para las variantes cuantizadas de Llama 3.2 se reduce a 8k tokens, muy lejos de los 128k del modelo original; no debe asumirse ventana larga.
- Riesgo de alucinación propio de un modelo de 3B, agravado por la pérdida de fidelidad de la cuantización; conviene verificar salidas en tareas factuales exige fuentes.
- Sesgos y seguridad: el modelo es estático y entrenado sobre una mezcla de datos públicos en línea con corte en diciembre de 2023; no incorpora conocimiento posterior.
- Licencia restringida: la Llama 3.2 Community License impone obligaciones (aviso de licencia, política de uso aceptable, umbral de usuarios mensuales con requisitos adicionales); no es una licencia permisiva tipo Apache 2.0.
- El formato MLX limita el despliegue a Apple Silicon: no hay pesos GGUF ni safetensors estándar para servidores NVIDIA en este repositorio.
- No se documentan mediciones de latencia, throughput ni pruebas de estrés, por lo que el rendimiento en producción debe validarse antes de usarlo.
- Las métricas publicadas son de fidelidad frente al BF16 del mismo modelo, no de calidad absoluta de la tarea; no sustituyen a benchmarks de razonamiento o código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-3bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2 Community: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Llama Recipes: https://github.com/meta-llama/llama-recipes
- README de Llama Models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Benchmark completo del repo: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit/blob/main/BENCHMARKS.md
- Papel referenciado: https://arxiv.org/abs/2204.05149
- Papel referenciado: https://arxiv.org/abs/2405.16406
