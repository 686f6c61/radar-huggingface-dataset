# signalpost/Opal-nano

## Resumen

Opal-nano es un modelo de generacion de texto en vietnamita publicado por Signalpost el 21 de diciembre de 2026, afinado sobre `Qwen/Qwen4-35B-A3B` para redactar publicaciones de redes sociales con una voz de creador concreta (el canal de Facebook de tecnologia e IA en vietnamita de Alan Dao). El modelo hereda la arquitectura MoE de la familia Qwen4 y se distribuye en bfloat16 (`Qwen4ExpForCausalLM`, 1102 tensores, 111 GB en 33 shards) junto con una cuantizacion GGUF Q4_K_M de 35,5 GB y un adaptador LoRA para Unsloth.

Su propuesta de valor es medible: Signalpost evalua las publicaciones generadas con **ViralFit**, un percentil 0-100 independiente del tema que mide el encaje de un post para distribucion social. Sobre 60 briefs reservados, Opal-nano coloca el 90,0 % de sus posts en el percentil 75 o superior, frente al 86,7 % del modelo base, con identicos ajustes de decodificacion (`temperature=0.7`, `top_p=0.9`, `max_new_tokens=380`).

La relevancia practica es doble: por un lado muestra un caso de especializacion de un MoE grande de 35B de parametros con una metrica de producto propia en lugar de benchmarks academicos; por otro, al ser una derivacion bajo licencia Apache 2.0 y con pesos GGUF, permite despliegue local autoalojado de un modelo de redaccion social especializado sin coste de API por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (clase `Qwen4ExpForCausalLM`, derivada de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (segun denominacion del modelo base; no se publica desglose detallado) |
| Parametros activos | 3B (segun la denominacion "A3B" del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de Unsloth usa `max_seq_length=2048`) |
| Tipos de cuantizacion | bfloat16 (pesos completos) y GGUF Q4_K_M (35,5 GB); el ejemplo de Unsloth menciona `UD-Q4_K_XL` del modelo base |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model-00001-of-00033.safetensors` + indice), GGUF (Q4_K_M) y adaptador LoRA (`adapter/`) |

## Arquitectura y entrenamiento

Opal-nano es un fine-tuning de `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, que en su version original incluye torre de vision y una cabeza MTP (multi-token prediction). Esta release elimina ambos componentes y queda estrictamente como modelo de texto (`text-only config and tokenizer`).

El entrenamiento se centra en el formato y el registro de blog social: el prompt de sistema documentado instruye al modelo a actuar como redactor del canal de Facebook de tecnologia e IA en vietnamita de Alan Dao y a devolver unicamente el contenido del post, sin explicaciones ni titulos. La evaluacion se adiciona con `enable_thinking=False` en la plantilla de chat, es decir, sin modo de razonamiento extendido. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La integracion con Unsloth mediante `gguf_packed=True` y `offload_layers=20` sugiere un procedimiento de ajuste LoRA cuantizado sobre el GGUF del modelo base.

## Capacidades

- Generacion de texto en vietnamita orientada a publicaciones de redes sociales (posts de Facebook).
- Redaccion con voz de canal definida: generacion de un post completo a partir de un brief, sin texto accesorio.
- Ajuste al formato de plataforma: salida directa como contenido del post, con control de longitud mediante el prompt de sistema.
- Control de registro y estilo mediante prompt de sistema en vietnamita (registro de creador, tono de divulgacion tecnologica).
- Compatibilidad con `transformers` (`AutoModelForCausalLM`), `llama.cpp` y Unsloth.
- Capacidad adicional de cuantizacion a GGUF Q4_K_M para inferencia local.
- No incluye vision: la torre de vision del modelo base no forma parte de la release.
- No incluye modo de razonamiento: la evaluacion documentada usa `enable_thinking=False`.
- No se documenta soporte de tool calling, function calling, uso de agentes ni otras capacidades multimodales.

## Casos de uso

- Programacion editorial de un canal de tecnologia: dado un brief (tema, angulo, datos clave), Opal-nano devuelve un post completo listo para revision humana. Es adecuado porque esta afinado especificamente sobre el registro del canal y elimina la salida explicativa.
- Clasificacion previa a publicacion con ViralFit: el modelo se integra en un flujo donde cada borrador se puntua con el percentil ViralFit antes de programarse, de modo que solo se publican los posts que superan el umbral 75 (el 90 % de las generaciones del modelo lo hacen en la evaluacion publicada).
- Generacion de variantes A/B: lanzar el mismo brief varias veces con `temperature=0.7` y `top_p=0.9` (los ajustes de la evaluacion) para obtener borradores alternativos y seleccionar por puntuacion ViralFit.
- Autoalojamiento sin coste por token: desplegar el GGUF Q4_K_M de 35,5 GB con `llama.cpp` en una maquina propia para eliminar el coste de API en volumen alto de redaccion.
- Ajuste a voz de marca desde datos propios: usar el adaptador LoRA y la libreria Unsloth como punto de partida para reentrenar el estilo con el historico de publicaciones de otro canal.
- Borradores de publicaciones dentro de un flujo de marketing: aportar el brief en el prompt de usuario y revisar la longitud contra el estilo habitual del canal, tal como advierte la model card.
- Redaccion de posts en un pipeline automático de contenido: el modelo admite carga con `AutoModelForCausalLM` y decodificacion determinista si se ajustan los parametros de generacion, lo que facilita su integracion en scripts de programacion editorial.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 60 briefs reservados, metricas identicas para ambos modelos (`temperature=0.7`, `top_p=0.9`, `max_new_tokens=380`):

| Modelo | Posts con percentil ViralFit 75 o superior |
|---|---:|
| Qwen4-35B-A3B (base) | 86,7 % |
| signalpost/Opal-nano | 90,0 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los pesos en bfloat16: aproximadamente 111 GB (tamano del conjunto de pesos safetensors publicado), lo que exige inferencia distribuida en varias GPU.
- VRAM estimada para el GGUF Q4_K_M (35,5 GB): aproximadamente 36-40 GB solo para los pesos, mas el margen para cache KV.
- GPU recomendadas para bfloat16: nodos multi-GPU de clase A100 80 GB o H100 80 GB (al menos dos para los pesos en bf16).
- GPU recomendadas para Q4_K_M: GPU de datacenter de 48-80 GB (A6000, A100, H100) o consumer de gama alta con 24-32 GB aplicando offload a RAM.
- Cabe en GPU consumer: el bf16 completo no cabe en ninguna; el Q4_K_M de 35,5 GB no cabe entero en 24 GB, pero puede ejecutarse con `llama.cpp` descargando capas a RAM.
- Opciones de despliegue documentadas: `transformers` (bf16), `llama.cpp` con el GGUF Q4_K_M, y Unsloth con el adaptador LoRA sobre el GGUF del modelo base (`gguf_packed=True`, `offload_layers=20`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signalpost/Opal-nano | 35B totales / 3B activos (MoE) | No disponible | 90,0 % de posts en ViralFit 75+ | Apache 2.0 | Hugging Face (safetensors, GGUF Q4_K_M, LoRA) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | 86,7 % de posts en ViralFit 75+ | No especificada en la informacion disponible | Hugging Face |
| Otros modelos vietnamitas de redaccion social (alternativas) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Mezcla ocasional de caracteres chinos en texto vietnamita. El propio autor recomienda anadir al prompt de sistema la instruccion `"Chỉ viết hoàn toàn bằng tiếng Việt; tuyệt đối không dùng chữ Hán (Trung/Nhật/Hàn)."`.
- El sesgo optimizador de ViralFit favorece publicaciones mas desarrolladas y largas; hay que revisar la longitud de salida frente al estilo habitual del canal.
- Solo esta validado en vietnamita; no hay datos publicados de calidad en otros idiomas.
- Al ser un modelo afinado para un registro muy concreto (canal de Facebook de un creador), puede no ser adecuado fuera de ese tipo de contenido sin reentrenamiento.
- Riesgo de alucinacion sobre datos tecnicos y cifras en los briefs: no se reportan tasas de factualidad; se recomienda revision humana.
- La licencia Apache 2.0 permite uso comercial, pero la release no incluye las garantias ni el soporte de un proveedor gestionado.
- El repositorio ocupa 150,3 GB (bf16 completo + GGUF + LoRA), lo que implica requisitos de almacenamiento relevantes.
- No se han publicado detalles de datos de entrenamiento, composicion del dataset ni alineamiento (RLHF/DPO), lo que limita la evaluacion de riesgos de sesgo.
- La evaluacion de rendimiento es del propio autor sobre 60 briefs propietarios y una metrica interna (ViralFit), no reproducible externamente.
- El comportamiento en bf16 exige infraestructura multi-GPU; el uso en un entorno modesto pasa obligatoriamente por cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/signalpost/Opal-nano
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Signalpost: https://signalpost.fyi
- Demo en vivo de ViralFit: https://signalpost.fyi/live-demo
- Guia de uso: https://signalpost.fyi/how-to-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
