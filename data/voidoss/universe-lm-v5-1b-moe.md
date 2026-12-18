# VoidOSS/Universe-LM-v5-1B-MoE

## Resumen

Universe-LM-v5-1B-MoE es un modelo de lenguaje de arquitectura propia desarrollado por VoidOSS (copyright de Talmeez Ahmad) y publicado bajo licencia Apache 2.0. Se trata de un transformer con bucles ("looped transformer") y mezcla de expertos dispersa (Sparse MoE) de 1,05B parametros unicos, de los cuales 315,4M estan activos por token. Al reutilizar el mismo bloque en 3 o 4 pasadas, el modelo alcanza entre 3,13B y 4,17B de parametros efectivos, una tecnica que aumenta la profundidad computacional sin incrementar el numero de pesos almacenados.

Su interes principal es que ha sido entrenado integramente en una unica GPU de consumo (RTX 4060 Ti de 8 GB) mediante cuantizacion INT8 de pesos y estado del optimizador en INT4, con un pico de 4.993 MB de VRAM. Incorpora atencion latente comprimida (Multi-Head Latent Attention con absorcion de matrices en decodificacion) y un mecanismo de parada adaptativa por token ("halt gate") que permite salidas tempranas con un numero variable de bucles.

El checkpoint publicado es muy temprano: 4.180 pasos y 21,36M de tokens acumulados, lejos de un asistente general terminado. Su utilidad actual se limita a generacion de codigo estructurado (HTML/Three.js, llamadas a herramientas) y a servir como referencia reproducible de entrenamiento de bajo consumo de VRAM, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), MoE disperso SwiGLU y atencion latente comprimida (Full T x T Compressed Latent Attention) |
| Parametros totales | 1,05B unicos; 3,13B efectivos con 3 bucles y 4,17B efectivos con 4 bucles |
| Parametros activos | 315,4M por token (8 expertos, top-2 activos) |
| Longitud de contexto | 2.048 tokens (max_seq_len del checkpoint) |
| Tipos de cuantizacion | Pesos INT8 (w_q/w_scale) en el checkpoint; no se documentan otros formatos |
| Idiomas soportados | No disponible (la model card solo muestra ejemplos en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, con pesos INT8); tokenizer BPE en JSON |

## Arquitectura y entrenamiento

La arquitectura combina tres innovaciones. Primero, una atencion latente comprimida que proyecta K y V en un vector latente de dimension 192 y una clave RoPE compartida y desacoplada de dimension 32, con absorcion de matrices en tiempo de decodificacion (diferencia maxima de 2,24e-08 frente a SDPA completa) y una cache latente en dos bloques ("Base + Deep"). Segundo, un MoE disperso SwiGLU con 8 expertos y top-2 activos, con despacho rapido de ordenacion unica y perdida auxiliar de balanceo al estilo Switch/Mixtral. Tercero, un esquema de bucle adaptativo: todas las pasadas comparten `final_norm` y `lm_head`, y una compuerta `halt_gate` aprendida por token decide cuando detener la iteracion, actuando como mecanismo de borrador integrado sin cabezal adicional.

El entrenamiento se realizo desde cero, sin backbone preentrenado, en una RTX 4060 Ti de 8 GB. Se ejecutaron 4.180 pasos sobre 21,36M de tokens empaquetados (max_seq_len=2048, con enmascaramiento de atencion en fronteras de documento mediante eos_id) a unas 1.405 tok/s. La VRAM pico fue de 4.993 MB, con pesos INT8 (1.016 MB), estado del optimizador INT4 empaquetado (522 MB, BTT-Adam v2), checkpointing de gradientes por capa y perdida de LM-head troceada en bloques de 128 tokens. La perdida paso de 9,304 a un minimo registrado de 0,018 (auxiliar 1,474). La model card menciona tambien un checkpoint intermedio de QA con 11,34M de tokens acumulados.

## Capacidades

