# Openintelligent/AtomicChat-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen
AtomicChat Qwen4-35B-A3B Uncensored GGUF es una distribucion cuantizada para llama.cpp del modelo base Qwen/Qwen4-35B-A3B, una variante MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos. La prepara el usuario Openintelligent, agrupando el trabajo de cuantizacion de AtomicChat, e incorpora tecnicas de abliteracion (eliminacion de capas de rechazo), cuantizacion con imatrix y un formato propietario denominado AD (Atomic Dynamic).

El paquete esta orientado a ejecucion local y a flujos multimodales de entrada imagen-texto. La model card distingue entre dos ramas de pesos: la version 1.8 original y la version v6, esta ultima acompanada de una LoRA de reparacion independiente. Segun la model card, en 2.400 ejecuciones emparejadas la version v6 con reparacion genero un 19,1 % menos de tokens de salida y consumio un 17,1 % menos de tiempo que la 1.8.

El repositorio ocupa 60,2 GB e incluye archivos GGUF cuantizados en multiples niveles (IQ2, IQ3, IQ4, Q4_K_M), safetensors en BF16, FP8 y NVFP4, y una tabla n-gram separada. La licencia declarada es Apache 2.0, lo que permite uso comercial, aunque conviene revisar las condiciones del modelo base y de las tecnicas de abliteracion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3.000 millones aproximados (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M; safetensors: BF16, FP8, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors; tambien MLX 4 bits en repo hermano |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la propia nomenclatura del modelo base. La model card no detalla el numero de expertos, la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La pipeline declarada es image-text-to-text, lo que indica soporte multimodal con entrada de imagen y texto.

La version distribuida por AtomicChat aplica abliteracion para reducir los mecanismos de rechazo del modelo original, cuantizacion guiada por imatrix para preservar calidad en niveles bajos y una familia de cuantizaciones propietarias AD (Atomic Dynamic). La rama v6 introduce una LoRA de reparacion externa (Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf) con la que, segun datos del autor, se reduce un 19,1 % el numero de tokens de salida y un 17,1 % el tiempo en 2.400 ejecuciones emparejadas. No se especifican innovaciones como decodificacion especulativa o atencion linear.

## Capacidades
- Generacion de texto y razonamiento conversacional en un modelo MoE de 35B totales y 3B activos, con posible modo de razonamiento visible mediante etiquetas think segun la familia Qwen4.
- Entrada multimodal imagen-texto: la pipeline declarada (image-text-to-text) sugiere soporte de descripcion de imagenes y preguntas visuales, aunque la model card no detalla tareas.
- Capacidad de ejecucion local en llama.cpp y Atomic Chat, con shards GGUF listos para descargar.
- Funcionamiento con cuantizaciones agresivas (IQ2/IQ3) para reducir huella de memoria a costa de precision.
- Variante "uncensored" mediante abliteracion, pensada para minimizar rechazos en generacion creativa o analisis sensible.
- Compatibilidad con la LoRA de reparacion v6 para mejorar eficiencia de salida.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, matematicas, codigo ni audio.

## Casos de uso
- Ejecucion local de un MoE de 35B en estaciones con una GPU de gama alta: gracias a las cuantizaciones IQ3/IQ4 el modelo puede cargarse en VRAM moderada, aprovechando que solo ~3B parametros se activan por token.
- Asistencia conversacional sin filtros predefinidos: la abliteracion permite responder consultas que otros modelos rechazan por politicas de seguridad, util en investigacion sobre sesgos y seguridad de modelos.
- Descripcion y analisis de imagenes en entornos privados: la naturaleza image-text-to-text y el formato GGUF facilitan pipelines offline sin enviar imagenes a la nube.
- Prototipado rapido con Atomic Chat o llama.cpp: el autor distribuye shards GGUF en varios niveles y una guia de ejecucion local, lo que reduce el coste de puesta en marcha.
- Experimentacion comparativa de cuantizaciones: la model card ofrece resultados de ocho formatos GGUF en 2.400 ejecuciones emparejadas, lo que permite estudiar el impacto de la cuantizacion en calidad y latencia.
- Investigacion en abliteracion y ajuste de rechazos: el par de versiones v1.8 y v6 con Repair LoRA permite medir el efecto de la reparacion sobre tokens de salida y tiempo (19,1 % y 17,1 % de reduccion respectivamente).
- Despliegue offline en entornos con restricciones de privacidad o sin conexion a internet, con pesos Apache 2.0 que permiten redistribucion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa documentada es la comparacion entre la version 1.8 y la v6 con Repair LoRA: 19,1 % menos tokens de salida y 17,1 % menos tiempo en 2.400 ejecuciones emparejadas. No se han divulgado resultados de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales estandar.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Por el tamano nominal del modelo base, el peso en BF16 rondaria los 70 GB, mientras que las cuantizaciones IQ2/IQ3 podrian situarse alrededor de 12-18 GB e IQ4/Q4_K_M aproximadamente en 20-24 GB, estimaciones no verificadas por el autor.
- GPU recomendadas: no disponibles; no se mencionan modelos concretos como A100, H100 o RTX 4090 en la model card.
- Compatibilidad con GPU de consumo: plausible en tarjetas con 24 GB usando cuantizaciones IQ3/IQ4, pero no confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp (shards GGUF) y Atomic Chat; existe un repo hermano en MLX 4 bits para Apple Silicon.
- Latencia y throughput: el autor solo reporta una mejora relativa del 17,1 % en tiempo para v6 con Repair frente a v1.8; no hay cifras absolutas de tokens por segundo.
- Tamanos de archivo: repositorio total de 60,2 GB con GGUF en dos shards por cuantizacion.

## Comparativa con modelos similares
| Modelo | Parametros | Activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AtomicChat Qwen4-35B-A3B Uncensored (este) | 35B | ~3B | no disponible | Si (image-text-to-text) | Apache 2.0 | GGUF, safetensors, MLX 4 bits |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Segun modelo base | Apache 2.0 | Safetensors |
| Qwen4-35B-A3B Uncensored Safetensors 1.8 | 35B | ~3B | no disponible | Si | Apache 2.0 | BF16, FP8, NVFP4 |
| Qwen4-35B-A3B Uncensored v6 | 35B | ~3B | no disponible | Si | Apache 2.0 | GGUF con Repair LoRA |

La comparativa con modelos alternativos de otros fabricantes no puede establecerse con rigor porque la informacion disponible no incluye datos de contexto, rendimiento ni evaluaciones.

## Limitaciones y advertencias
- La abliteracion elimina mecanismos de rechazo del modelo original, lo que incrementa el riesgo de generar contenido danino, sesgado o no seguro en produccion.
- No se han publicado evaluaciones estandar (MMLU, HumanEval, benchmarks de seguridad) que permitan valorar la degradacion de capacidad tras la abliteracion.
- El recuento de parametros indicado en el titulo esta sin verificar; las cifras de activos (~3B) proceden de la nomenclatura del modelo base.
- La longitud de contexto, los idiomas soportados y las capacidades multimodales concretas no estan documentados.
- La LoRA de reparacion v6 es un archivo adicional que debe cargarse en llama.cpp; usarla o no cambia el resultado respecto a la version 1.8.
- Las cuantizaciones IQ2/IQ3 pueden reducir notablemente la calidad y la fidelidad de las respuestas; se recomienda validar en la tarea concreta.
- Aunque la licencia es Apache 2.0, conviene comprobar las condiciones del modelo base Qwen y las implicaciones legales de distribuir derivados abliterados en jurisdicciones con normativa especifica.
- El contenido del modelo puede incluir alucinaciones propias de un MoE de ~3B activos; no hay documentacion sobre tasas de alucinacion.
- La fecha de publicacion (diciembre de 2026) indica un modelo reciente, con poca comunidad y sin validaciones externas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Openintelligent/AtomicChat-Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Coleccion Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Repo MLX 4 bits: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- LoRA de reparacion v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai-api
