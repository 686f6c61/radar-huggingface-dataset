# Xylolabs/Qwen3-8B-Base-MLX-3bit

## Resumen

Xylolabs/Qwen3-8B-Base-MLX-3bit es una cuantizacion en 3 bits (formato MLX) del modelo base Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs el 11 de diciembre de 2026. El objetivo es reducir el peso en disco y en memoria de un transformer denso de 8.200 millones de parametros hasta aproximadamente 3,5 GB, aplicando una mezcla de precisiones (4 bits en embeddings y head, 3 bits en atencion y MLP, BF16 en las normas) obtenida mediante GPTQ/OBS. El resultado es un checkpoint que cabe en la memoria unificada de un Mac con Apple Silicon y se carga directamente con la libreria mlx-lm.

El modelo hereda del base de Qwen3-8B un transformer causal denso de 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave-valor) y 32.768 tokens de contexto, entrenado sobre 36 billones de tokens en 119 idiomas. Al ser un checkpoint de la familia *-Base*, no dispone de post-entrenamiento conversacional (SFT/RLHF), por lo que es una base para fine-tuning y no un asistente listo para usar.

Su relevancia practica esta en la relacion tamano/fidelidad: el autor publica curvas de divergencia KL frente a la referencia BF16, de modo que quien lo integre sabe exactamente que degradacion asume (KL de 0,141 en WikiText-2) a cambio de un factor de ~2x de reduccion frente al cuantizado de 8 bits del mismo autor, sin salir del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3), GQA con 32 cabezas de consulta y 8 de clave-valor, 36 capas, 32.768 tokens de contexto |
| Parametros totales | 8,2 B (base Qwen3-8B-Base); 6,95 B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (en el modelo base) |
| Tipos de cuantizacion | 3 bits afin (group_size=64 en q/k/v/o, 128 en MLP), 4 bits afin en embed_tokens y lm_head (group_size=128), RMSNorm en BF16; media por debajo de 4,5 bits por peso |
| Idiomas soportados | 119 idiomas en el preentrenamiento del modelo base (no detallados en la ficha del cuantizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors con tensores cuantizados), libreria mlx |

Datos adicionales: tamano del repositorio 3,5 GB (3,531 GB segun la tabla del autor), libreria mlx, pipeline text-generation, 655 descargas y 0 likes en el momento de redactar la ficha.

## Arquitectura y entrenamiento

La base es Qwen3-8B-Base, un transformer causal denso con qk-layernorm, gelu en el MLP, embeddings y `lm_head` sin atar y atencion GQA. Se preentreno en tres fases: adquisicion de conocimiento general, fortalecimiento de razonamiento (STEM, codigo y logica) y extension de la longitud de secuencia hasta 32k tokens. El corpus suma 36 billones de tokens en 119 idiomas. Al tratarse de un modelo *Base*, no consta RLHF, DPO ni SFT adicional en la informacion disponible.

Esta ficha concreta es una conversion de los pesos a MLX seguida de cuantizacion GPTQ/OBS. La precision se reparte por grupos de capas: `embed_tokens` y `lm_head` quedan en 4 bits con grupo de 128; las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj` en 3 bits con grupo de 64; las proyecciones del MLP `gate_proj`, `up_proj` y `down_proj` en 3 bits con grupo de 128; y todas las normas RMS (layernorm, q_norm, k_norm y norm) en BF16. Esta asignacion asimetrica concentra los bits en las capas mas sensibles y libera bits en las mas redundantes. El punto de partida exacto del modelo base es la revision `49e3418fbbbc`.

## Capacidades

- Generacion de texto autoregresiva sobre un prompt, con 32.768 tokens de ventana.
- Modelado de lenguaje y scoring de probabilidades (perplejidad, KL, top-1) gracias a la salida de logits, util para evaluar cuantizaciones.
- Codigo y matematicas basicas heredadas del preentrenamiento de Qwen3, aunque sin refuerzo de razonamiento especifico.
- Capacidad multilingue: el base cubre 119 idiomas; la calidad por idioma no se detalla en esta ficha.
- Base para fine-tuning con LoRA o full-tuning sobre datos propios, al no haber sido ajustado con instrucciones.
- No consta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No consta modo thinking ni etiquetas think en el modelo base; esas capacidades pertenecen a los checkpoints con post-entrenamiento de Qwen3.

## Casos de uso

- Prototipos locales en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` en un Mac con memoria unificada, comprobando respuestas y logits sin descargar los 16 GB del BF16. Es el escenario para el que el autor disena la variante de 3 bits.
- Fine-tuning ligero en portatil: servir como base para LoRA sobre dominios estrechos (SMS clasificacion, resumenes cortos) cargando el modelo en ~3,5 GB de RAM, lo que deja espacio para adaptadores y batch.
- Comparacion de fidelidad de cuantizaciones: al ser un checkpoint de referencia con cifras KL publicas, sirve para medir el impacto de bajar de 4 a 3 bits en tareas propias comparando top-1 y KL frente al BF16.
- Sistema de generacion offline de bajo coste: desplegar en una Raspberry Pi o Mac mini como completador de texto para enrutamiento simple o clasificacion de intents, donde la calidad de 3 bits (top-1 del 82,96%) es aceptable.
- Investigacion de tecnicas de cuantizacion: el mapa de precision por capa (4 bits en embeddings, 3 bits en atencion/MLP, BF16 en normas) es un caso reproducible para estudiar el trade-off entre bits por grupo y perdida de fidelidad.
- Generacion de datos sinteticos y aumento de corpus: usar el modelo para muestrear completaciones sobre prompts de dominio y filtrar con heuristicas, ya que la velocidad en MLX es alta y el coste de licencia es Apache 2.0.
- Docencia y experimentos en clase: un modelo de 8,2 B cargable en un ordenador personal permite ilustrar cuantizacion, sampling y evaluacion de perplejidad con material de 3,5 GB.

