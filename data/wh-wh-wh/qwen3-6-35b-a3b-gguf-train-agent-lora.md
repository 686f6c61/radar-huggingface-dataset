# wh-wh-wh/Qwen3.6-35B-A3B-gguf-train-agent-lora

## Resumen

`wh-wh-wh/Qwen3.6-35B-A3B-gguf-train-agent-lora` es un adaptador LoRA publicado por el usuario `wh-wh-wh` sobre el modelo base `Qwen/Qwen3.6-35B-A3B`, una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos (35B-A3B). No es un modelo completo: el repositorio contiene unicamente el adaptador PEFT en safetensors y su equivalente en GGUF para llama.cpp, sin pesos de la base.

Su interes tecnico es que el LoRA se entrena directamente sobre una cuantizacion extremadamente agresiva (`UD-IQ1_M`, de Unsloth) mediante el flujo GGUF packed LoRA de Unsloth, con `gguf_packed=True` y sin fusionar la base durante el entrenamiento. El autor reporta mejora en tareas de agente con llamadas a herramientas en varios turnos respecto a la base sin adaptador, en una maquina de consumo con RTX 2080 Ti de 22 GB y un pico de 14,6 GB de VRAM.

El caso es relevante como prueba de concepto de ajuste fino sobre pesos cuantizados a ~1 bit: si el proceso funciona sin degradar el modelo, permite adaptar modelos MoE grandes en hardware domestico. El paquete se distribuye bajo una licencia MITNC-1.0 (MIT con exclusion explicita de Anthropic y productos Claude) y el adaptador esta especializado en tareas de agente a 8192 tokens de secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia qwen35moe) sobre el base Qwen/Qwen3.6-35B-A3B; el LoRA solo afecta a modulos de atencion, atencion lineal y expertos compartidos, no a los 256 expertos enrutados |
| Parametros totales | No disponible para el adaptador; el base es 35B-A3B segun la denominacion del modelo (no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (el base se denomina 35B-A3B) |
| Longitud de contexto | 8192 tokens durante el entrenamiento; el comando de llama-server del autor usa `-c 131072` con la base cuantizada |
| Tipos de cuantizacion | Base cuantizada en `UD-IQ1_M` (Unsloth GGUF); LoRA exportado en f16; KV cache q4_0 en el ejemplo de despliegue |
| Idiomas soportados | No disponibles |
| Licencia | mitnc-1.0 (MIT + NO CLAUDE; SPDX LicenseRef-MITNC-1.0) para el adaptador, scripts y documentacion; el base Qwen/Qwen3.6-35B-A3B es Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF f16 (`qwen36_flash-lora-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador se entrena con el flujo GGUF packed LoRA de Unsloth (`gguf_packed=True`), sin fusionar la base en ningun momento. Los modulos objetivo son `self_attn.{q,k,v,o}_proj`, `linear_attn.{in_proj_qkv,in_proj_z,out_proj}` y `mlp.shared_expert.{gate,up,down}_proj`; los 256 expertos enrutados quedan excluidos (`target_parameters=[]`). La configuracion del LoRA es r=16, alpha=32 y dropout=0, con 19.169.280 parametros entrenables.

El entrenamiento usa secuencias de 8192 tokens con `assistant_only_loss` y `packing=False`, optimizador `adamw_torch_fused` con lr 1e-4, scheduler coseno y warmup de 10 pasos, gradient checkpointing y batch efectivo de 4 (1 por dispositivo, acumulacion 4). Se ejecutaron 550 pasos. Para la atencion lineal GDN se sustituye la implementacion de PyTorch por `chunk_gated_delta_rule` de fla Triton (`USE_FLA_GDN=1`). La precision es fp32 en los primeros 200 pasos y fp16 desde el 201 hasta el 550 (`ALLOW_FP16=1`). El export se realiza con `save_pretrained_gguf(..., save_method="lora", quantization_method="f16")`.

El entorno de entrenamiento fue una NVIDIA GeForce RTX 2080 Ti de 22 GB (Turing, sm75), un Intel Xeon E5-2696 v2 (12C/24T), 34 GB de RAM, Windows, Python 3.12, PyTorch 2.14.1+cu132, CUDA 13.2, Triton 3.7.1, Unsloth 2026.12.9 y Transformers 5.27.1, con un pico de VRAM aproximado de 14,6 GB. El repositorio incluye dos parches de dependencias: `patch_gguf_embedding.py` (decodificacion memmap de la tabla de embeddings grande) y `patch_peft_gguf.py` (adaptacion de GGUF packed a PEFT).

## Capacidades

- Ajuste fino de un modelo base de razonamiento y generacion de texto; el adaptador hereda las capacidades del base, que no se detallan en la informacion disponible.
- Evaluado especificamente en tareas de agente con llamadas a herramientas en varios turnos, donde el autor reporta una tasa de exito superior a la base sin adaptador en su propio conjunto de evaluacion.
- Compatible con llama.cpp como LoRA externo mediante `--lora` y con el chat template incluido (`chat_template.jinja`).
- El ejemplo de despliegue configura decodificacion especulativa del tipo `draft-mtp` (`--spec-type draft-mtp --spec-draft-n-max 2`), dependiente de las capacidades de llama-server y no del adaptador.
- El ejemplo usa `--reasoning-format none`, por lo que la salida no se formatea con etiquetas think.
- Soporte multilingue: no disponible.

## Casos de uso

- Agentes con llamadas a herramientas en varios turnos: el adaptador se ha entrenado con `assistant_only_loss` sobre trazas de agente a 8192 tokens, que es el escenario exacto para el que el autor reporta mejora frente al base; encaja en asistentes que encadenan busquedas, lectura de ficheros y ejecucion de comandos.
- Automatizacion de desarrollo sobre modelos locales cuantizados a IQ1_M: el LoRA suma un comportamiento de agente sin necesidad de reentrenar la base ni de mover los 35B de parametros del checkpoint, lo que permite iterar rapidamente sobre el comportamiento.
- Despliegue en hardware de consumo: con la base UD-IQ1_M y el LoRA en f16 el conjunto cabe en una GPU de 22 GB; util para entornos de laboratorio, pruebas de concepto y prototipado sin acceso a clusters.
- Investigacion sobre ajuste fino de modelos cuantizados: los scripts `train.py`, `export_lora_gguf.py` y los dos parches permiten reproducir el experimento de entrenamiento sobre GGUF packed, que es el aporte metodologico mas singular del repositorio.
- Servidor local compatible con llama.cpp: el comando de ejemplo levanta `llama-server` con contenedor de contexto de 131072 tokens, KV cache q4_0 y `--cont-batching`, apto para servir el modelo en local con el adaptador aplicado.
- Generacion asistida con prompt de sistema propio: como el adaptador modifica atencion y expertos compartidos y no los expertos enrutados, puede combinarse con distintas configuraciones de plantilla y de herramientas sin reexportar el LoRA.
- Banco de pruebas de licenciamiento restrictivo: util para organizaciones que necesitan evaluar mecanismos de licencia con clausulas de exclusion de proveedor (`no-claude`) y clausulas no heredables en derivados.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El autor unicamente afirma que, en su propia evaluacion de agente con llamadas a herramientas en varios turnos, la version con LoRA tiene una tasa de exito "claramente superior" a la base, sin cifras ni identificacion del conjunto de prueba.

| Metrica | Resultado | Base de comparacion |
|---|---|---|
| Evaluacion de agente multi-turno con tool calling (autor) | mejora cualitativa, sin cifras | Qwen3.6-35B-A3B UD-IQ1_M sin LoRA |
| MMLU / HumanEval / GSM8K | No disponible | No disponible |
| Perplejidad | No disponible | No disponible |

## Requisitos de hardware

- Pico de VRAM durante el entrenamiento: aproximadamente 14,6 GB segun el autor, con batch efectivo de 4, secuencia 8192 y gradient checkpointing sobre la base UD-IQ1_M.
- GPU usada en entrenamiento: NVIDIA GeForce RTX 2080 Ti de 22 GB (sm75, Turing). No se публикуют cifras de inferencia; el pico de entrenamiento sugiere un requisito de inferencia inferior.
- El ejemplo de despliegue usa `-ngl 99` (todas las capas en GPU) con KV cache q4_0 y `--kv-unified --cache-ram 8192`; con base UD-IQ1_M mas LoRA f16 y KV cache cuantizada el conjunto cabe en una GPU consumer de 22 GB.
- Opciones de despliegue: llama.cpp / `llama-server` con `--lora` y `--chat-template-file`; para el adaptador PEFT en safetensors puede usarse la pila de Transformers/PEFT, aunque la informacion disponible solo documenta el flujo GGUF.
- Latencia y throughput: no disponibles.
- CPU: Intel Xeon E5-2696 v2 (12C/24T) y 34 GB de RAM en el entorno del autor; no se especifican requisitos minimos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrenamiento | Formato | Licencia |
|---|---|---|---|---|
| wh-wh-wh/Qwen3.6-35B-A3B-gguf-train-agent-lora | LoRA r=16, 19.169.280 entrenables | 8192 | safetensors + GGUF f16 | mitnc-1.0 (adapter) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B-A3B por denominacion, no verificado | no disponible | safetensors | Apache-2.0 |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ1_M) | 35B-A3B por denominacion, no verificado | no disponible | GGUF IQ1_M | segun el repositorio de Unsloth, no disponible |

No hay datos de rendimiento publicados para ninguna de las alternativas en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa. Modelos comparables de terceros no disponibles.

## Limitaciones y advertencias

- El repositorio no contiene los pesos base: es imprescindible descargar Qwen/Qwen3.6-35B-A3B o el GGUF `UD-IQ1_M` de Unsloth y aplicarlo como LoRA. El tamano del repo (0,1 GB) lo confirma.
- La base cuantizada a `UD-IQ1_M` se situa en torno a 1 bit por peso; es de esperar degradacion de calidad frente a la base original, y el autor no cuantifica ese efecto ni lo aísla de la mejora del LoRA.
- No hay metricas objetivas publicadas: la afirmacion de mejora proviene de una evaluacion propia del autor sin conjunto de referencia ni cifras.
- El adaptador solo actua sobre atencion, atencion lineal y expertos compartidos; los 256 expertos enrutados no se ajustan, por lo que los cambios de capacidades pueden ser modestos en tareas fuera del dominio de agente.
- La secuencia de entrenamiento es de 8192 tokens: aunque se anuncie un contexto de servicio de 131072 con la base, el comportamiento mas alla de 8192 tokens no esta cubierto por el ajuste.
- Idiomas soportados no disponibles; no se puede asegurar calidad multilingue del adaptador.
- Licencia mitnc-1.0: uso libre incluyendo comercial para terceros, pero prohibida cualquier actividad de Anthropic, PBC, sus asociados, empleados, outsourcing y herramientas como Claude o ClaudeBot, incluido entrenamiento, evaluacion, destilacion y generacion de datos sinteticos. Los derivados deben heredar la clausula, lo que puede ser incompatible con politicas corporativas de licenciamiento abierto estandar.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible. Al tratarse de un LoRA sobre un modelo cuantizado a muy baja precision, el riesgo de alucinacion es al menos el de la base.
- El entorno de entrenamiento es Windows + CUDA 13.2 + sm75, con dos parches propios (`patch_gguf_embedding.py`, `patch_peft_gguf.py`) sobre Unsloth/PEFT: la reproducibilidad fuera de esa combinacion de versiones no esta garantizada.
- La decodificacion especulativa `draft-mtp` y `--reasoning-format none` dependen del soporte de la version concreta de llama.cpp, no del adaptador.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa del repositorio.
- Los recuentos de parametros de Hugging Face no estan verificados; no deben usarse para estimar VRAM.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/wh-wh-wh/Qwen3.6-35B-A3B-gguf-train-agent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Base cuantizada usada en el entrenamiento: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Licencia: fichero LICENSE del repositorio del adaptador
- No se han encontrado en la informacion disponible papers, blogs, repos adicionales ni demos.
