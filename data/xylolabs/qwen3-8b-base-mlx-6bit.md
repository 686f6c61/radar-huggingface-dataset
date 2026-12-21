# Xylolabs/Qwen3-8B-Base-MLX-6bit

## Resumen

Qwen3-8B-Base-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs. El modelo original es un transformer causal denso de 8.200 millones de parametros (6.950 millones sin contar los embeddings) desarrollado por el equipo Qwen, con 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y una longitud de contexto de 32.768 tokens.

Esta version cuantizada aplica una cuantizacion afin de 6 bits con group_size=64 a las proyecciones de atencion y MLP, manteniendo los embeddings y el lm_head en 8 bits y las capas de normalizacion en BF16. El resultado ocupa 6,967 GB en disco, frente a los aproximadamente 16 GB que ocuparia el modelo en BF16, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada especifica para el ecosistema MLX (Apple), con metricas de fidelidad publicadas frente a la referencia BF16 en PyTorch. Es un modelo base (no instruct), por lo que esta pensado para fine-tuning o para servir como punto de partida, no para uso conversacional directo sin ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA y qk layernorm |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits afin (group_size=64) en atencion y MLP; 8 bits afin (group_size=64) en embeddings y lm_head; BF16 en RMSNorm |
| Idiomas soportados | No disponible en la ficha (el modelo base Qwen3 se entreno con 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |
| Capas | 36 |
| Cabezas de atencion | 32 Q / 8 KV (GQA) |
| Tamano del repositorio | 7,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un transformer causal denso de 36 capas con atencion de consulta agrupada (32 cabezas Q, 8 cabezas KV) y qk layernorm, una innovacion arquitectonica introducida en la generacion Qwen3 para mejorar la estabilidad del entrenamiento. El preentrenamiento se realizo en tres etapas sobre 36 billones de tokens en 119 idiomas: la primera etapa cubre modelado general de lenguaje y conocimiento; la segunda refuerza razonamiento, STEM, codigo y logica; y la tercera extiende la longitud de secuencia hasta 32.000 tokens para mejorar la comprension de contexto largo. Los hiperparametros se ajustaron mediante estudios de scaling law especificos para modelos densos y MoE.

La version publicada por Xylolabs no reentrena el modelo, sino que aplica cuantizacion OBS/GPTQ en formato MLX. Las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down) se cuantizan a 6 bits con group_size=64, mientras que los embeddings y el lm_head (no atados) se mantienen a 8 bits y las capas RMSNorm en BF16. Esta asignacion de precision busca preservar la fidelidad de las capas mas sensibles al ruido de cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en modo completado (modelo base, sin ajuste instruct).
- Razonamiento y conocimiento general adquiridos en el preentrenamiento.
- Capacidad de codigo y matematicas reforzada en la segunda etapa de preentrenamiento.
- Comprension de contexto largo hasta 32.768 tokens.
- Multilingue: el modelo base cubre 119 idiomas, aunque la ficha de la cuantizacion no detalla la lista.
- No incluye modo de pensamiento (thinking) ni etiquetas think: al ser un modelo base, no tiene ajuste de instrucciones.
- No soporta vision ni audio.
- No se documenta soporte de tool calling ni function calling en la model card (requiere fine-tuning posterior).

## Casos de uso

- Fine-tuning para dominio especifico: al ser un modelo base de 8.200 millones de parametros con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en tareas verticales (legal, medico, tecnico) en equipos Apple Silicon.
- Generacion de codigo en local: con 32.768 tokens de contexto y entrenamiento reforzado en codigo, puede usarse para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Experimentacion academica en Mac: permite investigar tecnicas de cuantizacion, interpretabilidad o fine-tuning en portatiles con memoria unificada de 16-32 GB sin necesidad de GPU dedicada.
- Evaluacion de fidelidad de cuantizacion: las metricas KL y top-1 publicadas frente a BF16 permiten estudiar el impacto de la cuantizacion de 6 bits en tareas de lenguaje.
- Procesamiento de documentos largos: la ventana de 32.000 tokens permite resumir o analizar contratos, articulos o informes completos en una sola pasada.
- Base para destilacion: puede emplearse como profesor o alumno en pipelines de destilacion hacia modelos mas pequenos para despliegue en movil.
- Generacion de datos sinteticos: el modelo base puede producir texto diverso para aumentar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch (evaluada en fp16), medidas en WikiText-2 (80x512) y prosa reservada (40x512). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Verificacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67% | 0,002395 | 97,52% | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96% | 0,001345 | 97,83% | No disponible |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09% | 0,018921 | 93,77% | 7/7 |

La verificacion de respuesta se realizo con decodificacion greedy en mlx-lm (referencia BF16 = 7/7). El modelo de 6 bits mantiene una divergencia KL muy baja (0,0044 en WikiText-2) y una concordancia top-1 del 96,67%, con una reduccion de tamano del 20% respecto a la version de 8 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 7 GB para los pesos en 6 bits, mas overhead de KV cache y runtime; con contexto de 32.000 tokens el uso total puede superar los 12-16 GB.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no es ejecutable en GPU NVIDIA/AMD sin reconversion.
- Cabe en consumer: si, en Mac con 16 GB o mas de memoria unificada; en 8 GB solo con contextos cortos.
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), servidor MLX-LM; no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Base MLX 6-bit | 8,2B | 32.768 | 6 bits MLX | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3-8B-Base MLX 8-bit | 8,2B | 32.768 | 8 bits MLX | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3-8B-Base MLX 4-bit | 8,2B | 32.768 | 4 bits MLX | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-8B-Base (BF16) | 8,2B | 32.768 | BF16 | Apache 2.0 | safetensors |

La comparativa se limita a variantes del mismo modelo base cuantizadas por el mismo autor, ya que no se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no seguira ordenes de forma fiable ni mantendra formato conversacional sin fine-tuning previo.
- Riesgo de alucinacion propio de los modelos de lenguaje de 8.000 millones de parametros; no se han publicado evaluaciones de factualidad.
- La cuantizacion de 6 bits introduce una divergencia KL de 0,0044 frente a BF16, aceptable pero no nula; tareas sensibles pueden requerir la version de 8 bits.
- Restriccion de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no hay pesos GGUF ni safetensors estandar para GPU NVIDIA.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y el aviso de licencia del modelo base Qwen3.
- No se documenta la lista de idiomas soportados en la ficha de la cuantizacion; el rendimiento en idiomas distintos del ingles y el chino no esta verificado.
- El recuento de parametros de la ficha de Hugging Face aparece sin verificar; los datos de arquitectura proceden de la model card del modelo base.
- El modelo base se entreno con datos hasta una fecha no especificada en la informacion disponible; puede carecer de conocimiento reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico (arXiv): https://arxiv.org/abs/2505.09388
