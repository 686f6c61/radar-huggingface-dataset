# tomngdev/Swift1.5-Qwen3.8-Flash-Next-GGUF

## Resumen

Swift 1.5 Qwen3.8-Flash-Next es un derivado de razonamiento eficiente del modelo Qwen3.8-Flash-Next, desarrollado por UkisAI. Su objetivo es reducir el coste computacional del razonamiento extendido: según la model card, emplea un 63,4 % menos de tokens de pensamiento con una aceleración de 1,8x y una pérdida de precisión inferior al 1 % frente al modelo base en configuracion xhigh. La version aqui descrita es una cuantizacion GGUF publicada por el usuario tomngdev, que aplica la receta GSQ-RCO del ISTA-DASLab con una imatrix de Unsloth.

El modelo base es multimodal (pipeline image-text-to-text) y cuenta con 179.551.050.368 parametros totales segun los safetensors del repositorio. La cuantizacion ocupa 159,5 GB e incluye el modulo MTP (multi-token prediction) cuantizado a Q4_K_M, lo que permite decodificacion especulativa en llama.cpp.

Es relevante para quienes necesitan razonamiento de alta calidad con trazas mas cortas en tareas de codigo y agentes de horizonte largo, pero su tamano lo situa fuera del alcance de hardware de consumo: requiere despliegues multi-GPU o nodos de servidor con gran cantidad de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Qwen3.8-Flash-Next; incluye modulo MTP |
| Parametros totales | 179.551.050.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta GSQ-RCO; token_embd en Q6_K, ffn_down_shexp en Q8_0, MTP en Q4_K_M, per_layer_token_embd en BF16 (carga perezosa desde disco, ~96 GiB) |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (licencia "other", con acceso empresarial segun la model card) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer multimodal con capacidad de procesar imagen y texto. UkisAI lo somete a un post-entrenamiento orientado a la eficiencia del razonamiento: identifica tokens asociados a sobrepensamiento patologico y los penaliza sin atacar directamente la longitud del razonamiento, y despues recupera precision mediante RL y OPD (on-policy distillation). El resultado son trazas de razonamiento mas cortas y, segun el autor, menos errores de sobrepensamiento. El post-entrenamiento se adapta especificamente a codigo y trabajo agente de horizonte largo (agentes personales, uso de terminal, ingenieria de software).

Los datos de entrenamiento se publican en el dataset ukisai/Qwen3.8-27B-multi-turn-agent-sft, aunque la model card aclara que no se usan tal cual, sino remuestreados y convertidos en entornos de RL. La cuantizacion GGUF de tomngdev aplica la receta GSQ-RCO del ISTA-DASLab con modificaciones: embeddings de tokens en Q6_K, capas ffn_down_shexp en Q8_0 y embeddings por capa en BF16 con carga perezosa. El modulo MTP, cuantizado a Q4_K_M con la receta de Unsloth, habilita decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento con trazas comprimidas: menos tokens de pensamiento que el modelo base con perdida de precision inferior al 1 % en xhigh.
- Generacion de codigo, incluyendo proyectos completos (la demo construye un juego 3D endless runner funcional).
- Capacidades multimodales de entrada imagen-texto, heredadas del pipeline image-text-to-text del modelo base.
- Trabajo agente de horizonte largo: agentes personales, uso de terminal y tareas de ingenieria de software segun la model card.
- Decodificacion especulativa mediante el modulo MTP incluido en la cuantizacion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Generacion de videojuegos y prototipos interactivos: la demo oficial construye un endless runner 3D jugable en 4 minutos 56 segundos frente a 8 minutos 52 segundos del modelo base, lo que lo hace adecuado para prototipado rapido de mecanicas y contenido.
- Agentes de terminal y automatizacion de sistemas: el post-entrenamiento especifico para uso de terminal y trabajo agente de horizonte largo permite encadenar comandos y corregir errores en sesiones prolongadas.
- Ingenieria de software asistida: con trazas de razonamiento mas cortas reduce el coste por tarea en pipelines de generacion y revision de codigo, manteniendo precision cercana al base.
- Agentes personales multi-turno: el dataset de entrenamiento se centra en conversaciones agente multi-turno, lo que encaja con asistentes que mantienen estado durante tareas largas.
- Analisis de imagenes con razonamiento: al heredar la entrada image-text-to-text, puede describir y razonar sobre capturas, diagramas o interfaces dentro de flujos de automatizacion.
- Despliegue en llama.cpp con decodificacion especulativa: la cuantizacion GGUF con MTP en Q4_K_M permite servir el modelo en infraestructura propia con aceleracion de generacion, aunque requiere nodos de gran memoria.
- Evaluacion comparativa de eficiencia de razonamiento: util como referencia para estudiar tecnicas de compresion de tokens de pensamiento en investigacion sobre RL y destilacion.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion que compara el checkpoint BF16 base con Swift 1.5 BF16, con columnas de puntuacion, tokens de pensamiento y mediana. Los valores numericos concretos no estan disponibles en la informacion proporcionada (la tabla aparece truncada). Los datos cualitativos confirmados son:

