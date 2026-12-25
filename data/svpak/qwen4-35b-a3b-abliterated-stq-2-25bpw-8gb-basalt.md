# svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante "abliterated" (sin mecanismos de rechazo), preparado por el usuario svpak para el motor de inferencia Basalt. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite una inferencia muy eficiente en VRAM limitada.

La cuantización STQ-Trellis PAIR1 a 2,25 bits por peso (bpw) reduce el tamaño de los expertos enrutados a 8,58 GiB, manteniendo el resto de componentes (tronco de atención, tabla PLE de n-gramas, MTP, DFlash 2 y visión) en el formato NVFP4 original. El objetivo principal es ejecutar el modelo de forma simultánea con ComfyUI en una GPU Blackwell de 16 GB, reservando unos 8,4 GB para generación de imagen/vídeo.

Su relevancia radica en combinar tres factores poco habituales: un modelo MoE de 35B en formato sin censura, una cuantización extremadamente agresiva (2,25 bpw) con pérdida de calidad controlada (KLD de 0,310), y un rendimiento medido de 220-232 tok/s en solitario sobre una RTX 5080, muy superior a alternativas GGUF IQ3_XXS del mismo tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con tabla PLE de n-gramas, cabeza especulativa MTP y DFlash 2 |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | ~3B |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | STQ-Trellis PAIR1 a 2,25 bpw para expertos enrutados; NVFP4 para el resto (atención, PLE, MTP, DFlash 2, visión) |
| Idiomas soportados | Inglés (en), ruso (ru), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (motor Basalt ≥ 0.7.3); fichero de 23,75 GiB, SHA256 `36d469dce8369f365af56e94124ca03b262628100f789571bffb0797894c57b2` |

## Arquitectura y entrenamiento

El modelo base es `orcarouter/Qwen4-35B-A3B-abliterated`, una versión con los mecanismos de rechazo eliminados (abliterated) de Qwen4-35B-A3B. La arquitectura es un transformer MoE con 35B parámetros totales y ~3B activos, equipado con una tabla PLE (n-gram) para predicción de tokens y una cabeza especulativa MTP (Multi-Token Prediction) que acelera la decodificación. El pack también incluye soporte de visión y DFlash 2, aunque la visión no fue habilitada ni probada en la configuración de referencia.

La cuantización se aplicó únicamente a los expertos enrutados mediante STQ-Trellis PAIR1 a 2,25 bpw, reduciendo su tamaño a 8,58 GiB. El resto de componentes mantiene el formato NVFP4 sin modificar. No se dispone de información sobre los datos de entrenamiento originales, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La "abliteración" es una modificación post-entrenamiento que elimina la dirección de rechazo en el espacio de activaciones.

## Capacidades

- Generación de texto en inglés, ruso y otros idiomas (multilingüe).
- Razonamiento multi-paso con modo de "thinking" configurable mediante `--reasoning-effort` (niveles low, high, xhigh) y sobrescritura por petición con `reasoning_effort`.
- Generación de código, con rendimiento medido de 179 tok/s en tareas de código (empaquetado con Basalt sobre RTX 5080).
- Tool calling / function calling a través de API compatible con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Capacidades de visión incluidas en el pack, activables con `--vision dynamic` (no probadas en la configuración de referencia por requerir VRAM adicional).
- Comportamiento sin censura: el modelo no emite rechazos ante las mismas peticiones que sí rechazan las variantes estándar de Qwen4.
- Decodificación especulativa mediante cabeza MTP, con mejor rendimiento y ~0,5 GB menos de VRAM que DFlash 2 en las pruebas del autor.
- Caché KV en NVFP4 (4 bits): un contexto de 128K consume ~1 GB en lugar de ~1,5-3 GB.
- Streaming de la tabla PLE desde disco NVMe con `--ple-io direct`, usando 0 GB de RAM y VRAM para dicha tabla.

## Casos de uso

