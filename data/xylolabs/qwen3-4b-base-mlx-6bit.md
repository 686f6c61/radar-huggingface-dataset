# Xylolabs/Qwen3-4B-Base-MLX-6bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-6bit es una cuantizacion de 6 bits en formato MLX de Qwen3-4B-Base, el modelo denso de 4.000 millones de parametros de la familia Qwen3 desarrollada por el equipo Qwen (Alibaba). El modelo original es un transformer causal preentrenado sobre 36 billones de tokens en 119 idiomas, con una ventana de contexto de 32.768 tokens y arquitectura de 36 capas con atencion GQA (32 cabezas de consulta y 8 de clave/valor).

La relevancia de esta version concreta radica en su formato: pesos cuantizados con MLX (la libreria de Apple para inferencia en silicio Apple) que reducen el tamano del repositorio a 3,4 GB, permitiendo ejecutar un modelo de 4B en Macs con memoria unificada moderada. La cuantizacion es mixta: capas de atencion y MLP en 6 bits con group_size=64, embeddings en 8 bits y pesos de normalizacion en BF16, lo que segun el autor mantiene un 96,69% de acuerdo top-1 con la referencia BF16 en WikiText-2.

Es un modelo base (no instruction-tuned), por lo que esta pensado como punto de partida para fine-tuning o para tareas de continuacion de texto, no para uso conversacional directo sin ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 KV), 36 capas, qk layernorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits affine (group_size=64) en atencion y MLP; 8 bits en embeddings/lm_head; BF16 en RMSNorm |
| Idiomas soportados | 119 idiomas segun la documentacion de Qwen3 (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer causal denso de 36 capas con atencion de consulta agrupada (GQA) y qk layernorm, una innovacion de Qwen3 que mejora la estabilidad del entrenamiento. El preentrenamiento de Qwen3 se realizo en tres etapas sobre 36 billones de tokens: la primera centrada en modelado de lenguaje general, la segunda en razonamiento (STEM, codigo, logica) y la tercera en comprension de contexto largo, extendiendo las secuencias hasta 32k tokens. El corpus incluye datos de codigo, STEM, razonamiento, libros, multilingues y datos sinteticos, con cobertura de 119 idiomas (el triple que Qwen2.5).

Sobre el modelo base, Xylolabs aplica una cuantizacion post-entrenamiento con MLX usando un esquema de precision mixta: las proyecciones q/k/v/o de atencion y gate/up/down del MLP se cuantizan a 6 bits con group_size=64, los embeddings (con lm_head atado) a 8 bits, y los pesos de RMSNorm se mantienen en BF16. El autor reporta que esta configuracion reduce el tamano a 3,366 GB manteniendo un 96,69% de acuerdo top-1 frente a la referencia PyTorch BF16 en WikiText-2 (80x512) y un 97,08% en prosa held-out (40x512), con una verificacion de completacion de 7/7 en decodificacion greedy.

## Capacidades

- Generacion de texto y modelado de lenguaje autoregresivo (modelo base, sin ajuste instructivo).
- Razonamiento, matematicas y codigo: capacidades heredadas del preentrenamiento de Qwen3 en STEM y programacion.
- Comprension de contexto largo: ventana de 32.768 tokens, entrenado especificamente en la tercera etapa para secuencias largas.
- Capacidades multilingues: cobertura de 119 idiomas durante el preentrenamiento.
- No incluye modo thinking ni etiquetas think: al ser un modelo base, no tiene comportamiento conversacional ni de razonamiento explicito ajustado.
- Soporte de tool calling / function calling: no disponible en el modelo base (requiere fine-tuning instructivo).
- Soporte de agentes y multi-step reasoning: no disponible como capacidad nativa; depende del ajuste posterior.
- Vision y audio: no soportados (modelo solo de texto).

## Casos de uso

- Fine-tuning para dominio especifico: al ser un modelo base de 4B con licencia Apache 2.0, es adecuado como punto de partida para SFT o LoRA en tareas verticales (legal, medico, tecnico) con coste de computo moderado.
- Inferencia local en Mac: gracias a la cuantizacion MLX de 6 bits (3,4 GB), puede ejecutarse en Macs con Apple Silicon y memoria unificada de 8-16 GB usando mlx-lm, ideal para prototipado sin GPU dedicada.
- Generacion de codigo en pipelines de continuacion: el preentrenamiento en codigo de Qwen3 permite usarlo como base para autocompletado o generacion de fragmentos tras fine-tuning ligero.
- Investigacion en cuantizacion: el modelo sirve como referencia para estudiar el impacto de la cuantizacion 6-bit mixta frente a 4-bit y 8-bit, con metricas KL y top-1 publicadas por el autor.
- Procesamiento de documentos largos: la ventana de 32k tokens permite tareas de resumen, extraccion o clasificacion sobre documentos extensos tras ajuste instructivo.
- Aplicaciones multilingues: la cobertura de 119 idiomas lo hace util como base para sistemas de traduccion o generacion en idiomas con menos recursos, siempre que se realice un ajuste posterior.
- Educacion e investigacion academica: modelo de 4B con licencia permisiva para experimentos de interpretabilidad, evaluacion de tecnicas de entrenamiento o comparativas de arquitectura.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16 (PyTorch), no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K no estan disponibles en la informacion proporcionada).

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69% | 0,003641 | 97,08% | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20% | 0,002210 | 97,24% | - |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50% | 0,020365 | 92,55% | 7/7 |

