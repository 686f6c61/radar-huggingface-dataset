# nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-StyleTune-GGUF es una distribucion cuantizada en formato GGUF de un merge de dos variantes del modelo Qwen4-35B-A3B: nokeepai/Qwen4-35B-A3B-Unbound (v1.4) y Gryphe/Qwen4-35B-A3B-StyleTune. El merge combina el modelo base con un blend del 0,80 del `lm_head` de StyleTune, orientado a mejorar el estilo de escritura creativa y roleplay. Lo publica el usuario nsrag2030 en Hugging Face bajo licencia Apache 2.0.

El modelo pertenece a la familia Qwen4 en su variante MoE (Mixture of Experts) con 35B de parametros totales y 3B activos, segun la nomenclatura A3B. Los metadatos del Hub indican 56.376.690.560 parametros en los pesos completos, cifra superior a los 35B nominales, lo que sugiere que el conteo del Hub incluye componentes adicionales como tablas de engram o el proyector de vision. El pipeline declarado es image-text-to-text, por lo que soporta entrada multimodal con imagenes.

La relevancia de esta ficha radica en que ofrece cuantizaciones listas para usar en hardware de consumo (desde IQ4_XS de ~28,5 GB hasta Q8_0 de ~60 GB), con soporte de offloading a SSD mediante mmap y tablas de engram independientes, lo que facilita el despliegue local de un modelo MoE grande en equipos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4; transformer con tablas de engram |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun nomenclatura |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; engram independientes en IQ4_NL, Q5_0, Q8_0; proyector de vision en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (shards divididos en dos ficheros por cuantizacion) |

## Arquitectura y entrenamiento

El modelo es un merge de dos variantes de Qwen4-35B-A3B: la version Unbound v1.4 de nokeepai y la version StyleTune de Gryphe. La fusion aplica un blend del 0,80 del `lm_head` de StyleTune sobre el modelo Unbound, lo que modifica la capa de salida para sesgar el estilo de generacion hacia escritura creativa y roleplay. No se dispone de informacion detallada sobre el entrenamiento original de Qwen4-35B-A3B, el numero de tokens utilizados, la composicion del dataset ni si hubo fases de RLHF o DPO.

La arquitectura es MoE con 35B de parametros totales y 3B activos, lo que permite inferencia con un coste computacional cercano al de un modelo de 3B pese a la capacidad de representacion de un modelo de 35B. El modelo incluye tablas de engram cuantizadas por separado (en el shard `-00002-of-00002.gguf`), que actuan como tablas de busqueda de tokens por capa y pueden descargarse a CPU o SSD mediante `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`. Ademas, se distribuye un proyector de vision (`mmproj`) para entradas multimodales imagen-texto.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML.
- Escritura creativa y roleplay, con ajuste de estilo mediante el blend del `lm_head` de StyleTune.
- Modo de razonamiento (thinking) configurable; la model card recomienda esfuerzo bajo para roleplay y escritura creativa.
- Entrada multimodal imagen-texto mediante el proyector de vision incluido (`mmproj-BF16.gguf` o `mmproj-Q8_0.gguf`).
- Soporte de cuantizacion flexible con tablas de engram independientes intercambiables mediante `--ple`.
- Compatibilidad con backends de inferencia local: llama.cpp, KoboldCpp y LM Studio.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Roleplay conversacional local: el modelo esta ajustado para personajes y narrativa interactiva; con la plantilla ChatML y el preset de SillyTavern incluido se puede desplegar en un equipo con 12-16 GB de VRAM usando Q4_K_M y 32-64 GB de RAM.
- Escritura creativa asistida: el blend del `lm_head` de StyleTune sesga la generacion hacia un estilo literario concreto, adecuado para redaccion de ficcion, dialogos y descripciones.
- Despliegue en hardware de consumo con VRAM limitada: la cuantizacion IQ4_XS (~28,5 GB) permite ejecutar el modelo con 8-10 GB de VRAM y 32 GB de RAM, descargando la tabla de engram a CPU o SSD.
- Procesamiento de imagenes con descripcion textual: el proyector de vision permite pasar imagenes junto con prompts de texto, util para tareas de captioning o analisis visual conversacional.
- Inferencia en Apple Silicon: la cuantizacion Q5_K_M (~41,5 GB) esta recomendada para memoria unificada de Apple Silicon con 24 GB de VRAM equivalentes y 64 GB de RAM.
- Experimentacion con merges y cuantizaciones: el repositorio incluye engram independientes en varias precisiones y un Modelfile de Ollama, lo que facilita probar combinaciones de precision del engram con distintos niveles de cuantizacion del modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (datos de la model card):
  - IQ4_XS (~28,5 GB): 8-10 GB de VRAM + 32 GB de RAM.
  - Q4_K_M (~36,1 GB): 12-16 GB de VRAM + 32-64 GB de RAM (opcion por defecto).
  - Q5_K_M (~41,5 GB): 24 GB de VRAM + 64 GB de RAM o Apple Silicon.
  - Q6_K (~51,5 GB): 24-32 GB de VRAM + 64 GB de RAM (casi sin perdida).
  - Q8_0 (~60,0 GB): 64 GB o mas de memoria unificada o multi-GPU.
- Proyector de vision adicional: `mmproj-BF16.gguf` (~882 MB) o `mmproj-Q8_0.gguf` (~600 MB).
- GPU recomendadas: no se especifican modelos concretos; las recomendaciones se expresan en terminos de VRAM y RAM. Con Q4_K_M cabe en GPUs consumer de 12-16 GB (por ejemplo, RTX 4070 Ti o RTX 4080) siempre que se acompanen de 32-64 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp, KoboldCpp, LM Studio y Ollama (incluye Modelfile). Se menciona compatibilidad con endpoints.
- Offloading a SSD: con `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU` se puede transmitir la tabla de engram desde un NVMe sin consumir VRAM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune-GGUF | 35B nominales (56,4B en metadatos Hub), 3B activos | no disponible | apache-2.0 | GGUF | Merge de Unbound v1.4 y StyleTune; cuantizaciones de 28,5 a 60 GB |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B nominales, 3B activos | no disponible | no disponible | no disponible | Modelo base del merge, orientado a generacion sin censura |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B nominales, 3B activos | no disponible | no disponible | no disponible | Modelo base del merge, orientado a estilo de escritura |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo esta etiquetado como `uncensored`, lo que implica que puede generar contenido sin filtros de seguridad; es responsabilidad del desplegador aplicar las salvaguardas adecuadas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factica.
- No se dispone de informacion sobre los idiomas soportados ni sobre la longitud de contexto, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- El merge modifica solo el `lm_head` con un blend de 0,80; el efecto sobre el rendimiento en tareas no creativas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base (Unbound y StyleTune) no tienen licencia explicitada en la informacion disponible; conviene verificar sus terminos antes de uso comercial.
- El tamano del repositorio (268,5 GB) y los shards divididos requieren descargar dos ficheros por cuantizacion y apuntar el backend al primero (`-00001-of-00002.gguf`).
- El modo de razonamiento (thinking) se recomienda en esfuerzo bajo para roleplay y escritura creativa; su comportamiento en otros esfuerzos no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune-GGUF
- Modelo fuente del merge (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo fuente del merge (StyleTune): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Repositorio del modelo sin cuantizar: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
