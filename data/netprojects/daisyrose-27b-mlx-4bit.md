# netprojects/DaisyRose-27B-MLX-4bit

## Resumen

DaisyRose-27B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo RadixArk/DaisyRose-27B, una variante de Qwen3.8-27B entrenada exclusivamente con aprendizaje por refuerzo (sin supervisión fina ni destilacion) sobre aproximadamente 1.200 tareas de agentes de horizonte largo. La conversión la publica el usuario netprojects para ejecutar el modelo en Apple Silicon mediante mlx-lm y mlx-vlm, conservando el codificador de vision y la capa de prediccion multi-token (MTP) propia del modelo base.

El modelo resuelve tareas de razonamiento, uso de herramientas y agentes autónomos con un modo de pensamiento activado por defecto, y mantiene el contexto de 256K del original. Es relevante porque permite ejecutar un modelo de 27B con visión y MTP en Macs con 32 GB de RAM unificada, con un tamaño de 16,3 GB y una fidelidad de 95,8% de coincidencia del siguiente token frente a bf16 y una divergencia KL de 0,0207.

El autor advierte en la model card que existe una versión más reciente, DaisyRose-27B-LayerFit-MLX-4bit, con un error KL un 34% menor a igual tamaño, pero esta build se mantiene publicada para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con codificador de vision y capa MTP (multi-token prediction); el tipo exacto de capa de atencion del base no se detalla en la informacion disponible |
| Parametros totales | Nominalmente 27B (segun el nombre del modelo); el desglose por componente no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 4-bit afino (affine), grupo 64, solo capas lineales; 4,70 bits por peso; la MTP tambien va en 4-bit |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout MLX (model-mtp.safetensors para la capa MTP) |

## Arquitectura y entrenamiento

DaisyRose-27B parte de Qwen3.8-27B y conserva su arquitectura, tokenizador y plantilla de chat, añadiendo un proceso de aprendizaje por refuerzo puro (sin SFT ni destilacion) sobre cerca de 1.200 tareas de agentes de horizonte largo. Mantiene la comprension de imagenes del base y su contexto de 256K tokens, y responde pensando por defecto, con plantilla de chat que acepta los parametros reasoning_effort (xhigh por defecto, medium y low) y enable_thinking=False.

La build MLX-4bit convierte a formato MLX con mlx-vlm las capas lineales del modelo base (revision 293a7a2) a 4 bits con cuantizacion affine y tamano de grupo 64, e incluye el codificador de vision y la capa MTP propia de DaisyRose. Esta capa MTP se usa como modelo borrador integrado en decodificacion especulativa cuando se pasa el mismo repositorio como draft model con draft kind mtp, y cada token propuesto se verifica con el modelo completo.

## Capacidades

- Generacion de texto con modo de razonamiento por defecto (pensamiento antes de responder, con esfuerzo configurable).
- Razonamiento matematico y de proposito general segun los benchmarks publicados del modelo base.
- Comprension de imagenes (pipeline image-text-to-text), con soporte de ejecucion mediante mlx-vlm.
- Uso de herramientas en formato XML de Qwen, que mlx-lm expone como tool_calls estilo OpenAI.
- Flujos de agentes y razonamiento de multiples pasos, orientado por el entrenamiento en tareas de horizonte largo.
- Generacion de codigo y tareas de ingenieria de software, reflejada en los resultados de Terminal Bench y SWE Bench del original.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Decodificacion acelerada con la capa MTP propia del modelo.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 256K tokens de contexto, lo que permite mantener historiales largos e instrucciones de negocio extensas en una sola ventana.
- Programacion asistida en local: el modelo soporta tool calling y tareas de codigo evaluadas en SWE Bench Pro v2 y DeepSWE, por lo que puede integrarse en programas de edicion de codigo y validacion en un Mac, sin depender de la nube.
- Agentes de automatizacion de terminal: el modelo destaca en Terminal Bench 4.1 (12,0 frente a 5,6 del base), lo que lo hace adecuado para agentes que planifican y ejecutan comandos en entornos controlados.
- Analisis de capturas y documentos visuales: con vision integrada, puede interpretar capturas de errores de terminal, diagramas o formularios y responder en lenguaje natural, sin necesidad de un modelo auxiliar.
- Asistentes de investigación y sintesis: el modo de pensamiento con nivel xhigh y el contexto largo permiten analizar documentos extensos de forma local, útil cuando no es posible enviar datos a servicios externos.
- Evaluacion rapida de pipelines de agentes: empaquetado en mlx-lm.server con API compatible con OpenAI, puede usarse como servidor de pruebas para validar prompts, plantillas de chat y tool calling antes de desplegar en produccion.

