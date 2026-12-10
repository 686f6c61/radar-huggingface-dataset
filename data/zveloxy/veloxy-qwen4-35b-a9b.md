# zveloxy/Veloxy-Qwen4-35B-A9B

## Resumen

Veloxy-Qwen4-35B-A9B es un checkpoint derivado de Qwen/Qwen4-35B-A3B, desarrollado por el usuario zveloxy, que aplica una tecnica propietaria denominada "active-expert upscaling": incrementa el numero de expertos enrutados por token de 8 a 56 sobre un total de 256 expertos mas uno compartido, elevando los parametros activos de aproximadamente 3B a 9,05B (unos 10,85B con la cabeza MTP). El modelo conserva la arquitectura MoE multimodal del original, con 40 capas en proporcion 3:1 entre atencion lineal y atencion completa, contexto nativo de 1.048.576 tokens y un codificador de vision ViT de 27 capas.

El autor afirma que todas las modificaciones de pesos se calculan de forma analitica en FP32 con invariantes de norma de Frobenius y varianza residual, sin actualizaciones de gradiente destructivas, y se escriben de vuelta en bfloat16 sin perdida. Ademas del upscaling, el modelo incorpora una ablacion de los circuitos de rechazo ("uncensored/abliterated") mediante una proyeccion SVD de rango 2 en cuatro flujos, con un SNR maximo declarado de 0,9244 en la capa 19.

Es relevante ahora porque combina tres tendencias activas en el ecosistema abierto: el escalado de capacidad activa en modelos MoE sin reentrenamiento, la eliminacion de alineamiento de seguridad y la preservacion de capacidades multimodales y de contexto largo. El repositorio ocupa 113,7 GB (105,87 GiB en 33 shards safetensors) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido multimodal (Qwen4MoeForConditionalGeneration): 40 capas con 30 de atencion lineal y 10 de atencion completa (intervalo 3:1), residual de 4 flujos Hyper-Connection |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 9,05B en el tronco; ~10,85B con la cabeza MTP especulativa |
| Longitud de contexto | 1.048.576 tokens (1M nativo), rope_theta 10.000.000, partial_rotary_factor 0,25, MRoPE entrelazado |
| Tipos de cuantizacion | BF16 nativo; suite GGUF Q8_0, i1-Q6_K, i1-Q4_K_M, i1-Q2_K, mmproj y mtp en repositorio separado |
| Idiomas soportados | Ingles (en) y turco (tr) declarados en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, bfloat16, 105,87 GiB); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE multimodal con 256 expertos enrutados mas uno compartido, tamaño intermedio de experto de 512 y activacion SiLU. El tronco usa un residual de 4 flujos Hyper-Connection con hidden_size 2048 y hc_lowrank 256. La atencion completa emplea 16 cabezas de consulta y 2 de clave/valor (GQA) con head_dim 256; la atencion lineal usa 16 cabezas de clave y 32 de valor con head_dim 128, kernel de convolucion 4 y estado SSM en FP32. Incluye una tabla de embeddings por capa (PLE) de 3-gramas en la capa 2, con 10M de base por 8 cabezas, dimension 2048 y convolucion k=4, que ocupa 41 GB. El vocabulario es de 248.320 entradas con embed_tokens y lm_head no atados. El codificador de vision es un ViT de 27 capas, hidden_size 1152, 16 cabezas, patch_size 16, spatial_merge 2 y salida de 2048.

El autor no describe un entrenamiento convencional. El upscaling de expertos se realiza de forma analitica: se aplica un factor de agudeza de router calibrado (alpha* = 1,45) sobre mlp.gate.weight en FP32 y un factor de igualacion de varianza por capa (rho_l, recortado entre 0,92 y 1,18) sobre mlp.experts.down_proj, calculado a partir de lotes de calibracion bilingues de codigo y matematicas. La ablacion de rechazo se implementa con una proyeccion SVD de rango 2 sobre cuatro flujos en modo dual (off y high). No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, ya que el proceso declarado no incluye actualizaciones de gradiente. Se preservan intactos el codificador de vision, la tabla PLE, la cabeza MTP y el contexto de 1M tokens.

## Capacidades