- Generación de texto sin filtros de contenido: el modelo está entrenado/ajustado para eliminar rechazos, lo que lo hace adecuado para aplicaciones donde los guardarraíles del modelo original resultan demasiado restrictivos, como investigación en seguridad de IA, redacción creativa de ficción adulta o generación de contenido para fines de red teaming.
- Coejecución con ComfyUI en una sola GPU: reservando ~8,4 GB de los 16 GB de una RTX 5080, el modelo convive con pipelines de generación de imagen o vídeo sin necesidad de descargar y recargar el LLM en cada render. En las pruebas, mantiene 139 tok/s de media mientras ComfyUI renderiza un vídeo.
- Asistente de código en entornos con VRAM limitada: con 179 tok/s en tareas de código y soporte de tool calling, puede integrarse en un IDE o pipeline local sobre una GPU de 16 GB de gama consumidor.
- Atención al cliente y conversaciones multi-turno: la ventana de 131.072 tokens y la caché KV cuantizada a 4 bits permiten mantener conversaciones extensas con ~1 GB de VRAM dedicada a la caché, reduciendo costes de memoria en despliegues de un solo usuario.
- Razonamiento agéntico de múltiples pasos: el modo `thinking` configurable y la API compatible con OpenAI y Anthropic facilitan la integración en frameworks de agentes (LangChain, etc.) sin adaptadores adicionales.
- Motor de generación de texto para escritura creativa y narrativa: el rendimiento de 222 tok/s en tareas de historia (frente a 188 tok/s del pack alternativo STQ-2.500bpw) lo hace adecuado para escritura interactiva donde la latencia importa.
- Despliegue en entornos con RAM limitada (32 GB): combinado con `--ple-io direct` y `--max-running 1`, el pico de RAM en solitario es de ~17 GB, y de ~27 GB + swap junto a ComfyUI, lo que encaja en estaciones de trabajo modestas.

## Benchmarks y rendimiento

El autor proporciona mediciones de rendimiento (tok/s, VRAM, RAM) en una RTX 5080 de 16 GB, 30 GB de RAM, Linux, con un tope de VRAM de ~7,5 GB (configuración "8 GB cap").

### LLM en solitario, tope de 8 GB

| Modelo / motor | ¿Censurado? | tok/s | VRAM | RAM |
|---|---|---:|---:|---:|
| **Este pack** (orcarouter abliterated, STQ 2.25 bpw, Basalt) | no | 220–232 | 7,4–7,8 GB | 16,6 GB |
| florian862-art Qwen4 STQ-2.5bpw-8GB (stock), Basalt | sí | 171 | 7,4 GB | 12,6 GB |
| Qwen4 stock UD-IQ3_XXS (GGUF), PolyStrata | sí | 114–118 | 7,5 GB | 16,2 GB |
| Qwen4 Unbound (nokeepai) RCO-IQ3_XXS (GGUF), PolyStrata | no | 116 | 7,5 GB | — |
| Inkling 2 Mini Heretic IQ3_S (GGUF), PolyStrata | no | 118 | ~7,5 GB | 14,9 GB |
| Inkling 2 Mini Uncensored NVFP4 (ykarout), Basalt | no | 75 | ~7,5 GB | 24,4 GB |

### LLM mientras ComfyUI renderiza un vídeo

| Modelo / motor (tope 8 GB) | tok/s del LLM durante render | Tiempo del clip | RAM + swap pico |
|---|---:|---:|---:|
| **Este pack**, Basalt | 139 avg (75–252) | 824 s | 27,3 GB + 19,8 GB |
| florian STQ-2.5bpw (stock), Basalt | 87 avg | 771 s | 20,4 GB + 18,9 GB |
| Qwen4 Unbound IQ3_XXS, PolyStrata | 82 avg | 587 s | 26,3 GB + 17,5 GB |
| Qwen4 stock UD-IQ3_XXS, PolyStrata | 76–82 | 709 s | 26,5 GB + 18,4 GB |
| Inkling 2 Mini Heretic IQ3_S, PolyStrata | 48–54 | 693 s | 24,3 GB + 8 GB |