## Benchmarks y rendimiento

Resultados publicados por RadixArk para los pesos originales BF16/FP8 (no mediciones de esta cuantizacion MLX):

| Benchmark | DaisyRose-27B | Qwen3.8-27B |
|---|---|---|
| Terminal Bench 4.1 | 12,0 | 5,6 |
| Terminal Bench 2.1 | 75,5 | 73,0 |
| DeepSWE v1.1 | 46,2 | 42,2 |
| SWE Bench Pro v2 | 94,7 | 91,3 |
| HLE (solo texto) | 34,3 | 33,9 |
| IFBench | 82,4 | 79,5 |
| GPQA Diamond | 90,7 | 89,2 |

Metricas de esta build 4-bit medidas por el publicador:

| Metrica | Valor |
|---|---|
| Tamano | 16,3 GB |
| Bits por peso | 4,70 |
| Coincidencia del siguiente token vs bf16 | 95,8% |
| KL vs bf16 | 0,0207 |
| GSM8K (50 preguntas, sin pensamiento, greedy) | 45/50 |
| Memoria pico, prompt de 8K tokens | 17,1 GB |
| Mac recomendado | 32 GB o superior |
| Pruebas de tool call / codigo / pensamiento / vision | pass / 3/3 / 2/2 / pass |

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB o mas para esta build 4-bit, segun la tabla comparativa del autor; memoria pico medida de 17,1 GB con prompt de 8K tokens y contextos cortos, y mayor con contextos largos.
- GPU: disenado especificamente para Apple Silicon. No hay datos de ejecución en GPU NVIDIA o AMD.
- Puede ejecutarse en un Mac de 24 GB elevando el limite de memoria GPU (por ejemplo, sudo sysctl iogpu.wired_limit_mb=27000 en un Mac de 32 GB) y usando contextos cortos.
- Opciones de ejecucion: mlx-lm (version 0.32.2 o superior, servidor con API OpenAI), mlx-vlm (version 0.7.11 o superior, con soporte de imagen y decodificacion MTP), LM Studio. No compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponible; la decodificacion especulativa con MTP reduce la latencia pero no se publican cifras numericas.
- Otros tamanos del mismo autor: 6-bit (23,1 GB, 36 GB+ de RAM), 8-bit (29,9 GB, 48 GB+), 3-bit (13,8 GB, 24 GB+), 2.5-bit (11,8 GB, solo texto) y bf16 (55,6 GB, 96 GB+).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-MLX-4bit (esta build) | 27B (nominal) | 256K | KL 0,0207 vs bf16; 95,8% coincidencia | Apache-2.0 | disponible |
| DaisyRose-27B-LayerFit-MLX-4bit (recomendada por el autor) | 27B (nominal) | 256K | KL un 34% menor que esta build | Apache-2.0 | disponible |
| DaisyRose-27B-MLX-6bit | 27B (nominal) | 256K | KL 0,0014; 98,7% coincidencia; RAM 36 GB+ | Apache-2.0 | disponible |
| RadixArk/DaisyRose-27B (original BF16/FP8) | 27B (nominal) | 256K | Referencia; benchmarks de la tabla | Apache-2.0 | disponible |

## Limitaciones y advertencias

- Build sustituida por el propio autor: la model card recomienda DaisyRose-27B-LayerFit-MLX-4bit por su menor error KL; esta build solo se mantiene por compatibilidad.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 27B; el modo de pensamiento y el contexto largo no lo eliminan.
- La plantilla de chat exige etiquetas think para el modo de razonamiento, y mlx-vlm activa el pensamiento solo si se pasa la opcion --enable-thinking, de ahi la inconsistencia si no se configura.
- Con decodificacion especulativa MTP en modo greedy, el resultado coincide hasta que el modelo completo corrige un casi empate, por lo que respuestas largas pueden divergir ligeramente.
- Se desconoce la composicion del dataset de RL de 1.200 tareas y su cobertura linguistica; los sesgos no estan documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el modelo base y las condiciones del mismo.
- Contexto de 256K requiere mas memoria que la memoria pico de 17,1 GB medida con 8K tokens.
- Solo para Apple Silicon; no se dispone de equivalencia de rendimiento en plataformas CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-MLX-4bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build recomendada por el autor: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-4bit
- Otras builds: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit, https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit, https://huggingface.co/netprojects/DaisyRose-27B-MLX-3bit, https://huggingface.co/netprojects/DaisyRose-27B-MLX-2.5bit, https://huggingface.co/netprojects/DaisyRose-27B-MLX-bf16
