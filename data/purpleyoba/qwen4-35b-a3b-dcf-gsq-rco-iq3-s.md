# PurpleYoba/qwen4-35b-a3b-dcf-gsq-rco-iq3-s

## Resumen

Qwen4-35B-A3B-DCF-GSQ-RCO-IQ3_S es una build GGUF privada y mixta en precisión, publicada por PurpleYoba el 25 de diciembre de 2026, que combina la cuantización GSQ-RCO IQ3_S de ISTA-DASLab del modelo Qwen4-35B-A3B con la edición DCF (DealignAI + actualización entrenada de Cyber-Frost). El resultado es un modelo conversacional de arquitectura Qwen4 con decodificación especulativa de tipo MTP/DFlash2 y "engram table", orientado a inferencia local con llama.cpp.

La identidad del modelo apunta a un MoE con 35.000 millones de parámetros totales y 3.000 millones activos (según la nomenclatura A3B), aunque el autor no publica la ficha de arquitectura ni verificaciones de rendimiento. El interés radica en que preserva 661 tensores del moe enrutado y la cabeza MTP del stock, mientras reemplaza 250 tensores densos modificados por DCF en Q8_0 sin recuantizar, lo que permite injertar una edición de "uncensored cyber" sin degradar el MoE original.

Su relevancia es de nicho: es una build experimental para uso privado, con ajuste de calibración GSQ-RCO del propio ISTA y una licencia comunitaria de DealignAI que restringe la inferencia alojada por terceros. No hay benchmarks publicados ni pruebas de aceptación del drafter MTP realizadas por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4, MoE con expertos enrutados, cabeza MTP incluida y "engram table" (descripción parcial del autor) |
| Parámetros totales | No disponible (nombre sugiere 35B, no verificado) |
| Parámetros activos | No disponible (nombre sugiere 3B, no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_S en shard 1 (formato GSQ-RCO), Q8_0 en 250 tensores densos de DCF, IQ4_NL en tabla engram |
| Idiomas soportados | No disponible |
| Licencia | DealignAI Community Model License v0.3 (licencia "other"); términos upstream en LICENSE.upstream |
| Formato de pesos | GGUF, dos shards (00001-of-00002, 00002-of-00002), más BF16 companions: mmproj, MTP, Cyber-Frost-DFlash2 |

## Arquitectura y entrenamiento

La build no es un entrenamiento nuevo, sino un ensamblaje quirúrgico de pesos. El shard 1 parte del GSQ-RCO IQ3_S oficial de ISTA-DASLab (base_model:ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) y conserva 661 tensores: los expertos enrutados, la cabeza MTP, el tokenizer y la plantilla de chat de ISTA. Los 250 tensores densos que DCF modifica se copian directamente del archivo DCF publicado en Q8_0, incluyendo 45 tensores con ambas ediciones; según el autor, ningún tensor pasa por una segunda etapa de redondeo. El shard 2 contiene la tabla engram IQ4_NL de DCF tal cual, sin cambios.

La calibración GSQ-RCO permanece la original de ISTA sobre pesos stock, lo que implica que la recalibración no se ha rehecho para los tensores densos editados. La ficha menciona compatibilidad con "qwen4exp" en llama.cpp y decodificación especulativa mediante la cabeza MTP o, alternativamente, el drafter Cyber-Frost-35B-DFlash2 convertido con el conversor de gufo-org. No hay dato de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) para la versión base.

## Capacidades

- Generación de texto conversacional multi-turno (mencionado en la card).
- Razonamiento por expertos enrutados MoE y decodificación especulativa opcional (MTP o DFlash2).
- Soporte de imágenes mediante el proyector multimodal `mmproj-BF16.gguf` (idéntico a los BF16 de Unsloth e ISTA).
- Modo "uncensored": el autor advierte explícitamente que puede responder a peticiones dañinas.
- Plantilla de chat y tokenizer heredados de ISTA.
- Ejecución en llama-server con soporte qwen4exp; se ha probado una generación corta en CPU que cargó ambos shards y produjo la palabra esperada.
- Tool calling, agentes, matemáticas o capacidades multilingües: no disponibles, no documentados en la información.

## Casos de uso

