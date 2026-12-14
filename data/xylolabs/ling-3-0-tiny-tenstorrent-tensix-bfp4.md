# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs y optimizada para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El modelo base emplea una arquitectura hibrida denominada bailing_hybrid en la model card, e incorpora mecanismos de atencion KDA y MLA segun la descripcion del autor. Esta variante aplica cuantizacion de bloque en formato bfloat4_b (BFP4) sobre las capas KDA, MLA, MLP densa, expertos y LM head, manteniendo el resto de tensores en bf16 o float32.

El objetivo de esta publicacion es permitir inferencia de un modelo de la familia Ling en hardware NPU de Tenstorrent, un ecosistema alternativo a las GPU de NVIDIA. El repositorio ocupa 15,8 GB y los pesos empaquetados en bfp4 suman 4,794 GB. La cuantizacion reporta una divergencia media de KL de 0,0903 frente a BF16 sobre 16.276 posiciones de texto en ingles y coreano, lo que indica una degradacion acotada de la distribucion de salida.

La relevancia actual radica en la escasez de pesos cuantizados de alta calidad para aceleradores no NVIDIA. Esta ficha resulta util para desarrolladores que evaluan desplegar modelos de generacion de texto en Tenstorrent y necesitan conocer el compromiso entre precision numerica, tamano de pesos y fidelidad respecto al modelo original. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (bailing_hybrid en la model card; atencion KDA y MLA segun el autor) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en capas KDA, MLA, MLP densa, expertos y LM head; bf16/float32 en el resto |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos quant4.json e indice de shards); empaquetado para ttnn |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny se describe en la model card como bailing_hybrid, una arquitectura hibrida que combina mecanismos de atencion KDA (probablemente una variante de atencion lineal o de estado) y MLA (Multi-head Latent Attention). Esta variante no entrena el modelo desde cero: parte de los pesos de inclusionAI/Ling-3.0-tiny y aplica cuantizacion post-entrenamiento de bloque en formato bfloat4_b sobre las matrices de atencion, MLP densa, expertos y la cabeza de lenguaje.

La cuantizacion se valida mediante divergencia KL calculada sobre 16.276 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. El limite de aceptacion es 1,5 veces la KL del formato Q4_K_M de referencia. El autor no detalla el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base y no se reproducen aqui.

Una innovacion tecnica destacable es el empaquetado especifico para Tensix: el script pack_tensix.py organiza los tensores en el layout de tiles de ttnn, y se documenta un tratamiento especial para q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23, con reordenacion par/impar de los ultimos 64 elementos de la parte rotatoria. Esto exige que cualquier implementacion respete ese orden de pares rotatorios.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano (idiomas cubiertos por la evaluacion de KL).
- Razonamiento y conversacion mediante plantilla de chat (apply_chat_template).
- Soporte de inferencia en GPU mediante transformers con trust_remote_code y dependencias CUDA/FLA.
- Soporte de inferencia en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Capacidad de tool calling, function calling o agentes: no disponible.
- Capacidad de vision o audio: no disponible.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para ttnn y permite ejecutar generacion de texto en Wormhole o Blackhole sin GPU NVIDIA, usando el script pack_tensix.py para cargar los tensores en DRAM.
- Evaluacion de cuantizacion BFP4: util para investigadores que quieran medir el impacto de bfloat4_b en la calidad de salida frente a BF16 y Q4_K_M, usando la metrica de KL reportada como referencia.
- Prototipado en transformers: la ruta de quickstart con trust_remote_code y Transformers 4.57.1 permite probar el modelo en GPU antes de portarlo a Tensix.
- Investigacion en arquitecturas hibridas: al derivar de bailing_hybrid con KDA y MLA, sirve para estudiar el comportamiento de estos mecanismos de atencion en tareas de generacion de texto.
- Procesamiento de texto multilingue ingles-coreano: la validacion de KL sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de generacion en esos idiomas.
- Benchmarking de hardware alternativo: permite comparar latencia y throughput de Tenstorrent frente a GPU en cargas de generacion de texto con pesos de 4,794 GB.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4) | 4,794 GB |
| Divergencia KL media vs BF16 | 0,0903 |
| Posiciones evaluadas (KL) | 16.276 |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia coreana, texto plano y plantilla de chat |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Aceleradores objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- Opciones de despliegue: ttnn/tt-metal en Tensix; transformers con trust_remote_code en GPU (requiere Transformers 4.57.1 y flash-linear-attention 0.4.2).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | BFP4 (bfloat4_b) + bf16/float32 | MIT | Tenstorrent Tensix |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | BF16 original | MIT (segun el autor) | GPU |
| Referencia Q4_K_M del autor | no disponible | no disponible | Q4_K_M | no disponible | GPU |

No se dispone de datos de rendimiento comparado entre estas variantes mas alla de la KL frente a BF16 y el limite respecto a Q4_K_M.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,0903 frente a BF16; no es una copia exacta del modelo original.
- El recuento de parametros no esta verificado; no se debe inferir tamano ni VRAM a partir de los 15,8 GB del repositorio.
- El modelo esta pensado para Tensix; la ruta en transformers requiere dependencias CUDA/FLA y puede no funcionar en otros entornos sin ajustes.
- El empaquetado de q_b_proj y kv_a_proj_with_mqa en capas concretas exige respetar la reordenacion par/impar; una implementacion incorrecta produce resultados erroneos.
- Idiomas soportados no documentados formalmente; la evaluacion solo cubre ingles y coreano.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia MIT permite uso comercial, pero el modeling file original conserva cabecera Apache-2.0; revisar LICENSE y LICENSE-CODE antes de redistribuir.
- No hay datos publicados de tool calling, agentes, vision ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
