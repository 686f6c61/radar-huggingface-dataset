# tomjerr/Qwen3-0.6B-W8A8KV8-INT8

## Resumen

Qwen3-0.6B-W8A8KV8-INT8 es un checkpoint cuantizado del modelo Qwen3-0.6B de Alibaba Qwen, publicado por el usuario tomjerr mediante su toolkit QuanTools. No se trata de un modelo nuevo, sino de una version comprimida del modelo base que reduce el peso de los pesos, las activaciones y la cache KV a INT8, manteniendo practicamente intacta la calidad del original en las pruebas publicadas por el autor. El checkpoint ocupa 0,9 GB en el repositorio y declara 751.632.384 parametros reales en safetensors.

La relevancia de este artefacto es doble. Por un lado, demuestra una receta de cuantizacion W8A8 con rotaciones QuaRot (R1-R4) y cache KV INT8 que conserva la precision del BF16 en tareas de codigo, tool calling y matematicas. Por otro, al estar en formato compressed-tensors, se puede cargar directamente en stacks de inferencia modernos (vLLM, TGI, PyTorch nativo) sin conversion intermedia. El modelo base Qwen3-0.6B es un transformer denso de la familia Qwen3, con licencia Apache 2.0 y pensado para despliegues ligeros en CPU o GPU de gama baja.

El checkpoint esta pensado para desarrolladores que necesitan ejecutar un modelo de lenguaje pequeno con tool calling y generacion de codigo en entornos con recursos limitados, aceptando un pequeno compromiso en tareas de razonamiento matematico a cambio de una huella de memoria notablemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con compressed-tensors |
| Parametros totales | 751.632.384 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | INT8 W8A8 (pesos simetricos per-channel, activaciones simetricas dinamicas per-token), KV cache INT8 simetrica por bloques `[16, 64]` post-RoPE |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `int-quantized`) |

## Arquitectura y entrenamiento

El checkpoint parte del transformer denso Qwen3-0.6B y aplica una receta de cuantizacion post-entrenamiento (PTQ) implementada en QuanTools. Los pesos se cuantizan a INT8 simetrico per-channel con GPTQ nativo Hessian-aware, incluyendo `actorder` y recorte por MSE. Las activaciones se cuantizan dinamicamente per-token a INT8 simetrico. La cache KV se almacena en INT8 por bloques de forma `[16, 64]` y se aplica despues de RoPE (`post_rope`).

La innovacion principal son las transformaciones QuaRot. Las rotaciones R1 (residual global) y R2 (`v_proj`/`o_proj`) se fusionan offline en los pesos, por lo que no anaden coste en inferencia. Las rotaciones R3 (`post_rope_qk`) y R4 (entrada de `mlp.down_proj`) se aplican en linea mediante Hadamard por bloques con `block_size=128` y `sign_seed=0`, declaradas en `config.json -> quantization_config.transform_config`. El modulo `model.embed_tokens` se mantiene en BF16 con R1 fusionada. La calibracion se realizo sobre un dataset mixto de chat y agente de codigo (`chat_agent_mix_512x1024`), con cinco dominios. No se documenta en la informacion disponible un proceso adicional de RLHF o DPO especifico para este checkpoint; se hereda el del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3-0.6B.
- Generacion de codigo, con rendimiento identico al BF16 en HumanEval (0,48) segun la evaluacion del autor.
- Tool calling / function calling, con rendimiento identico al BF16 en la suite `full_call` (0,7083).
- Razonamiento matematico basico (GSM8K 0,52 frente a 0,54 en BF16).
- Soporte de razonamiento multi-paso y agentes, segun el dataset de calibracion orientado a agente de codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada para este checkpoint.

## Casos de uso

