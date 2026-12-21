# Xylolabs/Qwen3-4B-Base-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-3bit es una version cuantizada a 3 bits del modelo base Qwen3-4B-Base de Alibaba Qwen, convertida y optimizada para el framework MLX de Apple (ml-explore/mlx-lm). Se trata de un modelo de lenguaje causal denso de 4.000 millones de parametros (3.600 millones sin contar embeddings) orientado a generacion de texto, derivado de la familia Qwen3 preentrenada sobre 36 billones de tokens en 119 idiomas.

La relevancia de esta variante reside en su reduccion de huella de memoria: el repositorio ocupa 1,7 GB, lo que permite ejecutar un modelo de 4B en equipos con Apple Silicon (Mac con chip M) en un espacio muy reducido. La cuantizacion emplea tecnicas OBS/GPTQ con un mapa de precision mixto: atencion y MLP en 3 bits con group_size variable, embeddings en 4 bits y normalizaciones en BF16.

Es importante senalar que se trata de un modelo *base* (preentrenado), no de un modelo ajustado para instrucciones o chat, por lo que su uso principal es la continuacion de texto y el fine-tuning, no la conversacion directa sin adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con qk layernorm y GQA (32 cabezas Q, 8 KV) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3-bit affine (atencion group_size=64, MLP group_size=128), embeddings 4-bit group_size=128, normalizaciones BF16 |
| Idiomas soportados | No disponible en la ficha del modelo cuantizado; el modelo base Qwen3 se preentreno en 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Capas | 36 |
| Tamano del repositorio | 1,7 GB |
| Libreria | mlx (ml-explore/mlx-lm) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Base, es un transformer causal denso de 36 capas con atencion de query agrupada (GQA, 32 cabezas de query y 8 de key/value) e incorpora qk layernorm para mejorar la estabilidad del entrenamiento. Fue preentrenado en tres etapas: la primera centrada en modelado de lenguaje general y adquisicion de conocimiento, la segunda en razonamiento (STEM, codigo y logica) y la tercera en comprension de contexto largo, extendiendo las secuencias de entrenamiento hasta 32k tokens. El corpus de preentrenamiento abarca 36 billones de tokens en 119 idiomas, con mezcla de datos de codigo, STEM, libros, multilingues y sinteticos.

Sobre esa base, Xylolabs aplica una cuantizacion OBS/GPTQ para el runtime MLX con precision mixta: las proyecciones de atencion (q, k, v, o) se cuantizan a 3 bits con group_size=64, las proyecciones MLP (gate, up, down) a 3 bits con group_size=128, los embeddings (con lm_head atado) a 4 bits con group_size=128 y los pesos de RMSNorm se mantienen en BF16. No se ha aplicado RLHF ni DPO: es un modelo de preentrenamiento puro.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base, sin ajuste instruct).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.
- Generacion de codigo y contenido tecnico (STEM).
- Capacidad multilingue derivada del corpus de 119 idiomas del modelo base.
- Procesamiento de contexto largo de hasta 32.768 tokens.
- Fine-tuning y adaptacion posterior (al ser un modelo base, es el punto de partida para SFT/DPO).
- No dispone de modo chat ni de etiquetas think activadas por defecto (al ser la variante Base, no la instruct).
- No se documenta soporte nativo de tool calling ni de vision en esta variante.

## Casos de uso

- Continuacion de texto y generacion libre en Mac con Apple Silicon: el modelo puede ejecutarse con `mlx_lm.generate` ocupando 1,7 GB, ideal para prototipos locales en equipos con memoria unificada limitada.
- Base para fine-tuning en dominios especificos: al ser un modelo preentrenado de 4B con licencia Apache 2.0, sirve como punto de partida para SFT en tareas de dominio (legal, medico, tecnico) con coste de computo reducido.
- Generacion de codigo en entornos de desarrollo locales: su tamano reducido permite autocompletado y generacion de fragmentos de codigo en portatiles sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir o analizar contratos, informes o articulos extensos en una sola pasada.
- Experimentacion en investigacion: util para pruebas de cuantizacion, evaluacion de degradacion por precision y estudios de eficiencia en MLX.
- Generacion de datos sinteticos: puede emplearse para producir corpus de texto a gran escala en pipelines de entrenamiento, dado su bajo coste de inferencia.
- Prototipado de asistentes multilingues: su cobertura de idiomas del modelo base permite experimentar con generacion en varios idiomas antes de pasar a modelos mayores.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia PyTorch BF16 (evaluada en fp16) sobre WikiText-2 (80x512) y prosa reservada (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,713 | 0,219173 | 76,92% | 0,173488 | 78,52% | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20% | 0,002210 | 97,24% | - |
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69% | 0,003641 | 97,08% | 7/7 |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50% | 0,020365 | 92,55% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada. El modelo base remite a la evaluacion detallada del blog de Qwen3.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,7 GB de pesos en disco; en memoria unificada de Apple Silicon se recomienda al menos 4-6 GB disponibles para pesos, KV cache y overhead del runtime.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el runtime MLX esta disenado para Mac.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no esta pensado para CUDA (no es un formato GGUF ni compatible con llama.cpp de forma directa).
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), integracion en aplicaciones MLX; no se documenta compatibilidad con vLLM, TGI, Ollama o llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-3bit | 4,0B | 32.768 | 3-bit (MLX) | 1,7 GB | Apache 2.0 | MLX |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | 4-bit (MLX) | 2,5 GB | Apache 2.0 | MLX |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | 8-bit (MLX) | 4,3 GB | Apache 2.0 | MLX |
| Qwen/Qwen3-4B-Base (original) | 4,0B | 32.768 | BF16 | no disponible en ficha | Apache 2.0 | transformers |

La variante 3-bit sacrifica fidelidad (KL 0,219 frente a 0,002 del 8-bit) a cambio de reducir el tamano a 1,7 GB, aproximadamente un 60% menos que la version 8-bit. El modelo base original en BF16 ofreceria la maxima fidelidad pero con mayor huella de memoria.

## Limitaciones y advertencias

- Es un modelo *base* preentrenado, no ajustado para instrucciones: no responde de forma fiable a preguntas directas ni sigue instrucciones sin fine-tuning previo.
- La cuantizacion a 3 bits introduce una degradacion notable: la divergencia KL de 0,219 y el 76,92% de top-1 en WikiText-2 indican perdida de fidelidad frente al BF16, mayor que en las variantes 4, 6 y 8 bits.
- Riesgo de alucinacion inherente a un modelo de 4B sin ajuste de alineamiento (sin RLHF/DPO).
- Sesgos potenciales heredados del corpus de preentrenamiento en 119 idiomas; no se documentan analisis de sesgo en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B-Base.
- Compatibilidad limitada: el formato MLX solo funciona en el ecosistema Apple (mlx-lm); no es portable directamente a CUDA, vLLM o llama.cpp.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el; los datos de tamano provienen del repositorio (1,7 GB).
- La ventana de contexto de 32.768 tokens puede degradar la calidad en los extremos si no se gestiona adecuadamente el KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