- Generacion de texto y razonamiento general sobre el tronco MoE heredado de Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al ViT de 27 capas preservado en BF16.
- Razonamiento matematico y generacion de codigo, con calibracion especifica sobre lotes bilingues de codigo y matematicas.
- Capacidad de contexto largo de hasta 1.048.576 tokens, con RoPE de theta 10M y MRoPE entrelazado.
- Decodificacion especulativa mediante la cabeza MTP de un token, preservada del modelo base.
- Modo "uncensored": los circuitos de rechazo se han ablacionado en modo dual (off y high), lo que reduce las negativas a responder.
- Soporte multilingue limitado a ingles y turco segun la model card.
- Capacidad de tool calling y function calling: no confirmada de forma explicita en la informacion disponible, aunque el modelo base Qwen4 suele incluirla; se debe verificar en la practica.
- Capacidad de agentes y razonamiento multi-paso: no documentada especificamente en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos con imagenes: el contexto de 1M tokens y el codificador de vision permiten ingerir informes escaneados, graficos y texto en una sola pasada para extraccion estructurada o resumen.
- Asistencia de codigo en produccion: la calibracion del autor se hizo sobre lotes de codigo bilingues, por lo que el modelo es adecuado para autocompletado y refactorizacion en pipelines de CI/CD, aunque conviene validar el tool calling antes de integrarlo.
- Razonamiento matematico asistido: el upscaling de expertos busca mantener la agudeza en matematicas; util para tutoria automatica o verificacion de derivaciones paso a paso.
- Analisis de imagenes tecnicas: diagramas de arquitectura, capturas de pantalla o tablas escaneadas pueden procesarse directamente gracias al ViT intacto, sin perdida de calidad por la modificacion.
- Investigacion sobre alineamiento y seguridad: al ser una version abliterated, sirve para estudiar la eliminacion de circuitos de rechazo y comparar comportamientos frente al modelo base.
- Despliegue local con cuantizacion GGUF: la suite i1-Q4_K_M y Q8_0 permite ejecutar el modelo en estaciones de trabajo con menos VRAM que el BF16 completo, manteniendo el codificador de vision via mmproj.
- Aplicaciones en turco e ingles: el modelo declara soporte para ambos idiomas, util para productos bilingues en esos mercados.
- Generacion de codigo con contexto de repositorio completo: la ventana de 1M tokens permite incluir multiples ficheros y documentacion en el prompt.

## Benchmarks y rendimiento

La model card solo reporta la NLL de calibracion bilingue (menor es mejor) y metricas internas del proceso de ablacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Qwen4-35B-A3B (stock) | Veloxy-Qwen4-35B-A9B |
|---|---|---|
| NLL de calibracion bilingue | 1,10253 | 1,06339 (mejora de 0,03914 nats) |
| NLL con k=56 sin calibracion | 1,17176 | no aplica |
| Expertos enrutados por token | 8 de 256 (+1 compartido) | 56 de 256 (+1 compartido) |
| Parametros activos por token | ~3B | 9,05B (tronco), ~10,85B con MTP |
| SNR pico del subespacio de rechazo | no disponible | 0,9244 en capa 19 |

## Requisitos de hardware

- VRAM para BF16 completo: aproximadamente 106 GiB de pesos mas overhead de activaciones y cache KV; requiere multiples GPU de 80 GB (por ejemplo, 2x A100 80GB o 2x H100 80GB) o una H200 de 141 GB.
- VRAM para GGUF Q8_0: en torno a 60 GB, viable en una A100 80GB o H100.
- VRAM para i1-Q4_K_M: aproximadamente 30-35 GB, viable en una RTX 5090 de 32 GB o en dos RTX 4090 de 24 GB.
- VRAM para i1-Q2_K: en torno a 18-20 GB, cabe en una RTX 4090 o RTX 4080.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para BF16; RTX 4090, RTX 5090 y workstation con 48 GB para cuantizaciones.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama para GGUF, y presumiblemente vLLM y TGI aunque no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles. El mayor numero de expertos activos por token (56 frente a 8) incrementa el coste de computo por token en comparacion con el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A9B | 56,8B | 9,05B (~10,85B con MTP) | 1.048.576 | Apache 2.0 | Upscaling de expertos y ablacion de rechazo |
| Qwen/Qwen4-35B-A3B | no disponible en la informacion | ~3B | 1.048.576 | Apache 2.0 (heredada) | Modelo base, alineado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El upscaling de expertos y la ablacion de rechazo son modificaciones analiticas no validadas de forma independiente; los unicos datos de rendimiento son los reportados por el propio autor.
- La ablacion de rechazo reduce las negativas de seguridad, lo que puede aumentar la probabilidad de contenido danino si se despliega sin filtros externos.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas declarados solo ingles y turco; el rendimiento en castellano no esta documentado.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de los datos de calibracion antes de uso comercial.
- El mayor numero de expertos activos incrementa el coste de inferencia y la VRAM necesaria frente al modelo base.
- La model card no documenta el soporte de tool calling ni de agentes; debe verificarse empiricamente antes de integrarlo en produccion.
- El contexto de 1M tokens puede degradar la calidad en posiciones muy lejanas; no se aportan evaluaciones de longitud efectiva.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B
- Repositorio GGUF: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