La referencia BF16 obtiene 7/7 en la verificacion de completacion. La cuantizacion de 6 bits reduce el tamano un 21% respecto a 8 bits con una perdida de top-1 de solo 0,51 puntos porcentuales en WikiText-2, mientras que bajar a 4 bits degrada el top-1 a 91,50% (perdida de 5,19 puntos).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 3,4 GB para los pesos en 6 bits, mas overhead de contexto y KV cache; en la practica, 4-6 GB de memoria unificada o VRAM.
- GPU recomendadas: no aplica directamente, ya que MLX esta disenado para Apple Silicon (M1/M2/M3/M4). Para GPU NVIDIA/AMD seria necesario convertir los pesos a otro formato (GGUF, safetensors estandar).
- Cabe en consumer GPU: si, tras conversion a GGUF o formato compatible, cabria en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: mlx-lm (nativo, recomendado por el autor), con conversion a llama.cpp/Ollama o vLLM para otros entornos (requiere conversion previa).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comando de ejecucion: `mlx_lm.generate --model Xylolabs/Qwen3-4B-Base-MLX-6bit --prompt "Hello"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-6bit | 4,0B | 32.768 | 6 bits mixta | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | 8 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | 4 bits | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-4B-Base (original) | 4,0B | 32.768 | BF16 | Apache 2.0 | safetensors |

La comparativa natural son las otras cuantizaciones del mismo autor y el modelo original: la version de 6 bits ofrece un equilibrio entre tamano (3,4 GB) y fidelidad (96,69% top-1) que la de 4 bits no alcanza (91,50%) y que la de 8 bits mejora ligeramente (97,20%) a cambio de un 27% mas de tamano. No se dispone de comparativas con modelos de otras familias (Llama, Gemma, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no responde a instrucciones ni mantiene conversaciones de forma fiable sin ajuste posterior.
- Riesgo de alucinacion: como todo modelo de lenguaje preentrenado, puede generar contenido plausible pero incorrecto; no hay datos especificos de tasas de alucinacion.
- Sesgos conocidos: no se documentan sesgos especificos para esta cuantizacion; los sesgos del modelo base Qwen3-4B-Base no estan detallados en la informacion disponible.
- Limitaciones de idioma: aunque se declaran 119 idiomas, la calidad por idioma no esta cuantificada y los idiomas con menos recursos pueden rendir peor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales conocidas.
- Dependencia de MLX: los pesos estan en formato MLX, por lo que requieren Apple Silicon o conversion previa para otros entornos; no son directamente utilizables en vLLM, TGI o llama.cpp sin transformacion.
- Cuantizacion 6-bit no estandar: el esquema de precision mixta (6 bits en atencion/MLP, 8 bits en embeddings) es especifico de este autor y puede no ser compatible con todas las herramientas de cuantizacion.
- Fecha de creacion futura (2026-12-11): dato anomalo en los metadatos, posible error de registro; no afecta al uso tecnico pero conviene verificarlo.
- Descargas bajas (420) y 0 likes: modelo poco validado por la comunidad, con menor probabilidad de soporte o correcciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-6bit/
- mlx-lm (repositorio): https://github.com/ml-explore/mlx-lm
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
