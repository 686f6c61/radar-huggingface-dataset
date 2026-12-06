# TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ4-mtp

## Resumen

Ternary-Bonsai-2-27B-MLX-oQ4-mtp es una cuantización mixta de precisión (oQ4, 4,70 bits por peso) del modelo Ternary-Bonsai-2-27B de prism-ml, un VLM de 27,78 mil millones de parámetros cuya torre de lenguaje ha sido ternarizada (pesos restringidos a tres valores). La publica el usuario TokenAI-zer, sin afiliación con Prism ML, pipenetwork ni Alibaba Cloud, y está pensada exclusivamente para Apple Silicon mediante la librería MLX.

El interés de esta build concreta es doble. Por un lado, usa cuantización estándar de MLX (no los kernels propietarios del GGUF original), de modo que funciona en oMLX y en `mlx-vlm` sin modificaciones, conservando la torre de visión en BF16 (333 tensores intactos). Por otro, incorpora una cabeza MTP (multi-token prediction) de 15 tensores y 0,42 B de parámetros injertada desde Qwen/Qwen3.8-27B, lo que habilita decodificación especulativa autoinducida en oMLX.

El resultado es un modelo multimodal imagen-texto de licencia Apache-2.0 que cabe en unos 15,85 GiB de memoria unificada y acelera la generación entre un 1,2× y un 1,8× respecto a la misma build sin MTP. Es relevante para quienes despliegan modelos grandes en Macs con memoria unificada abundante y quieren visión más especulación sin salir del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención con torre de visión y cabeza MTP; backbone ternarizado (base Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4 mixta, 4,70 bits por peso; variantes oQ2 (3,00 bpw), oQ3 (3,70 bpw), oQ6 (6,70 bpw) y oQ8 (8,50 bpw) del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (no GGUF; incompatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un VLM de 27 B con atención híbrida, según la descripción del linaje Qwen3.8-27B. Prism ML ternarizó los pesos del lenguaje a 1,72 bpw aplicando una rotación de Hadamard por bloques en línea dentro de sus propios kernels. Esta build no conserva ese esquema: re-cuantiza con el cuantizador afín estándar de MLX en precisión mixta, manteniendo la torre de visión en BF16 y añadiendo la cabeza MTP de Qwen3.8-27B sin modificar.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor solo documenta el proceso de cuantización y el injerto de la cabeza MTP. La innovación técnica destacable es la combinación de ternarización con cuantización afín de 4 niveles: como la rejilla se construye desde el mínimo y el máximo del grupo, el valor cero (el más frecuente en un tensor ternario) no es representable exactamente, y por eso aumentar los bits reduce el error de forma monótona. La cabeza MTP permite decodificación especulativa con aceptación medida entre el 44,5 % y el 67,4 % de los borradores.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text, torre de visión en BF16).
- Decodificación especulativa autoinducida mediante la cabeza MTP injertada, con ganancias de 1,2× a 1,8× en tokens por segundo.
- Conversación con plantilla de chat aplicada mediante `apply_chat_template` de `mlx-vlm`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en Mac con memoria unificada: con 15,85 GiB en disco y un requisito similar de memoria libre, cabe en equipos Apple Silicon de 32 GB o más y permite ejecutar un VLM de 27 B sin GPU dedicada.
- Asistente multimodal de escritorio: descripción de capturas, extracción de datos de imágenes y preguntas sobre documentos escaneados, aprovechando la torre de visión conservada en BF16.
- Prototipado de aplicaciones de visión con MLX: al funcionar con `mlx-vlm` estándar (≥ 0.7), se integra en scripts Python sin necesidad de runtimes propietarios.
- Servicio HTTP local con oMLX: `omlx serve` expone el modelo en el puerto 8000 con decodificación especulativa activada mediante `mtp_enabled`, útil para demos y entornos de desarrollo sin conexión.
- Evaluación de cuantización ternaria: sirve como referencia práctica para medir cuánta fidelidad se recupera al pasar de 3,00 a 8,50 bpw sobre un modelo ternario, con métricas de divergencia KL publicadas.
- Generación de texto interactiva de baja latencia en Mac: para tareas de redacción o resumen donde el rendimiento de 15,9-23,9 tok/s con MTP es suficiente y se prefiere no depender de la nube.
- Investigación sobre cabezas MTP injertadas: caso de estudio reproducible de cómo una cabeza entrenada con estados ocultos en precisión completa se comporta al leer estados ternarizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la conversión BF16 del modelo, sobre cinco prompts y logits del último token en modo greedy:

| Build | bpw | Tamano en disco | KL(bf16‖q) | Error rel. max. | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| oQ2 | 3,00 | 10,83 GiB (11,63 GB) | 0,37658 | 0,2472 | 4/5 | 16/25 |
| oQ3 | 3,70 | 12,91 GiB (13,86 GB) | 0,03478 | 0,1077 | 5/5 | 21/25 |
| oQ4 | 4,70 | 15,85 GiB (17,02 GB) | 0,01476 | 0,0519 | 5/5 | 23/25 |
| oQ6 | 6,70 | 22,09 GiB (23,72 GB) | 0,00074 | 0,0164 | 5/5 | 24/25 |
| oQ8 | 8,50 | 27,94 GiB (30,00 GB) | 0,00008 | 0,0083 | 5/5 | 25/25 |

Rendimiento de la decodificación especulativa con la cabeza MTP (medido en oQ6 sobre oMLX):

| Tokens generados | Borradores aceptados | Tokens/ciclo |
|---|---|---|
| 57 | 31/46 (67,4 %) | 2,38 |
| 175 | 57/128 (44,5 %) | 1,51 |
| 470 | 178/364 (48,9 %) | 1,62 |

Velocidad extremo a extremo en la misma máquina: 13,1-13,4 tok/s sin MTP y 15,9-23,9 tok/s con MTP, hasta 1,8× en la ejecución más larga. Como referencia, la cabeza MTP nativa de esta familia acepta alrededor del 74 % en el mismo equipo.

## Requisitos de hardware

- VRAM/memoria unificada: unos 15,85 GiB libres para prompt corto en la build oQ4; más para contextos largos. Las variantes oQ2, oQ3, oQ6 y oQ8 requieren 10,83, 12,91, 22,09 y 27,94 GiB respectivamente.
- GPU: exclusivamente Apple Silicon (construido y probado en un M5 Max de 128 GB); no se indica soporte para A100, H100 ni RTX 4090, ya que el formato es MLX safetensors.
- Consumer GPU: no aplica en el sentido habitual; cabe en Macs con memoria unificada suficiente (32 GB o más para oQ4, 64 GB o más para oQ8).
- Despliegue: oMLX ≥ 0,6,4 para decodificación especulativa con MTP; `mlx-vlm` ≥ 0,7 para inferencia simple. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 13,1-13,4 tok/s sin MTP y 15,9-23,9 tok/s con MTP en oQ6 sobre M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-MLX-oQ4-mtp (esta ficha) | 27,78 B | no disponible | oQ4, 4,70 bpw | Apache-2.0 | MLX safetensors, Apple Silicon |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27 B (aprox.) | no disponible | ternaria 1,72 bpw | no disponible | GGUF con kernels propios; sin visión ni MTP |
| Qwen/Qwen3.8-27B | 27 B (aprox.) | no disponible | BF16 original | Apache-2.0 | Pesos completos; origen de la cabeza MTP |
| Variantes oQ2/oQ3/oQ6/oQ8 del mismo autor | 27,78 B | no disponible | 3,00-8,50 bpw | Apache-2.0 | MLX safetensors, Apple Silicon |

## Limitaciones y advertencias

- El formato es MLX safetensors: no carga en llama.cpp, Ollama ni LM Studio, lo que restringe el despliegue a Apple Silicon.
- Solo se ha probado en un M5 Max de 128 GB con macOS 15 o superior; el comportamiento en otros chips no está documentado.
- La cabeza MTP injertada acepta menos borradores que una nativa (44,5-67,4 % frente a ~74 %), porque fue entrenada con estados ocultos en precisión completa y ahora lee estados ternarizados.
- La referencia de las métricas de fidelidad es la conversión BF16, no el GGUF original; cualquier error en esa conversión se heredaría en todas las builds y no aparecería en la tabla.
- oQ2 cambia una predicción top-1 en la muestra de cinco prompts; no debe tratarse como una opción sin coste de calidad.
- Sin la opción `mtp_enabled` en oMLX, la cabeza se carga pero la ruta especulativa no se ejecuta, con el coste de memoria añadido.
- No hay datos publicados sobre sesgos, tasa de alucinación, idiomas soportados, longitud de contexto ni soporte de tool calling.
- El autor no está afiliado a Prism ML, pipenetwork ni Alibaba Cloud; la licencia Apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones del linaje ternario original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ4-mtp
- Variante oQ2: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ2-mtp
- Variante oQ3: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ3-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ6-mtp
- Variante oQ8: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ8-mtp
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
