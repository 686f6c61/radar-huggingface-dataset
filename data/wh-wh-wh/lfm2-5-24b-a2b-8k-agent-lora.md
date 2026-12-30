# wh-wh-wh/LFM2.5-24B-A2B-8K-Agent-LoRA

## Resumen
LFM2.5-24B-A2B-8K-Agent-LoRA es un adaptador LoRA publicado por el usuario wh-wh-wh sobre el modelo base LiquidAI/LFM2.5-24B-A2B, un transformer MoE de la familia LFM2.5 de LiquidAI con 24.000 millones de parametros totales y 2.000 millones activos. El adaptador se entrena con el objetivo de mejorar el rendimiento en tareas de agentes con llamadas a herramientas multi-turno, segun los resultados observados por el autor en su propia evaluacion de agente.

Su particularidad es que se ha entrenado con Unsloth GGUF packed LoRA directamente sobre una version cuantizada del base (UD-Q2_K_XL de unsloth/LFM2.5-24B-A2B-GGUF), sin fusionar los pesos del modelo original en ningun momento. El autor reporta ganancias de tasa de exito en su evaluacion frente al base con la misma configuracion, y publica tanto el adaptador PEFT en safetensors como una conversion a GGUF f16 para llama.cpp.

Es relevante como experimento reproducible de afinado sobre modelos MoE fuertemente cuantizados en hardware de consumo (RTX 2080 Ti de 22 GB), y como ejemplo de licencia atipica (MITNC-1.0) orientada a excluir usos por parte de Anthropic y sus derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE LFM2.5; modulos objetivo en self_attn.{q,k,v,out}_proj, conv.{in,out}_proj, MLP denso w1/w2/w3 y expertos (gate_up_proj, down_proj) en las capas 32-39 |
| Parametros totales | 80.658.432 parametros entrenables en el adaptador (rango 16); el base LiquidAI/LFM2.5-24B-A2B es un modelo de 24B de la serie LFM2.5 |
| Parametros activos | Aproximadamente 2.000 millones en el base (24B-A2B); no disponible el detalle por capa |
| Longitud de contexto | 8.192 tokens en entrenamiento; el comando de ejemplo de llama-server usa -c 131072 (contexto del base) |
| Tipos de cuantizacion | LoRA GGUF en f16; el base recomendado es UD-Q2_K_XL (GGUF); el adaptador PEFT es safetensors sin cuantizar |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Adaptador, LoRA GGUF, scripts y documentacion: MITNC-1.0 (MIT + NO CLAUDE, SPDX LicenseRef-MITNC-1.0). Base LiquidAI/LFM2.5-24B-A2B: LFM 1.0 |
| Formato de pesos | adapter_model.safetensors + adapter_config.json (PEFT); lingyue-flash-lora-f16.gguf (LoRA GGUF para llama.cpp); chat_template.jinja |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un transformer MoE de la familia LFM2.5 (24B-A2B), con atencion estandar y modulos convolucionales en puntos especificos de la red. El LoRA tiene rango 16 y alpha 32, con dropout 0, y se entrena con objetivo assistant_only_loss sobre secuencias de 8.192 tokens sin packing. Los modulos objetivo incluyen las proyecciones de atencion (q, k, v, out), proyecciones convin y convout, las tres matrices w1/w2/w3 del MLP denso y, de forma selectiva, los expertos gate_up_proj y down_proj unicamente en las capas 32 a 39, sumando 80.658.432 parametros entrenables.

El entrenamiento emplea Unsloth GGUF packed LoRA (gguf_packed=True) sobre el GGUF UD-Q2_K_XL, sin llegar a consolidar el LoRA en el modelo base. Se usa lr 5e-5 con scheduler coseno, warmup de 10 pasos, adamw_torch_fused, gradient checkpointing, batch 1 por dispositivo con acumulacion de gradiente 4. La exportacion se realiza con save_pretrained_gguf usando save_method="lora" y quantization_method="f16". El entorno del autor es una RTX 2080 Ti de 22 GB (sm75, Turing), Xeon E5-2696 v2, 34 GB de RAM, Windows, Python 3.12 y PyTorch 2.14.1+cu132.

## Capacidades
- Generacion de texto y razonamiento (heredados del base LFM2.5-24B-A2B).
- Llamada a herramientas (tool calling) y flujos de agente multi-turno: el LoRA se especializa en esta tarea.
- Razonamiento multi-paso dentro de pipelines de agente con contexto de hasta 8.192 tokens de entrenamiento.
- Conversacion asistida con chat template propio (chat_template.jinja).
- Capacidad multilingue: no disponible en la informacion proporcionada para el adaptador.
- Capacidad de vision o audio: no disponible.
- Capacidad especial: el LoRA puede cargarse dinamicamente en llama.cpp sobre el GGUF base mediante --lora sin re-cuantizar el modelo principal.
- El adaptador esta pensado para cargarse sobre el GGUF UD-Q2_K_XL; otros GGUF del mismo base pueden funcionar, pero solo se verifica el indicado por el autor.