- Asistente de codigo en local: el checkpoint ocupa 0,9 GB y conserva HumanEval 0,48, por lo que se puede desplegar en portatiles o estaciones de trabajo sin GPU dedicada para autocompletado y explicacion de fragmentos de codigo.
- Tool calling en agentes ligeros: la suite `full_call` mantiene 0,7083 tras la cuantizacion, lo que permite usar el modelo como planificador de llamadas a funciones en pipelines de automatizacion con presupuesto de memoria reducido.
- Clasificacion y extraccion de informacion en produccion: al ser un modelo de 0,6B en INT8, se puede servir con alta concurrencia en una sola GPU consumer para tareas de etiquetado, resumen corto y extraccion estructurada.
- Prototipado rapido de aplicaciones LLM: sirve como modelo de desarrollo antes de escalar a variantes mayores de Qwen3, manteniendo la misma API y formato de chat.
- Evaluacion de tecnicas de cuantizacion: al incluir QuaRot R1-R4 y KV cache INT8 documentadas, es un caso de referencia para comparar recetas W8A8 en entornos de investigacion.
- Despliegue en edge o entornos con CPU: el formato compressed-tensors y el tamano reducido permiten ejecutarlo en servidores sin GPU para tareas de baja latencia y bajo throughput.
- Educacion y demos: util para talleres donde se necesita un modelo funcional con tool calling en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (suites held-out):

| Modelo | HumanEval (50) | Tool-Calling full_call (48) | GSM8K (50) |
|---|---:|---:|---:|
| Qwen3-0.6B BF16 | 0,48 | 0,7083 | 0,54 |
| Este W8A8+QuaRot+KV8 | 0,48 | 0,7083 | 0,52 |

No se han publicado otros resultados de benchmarks (MMLU, MMLU-Pro, MT-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB para los pesos en INT8, mas overhead de activaciones y cache KV INT8; en la practica cabe en menos de 2 GB de VRAM para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3050, RTX 4060, T4, L4 y superiores son suficientes. Para mayor throughput, A10G, L40S o A100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (ejemplo `examples/pytorch_native_infer.py` de QuanTools), vLLM y TGI mediante soporte compressed-tensors; llama.cpp y Ollama requeririan conversion a GGUF, no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (Qwen3-0.6B W8A8+QuaRot+KV8) | 751.632.384 | no disponible | 0,48 | 0,7083 | Apache 2.0 | Hugging Face (tomjerr) |
| Qwen/Qwen3-0.6B (BF16) | 0,6B | no disponible | 0,48 | 0,7083 | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-1.7B (BF16) | 1,7B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (oficial) |
| Llama 3.2 1B Instruct | 1,2B | no disponible | no disponible | no disponible | Llama 3.2 Community License | Hugging Face (Meta) |

La comparativa se limita a lo documentado en la informacion disponible; los datos de los modelos alternativos no se han verificado en esta ficha.

## Limitaciones y advertencias

- El checkpoint hereda los sesgos y riesgos de alucinacion del modelo base Qwen3-0.6B; no se han documentado evaluaciones de sesgo especificas para esta version cuantizada.
- La cuantizacion introduce una perdida pequena pero medible: GSM8K baja de 0,54 a 0,52, por lo que no se recomienda para tareas matematicas donde el margen sea critico.
- La cache KV INT8 por bloques puede degradar la calidad en contextos muy largos; no se han publicado evaluaciones de contexto largo para este checkpoint.
- Los idiomas soportados no estan documentados en la informacion disponible; se asume la cobertura del modelo base, sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor del checkpoint no ofrece garantias ni soporte; conviene validar el comportamiento en el dominio propio antes de produccion.
- El repositorio tiene muy pocas descargas (18) y ningun "like" en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- El pipeline no esta declarado en Hugging Face, lo que puede afectar a la carga automatica en algunas herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/tomjerr/Qwen3-0.6B-W8A8KV8-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio QuanTools: https://github.com/tom-jerr/QuantTools
- Ejemplo de inferencia nativa: https://github.com/tom-jerr/QuantTools (ruta `examples/pytorch_native_infer.py`)
