# Xylolabs/Qwen3-4B-Base-MLX-3bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen3-4B-Base de Alibaba Qwen, empaquetada en formato MLX para ejecucion eficiente en hardware Apple Silicon. El trabajo lo firma Xylolabs, que aplica una tecnica propia de cuantizacion post-entrenamiento basada en Full-Hessian Block-OBS combinada con GPTQ intra-bloque, logrando un peso medio inferior a 4,5 bits por parametro y un tamano de repositorio de 1,7 GB. El modelo subyacente es un transformer denso causal de 4.022 millones de parametros (3,6B no-embedding), 36 capas y atencion GQA con 32 cabezas de consulta y 8 de clave/valor.

La relevancia de esta ficha esta en que permite ejecutar un modelo de la familia Qwen3 en equipos con memoria unificada limitada, a costa de una perdida de fidelidad medible: el KL de divergencia frente a la referencia BF16 en WikiText-2 es de 0,219 y la coincidencia top-1 baja al 76,92%, muy lejos del 97,20% que alcanza la variante de 8 bits del mismo autor. Es, por tanto, una opcion de compromiso para entornos con restricciones severas de memoria, no un sustituto directo del modelo completo.

La licencia es Apache 2.0, heredada del modelo base Qwen3-4B-Base, y los pesos se distribuyen en safetensors con cuantizacion afin por grupos. No hay informacion publicada sobre idiomas soportados en la model card de esta variante concreta, aunque el modelo base declara preentrenamiento sobre 119 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal, atencion GQA, qk layernorm |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B no-embedding |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3 bits afin con group_size 64 y 128; embeddings y lm_head en 4 bits; RMSNorm en BF16 |
| Idiomas soportados | No disponible en esta variante (el modelo base declara 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer denso con 36 capas, atencion con query grouping (32 cabezas Q, 8 cabezas KV) y qk layernorm en todas las capas. Se preentreno en tres etapas sobre un corpus de 36 billones de tokens en 119 idiomas, con una tercera fase dedicada a extender la longitud de secuencia hasta 32k tokens para mejorar la comprension de contexto largo. Es un modelo exclusivamente de preentrenamiento, sin ajuste por RLHF ni DPO, por lo que no incorpora modo thinking ni alineacion conversacional.

La cuantizacion de Xylolabs aplica Full-Hessian Block-OBS en dos pasadas con reconstruccion por bloques, combinada con GPTQ intra-bloque. El mapa de precision es heterogeneo: las proyecciones de atencion (q, k, v, o) usan 3 bits con group_size 64, las proyecciones MLP (gate, up, down) usan 3 bits con group_size 128, y los embeddings con lm_head atado se mantienen en 4 bits con group_size 128. Las ponderaciones de RMSNorm (layernorm, q_norm, k_norm, norm) se conservan en BF16. El autor reporta un control de auto-KL de 0,000000 frente a la referencia PyTorch BF16, lo que valida la metodologia de medicion.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje general.
- Razonamiento STEM, matematicas y codigo, heredados de la segunda etapa de preentrenamiento del modelo base.
- Comprension de contexto largo hasta 32.768 tokens.
- Capacidad multilingue amplia segun el modelo base (119 idiomas), aunque no verificada en esta variante cuantizada.
- No dispone de tool calling ni function calling nativo: es un modelo base sin ajuste de instrucciones.
- No soporta agentes ni razonamiento multi-paso guiado, al carecer de alineacion conversacional.
- No tiene vision, audio ni modo thinking.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX.

## Casos de uso

- Prototipado en Mac con memoria unificada limitada: permite cargar un modelo de 4B en equipos con 8-16 GB de RAM unificada, usando `mlx_lm.generate`, para pruebas rapidas de generacion sin depender de GPU dedicada.
- Generacion de texto en local con requisitos de privacidad: al ejecutarse en el dispositivo, es adecuado para completar textos o resumir documentos sensibles que no pueden salir del portatil.
- Fine-tuning ligero como punto de partida: su tamano reducido y licencia Apache 2.0 permiten usarlo como base para ajustes especificos en tareas de dominio con recursos modestos.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para comparar la perdida de fidelidad de 3 bits frente a 4, 6 y 8 bits del mismo autor en tareas de perplexidad y acuerdo top-1.
- Educacion e investigacion: util para demostrar el efecto del ruido de cuantizacion en modelos densos de 4B sin necesidad de infraestructura de datacenter.
- Completado de codigo offline en entornos Apple: integrable en editores o scripts locales mediante MLX para autocompletado basico, asumiendo la degradacion de calidad del 3 bits.
- No recomendado para atencion al cliente ni pipelines de produccion conversacional, al no estar alineado para instrucciones.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor, medidos frente a la referencia PyTorch BF16 sobre WikiText-2 (80x512) y prosa reservada (40x512):

| Variante | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado | Verificacion |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 1,713 | 0,219173 | 76,92% | 0,173488 | 78,52% | 7/7 |
| MLX 4-bit | 2,482 | 0,027769 | 91,50% | 0,020365 | 92,55% | 7/7 |
| MLX 6-bit | 3,366 | 0,004360 | 96,69% | 0,003641 | 97,08% | 7/7 |
| MLX 8-bit | 4,274 | 0,002198 | 97,20% | 0,002210 | 97,24% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada. El modelo base remite a su blog y al informe tecnico arXiv:2505.09388 para esas evaluaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,7 GB de pesos mas overhead de activaciones y cache KV; con contexto de 32k la cache KV crece de forma apreciable y puede requerir varios GB adicionales.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para CUDA.
- Cabe en equipos consumer Apple con 8 GB de memoria unificada para contextos cortos; para contextos largos se recomienda 16 GB o mas.
- Despliegue: `mlx_lm.generate` y el ecosistema mlx-lm. No es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-3bit | 4,0B | 32.768 | 3 bits MLX | Apache 2.0 | Top-1 76,92% en WikiText-2 |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,0B | 32.768 | 4 bits MLX | Apache 2.0 | Top-1 91,50%; 2,48 GB |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,0B | 32.768 | 8 bits MLX | Apache 2.0 | Top-1 97,20%; 4,27 GB |
| Qwen/Qwen3-4B-Base (BF16) | 4,0B | 32.768 | BF16 | Apache 2.0 | Referencia de fidelidad |

La comparativa natural es con las otras cuantizaciones del mismo autor y con el modelo base sin cuantizar. Frente a la variante de 4 bits, el 3 bits ahorra unos 0,77 GB a costa de bajar el acuerdo top-1 en unos 14,6 puntos porcentuales en WikiText-2. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad significativa: KL de 0,219 y top-1 del 76,92% frente a BF16, lo que implica degradacion apreciable en tareas sensibles a la precision.
- Es un modelo base sin alineacion: no sigue instrucciones de forma fiable ni mantiene formato conversacional sin ajuste posterior.
- Riesgo de alucinacion inherente al preentrenamiento, agravado por el ruido de cuantizacion a 3 bits.
- Idiomas soportados no verificados en esta variante; la cobertura multilingue del base no garantiza calidad tras la cuantizacion.
- Dependencia de MLX y Apple Silicon: no es portable directamente a CUDA ni a los runners habituales de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- La cache KV para 32k tokens puede consumir mas memoria que los propios pesos, limitando el contexto efectivo en equipos pequenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
