# Xylolabs/Qwen3-4B-Base-MLX-6bit

## Resumen

Qwen3-4B-Base-MLX-6bit es una version cuantizada a 6 bits del modelo base Qwen3-4B-Base de Alibaba Qwen, convertida y optimizada para el framework MLX de Apple (orientado a chips Apple Silicon). La publica el usuario Xylolabs, que aplica un esquema de cuantizacion OBS/GPTQ sobre los pesos originales en BF16, manteniendo las capas de normalizacion en BF16 y los embeddings en 8 bits para preservar la fidelidad numerica.

El modelo subyacente es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens. Qwen3 fue preentrenado sobre 36 billones de tokens en 119 idiomas, con un pipeline de tres etapas que prioriza conocimiento general, razonamiento STEM/codigo y comprension de contexto largo.

La relevancia de esta ficha concreta es practica: ofrece un modelo de 4B con contexto de 32k ejecutable en Macs con memoria unificada moderada, con una perdida de fidelidad medida muy baja frente al BF16 de referencia (KL de 0,00436 en WikiText-2 y 96,69 % de coincidencia top-1). Es una opcion atractiva para prototipado local, generacion de texto y tareas de razonamiento ligero en hardware Apple, aunque al ser un modelo *base* (no instruct) no incorpora alineamiento conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA con qk layernorm |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits affine (group_size=64) en proyecciones; embeddings en 8 bits; RMSNorm en BF16 |
| Idiomas soportados | 119 idiomas segun Qwen3 (no detallados en la model card de esta version) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer causal denso con 36 capas, normalizacion RMSNorm y atencion con grouped-query attention (32 cabezas Q, 8 cabezas KV). Incorpora qk layernorm en todas las capas, una refinacion arquitectonica introducida en Qwen3 para mejorar la estabilidad del entrenamiento. El preentrenamiento se realizo en tres etapas sobre 36 billones de tokens en 119 idiomas: la primera centrada en modelado de lenguaje general, la segunda en razonamiento STEM, codigo y logica, y la tercera en comprension de contexto largo, extendiendo las secuencias hasta 32k tokens. Los hiperparametros se ajustaron mediante estudios de scaling law especificos para modelos densos y MoE.

Sobre esa base, Xylolabs aplica una cuantizacion post-entrenamiento con un esquema OBS/GPTQ que asigna precision por grupo de capas: embeddings (con lm_head atado) en 8 bits affine con group_size=64, proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down) en 6 bits affine con group_size=64, y todos los pesos de RMSNorm (layernorm, q_norm, k_norm) en BF16. El resultado son 3,366 GB de pesos, frente a los 4,274 GB de la variante 8-bit y los 2,482 GB de la 4-bit del mismo autor.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje general.
- Razonamiento STEM y matematicas, reforzado en la segunda etapa de preentrenamiento de Qwen3.
- Generacion y comprension de codigo, con datos de programacion en el corpus de entrenamiento.
- Comprension de contexto largo hasta 32.768 tokens.
- Capacidades multilingues sobre 119 idiomas (segun Qwen3).
- No es un modelo instruct: no incluye alineamiento RLHF/DPO ni modo de razonamiento explicito con etiquetas think.
- Soporte de tool calling y comportamiento agentico: no disponible en esta variante base (requiere ajuste o uso de la version instruct).
- Vision y audio: no soportados.

## Casos de uso

- Prototipado local en Mac: ejecutar generacion de texto directamente con `mlx_lm.generate` en un Apple Silicon con memoria unificada suficiente, sin necesidad de GPU dedicada, gracias a los 3,4 GB de pesos.
- Fine-tuning ligero y experimentacion: al ser un modelo base Apache 2.0, sirve como punto de partida para ajuste supervisado o LoRA en tareas especificas (clasificacion, extraccion, resumen) sobre corpus propios.
- Generacion de texto y completado en contextos largos: los 32k tokens de ventana permiten procesar documentos extensos, informes o transcripciones completas en una sola pasada.
- Investigacion en cuantizacion: la model card publica metricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio util para evaluar el impacto de la cuantizacion 6-bit con OBS/GPTQ en MLX.
- Generacion de codigo asistida en local: el corpus de entrenamiento incluye codigo y STEM, adecuado para autocompletado o generacion de fragmentos en entornos de desarrollo con privacidad de datos.
- Pipelines de evaluacion y benchmarking: servir como referencia base para comparar variantes 4/6/8 bits del mismo autor en tareas de perplejidad y coincidencia top-1.
- Aplicaciones multilingues: traduccion y generacion en idiomas cubiertos por Qwen3, con la salvedad de que es un modelo base y requiere prompting cuidadoso.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de cuantizacion frente a la referencia PyTorch BF16, evaluadas en WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm:

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69 % | 0,003641 | 97,08 % | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20 % | 0,002210 | 97,24 % | no disponible |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50 % | 0,020365 | 92,55 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante cuantizada. La model card remite al blog de Qwen3 para las evaluaciones del modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3,4 GB solo para los pesos; en la practica se recomienda reservar entre 5 y 8 GB de memoria unificada para el modelo, el contexto y el runtime.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en consumer hardware: si, en cualquier Mac con al menos 8 GB de memoria unificada; 16 GB o mas ofrece margen comodo para contextos largos.
- Opciones de despliegue: `mlx_lm.generate` (CLI), `mlx-lm` como libreria Python y `mlx_lm.server` para servir via API compatible con OpenAI. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren formatos distintos (GGUF, safetensors estandar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Base-MLX-6bit | 4,0B | 32.768 | MLX safetensors 6-bit | Apache 2.0 | Objeto de esta ficha; 3,37 GB |
| Xylolabs Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | MLX safetensors 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,0022), 4,27 GB |
| Xylolabs Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | MLX safetensors 4-bit | Apache 2.0 | Menor tamano (2,48 GB), peor KL (0,0278) |
| Qwen/Qwen3-4B-Base | 4,0B | 32.768 | safetensors BF16 | Apache 2.0 | Modelo original en precision completa; requiere transformers >= 4.51.0 |

## Limitaciones y advertencias

- Es un modelo *base* sin alineamiento: no sigue instrucciones de forma fiable ni mantiene conversaciones coherentes sin ajuste previo o prompting de completado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion 6-bit introduce ademas una pequena degradacion (KL 0,00436 frente a BF16) que puede acumularse en generaciones largas.
- Dependencia exclusiva del ecosistema MLX y hardware Apple Silicon: no es portable a CUDA ni a runtimes como llama.cpp u Ollama sin reconversion.
- La cobertura de 119 idiomas procede del modelo base Qwen3; la model card de esta variante no detalla el rendimiento por idioma.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los terminos del modelo original y las condiciones de uso aceptable de Qwen.
- El recuento de parametros indicado por Hugging Face no esta verificado; las cifras de esta ficha proceden de la model card del modelo base.
- No se han publicado evaluaciones estandar de calidad (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
