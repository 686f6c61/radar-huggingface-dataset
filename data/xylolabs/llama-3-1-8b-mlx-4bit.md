# Xylolabs/Llama-3.1-8B-MLX-4bit

## Resumen

Llama-3.1-8B-MLX-4bit es una cuantizacion en formato MLX del modelo base (no instruido) meta-llama/Llama-3.1-8B, publicada por Xylolabs para su uso con la libreria mlx-lm en hardware Apple Silicon. No se trata de un modelo nuevo: los pesos originales de Meta se han convertido a MLX y se han cuantizado con un esquema mixto de 4 y 6 bits, con el objetivo de reducir el peso del checkpoint de aproximadamente 16 GB en bfloat16 a 4,64 GB manteniendo una fidelidad alta respecto al modelo de referencia.

El interes practico esta en la combinacion de dos factores: por un lado, el contexto nativo de 128.000 tokens de la familia Llama 3.1 y su vocabulario multilingue; por otro, un proceso de cuantizacion mas cuidadoso de lo habitual, con optimizacion de pesos por capas de segundo orden y capas selectivas en 6 bits, que segun el autor reduce la divergencia KL frente a alternativas GGUF Q4_K_M. El modelo conserva la licencia Llama 3.1 Community License y esta pensado para generacion de texto en local sobre Macs con memoria unificada.

