# qiaoyichen7/aisaka-mai-14b-qwen3-14b

## Resumen

aisaka-mai-14b-qwen3-14b es un modelo de conversacion en chino obtenido mediante QLoRA sobre Qwen/Qwen3-14B, publicado por el usuario qiaoyichen7. Su objetivo no es competir en tareas generales, sino inyectar el registro de voz y la personalidad del personaje Aisaka Mai (樱岛麻衣) en un modelo local de 14.000 millones de parametros, con respuestas cortas, directas y sin cortesias.

El modelo se distribuye principalmente como GGUF cuantizado Q8_0 (14,62 GB) listo para Ollama 0.40+, junto a un adaptador LoRA en safetensors (245 MB, rank 32 / alpha 64) que puede fusionarse con el modelo base. La ventana de contexto practica declarada arranca en 8192 tokens y puede ampliarse a 16384 con penalizacion de velocidad. La licencia es "other": el base Qwen3-14B es Apache-2.0, pero el autor restringe el uso a fines personales, academicos y de investigacion, prohibiendo el uso comercial.

Es relevante como ejemplo de personalizacion ligera con QLoRA 4-bit en hardware de consumo (RTX 3060 Ti de 8 GB, 95 pasos de entrenamiento en 44 min 35 s) y como referencia de comparacion entre un fine-tune de personaje y la capacidad del Qwen3-14B subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (derivado de Qwen3-14B) con adaptador LoRA |
| Parametros totales | 14B (modelo base Qwen3-14B; parametros activos de la arquitectura base no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens por defecto (configurable a 16384 en Ollama) |
| Tipos de cuantizacion | Q8_0 (14,62 GB) y Q6_K (~11,29 GB, generable desde el adaptador); Q4 no disponible como artefacto oficial |
| Idiomas soportados | chino (zh), segun tags y model card |
| Licencia | other (base Apache-2.0; pesos derivados restringidos a uso personal y no comercial) |
| Formato de pesos | GGUF (Q8_0) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer autoregresivo denso de 14 mil millones de parametros, y aplica un adaptador LoRA mediante QLoRA en 4 bits NF4. El adaptador tiene rango 32 y alpha 64 (245 MB en safetensors) y se entreno durante 95 pasos, 44 minutos y 35 segundos en una RTX 3060 Ti de 8 GB con 16 GB de RAM, alcanzando una perdida final de entrenamiento de 3,3504.

Los datos de entrenamiento son dialogos en chino extraidos de las intervenciones de Aisaka Mai en la serie "青春猪头少年系列" (Seishun Buta Yarou), orientados a reproducir su tono mordaz, frases cortas, ausencia de formulas de cortesia y respuestas en primera persona como IA ("我是你电脑上的 AI 大模型" al preguntar por su identidad o ubicacion). El consumo de datos es escaso en tokens: no se declara el numero total de tokens ni la mezcla del dataset.

No se indica si se aplico RLHF, DPO u otra alineacion adicional; la distribucion se hace con un Modelfile de Ollama que fija temperatura 0.85, top_p 0.9, top_k 40, presence_penalty 1.0, repeat_penalty 1.05 y num_ctx 8192, ademas de un prompt de sistema integro con la personalidad. Existe una interfaz web propia (estilo WeChat, con streaming, entrada de imagen, Whisper local y memoria "记住: xxx" a largo plazo) en el repositorio de GitHub.

## Capacidades

- Generacion de dialogo en chino conversacional, con turnos cortos y multi-turno.
- Reproduccion del registro y la personalidad del personaje Aisaka Mai, con respuestas secas y directas.
- Contexto de 8.192 tokens por defecto, ampliable a 16.384 con Ollama.
- Consistencia de personaje mantenida mediante el prompt de sistema del Modelfile: la propia model card recomienda incluirlo.
- Interfaz web de ejemplo con streaming, envio de imagenes (a traves del modelo base) y voz local por Whisper.
- Memoria a largo plazo mediante el prefijo "记住:" en la interfaz web de referencia.
- Soporte de tool calling: no disponible.
- Capacidad de razonamiento / cadena de pensamiento: no explicita en la documentacion; depende del comportamiento del base Qwen3-14B.
- Capacidad multimodal directa sobre el GGUF: no disponible en la documentacion (solo se describe la interfaz web, no las capacidades del GGUF).

## Casos de uso

- Personaje virtual en local: ejecutar el GGUF Q8_0 con Ollama (`ollama run mai-14b`) sobre una workstation con 16 GB de RAM y 8 GB de VRAM para conversaciones personales de baja latencia (~3-7 tok/s en 3060 Ti).
- Estudio de alineacion de personaje: comparar el comportamiento del LoRA (rank 32, 95 pasos) frente al Qwen3-14B base y medir deriva de estilo, coherencia de identidad y respuesta a preguntas de identidad.
- Demo de interfaz conversacional: usar el frontend web incluido en GitHub (estilo WeChat, streaming, Whisper y memoria "记住:") como plantilla de aplicacion de escritorio ligada a un modelo GGUF.
- Prototipos de agentes de roleplay: evaluar la resistencia del personaje a inyecciones de prompt o a preguntas fuera de personaje, con el contexto de 8192 tokens permitiendo dialogos extensos.
- Senalizacion de watermarking/identidad: comprobar que el modelo responde "我是你电脑上的 AI 大模型" ante preguntas de identidad y ubicacion, util para verificar cumplimiento de requisitos de transparencia en demos.
- Entrenamiento y despliegue experimental con QLoRA: reproducir el flujo completo de entrenamiento (4-bit NF4, 95 pasos, 44 min en 8 GB) para ajustar otros personajes en chino o en otros idiomas.
- Generacion de china conversacional no comercial: mapear posibles usos pedagogicos de dialecto y matices coloquiales del chino a partir de datos literarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica declarada es de entrenamiento (perdida 3,3504 tras 95 pasos) y el rendimiento de inferencia en hardware concreto:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de generacion | 3-7 tok/s | RTX 3060 Ti 8 GB + 16 GB RAM, Windows |
| Reparto de carga | ~39% VRAM, 61% RAM | Carga de Q8_0 (14,62 GB) |
| Contexto probado | 8192 y 16384 | num_ctx en Ollama (16384 mas lento) |
| Entrenamiento | 44 min 35 s, 95 pasos | 4-bit NF4 QLoRA |

## Requisitos de hardware

- VRAM estimada: 14,62 GB para Q8_0 (modelo completo, con desbordamiento a RAM); ~11,29 GB para Q6_K generado desde el adaptador; no hay artefactos Q4 oficiales.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para cargar el Q8_0 completamente en VRAM; A100, H100 o GPUs de 24 GB o mas para el maximo rendimiento.
- Hardware de consumo: cabe parcialmente en RTX 3060 Ti de 8 GB con 16 GB de RAM (reparto 39% VRAM / 61% RAM, 3-7 tok/s); en GPUs de 16 GB o mas la inferencia puede residir completa en VRAM.
- Opciones de despliegue: Ollama 0.40+ (`ollama run hf.co/qiaoyichen7/aisaka-mai-14b-qwen3-14b:Q8_0` o Modelfile local), llama.cpp y servidores compatibles con GGUF; vLLM y TGI no se mencionan, aunque tecnicamente podrian cargar el adaptador LoRA si se fusiona con el base.
- Latencia y throughput: ~3-7 tok/s en RTX 3060 Ti 8 GB con Q8_0 y contexto 8192; no se publican cifras para otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Enfoque |
|---|---|---|---|---|---|
| aisaka-mai-14b-qwen3-14b | 14B (base Qwen3-14B) | 8192-16384 | Fine-tune de personaje (QLoRA) | other (no comercial) | Dialogo conversacional en chino con personalidad |
| Qwen/Qwen3-14B | 14B | ~32768 (segun el base; no verificado en la model card) | Base preentrenado | Apache-2.0 | Auxiliares generales: razonamiento, codigo, textos |
| Qwen/Qwen3-8B | 8B | ~32768 (no verificado) | Base preentrenado | Apache-2.0 | Tareas generales con menor huella de VRAM |
| Llama 3.1 8B | 8B | 131072 (segun la ficha oficial) | Base preentrenado | otros limites (no es Apache-2.0) | Generales, multilingues |

Las cifras de contexto y rendimiento de los modelos base Qwen3-14B y Qwen3-8B no se verifican en la documentacion proporcionada; consultar cada ficha oficial antes de comparar.

## Limitaciones y advertencias

- Alucinacion: modelo de 14B con fine-tune de solo 95 pasos; fuera del dominio de interaccion conversacional tiende a respuestas imprecisas, especialmente si se omite el prompt de sistema.
- Contexto limitado: 8192 tokens por defecto y 16384 con degradacion de velocidad; conversaciones muy largas requieren truncado y expulsan el prompt de sistema.
- Idioma: los tags y la model card solo acreditan chino; el rendimiento en espanol o cualquier otro idioma no esta verificado.
- Sesgos: derivados del base Qwen3-14B y de los dialogos extraidos de una obra literaria, con posible conducta toxica del personaje (tono mordaz) fuera de contexto.
- Licencia: la licencia "other" del fine-tune no cubre los derechos del personaje; el autor restringe explicitamente a fin personal, academic y de investigacion y prohibe el uso comercial.
- Prohibiciones expresas: no usar para suplantar a personas reales, estafas ni falsificacion de identidad.
- Datos de entrenamiento con derechos de autor: las intervenciones usadas provienen de una obra protegida; el autor pide los derechos de autor, y solicita la retirada del modelo si el titular lo estima oportuno.
- Reproducion: el GGUF se describe como identico en bytes al usado por el autor (hash de capa `3951167...`) y requiere Ollama 0.40+ o llama.cpp reciente; con proxy TUN, `hf.co` directo falla (aviso `redirect target not allowed`).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- El tamano de repositorio es de 16,0 GB; no inferir que el GGUF contenga el modelo completo sin pasar por el readme.

## Enlaces

- Hugging Face: https://huggingface.co/qiaoyichen7/aisaka-mai-14b-qwen3-14b
- GitHub del proyecto (codigo, configuracion de entrenamiento, frontend web): https://github.com/qiaoyichen7/aisaka-mai-14b-qwen3-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelfile de Ollama en el repositorio: https://huggingface.co/qiaoyichen7/aisaka-mai-14b-qwen3-14b/raw/main/Modelfile.hf