- Inferencia local privada de un Qwen4 MoE cuantizado a IQ3_S: la build permite correr una familia MoE de gran tamaño en una sola máquina con llama.cpp, cargando shard 1 con soporte qwen4exp y manteniendo el shard 2 junto a él.
- Experimentación con fusiones quirúrgicas de pesos: sirve como caso de estudio para investigadores que quieran medir el impacto de injertar deltas LoRA/ediciones en tensores densos de un MoE mientras el resto del modelo queda en cuantización agresiva.
- Pruebas de decodificación especulativa: la ficha proporciona un drafter DFlash2 alternativo y una cabeza MTP, útil para comparar aceptación de drafters en entornos llama.cpp.
- Aplicaciones multimodales locales: con `mmproj-BF16.gguf` y `--mmproj`, el modelo puede usarse en tareas sobre imágenes sin depender de servicios externos, siempre que las dependencias upstream lo permitan.
- Investigación en seguridad de alineación: al ser una edición "uncensored", puede emplearse en laboratorio para estudiar tasas de rechazo y respuestas a prompts dañinos, bajo supervisión.
- Ajuste fino de experimentos de bajo presupuesto: al estar en formato GGUF y tamaño repo de 35,4 GB, el coste de almacenamiento y transporte es manejable para pruebas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que no ha medido calidad, velocidad ni aceptación del drafter de esta combinación.

## Requisitos de hardware

- VRAM estimada: ratio desfavorable por el formato IQ3_S y las dos piezas Q8_0/IQ4_NL; con repo de 35,4 GB, una GPU de 32-48 GB es un punto de partida ajustado. El dato exacto no está publicado y el autor recomienda cargar ambos shards, lo que condiciona la memoria.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para inferencia cómoda; en consumer, RTX 4090 (24 GB) requiere reparto CPU/GPU moderado.
- MTP/DFlash2: consumes VRAM adicional; el drafter Q4_K_M y el proyector F16 están disponibles como variantes más ligeras.
- Despliegue: llama.cpp (build específico con qwen4exp) mediante `llama-server -m Qwen4-35B-A3B-DCF-GSQ-RCO-IQ3_S-00001-of-00002.gguf`; no hay confirmación de compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; solo consta una prueba corta en CPU que generó la palabra esperada y repitió la frase.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PurpleYoba Qwen4-35B-A3B-DCF-GSQ-RCO-IQ3_S | Nombre: 35B/A3B (sin verificar) | No disponible | Sin benchmarks | DealignAI v0.3 (other) | Hugging Face, 20 descargas |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | Nombre: 35B/A3B (sin verificar) | No disponible | No disponible | Upstream Qwen + ISTA | Hugging Face, público |
| PurpleYoba Qwen4-35B-A3B-Uncensored-Cyber-LoRA-UD-Q4_K_XL | Nombre: 35B/A3B (sin verificar) | No disponible | No disponible | DealignAI y upstream | Hugging Face, público |
| Unsloth Qwen4-35B-A3B-GGUF | Nombre: 35B/A3B (sin verificar) | No disponible | No disponible | Upstream Qwen | Hugging Face, público |

## Limitaciones y advertencias

- La build es "uncensored": el autor avisa de que puede responder a peticiones dañinas; no es apta para producción sin filtros adicionales.
- Licencia DealignAI Community Model License v0.3 prohíbe la inferencia alojada por terceros; el autor indica que la build es para uso privado.
- Los términos upstream (Qwen, ISTA-DASLab, Unsloth, Blackfrost AI, gufo-org) siguen aplicando y se recogen en `LICENSE.upstream`.
- Calidad no medida: sin benchmarks ni pruebas del drafter en un motor real.
- Requiere un build no estándar de llama.cpp con qwen4exp; la disponibilidad en otros runtimes no está confirmada.
- Repo de 35,4 GB, poco manejable en entornos con pocos recursos; los shards deben mantenerse juntos.
- La arquitectura MoE y la calibración GSQ-RCO proceden de pesos stock, por lo que la combinación con DCF puede introducir comportamiento inhomogéneo entre tensores densos y expertos.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-dcf-gsq-rco-iq3-s
- Modelo base GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- DCF (Uncensored-Cyber-LoRA-UD-Q4_K_XL): https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- DealignAI Qwen4-35B-A3B-UNCENSORED-GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Unsloth Qwen4-35B-A3B-GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter Blackfrost Cyber-Frost-35B-DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