Al ser pesos base (no instruction-tuned), no incorpora ajuste por instrucciones ni plantilla de chat propia; requiere prompting de continuacion o un ajuste posterior para tareas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos convertidos a MLX |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no verificado en esta cuantizacion) |
| Tipos de cuantizacion | Afin mixta 4/6 bits, group size 64; 6 bits en 8 capas mlp.down_proj y 8 capas self_attn.v_proj, 4 bits en el resto de lineales, embeddings y lm_head; escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | no disponible en la model card (Llama 3.1 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors en formato MLX (repo de 4,7 GB; checkpoint de 4,64 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, entrenado por Meta sobre del orden de 15 billones de tokens (dato de la familia Llama 3.1, no detallado en esta model card). Xylolabs no ha reentrenado el modelo; su aportacion es el pipeline de conversion y cuantizacion.

La innovacion tecnica de esta publicacion reside en el metodo de cuantizacion: cuantizacion afin mixta 4/6 bits con group size 64, donde se preservan en 6 bits las proyecciones mas sensibles (mlp.down_proj y self_attn.v_proj en 8 capas cada una) mientras el resto de lineales, embeddings y lm_head van a 4 bits. Los pesos se optimizan con un procedimiento por capas de segundo orden en dos pasadas (estilo OBS, incluyendo lm_head) sobre 192 secuencias de texto de 1024 tokens. Las escalas, sesgos y normas se mantienen en bfloat16. No hay informacion sobre RLHF, DPO ni ajuste por instrucciones: son pesos base.

## Capacidades

- Generacion de texto autoregresiva y continuacion de prompts; es un modelo base, no un asistente instruido.
- Razonamiento y conocimiento general heredados de Llama 3.1 8B.
- Generacion de codigo y matematicas a nivel del modelo base (sin modo thinking).
- Capacidad multilingue limitada a los idiomas cubiertos por Llama 3.1 (no confirmada especificamente para esta cuantizacion).
- No incluye soporte nativo de tool calling ni function calling (requiere plantilla y ajuste propios).
- No incluye capacidades de agente o razonamiento multi-paso preentrenadas.
- No dispone de vision ni audio.
- Inferencia optimizada para Apple Silicon mediante mlx-lm.

## Casos de uso

- Generacion de texto local en Mac: ejecutar el modelo con mlx-lm en un Mac con memoria unificada suficiente para prototipar sin depender de la nube, aprovechando el peso reducido de 4,64 GB.
- Fine-tuning ligero sobre pesos base: servir como punto de partida cuantizado para LoRA o adaptaciones de dominio en entornos Apple, aunque para entrenamiento conviene partir de los pesos bf16 originales.
- Completado de codigo y documentacion tecnica: usar el modelo como motor de autocompletado en editores sobre hardware Apple, con latencia baja gracias a la cuantizacion.
- Procesamiento de documentos largos: aprovechar la ventana de 128.000 tokens para resumir o extraer informacion de contratos y articulos extensos en local.
- Experimentacion en investigacion: comparar el efecto de la cuantizacion mixta 4/6 bits frente a GGUF Q4_K_M usando las metricas de KL y top-1 publicadas.
- Pipeline de generacion de datos sinteticos: generar texto a granel en estaciones de trabajo Mac sin GPU dedicada, reduciendo costes de infraestructura.
- Evaluacion de privacidad: desplegar generacion de texto sobre datos sensibles sin salir del dispositivo, dado que la inferencia es completamente local.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al mismo modelo en BF16 (meta-llama/Llama-3.1-8B@d04e592b), medidas sobre WikiText-2 (80 fragmentos de 512 tokens) y texto reservado (40 fragmentos de 512 tokens), con token BOS 128000 por fragmento:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,53 GB | 0,001399 | 98,06% | 0,001207 | 98,20% |
| MLX 4-bit (este modelo) | 4,64 GB | 0,037686 | 90,66% | 0,025261 | 91,38% |
| GGUF Q4_K_M (referencia) | 4,92 GB | 0,029846 | 92,16% | 0,026917 | 91,72% |

No se han publicado resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,64 GB solo para pesos; con cache KV para contexto largo se recomienda al menos 8-16 GB de memoria unificada segun la longitud de contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-lm 0.32.2.
- No esta pensado para GPU NVIDIA ni CUDA; para ese caso existen las variantes GGUF del mismo autor.
- Cabe en Macs consumer con 16 GB o mas de memoria unificada; en equipos de 8 GB el margen es muy ajustado para contextos largos.
- Despliegue: mlx-lm (comando mlx_lm.generate); no es compatible directamente con vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia |
|---|---|---:|---|---:|---|
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8,03 B | 128.000 (heredado) | MLX safetensors | 4,64 GB | Llama 3.1 Community |
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8,03 B | 128.000 (heredado) | MLX safetensors | 8,53 GB | Llama 3.1 Community |
| Xylolabs/Llama-3.1-8B-GGUF | 8,03 B | 128.000 (heredado) | GGUF | no disponible | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B (original) | 8,03 B | 128.000 | safetensors bf16 | ~16 GB | Llama 3.1 Community |

Frente a la variante 8-bit del mismo autor, esta version sacrifica aproximadamente 7,4 puntos de top-1 en WikiText-2 a cambio de reducir el peso un 46%. Frente al GGUF Q4_K_M de referencia, ocupa algo menos de espacio (4,64 frente a 4,92 GB) pero muestra mayor divergencia KL (0,0377 frente a 0,0298) en WikiText-2, aunque mejora ligeramente en top-1 sobre texto reservado.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a formatos de chat sin plantilla o fine-tuning adicional.
- La cuantizacion 4-bit introduce degradacion medible: top-1 de 90,66% en WikiText-2 frente a BF16, lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente a Llama 3.1 8B; la cuantizacion puede amplificarlo en contextos largos.
- No se documentan sesgos especificos en la model card; hereda los sesgos del modelo original de Meta.
- Idiomas soportados no declarados en la ficha; la cobertura multilingue real de esta cuantizacion no esta verificada.
- Uso comercial sujeto a la Llama 3.1 Community License y su Acceptable Use Policy, con las restricciones habituales de Meta (entre ellas, la clausula de licencia para productos con mas de 700 millones de usuarios activos mensuales).
- Compatible unicamente con el ecosistema MLX; no sirve para despliegues CUDA sin reconversion.
- Repositorio con muy pocas descargas (42) y sin likes: ecosistema de validacion limitado, conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Repositorio del pipeline de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria de inferencia: https://github.com/ml-explore/mlx-lm
