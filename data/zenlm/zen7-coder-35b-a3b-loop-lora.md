# zenlm/zen7-coder-35b-a3b-loop-lora

## Resumen

Zen7-Coder-35B-A3B es un adaptador LoRA para generacion de codigo orientado a agentes, desarrollado por Hanzo AI y Zoo Labs Foundation sobre el modelo base Qwen/Qwen4-35B-A3B. El adaptador tiene rango 16, escala 16.0 y 5.014 millones de parametros entrenables (aproximadamente 19 MB), y se combina con un esquema de profundidad recurrente ("looped transformer") que aplica tres pasadas sobre las capas 12 a 27 del modelo base, produciendo 72 capas virtuales efectivas.

El modelo resuelve el problema de especializar un MoE grande en tareas de programacion agentica (Rust, TypeScript, Go, Python y flujos MCP) sin reentrenar los pesos completos, manteniendo compatibilidad con el modelo base en BF16, en cuantizacion de 3 bits y en una variante ternaria. Su relevancia radica en que demuestra un flujo de ajuste eficiente en parametros sobre Apple Silicon con MLX, con un adaptador de menos de 20 MB que se puede intercambiar en caliente.

La arquitectura subyacente es qwen4_moe: 40 capas fisicas, 256 expertos MoE enrutados y una mezcla de atencion lineal Gated DeltaNet con atencion completa. El entrenamiento se realizo en 180 iteraciones con una longitud maxima de secuencia de 384 tokens, lo que limita el contexto efectivo observado en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen4-35B-A3B (qwen4_moe, 40 capas fisicas, 256 expertos MoE enrutados, Gated DeltaNet hibrido con atencion completa, PLE) con profundidad recurrente L12..27, T=3 (72 capas virtuales) |
| Parametros totales | 35B en el modelo base (no disponible el desglose exacto); adaptador LoRA de 5.014M parametros entrenables |
| Parametros activos | No disponible (el modelo base es MoE con 256 expertos enrutados, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso max_seq_length=384 |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base se distribuye en 3 bits (mlx-community/Qwen4-35B-A3B-3bit-text), BF16 y variante ternaria (1.58-bit AbsMean) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (metadatos upstream loop_adapter_mlx.json bajo MIT) |
| Formato de pesos | adapters.safetensors (MLX LoRA), adapter_config.json (mlx_lm.lora), loop_adapter_mlx.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 40 capas fisicas y 256 expertos enrutados que combina atencion lineal Gated DeltaNet con atencion completa. El LoRA tiene rango 16, escala 16.0 y 24 capas objetivo, y afecta a las proyecciones self_attn.{q,k,v,o}_proj y mlp.shared_expert.{gate,up,down}_proj. Los expertos MoE dispersos y las capas GDN permanecen congelados, de modo que solo el 0.009% de los parametros se entrena. Sobre las capas 12 a 27 se aplica un bucle recurrente con tres pasadas (core_start=12, core_end=28, num_passes=3, mixer_layers=[15, 19, 23, 27]) y Open-Channel v4 con delta_rms_match=true, lo que da 72 capas virtuales efectivas.

El entrenamiento se realizo en Apple M1 Max con MLX: 180 iteraciones sobre un dataset agentico de Rust, TypeScript, Go, Python y MCP, con AdamW, decaimiento coseno de 1e-4 a 1e-5, warmup de 15 pasos, max_seq_length=384, seed=43, grad_checkpoint=true y mask_prompt=true. La perdida de validacion paso de 4.286 a 1.245/1.267 (reduccion de 3.04 nats en el mejor punto y 3.02 nats al final). El adaptador es intercambiable en caliente entre Qwen4-35B-A3B-3bit-text, Qwen4-35B-A3B en BF16 y Zen7-35B-A3B-Ternary-Base, ya que las formas de las proyecciones densas self_attn y shared_expert son identicas.

## Capacidades

- Generacion de codigo en Rust, TypeScript, Go y Python, con ejemplos publicados de funciones Rust concisas (empaquetado de trits en un byte).
- Razonamiento agentico y flujos multi-paso orientados a tareas de programacion y MCP.
- Identidad de modelo declarada en respuestas sin system prompt (se identifica como Zen7-Coder-35B-A3B, creado por Hanzo AI y Zoo Labs Foundation).
- Capacidad de operar con profundidad recurrente configurable (T=3 por defecto, 72 capas virtuales).
- Compatibilidad con cuantizacion de 3 bits y variantes ternarias del modelo base.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de codigo Rust en local sobre Apple Silicon: el adaptador se ejecuta con MLX sobre el modelo base cuantizado a 3 bits, con un consumo de 24.69-24.71 GB de RAM unificada y 16.3 tok/s en generacion de codigo Rust, lo que permite asistencia de codigo sin GPU dedicada.
- Asistencia de programacion en flujos MCP: el adaptador fue entrenado especificamente con datos de MCP y lenguajes Rust, TypeScript, Go y Python, por lo que encaja en pipelines de herramientas conectadas a servidores MCP.
- Experimentacion con arquitecturas looped transformer: al aplicar tres pasadas sobre las capas 12 a 27, sirve para investigar el efecto de la profundidad recurrente en tareas de codigo sin reentrenar el modelo base.
- Prototipado de agentes de codigo en entornos con memoria limitada: el adaptador de 19 MB se puede intercambiar en caliente entre variantes del modelo base (3 bits, BF16, ternaria) sin descargar pesos adicionales.
- Evaluacion de cuantizacion ternaria en produccion: combinado con Zen7-35B-A3B-Ternary-Base, permite medir el impacto de la compresion 1.58-bit en tareas de generacion de codigo.
- Formacion y demostraciones tecnicas: el flujo de entrenamiento reproducible (180 iteraciones, seed=43, configuracion documentada) sirve como referencia para ajustar LoRA sobre MoE en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos empiricos publicados son de entrenamiento e inferencia en Apple M1 Max:

| Metrica | Valor |
|---|---|
| Perdida de validacion (inicial) | 4.286 |
| Perdida de validacion (mejor) | 1.245 |
| Perdida de validacion (final) | 1.267 |
| Throughput de generacion (T=3, 72 capas virtuales) | 16.1-16.4 tok/s |
| Throughput en generacion de codigo Rust | 16.3 tok/s |
| Memoria pico unificada | 24.69-24.71 GB |
| Throughput de prompt (identidad) | 25.9 tok/s |
| Throughput de prompt (codigo Rust) | 110.0 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: 24.69-24.71 GB de memoria unificada en Apple M1 Max con el modelo base en 3 bits y T=3 (72 capas virtuales). En BF16 el requisito sera sustancialmente mayor (no disponible).
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada para la configuracion de 3 bits; no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta (M1 Max o superior con 32 GB o mas); no hay datos para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: MLX (mlx_lm.lora) con el script zen7_qwen4_loop_ternary.py; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16.1-16.4 tok/s en generacion y hasta 110 tok/s en procesamiento de prompt sobre M1 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Coder-35B-A3B | 35B base + 5.014M LoRA | No disponible (entrenado a 384) | 16.3 tok/s en M1 Max, perdida 1.245 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B | 35B MoE | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base) |
| Looped-Qwen4-35B-A3B | 35B MoE con bucle T=3 | No disponible | No disponible | MIT (metadatos del loop adapter) | Hugging Face (sliderforthewin) |
| Zen7-35B-A3B-Ternary-Base | 35B MoE ternario | No disponible | No disponible | No disponible | Referenciado en la model card |

## Limitaciones y advertencias

- El adaptador tiene 0 descargas y 0 likes en Hugging Face, y el repositorio ocupa 0.0 GB en el momento de la consulta; no hay evidencia de uso en produccion.
- El entrenamiento se realizo con max_seq_length=384, por lo que el rendimiento en contextos largos no esta validado.
- No se documentan benchmarks estandar, lo que impide comparar de forma objetiva con otros modelos de codigo.
- El ejemplo de codigo Rust publicado en la model card contiene una nota del propio autor indicando que la implementacion de empaquetado de trits no es correcta para base-3 PTQ1_0 y propone una alternativa con Horner; conviene revisar las salidas de codigo antes de usarlas.
- La arquitectura depende de MLX y de Apple Silicon; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen4-35B-A3B y del loop adapter de terceros (MIT); hay que verificar las condiciones de ambos.
- No se especifican idiomas soportados ni sesgos conocidos.
- El modelo base es MoE con 256 expertos, pero no se detalla el numero de parametros activos, lo que dificulta estimar costes de inferencia en otros entornos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Loop adapter: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Modelo base cuantizado a 3 bits: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text