## Benchmarks y rendimiento

El autor publica curvas de fidelidad frente a la referencia PyTorch BF16 (evalua en fp16) en WikiText-2 (80x512) y en prosa reservada (40x512), con decodificacion greedy en mlx-lm. La comprobacion de completado es BF16 = 7/7.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Prosa KL | Prosa top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 3,531 | 0,140719 | 82,96 % | 0,101262 | 85,29 % |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09 % | 0,018921 | 93,77 % |
| Xylolabs MLX 6-bit | 6,967 | 0,004402 | 96,67 % | 0,002395 | 97,52 % |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96 % | 0,001345 | 97,83 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta ficha. El blog de Qwen3 reporta evaluaciones del modelo base, pero no se incluyen cifras en este material.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~3,5 GB solo de pesos en el formato 3-bit; con KV cache y overhead, aproximadamente 4-5 GB en contexto corto y hasta 8-10 GB para contexto cercano a 32k en un modelo de 36 capas.
- GPU recomendadas: cualquier Mac con Apple Silicon (M1 a M4 Max) con memoria unificada de 16 GB o superior; en GPU NVIDIA/AMD con CUDA no funciona mlx-lm directamente y habria que reconvertir a GGUF o transformers.
- Cabe en GPU de consumo: si, en Mac mini M2/M3/M4 base con 16 GB, MacBook Air y Pro, y en modelos de sobremesa (M1 Max, M2 Ultra, M3 Ultra) con holgura.
- Opciones de despliegue: mlx-lm (libreria oficial, `pip install -U mlx-lm`); no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI sin reconversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del chip y del batch, y el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (esta ficha) | 8,2 B (cuantizado) | 32.768 | 0,1407 (top-1 82,96 %) | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs MLX 4-bit | 8,2 B (cuantizado) | 32.768 | 0,0290 (top-1 92,09 %) | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs MLX 6-bit | 8,2 B (cuantizado) | 32.768 | 0,0044 (top-1 96,67 %) | Apache 2.0 | Hugging Face, mlx-lm |
| Qwen/Qwen3-8B-Base (BF16) | 8,2 B | 32.768 | referencia | Apache 2.0 | Hugging Face, transformers |

Frente a la version BF16 de Hugging Face, esta ficha reduce el repo de ~16 GB a 3,5 GB a costa de un KL de 0,14 y una caida de top-1 de ~17 puntos en WikiText-2, mientras el 4-bit del mismo autor rinde mejor con solo 1,5 GB extra. No se dispone de comparativas frente a GGUF Q3/Q4 de otros autores en el material disponible.

## Limitaciones y advertencias

- No es un modelo conversacional: al derivar de la rama Base, respondera con continuaciones de texto en lugar de instrucciones estructuradas; requiere fine-tuning o una plantilla de chat aplicada manualmente.
- El KL de 0,14 en WikiText-2 y la caida de top-1 al 82,96 % implican una degradacion sensible frente al 4-bit; en tareas de generacion codigo o razonamiento la perdida puede ser mayor y no se mide aqui.
- La cuantizacion es afin por grupo en 3 bits, con precision reducir en `q/k/v/o`; no se garantiza robustez ante prompts muy largos cerca de los 32k sin evaluacion adicional.
- Riesgo de alucinacion intrinseco a un modelo de 8 B sin ajuste instruccional ni RLHF; no es apto para respuestas factuales en produccion sin verificacion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; el corpus multilingue de 119 idiomas puede inducir sesgos culturados, sin metricas publicas.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion derivada hay que cumplir tambien las condiciones del modelo base, que es igualmente Apache 2.0; no se exigen atribuciones adicionales conocidas.
- Solo se ha validado el formato MLX: no hay garantia de que los archivos safetensors cuantizados se carguen en transformers, vLLM o llama.cpp sin conversion.
- El autor etiqueta la ficha como region:us y no proporciona descripcion de idiomas en el repo; verificar antes de desplegar en produccion en un idioma concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variantes del mismo autor: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit, https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-3bit/
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit/blob/main/BENCHMARKS.md
