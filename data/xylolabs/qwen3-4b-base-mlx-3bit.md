# Xylolabs/Qwen3-4B-Base-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3-4B-Base, un transformer causal denso de 4.000 millones de parametros desarrollado por el equipo Qwen (Alibaba). La conversion la realiza Xylolabs mediante una tecnica de cuantizacion OBS/GPTQ orientada a pesos por debajo de 4,5 bits, disenada especificamente para escenarios con memoria limitada.

El modelo base conserva la arquitectura de Qwen3 en su variante densa de 4B: 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave-valor) y una longitud de contexto de 32.768 tokens. El checkpoint cuantizado reduce el peso a 1,713 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada modesta mediante la libreria mlx-lm.

Su relevancia radica en el compromiso entre tamano y fidelidad: frente al 8-bit o 6-bit de la misma familia, el 3-bit sacrifica precision (KL de 0,219 en WikiText-2 frente a 0,002 del 8-bit) pero mantiene una tasa de coincidencia top-1 del 76,92%, suficiente para tareas de generacion de texto y prototipado local en macOS. La licencia Apache 2.0, heredada del modelo original, facilita su integracion tanto en proyectos personales como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con qk layernorm y GQA (32 cabezas Q, 8 cabezas KV) |
| Parametros totales | 4.0B (3.6B no-embedding) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3-bit affine (grupos de 64 y 128 segun capa); embed_tokens y lm_head en 4-bit; RMSNorm en BF16 |
| Idiomas soportados | 119 idiomas segun el modelo base (no detallado en este checkpoint) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion MLX del base Qwen3-4B-Base, un transformer causal denso de 36 capas. La cuantizacion emplea OBS/GPTQ con un mapa de precision heterogeneo: las proyecciones de atencion (q, k, v, o) usan 3-bit affine con `group_size=64`; las proyecciones MLP (gate, up, down) usan 3-bit affine con `group_size=128`; `embed_tokens` (con `lm_head` atado) permanece en 4-bit affine con `group_size=128`; y los pesos RMSNorm (layernorm, q_norm, k_norm, norm) se conservan en BF16.

El modelo base Qwen3-4B-Base se entreno con 36 billones de tokens en 119 idiomas, en tres fases: la primera de modelado de lenguaje general, la segunda con enfasis en razonamiento, STEM y codigo, y la tercera extendiendo la longitud de secuencia hasta 32k tokens. No consta que este checkpoint haya sido sometido a RLHF o DPO adicionales; es un modelo base sin ajuste instructivo. La model card no detalla hiperparametros adicionales del proceso de cuantizacion (calibracion, dataset de calibracion, etc.).

## Capacidades

- Generacion de texto autoregresiva en 119 idiomas (heredada del modelo base; este checkpoint no documenta cualificaciones adicionales).
- Modelado de lenguaje y aprendizaje en contexto; al ser un modelo base, requiere prompting con ejemplos o ajuste posterior para tareas instructivas.
- Razonamiento logico, STEM, codigo y matematicas como capacidades de continuacion de texto, sin modo instructivo explicito.
- Soporte de contexto largo hasta 32.768 tokens.
- Sin vision, audio, tool calling nativo ni agentes: la model card no declara capacidad de function calling ni modo de pensamiento, al tratarse de un modelo base.
- No incluye etiquetas think ni plantillas de chat en la informacion disponible.

## Casos de uso

- Prototipado local en Apple Silicon: con 1,713 GB de pesos puede cargarse en MacBooks con 8 GB o 16 GB de memoria unificada via mlx-lm para experimentos de generacion de texto en desarrollo.
- Completado de codigo en editor: el modelo base puede autocompletar lineas o bloques en IDE locales; su tamano reducido minimiza el consumo de memoria frente a modelos de 7B o mayores.
- Generacion de texto en entornos con VRAM/RAM escasa: util para demos, notebooks o runners con presupuesto de memoria estricto, aceptando la perdida de fidelidad del 3-bit.
- Ajuste fino/lora como punto de partida: al ser un base model y caber en memoria consumer, sirve de inicializacion para LoRA en tareas de dominio especifico.
- Experimentacion con cuantizacion y evaluacion de fidelidad: util para investigadores que comparan la degradacion KL de distintas precisiones (3/4/6/8-bit) en el mismo modelo.
- Generacion de datos sinteticos a bajo coste: para tareas de completado y aumento de corpus en pipelines de preentrenamiento o fine-tuning.
- Educacion y exploracion didactica de LLMs en portatiles, gracias a la ejecucion con `mlx_lm.generate` en una sola linea de comandos.

## Benchmarks y rendimiento

Datos de fidelidad cuantizacion frente al modelo en BF16 (referencia PyTorch, evaluado en fp16), medidos en WikiText-2 (80x512) y prose hold-out (40x512) por Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Hold-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,713 | 0,219173 | 76,92% | 0,173488 | 78,52% | 7/7 |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50% | 0,020365 | 92,55% | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69% | 0,003641 | 97,08% | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20% | 0,002210 | 97,24% | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible para este checkpoint cuantizado.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,7 GB para los pesos; con cache KV a 32k tokens el consumo agregado crece, pero no se ha publicado una cifra concreta.
- GPU/entorno recomendado: Apple Silicon (M1/M2/M3/M4) con MLX. No se documenta soporte para CUDA en esta distribucion.
- Cabe en consumer GPU/equipo: si, en MacBooks con 8 GB o 16 GB de memoria unificada; no se indica compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integracion con agentes de codigo mediante el prompt sugerido en la model card; llama.cpp, vLLM, TGI u Ollama no estan documentados para este checkpoint MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano pesos | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Base-MLX-3bit | 4,0B | 32.768 | 1,713 GB | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | 2,482 GB | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3-4B-Base-MLX-6bit | 4,0B | 32.768 | 3,366 GB | Apache 2.0 | MLX safetensors |
| Xylolabs Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | 4,274 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-4B-Base (original) | 4,0B | 32.768 | no disponible | Apache 2.0 | safetensors |

El 3-bit es el checkpoint de mayor compresion de la serie MLX publicada por Xylolabs, a costa de un KL de 0,219 frente a 0,028 del 4-bit y 0,002 del 8-bit. Las variantes 4/6/8-bit son la alternativa directa cuando hay memoria disponible y la fidelidad importa.

## Limitaciones y advertencias

- Degradacion notable de precision: KL de 0,219 en WikiText-2 (~80x el 8-bit) y top-1 del 76,92%, lo que puede aumentar errores factuales y de coherencia en generacion larga.
- Modelo base: no es instructivo; no responde a instrucciones ni formato conversacional sin prompting con ejemplos o ajuste.
- Riesgo de alucinacion incrementado frente al original BF16 por la cuantizacion agresiva en las proyecciones de atencion y MLP.
- Sesgos: no se documenta analisis de sesgos para este checkpoint; hereda los del Qwen3-4B-Base, no evaluados aqui.
- Idiomas: soporte declarado de 119 idiomas por el modelo base, pero sin pruebas especificas en este checkpoint cuantizado.
- Licencia: Apache 2.0 permitida para uso comercial; conviene revisar las NOTICE y atribuciones de Qwen original.
- Despliegue: MLX es especifico del ecosistema Apple; no es portable a CUDA sin reconvertir.
- No se documenta compatibilidad con plantillas de chat, tool calling ni modo de razonamiento en este formato base.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 4-bit hermana: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Variante 6-bit hermana: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Variante 8-bit hermana: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Guia Model Zoo (Xylolabs): https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-3bit/
- Repo mlx-lm: https://github.com/ml-explore/mlx-lm
- Repo Xylolabs tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
