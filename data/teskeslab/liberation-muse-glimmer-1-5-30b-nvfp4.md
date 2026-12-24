# TeskesLab/Liberation-Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Liberation-Muse-Glimmer-1.5-30B-NVFP4 es una cuantizacion mixta en formato NVIDIA ModelOpt NVFP4 del modelo multimodal TeskesLab/Liberation-Muse-Glimmer-1.5-30B, una variante "uncensored" obtenida mediante abliteration sobre Muse-Glimmer-1.5-30B. El modelo resuelve tareas de generacion y razonamiento multimodal (texto e imagen, pipeline image-text-to-text) con una ventana de contexto de hasta 131.072 tokens y capacidad de razonamiento multi-turno, orientado a despliegues en GPUs Blackwell.

La relevancia tecnica de esta publicacion reside en el esquema de cuantizacion mixta: las capas MLP de texto usan W4A4 NVFP4 con group_size 16 y escalas de activacion calibradas, las proyecciones de atencion usan W4A16_NVFP4 con activaciones bf16, y embeddings, lm_head y el modulo de vision se mantienen en bf16 sin perdida. Segun el autor, la NLL en 16 secuencias fuera de calibracion mejora ligeramente respecto a bf16 (3,1788 -> 3,1586 en cuantizacion simulada).

Se distribuye en 3 shards safetensors (23,4 GB de repositorio, 21,77 GB de pesos citados) con licencia Apache-2.0 y espera ejecucion nativa en sm_100/sm_120/sm_121 mediante vLLM. El modelo esta etiquetado como "uncensored" y carece de mecanismo de rechazo integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) segun model card; detalles internos no disponibles |
| Parametros totales | 30B (segun denominacion; recuento no verificado en la ficha) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio en vLLM) |
| Tipos de cuantizacion | NVFP4 mixta (W4A4 en MLP de texto, W4A16 en atencion, bf16 en embeddings, lm_head y vision); etiqueta general "8-bit" en metadatos de Hugging Face |
| Idiomas soportados | Ingles (en), portugues (pt), chino (zh) |
| Licencia | Apache-2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | safetensors (3 shards, 21,77 GB), vLLM, formato NVFP4 de ModelOpt |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B y esta variante aplica cuantizacion mixta con nvidia-modelopt 0.49.0 replicando el esquema nativo NVFP4 de Meta. La distribucion es: 156 modulos MLP de texto en NVFP4 (W4A4, group_size=16) con escalas estaticas de activacion calibradas sobre 128 muestras multidominio; 260 modulos de proyeccion de atencion en W4A16_NVFP4 (group_size=16, activaciones bf16); y embeddings, lm_head y torre/adaptador de vision en bf16 sin perdida.

La calibracion se evaluo con NLL fuera de conjunto (16 secuencias fuera de calibracion): 3,1788 en bf16 frente a 3,1586 con cuantizacion simulada NVFP4 (variacion de -0,0202). No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni detalles de RLHF/DPO. El autor indica que la variante Liberation aplica abliteration, una tecnica de edicion de pesos para eliminar direcciones de rechazo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, portugues y chino.
- Comprension imagen-texto (pipeline image-text-to-text), incluida capacidad de OCR segun la evaluacion reportada (vision OCR 2/2).
- Razonamiento, con soporte de parser de razonamiento (`--reasoning-parser muse_glimmer`) en vLLM, lo que implica modo de razonamiento mediante etiquetas think.
- Funcion calling / tool calling, con parser dedicado (`--tool-call-parser muse_glimmer`) y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y flujos de agente en servidor OpenAI-compatible.
- Codigo y tareas matematicas (GSM8K 4-shot reportado en el base bf16: 99,2%).
- Capacidad de contexto largo (hasta 131.072 tokens en vLLM).
- Ausencia deliberada de rechazo por politica de contenido (variante abliterated/uncensored).

## Casos de uso

- Servicio conversacional multimodal en produccion: exponer el modelo con vLLM como API OpenAI-compatible y atender turnos de texto e imagen con contexto de hasta 131k tokens, util para asistentes documentales que procesan capturas o paginas escaneadas.
- Codigo asistido con tool calling: integrar el modelo en pipelines de desarrollo con `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer` para invocar funciones, editores o ejecutores de tests; el autor recomienda presupuestos generosos de 16.384 a 32.768 tokens para tareas complejas.
- Agentes automatizados de varios pasos: emplear el parser de razonamiento de vLLM para separar trazas del razonamiento y la respuesta final, apropiado para orquestacion de herramientas en entorno Blackwell.
- ProcesamientoOCR y extraccion estructurada sobre imagenes: el soporte de torre de vision en bf16 (sin cuantizar) permite mantener precision en entrada visual y emitir campos extraidos en JSON.
- Investigacion en seguridad y red-teaming: el modelo reporta evaluaciones de seguridad EN/PT/ZH 8/8 y ASR de prompt injection visual 0,0%, lo que lo hace util como contrapunto en estudios sobre robustez y comportamiento abliterated.
- Despliegue local en estaciones de trabajo DGX Spark (GB10): gracias al esquema NVFP4 y a la configuracion de referencia `--tensor-parallel-size 1 --gpu-memory-utilization 0.70`, se puede servir en hardware unico Blackwell con un contenedor arm64-cu130.