El autor indica además que el pack alternativo `Qwen4-35B-A3B-Uncensored-STQ-2.500bpw-8GB` tiene un KLD de 0,173 frente a 0,310 de este pack, con el mismo pico de VRAM y sin rechazos en los mismos prompts, pero es más lento cuando la RAM escasea (188 frente a 222 tok/s en historia; 89 frente a 179 en código).

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell obligatoria (RTX 50xx, sm_120). Basalt no funciona en RTX 30/40. Probado en RTX 5080 de 16 GB.
- VRAM estimada en inferencia: ~7,4–7,8 GB con tope de 8 GB (`--vram-reserve-mib 8400`). En una GPU real de 8 GB, el autor recomienda usar un valor pequeño (p. ej. `700`) para el reserve.
- RAM: 32 GB recomendados. En solitario: ~17 GB pico. Junto con ComfyUI: ~27 GB + swap (añadir 16 GB de swap en SSD).
- Disco: NVMe recomendado. Con `--ple-io direct`, la tabla PLE de 10,7 GiB se lee desde disco en lugar de RAM.
- Motor de despliegue: Basalt ≥ 0.7.3 (las versiones anteriores no leen `experts v8` / STQ PAIR1). La API es compatible con OpenAI y Anthropic.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato `.basalt`; requiere el motor Basalt.
- Latencia y throughput medidos: 220–232 tok/s en solitario (respuestas de 600 tokens en caliente), 139 tok/s de media durante render de vídeo con ComfyUI.
- Visión: incluida en el pack pero no probada en la configuración de referencia; requiere `--vision dynamic` y VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tok/s, 8 GB cap) | Licencia | ¿Censurado? | Motor |
|---|---|---|---|---:|---|---|
| **Este pack** (STQ 2,25 bpw) | 35B MoE / ~3B activos | 128K | 220–232 | Apache 2.0 | no | Basalt |
| florian862-art Qwen4 STQ-2.5bpw | 35B MoE / ~3B activos | 128K (no verificado) | 171 | Apache 2.0 | sí | Basalt |
| Qwen4 stock UD-IQ3_XXS (GGUF) | 35B MoE / ~3B activos | no disponible | 114–118 | Apache 2.0 | sí | PolyStrata |
| Qwen4 Unbound RCO-IQ3_XXS (GGUF) | 35B MoE / ~3B activos | no disponible | 116 | no disponible | no | PolyStrata |
| Inkling 2 Mini Heretic IQ3_S | no disponible | no disponible | 118 | no disponible | no | PolyStrata |

## Limitaciones y advertencias

- Solo funciona en GPU NVIDIA Blackwell (RTX 50xx). No es compatible con RTX 30/40 ni con GPUs AMD o Apple Silicon.
- Requiere el motor Basalt ≥ 0.7.3; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- La cuantización a 2,25 bpw introduce pérdida de calidad medible: KLD de 0,310 frente a 0,173 del pack STQ-2.500bpw del mismo autor. Puede degradar tareas de razonamiento complejo o generación de código de alta precisión.
- La "abliteración" elimina los mecanismos de rechazo, lo que implica riesgos de seguridad y responsabilidad legal en aplicaciones de producción. No es adecuado para despliegues públicos sin filtros externos.
- El modelo está entrenado principalmente en inglés; el soporte de ruso y otros idiomas está declarado pero no se han publicado evaluaciones cuantitativas.
- La visión está incluida pero no fue probada en la configuración de referencia; su activación requiere VRAM adicional que puede no estar disponible junto con ComfyUI.
- El uso conjunto con ComfyUI requiere ~27 GB de RAM + swap; en sistemas con 30 GB de RAM, el autor advierte de que la RAM es el cuello de botella.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" del modelo puede entrar en conflicto con políticas de contenido de plataformas y con legislación local sobre contenido generado.
- El pack se creó a partir de piezas existentes (modelo abliterated de orcarouter + cuantización STQ), no de un entrenamiento propio; la calidad depende del modelo base subyacente.
- Existe un pack más preciso del mismo autor (STQ-2.500bpw, KLD 0,173) que conviene evaluar antes de elegir este.

## Enlaces

- Hugging Face: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Pack alternativo más preciso: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Packs STQ de florian862-art para Qwen4: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Perfil del autor: https://huggingface.co/svpak