| Metrica | Resultado |
|---|---|
| Reduccion de tokens de pensamiento | 63,4 % menos |
| Aceleracion | 1,8x |
| Perdida de precision vs base (xhigh) | < 1 % |
| Demo de juego 3D: tiempo de construccion | 4 min 56 s (Swift 1.5) vs 8 min 52 s (base) |

No se han publicado en la informacion disponible los valores por benchmark (MMLU, HumanEval, Terminal-Bench 2.1, etc.).

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 159,5 GB; la carga completa requiere al menos esa cantidad de memoria, y los embeddings por capa en BF16 (~96 GiB) se cargan de forma perezosa desde disco, por lo que conviene almacenamiento NVMe rapido.
- GPU recomendadas: nodos multi-GPU de centro de datos (A100 80 GB, H100 80 GB) en configuraciones de 2 a 4 unidades segun el presupuesto de memoria; no cabe en una unica GPU de 80 GB con la cuantizacion publicada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual; requeriria offloading masivo a RAM y perderia viabilidad practica.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, llama-server) para el formato GGUF; el modulo MTP habilita decodificacion especulativa en llama.cpp. vLLM y TGI requeririan los pesos en safetensors del modelo base.
- Latencia y throughput: no disponibles; la model card solo reporta la aceleracion agregada de 1,8x frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-Flash-Next (esta ficha) | 179,5 B | no disponible | Razonamiento comprimido, multimodal | swift-open-license-1.0 | GGUF (tomngdev, UkisAI) |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | Razonamiento extendido, multimodal | no disponible | safetensors y GGUF (Qwen, Unsloth) |
| Qwen3.8-Flash-Next GSQ-RCO (ISTA-DASLab) | no disponible | no disponible | Cuantizacion IQ3_S del base | no disponible | GGUF |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores. No disponible para el resto de filas.

## Limitaciones y advertencias

- La licencia swift-open-license-1.0 es de tipo "other" y la model card remite a un regimen de licencia empresarial; es imprescindible revisar los terminos antes de cualquier uso comercial.
- El modelo es un derivado de un base de Qwen con post-entrenamiento propio; hereda los sesgos y riesgos de alucinacion del modelo original, no cuantificados en la informacion disponible.
- La compresion de razonamiento puede degradar tareas que requieren cadenas de pensamiento muy largas; la perdida declarada (<1 %) se mide en xhigh y podria ser mayor en otros regimenes.
- El tamano (159,5 GB en GGUF) y la carga perezosa de los embeddings por capa hacen inviable el despliegue en hardware de consumo y complican la gestion de memoria en servidores.
- No hay informacion publicada sobre idiomas soportados, contexto maximo ni resultados por benchmark en esta ficha; conviene validar el comportamiento en el idioma y dominio objetivo antes de produccion.
- La cuantizacion modifica los pesos respecto al BF16; los numeros de la model card corresponden al checkpoint BF16, no a esta version GGUF.
- El repositorio tiene un volumen de descargas muy bajo (60) y un solo like, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tomngdev/Swift1.5-Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next/blob/main/LICENSE
- Web de UkisAI: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- GGUF de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF
- GGUF GSQ-RCO de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Receta GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Imatrix de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Demo jugable: https://ukisai.com/swift-games/flash-next
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