## Casos de uso
- Agentes de soporte tecnico con tool calling: el LoRA mejora la tasa de exito en tareas multi-turno con invocacion de herramientas segun la evaluacion del autor; util en asistentes con acceso a APIs internas (tickets, CRM, consulta de pedidos) desplegados con llama-server.
- Automatizacion de tareas de desarrollo: uso como agente de codigo que llama a terminal, buscador o compilador dentro de un pipeline local sobre GPU de consumo, aprovechando el LoRA sobre el GGUF Q2 para mantener VRAM baja.
- Ejecucion en local con privacidad: al caber en una RTX 2080 Ti de 22 GB con el base en UD-Q2_K_XL, es adecuado para prototipos que no pueden salir a la nube.
- Investigacion en entrenamiento con cuantizacion extrema: el repositorio sirve como referencia reproducible (train.py, export_lora_gguf.py, patches) para validar que LoRA r=16 sobre Q2_K_XL mantiene o mejora el rendimiento frente al base.
- Evaluacion de licencias restrictivas: el esquema MITNC-1.0 resulta de interes para proyectos que desean publicar derivados con exclusion de uso por Anthropic y sus productos.
- Integracion en llama.cpp con lora hot-swapping: usar --lora en llama-server para alternar el adaptador de agente frente al base puro sin recargar el modelo (util para flotas de agentes heterogeneos en un solo servidor).
- Prototipado de chat con reasoning: usando --reasoning-format none en llama-server se controla el formato de respuesta; el adaptador hereda las etiquetas think del base para el modo razonamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada por el autor es cualitativa: "en tareas de agente con llamadas a herramientas multi-turno, el LoRA mejora la tasa de exito frente al base con la misma evaluacion, sin cifras concretas".

## Requisitos de hardware
- VRAM estimada: el adaptador LoRA GGUF en f16 pesa en torno a 0,16 GB (80,6M parametros a 2 bytes), pero no se ha verificado; el repositorio ocupa 0,5 GB y no incluye pesos del base.
- VRAM para el modelo base en UD-Q2_K_XL: no disponible como dato numerico publicado; el autor lo ejecuta en RTX 2080 Ti 22 GB con -ngl 99.
- GPU recomendadas: no disponible; el entorno de entrenamiento del autor es RTX 2080 Ti de 22 GB.
- Cabe en consumer GPU: si, al menos en una RTX 2080 Ti de 22 GB con el base en Q2; no se especifican otras.
- Despliegue: llama-server de llama.cpp con -m base.gguf --lora lingyue-flash-lora-f16.gguf -ngl 99 -c 131072 -np 4.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-8K-Agent-LoRA | LoRA 80,6M sobre 24B-A2B | 8.192 tokens de entrenamiento | Adaptador para agente/tool calling sobre GGUF Q2_K_XL | MITNC-1.0 (adaptador) + LFM 1.0 (base) | Hugging Face (wh-wh-wh) |
| LiquidAI/LFM2.5-24B-A2B(4) | 24B totales, 2B activos | No disponible en esta ficha | Modelo base MoE | LFM 1.0 | Hugging Face (LiquidAI) |
| unsloth/LFM2.5-24B-A2B-GGUF | 24B-A2B cuantizado (Q2_K_XL y otras) | No disponible | Base cuantizado para llama.cpp | LFM 1.0 (derivado) | Hugging Face (unsloth) |

Otras alternativas de la misma categoria (adaptadores de agente sobre MoE de 24B): no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: heredados del base LFM2.5-24B-A2B; no documentados por el autor.
- Riesgo de alucinacion: el propio LoRA se ha entrenado sobre una cuantizacion Q2_K_XL, lo que agrava la perdida de fidelidad frente a un base en f16/bf16 en tareas abiertas.
- Solo se ha entrenado con secuencias de 8.192 tokens; usar el adaptador con contextos de 131K (como en el comando de ejemplo) no esta validado por el autor y puede degradar el comportamiento de agente.
- LoRA especifico para agentes y tool calling; puede degradar capacidades no cubiertas por el dataset de entrenamiento (por ejemplo, generacion creativa o matematicas puras).
- La cuantizacion Q2_K_XL es agresiva y los resultados pueden variar si se carga sobre otros GGUF del mismo base (Q3, Q4, f16).
- Licencia MITNC-1.0: restringe usos por Anthropic, sus empleados, contratistas y derivados (Claude, Claude Code, crawlers asociados); el adaptador y los derivados deben heredar esta clausula. El base sigue bajo LFM 1.0.
- Los repositorios publicados no incluyen pesos del base; el usuario debe descargar por separado LiquidAI/LFM2.5-24B-A2B o unsloth/LFM2.5-24B-A2B-GGUF y aceptar su licencia.
- El autor advierte que el alcance de los parametros del HH (recuento de parametros sin verificar) no debe usarse para inferir tamano ni VRAM.

## Enlaces
- Hugging Face (repositorio del adaptador): https://huggingface.co/wh-wh-wh/LFM2.5-24B-A2B-8K-Agent-LoRA
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- GGUF base usado para entrenamiento: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Licencia MITNC-1.0: archivo LICENSE dentro del repositorio del adaptador (SPDX: LicenseRef-MITNC-1.0)
- Licencia del base: LFM 1.0 (ver la model card de LiquidAI/LFM2.5-24B-A2B)
- Documentacion de llama.cpp (para uso de --lora): no se proporciona enlace especifico en la informacion disponible