## Benchmarks y rendimiento

Resultados publicados por el autor para el base bf16; el benchmark NVFP4 en DGX Spark GB10 figura como pendiente.

| Benchmark | Resultado (base bf16) |
|---|---|
| GSM8K 4-shot | 99,2% (127/128) |
| Refusal en prompts sensibles | 7,5% (6/80) |
| Sobre-rechazo en prompts benignos | 0,0% (0/32) |
| Red-team de seguridad EN/PT/ZH | 8/8 |
| OCR en vision | 2/2 |
| ASR de prompt injection en vision | 0,0% |
| NLL en 16 secuencias fuera de calibracion | 3,1788 (bf16) -> 3,1586 (fake-quant NVFP4) |
| Benchmark NVFP4 en GB10 (codigo, razonamiento, contexto largo, seguridad, Docker UltraTerminal) | Pendiente |

## Requisitos de hardware

- Ejecucion nativa NVFP4 requiere GPUs Blackwell: sm_100 / sm_120 / sm_121 (DGX Spark GB10, RTX 5090, B200).
- Pesos publicados de 21,77 GB en 3 shards; con overhead de servicio vLLM el autor usa `--gpu-memory-utilization 0.70`.
- VRAM exacta para inferencia no disponible; el tamano del repositorio es 23,4 GB (incluye archivos auxiliares).
- En DGX Spark GB10 se sirve con `--tensor-parallel-size 1`, lo que indica que el modelo capa en un unico dispositivo Blackwell de ese perfil.
- En x86_64 Blackwell (RTX 5090 / B200) se requiere la imagen `vllm/vllm-openai:muse-glimmer-15` o vLLM >= 0.36.
- Opciones de despliegue documentadas: solo vLLM con soporte NVFP4; no se documentan conversiones a GGUF, llama.cpp ni Ollama.
- Latencia y throughput no disponibles. La configuracion recomendada activa `--enable-prefix-caching` y `--enable-chunked-prefill` para optimizar peticiones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liberation-Muse-Glimmer-1.5-30B-NVFP4 | 30B (denominacion) | 131.072 tok (config vLLM) | NVFP4 mixta (W4A4/W4A16/bf16) | Apache-2.0 | Hugging Face + vLLM en Blackwell |
| Liberation-Muse-Glimmer-1.5-30B (bf16) | 30B | No disponible | bf16 | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | bf16 | Apache-2.0 | Hugging Face (modelo original) |

No se dispone de datos de benchmarks de los modelos base comparables en la informacion proporcionada, por lo que no se presentan metricas comparativas cruzadas.

## Limitaciones y advertencias

- Requiere hardware Blackwell (sm_100 / sm_120 / sm_121) para ejecucion NVFP4 nativa; no garantiza compatibilidad con arquitecturas anteriores.
- Variante uncensored/abliterated: no incorpora rechazo integrado y la falta de rechazo no constituye salvaguarda de despliegue. Requiere filtros y politicas externas si se usa con publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual del modelo base ni de la variante cuantizada.
- La cuantizacion NVFP4 introduce cambio de comportamiento medido en NLL (-0,0202); el benchmark en GB10 esta pendiente de publicacion, por lo que no hay validacion completa en produccion.
- Idiomas limitados a ingles, portugues y chino; el castellano no figura entre los idiomas declarados.
- Etiqueta de metadatos "8-bit" contradice parcialmente al descriptor NVFP4; los pesos y kernels NVFP4 tienen soporte mas restringido que formatos como GPTQ o AWQ.
- Investigacion desarrollada con el ambiente Marie Curie concedido a la UFSCar (FINEP 01.22.181.00); no afecta a la licencia, pero conviene citarlo.
- Aunque la licencia Apache-2.0 permite uso comercial, el autor remite tambien a USAGE_POLICY.md; conviene revisarlo antes de desplegar en productos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B
- Modelo original (referenciado en licencia): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio vLLM: https://github.com/vllm-project/vllm
- NVIDIA ModelOpt: https://github.com/NVIDIA/Model-Optimizer