- Generacion de texto autoregresiva con bucle adaptativo y parada temprana por token.
- Generacion de codigo estructurado: produce documentos HTML completos con Three.js y WebGL (escenas 3D, agujero negro raymarched, oasis voxel, giroscopio arquitectonico) sin edicion manual y sin errores de consola en los ejemplos reportados.
- Tool calling basico: en la prueba de `edit_file` sobre 20 ficheros no vistos obtuvo 20/20 de sintaxis valida, aunque 0/20 de tests unitarios superados.
- Razonamiento multi-paso limitado: el bucle adaptativo permite profundidad variable, pero la model card no reporta capacidades de agente consolidadas.
- Capacidad multilingue: no disponible; los ejemplos son en ingles.
- Sin vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Generacion de escenas 3D WebGL y Three.js: el modelo produce HTML autocontenido con escenas interactivas (giroscopios, voxel, shaders GLSL) en torno a 22,6 tok/s con 1,61 bucles medios, util para prototipado rapido de demos visuales.
- Edicion de codigo mediante tool calling: la sintaxis valida 20/20 en ficheros no vistos permite usarlo como generador de parches estructurados en pipelines internos, aunque sin garantia de correccion funcional.
- Experimentacion en entrenamiento de bajo VRAM: sirve como referencia reproducible para entrenar modelos MoE con bucles en GPUs de 8 GB, dado que la model card documenta configuracion, perdidas y consumo de memoria.
- Investigacion en atencion latente comprimida: la implementacion de MLA con absorcion de matrices y cache en dos bloques es reutilizable para estudiar eficiencia de decodificacion en contextos de 2.048 tokens.
- Evaluacion de decodificacion adaptativa: el halt_gate permite medir el compromiso entre calidad y coste computacional variando halt_threshold (0,55 en los ejemplos).
- Prototipado de asistentes conversacionales: solo en fase experimental; la model card reconoce que las respuestas abiertas derivan a mitad de frase, por lo que no es apto para atencion al cliente en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una comparativa propia de generacion WebGL en una RTX 4060 Ti de 8 GB:

| Modelo | Parametros | VRAM pico en evaluacion | Decodificacion (tok/s) | Ejecutable en vivo (0 errores de consola) |
|---|---|---:|---:|---|
| Universe-LM-v5-1B | 1,05B unicos / 315,4M activos / 3,13B-4,17B efectivos | 2.966-3.043 MB | 18,3-21,8 (1,91-2,30 bucles) | 2/2 |
| Qwen3-1.7B | 1,7B denso (BF16) | 4.181 MB | 32,3-32,6 | 0/2 |
| Qwen3-4B | 4,0B denso (4-bit NF4) | 2.818 MB | 20,5-20,6 | 0/2 |

Esta tabla mide una tarea muy concreta (generar HTML Three.js ejecutable) y no es comparable con benchmarks academicos.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.966-3.043 MB en evaluacion con pesos INT8 y cache latente; el checkpoint completo ocupa 9,8 GB en disco.
- GPU recomendadas: RTX 4060 Ti de 8 GB es la plataforma de referencia del autor; cualquier GPU con 4 GB o mas de VRAM deberia poder cargar los pesos INT8.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070 y superiores; no hay datos para GPUs de datacenter.
- Opciones de despliegue: solo se documenta carga nativa en PyTorch con el paquete `btt` (`UniverseV5Model`, `enable_eval_weight_cache(True)` y `generate_adaptive`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF o safetensors.
- Latencia y throughput: 18,3-21,8 tok/s en RTX 4060 Ti con 1,91-2,30 bucles medios; 22,6 tok/s en el ejemplo Three.js con 1,61 bucles. El entrenamiento alcanzo unas 1.405 tok/s con max_seq_len=2048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Universe-LM-v5-1B-MoE | 1,05B unicos / 315,4M activos | 2.048 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Arquitectura propia, checkpoint temprano (21,36M tokens) |
| Qwen3-1.7B | 1,7B densos | No disponible en la informacion | No disponible en la informacion | Publico | 32,3-32,6 tok/s en la comparativa del autor; fallo 0/2 en la tarea WebGL |
| Qwen3-4B | 4,0B densos | No disponible en la informacion | No disponible en la informacion | Publico | 20,5-20,6 tok/s en 4-bit NF4; fallo 0/2 en la tarea WebGL |

La comparativa del autor no es neutral: mide una tarea especifica donde su modelo fue entrenado y los modelos Qwen no. No hay datos de benchmarks estandar que permitan una comparacion justa.

## Limitaciones y advertencias

- Checkpoint muy temprano: 21,36M de tokens de entrenamiento (11,34M en el checkpoint de QA) desde cero, sin backbone preentrenado. La propia model card lo califica como "no un asistente general terminado".
- Deriva conversacional: las respuestas abiertas de varias frases se cortan o desvian a mitad de frase; no es apto para chat de produccion.
- Tool calling sin garantia funcional: 20/20 de sintaxis valida pero 0/20 de tests unitarios superados en ficheros no vistos.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas no documentados; solo hay evidencia de ingles.
- Sin soporte de ecosistema de inferencia: no hay pesos GGUF, safetensors ni integracion con vLLM, Ollama o TGI; requiere el paquete `btt` del autor.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo y la ausencia de evaluaciones independientes desaconsejan su uso en produccion.
- Riesgo de alucinacion alto por el bajo volumen de entrenamiento; no hay evaluaciones de sesgo ni de seguridad.
- La comparativa con Qwen3 publicada por el autor no es una evaluacion imparcial.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Universe-LM-v5-1B-MoE
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
