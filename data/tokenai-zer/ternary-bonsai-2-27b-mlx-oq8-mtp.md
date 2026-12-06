# TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ8-mtp

## Resumen

Ternary-Bonsai-2-27B-MLX-oQ8-mtp es una cuantizacion de precision mixta en formato MLX (oQ8, 8,50 bits por peso) del modelo ternario prism-ml/Ternary-Bonsai-2-27B, un VLM de 27,78 mil millones de parametros derivado de Qwen/Qwen3.8-27B mediante ternarizacion a 1,72 bpw. La publica el usuario TokenAI-zer, sin afiliacion con Prism ML, pipenetwork ni Alibaba Cloud, y se distribuye bajo licencia Apache-2.0.

El interes de esta build concreta esta en que sustituye los kernels propietarios del release oficial de MLX por cuantizacion estandar de MLX, de modo que funciona en oMLX y mlx-vlm sin modificaciones, y ademas conserva dos componentes que el release oficial descarta: la torre de vision (333 tensores en BF16) y una cabeza MTP (15 tensores, 0,42 B parametros) injertada desde Qwen/Qwen3.8-27B para habilitar decodificacion especulativa autoinducida.

Con 27,94 GiB en disco y una divergencia KL de 0,00008 frente a la conversion bf16 de referencia, es la variante de mayor fidelidad de la familia (top-1 5/5, top-5 25/25 en la muestra de evaluacion). Esta pensada para Apple Silicon con macOS 15 o superior; en las pruebas del autor, la cabeza MTP eleva el throughput de 13,1 a 23,9 tok/s en el mejor caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion hibrida y torre de vision (base Qwen3.8-27B), backbone ternario; cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8 de precision mixta, 8,50 bits por peso; variantes hermanas oQ2 (3,00 bpw), oQ3 (3,70 bpw), oQ4 (4,70 bpw) y oQ6 (6,70 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (no GGUF; no carga en llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo base es una ternarizacion de Qwen/Qwen3.8-27B, un VLM de 27B con atencion hibrida, llevada a cabo por Prism ML a 1,72 bpw con una rotacion de Hadamard por bloques aplicada en linea por sus propios kernels. Cada peso del lenguaje toma uno de tres valores. Sobre esa base, esta build aplica cuantizacion afin de grupo con la libreria estandar de MLX en lugar de los kernels personalizados, lo que permite ejecutarla en runtimes sin parchear.

La innovacion principal es doble. Por un lado, la torre de vision se mantiene intacta en BF16 (333 tensores), preservando la capacidad image-text-to-text que el release oficial de MLX pierde. Por otro, se injertan 15 tensores `mtp.*` (0,42 B parametros) procedentes de Qwen/Qwen3.8-27B sin modificar, lo que habilita decodificacion especulativa autoinducida en oMLX 0.6.4 o superior. El autor documenta que la cabeza fue entrenada contra estados ocultos en precision completa y ahora lee estados ternarizados, de ahi que su tasa de aceptacion (44,5-67,4%) quede por debajo del ~74% de una cabeza MTP nativa. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y respuesta texto-a-partir-de-imagen (pipeline image-text-to-text), gracias a la torre de vision conservada en BF16.
- Decodificacion especulativa autoinducida mediante la cabeza MTP injertada, con aceleracion de hasta 1,8x en las mediciones del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la model card no menciona etiquetas think para esta build.
- Entrada multimodal imagen-texto mediante `mlx-vlm` y `apply_chat_template` con `num_images`.

## Casos de uso

- Inferencia local de VLM en Apple Silicon: un desarrollador con un Mac de memoria unificada alta puede servir el modelo con oMLX y obtener respuestas sobre imagenes sin depender de la nube, ya que la torre de vision se conserva intacta en BF16.
- Aceleracion de prototipos conversacionales: activando `mtp_enabled` en oMLX se obtiene decodificacion especulativa sin modelo draft separado, lo que reduce la latencia percibida en chat interactivo (hasta 23,9 tok/s frente a 13,1 tok/s en las pruebas del autor).
- Evaluacion de cuantizacion ternaria: investigadores que estudian el impacto de la precision pueden comparar las cinco variantes oQ2-oQ8 con las metricas de divergencia KL, error relativo maximo y solapamiento top-5 ya publicadas, sin reejecutar la calibracion.
- Procesamiento de documentos con imagen en local: al mantener la vision, el modelo puede describir graficos, capturas o diagramas en flujos donde los datos no pueden salir del dispositivo.
- Banco de pruebas de decodificacion especulativa: la combinacion backbone ternario mas cabeza MTP de precision completa es un caso de estudio util para medir la degradacion de aceptacion de drafts cuando el modelo draft y el target no comparten distribucion de estados ocultos.
- Despliegue en estaciones de trabajo macOS para tareas de asistencia textual y multimodal de baja concurrencia, donde el requisito de ~27,94 GiB de memoria unificada libre es asumible.
- Referencia de fidelidad para pipelines de cuantizacion: el build oQ8 sirve como punto de comparacion casi indistinguible del bf16 (KL 0,00008) para validar otras tecnicas de compresion sobre modelos ternarios.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si documenta metricas de fidelidad de cuantizacion frente a la conversion bf16, sobre cinco prompts y logits del ultimo token en modo greedy:

| Build | bpw | Tamano en disco | KL(bf16‖q) | Error rel. max. | Top-1 | Top-5 |
|---|---|---|---|---|---|---|
| oQ2 | 3,00 | 10,83 GiB (11,63 GB) | 0,37658 | 0,2472 | 4/5 | 16/25 |
| oQ3 | 3,70 | 12,91 GiB (13,86 GB) | 0,03478 | 0,1077 | 5/5 | 21/25 |
| oQ4 | 4,70 | 15,85 GiB (17,02 GB) | 0,01476 | 0,0519 | 5/5 | 23/25 |
| oQ6 | 6,70 | 22,09 GiB (23,72 GB) | 0,00074 | 0,0164 | 5/5 | 24/25 |
| oQ8 | 8,50 | 27,94 GiB (30,00 GB) | 0,00008 | 0,0083 | 5/5 | 25/25 |

Rendimiento de la cabeza MTP (build oQ6, oMLX):

| Tokens generados | Drafts aceptados | Tokens/ciclo |
|---|---|---|
| 57 | 31/46 (67,4%) | 2,38 |
| 175 | 57/128 (44,5%) | 1,51 |
| 470 | 178/364 (48,9%) | 1,62 |

Throughput extremo a extremo en la misma maquina: 13,1-13,4 tok/s sin MTP frente a 15,9-23,9 tok/s con MTP, aproximadamente 1,8x en el mejor caso.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 27,94 GiB libres para prompt corto; mas para contexto largo.
- Plataforma: exclusivamente Apple Silicon con macOS 15 o superior; construido y probado en un M5 Max de 128 GB.
- GPU consumer: no aplica a GPU discretas NVIDIA o AMD; requiere memoria unificada de Apple. En un Mac con 32 GB unificados no cabe con holgura; se necesita un equipo de 64 GB o superior, y 128 GB para contexto largo comodo.
- Runtime: oMLX 0.6.4 o superior para decodificacion especulativa; `mlx-vlm` 0.7 o superior para inferencia simple.
- Incompatibilidades: no carga en llama.cpp, Ollama ni LM Studio por ser safetensors MLX y no GGUF.
- Latencia y throughput: 13,1-13,4 tok/s sin MTP y 15,9-23,9 tok/s con MTP en M5 Max de 128 GB, segun el autor.
- Alternativas de menor huella: oQ2 (10,83 GiB), oQ3 (12,91 GiB) y oQ4 (15,85 GiB), con perdida de fidelidad creciente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Vision | MTP | Licencia | Notas |
|---|---|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-MLX-oQ8-mtp (este) | 27,78 B | no disponible | oQ8 8,50 bpw, MLX safetensors | Si (BF16) | Si (injertada) | Apache-2.0 | Requiere Apple Silicon; ~30 GB en disco |
| prism-ml/Ternary-Bonsai-2-27B-gguf (base) | 27,78 B | no disponible | Ternario 1,72 bpw, GGUF | No en release MLX oficial | No en release MLX oficial | Apache-2.0 | Kernels propietarios; runtime propio |
| Qwen/Qwen3.8-27B (origen) | ~27 B | no disponible | BF16 | Si | Si (nativa, ~74% aceptacion) | Apache-2.0 | Precision completa; mayor huella de memoria |
| Variantes oQ2/oQ3/oQ4/oQ6 de la misma familia | 27,78 B | no disponible | 3,00-6,70 bpw, MLX safetensors | Si | Si | Apache-2.0 | Compromiso tamano-fidelidad; oQ2 pierde top-1 en 1 de 5 prompts |

## Limitaciones y advertencias

- La medicion de fidelidad usa como referencia la conversion bf16, no el GGUF original; un error en esa conversion se heredaria en todas las variantes sin aparecer en la tabla.
- La cabeza MTP injertada rinde por debajo de una nativa (~44,5-67,4% de aceptacion frente a ~74%) porque fue entrenada contra estados ocultos en precision completa y ahora lee estados ternarizados.
- El modelo base es ternario: la cuantizacion afin no representa el valor cero, el mas frecuente en un tensor ternario, lo que explica la perdida medible en builds de pocos bits.
- Dependencia estricta de Apple Silicon y macOS 15 o superior; no hay soporte para CUDA, ROCm ni despliegue en servidores x86.
- Formato safetensors MLX: incompatible con llama.cpp, Ollama y LM Studio; no hay GGUF de esta build.
- Sin datos publicados sobre sesgos, tasa de alucinacion, cobertura idiomatica ni evaluaciones de seguridad.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Prism ML, pipenetwork ni Alibaba Cloud; conviene verificar la procedencia de los pesos base antes de un despliegue en produccion.
- Requiere habilitar `mtp_enabled` en oMLX; sin ello la cabeza se carga pero no se usa y solo consume memoria adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ8-mtp
- Variante oQ2: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ2-mtp
- Variante oQ3: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ3-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ4-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Ternary-Bonsai-2-27B-MLX-oQ6-mtp
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo origen de la cabeza MTP: https://huggingface.co/Qwen/Qwen3.8-27B
