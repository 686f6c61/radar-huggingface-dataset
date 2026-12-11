# stdstu123/qwen3.8-27B-Director-W4A4-W8A8

## Resumen

qwen3.8-27B-Director-W4A4-W8A8 es un checkpoint vision-language cuantizado publicado por el usuario stdstu123 en Hugging Face, concebido como el "Director LLM" del agente multimodal LynnReal Omni 2.0. No es un modelo entrenado desde cero: es un ajuste fino (LoRA de rango 32 sobre 418 proyecciones de lenguaje y vision) del build BF16 de Qwen3.8-27B Coder390, un modelo de la familia Qwen3.5 con arquitectura `Qwen3_5ForConditionalGeneration`. Su funcion principal es preparar subtitulos de generacion y edicion H3, planificar planos y revisar entradas visuales dentro de un pipeline de produccion de video a 1080p.

La relevancia tecnica del checkpoint esta en su esquema de cuantizacion mixta: 192 proyecciones de lenguaje en NVFP4 W4A4 con bloques de peso de 16 elementos, 208 proyecciones en FP8 W8A8, y la torre de vision, el modulo MTP y las capas no cuantizadas en BF16. El empaquetado se realizo con ModelOpt usando las asignaciones de precision mixta de Coder390 y calibracion sobre 36 ejemplos de texto y multimodales del conjunto de SFT.

El modelo declara 18.800.348.400 parametros reales en safetensors pese a la denominacion "27B" del nombre, con un repositorio de 23,8 GB. Esta pensado para servirse con vLLM y el backend `modelopt_mixed`, y su validacion se realizo en el runtime Hopper de vLLM 0.29.0 sobre H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`model_type: qwen3_5`), vision-language con modulo MTP |
| Parametros totales | 18.800.348.400 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 4096`) |
| Tipos de cuantizacion | NVFP4 W4A4 (192 proyecciones de lenguaje, bloques de 16), FP8 W8A8 (208 proyecciones de lenguaje), BF16 (torre de vision, MTP y capas no cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado con ModelOpt) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint BF16 de Qwen3.8-27B Coder390 (revision `7eced947d7132dffbc2c0ea4db332081360afbf8`), que a su vez deriva de Merkyor EfficientThink. Sobre esa base se entreno una LoRA de rango 32 que afecta a 418 proyecciones de lenguaje y vision. La adaptacion SFT v609 incorpora 608 actualizaciones SFT en esa ejecucion, y su linaje de adaptadores acumula 17.584 actualizaciones SFT mas 388 actualizaciones RLOO, lo que indica un pipeline de ajuste supervisado seguido de optimizacion por preferencias con RLOO.

El release acumula los deltas de la LoRA v609 en FP32 para la fusion en BF16 y despues calibra y empaqueta con ModelOpt siguiendo las asignaciones de precision mixta por capa de Coder390. La calibracion emplea 36 ejemplos de texto y multimodales de la particion de entrenamiento SFT. El bundle incluye el modelo completo, tokenizer, chat template y procesadores multimodales. El modulo MTP (multi-token prediction) se mantiene en BF16, lo que sugiere soporte de decodificacion especulativa nativa, aunque la model card no detalla su uso.

## Capacidades

- Generacion de subtitulos de video (captions) para tareas de texto-a-video y edicion, con campos estructurados de plano, duracion y referencias.
- Planificacion de planos (shot planning) dentro de un pipeline de produccion audiovisual.
- Revision y analisis de entradas visuales (image-text-to-text).
- Procesamiento multimodal: acepta imagenes y texto como entrada.
- Generacion de texto y razonamiento derivados de la base Coder390 (orientada a codigo).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo actua como "Director LLM" de un agente, pero no se detallan capacidades agenticas genericas.
- Capacidades multilingues: no disponible.
- Modo thinking: la base EfficientThink sugiere etiquetas think, pero no se confirma en la informacion proporcionada.

## Casos de uso

- Generacion de captions para produccion de video: el modelo recibe tarea, duracion, escena y referencias en el mensaje de usuario y devuelve un `caption.txt` que alimenta directamente el sampler de video H3, con parametros de muestreo recomendados (temperatura 0,25, top-p 0,9, repetition penalty 1,14, frequency penalty 0,30).
- Planificacion de planos en pipelines de cine: el Director LLM descompone una escena en planos con duracion y referencias, adecuado por su entrenamiento especifico en tareas de direccion.
- Edicion de video asistida: prepara captions de edicion que el agente Omni 2 usa para modificar material existente.
- Revision automatica de material visual: la torre de vision en BF16 permite evaluar fotogramas o imagenes de referencia sin perdida de precision en la percepcion.
- Integracion en agentes multimodales: se sirve con vLLM (`--quantization modelopt_mixed`) como componente de un agente mayor que orquesta generacion y edicion.
- Prototipado en investigacion de video generativo: el checkpoint permite reproducir el pipeline del paper LynnReal-Omni 2.0 con un unico despliegue en H100.
- Despliegue con requisitos de memoria reducidos: la cuantizacion mixta NVFP4/FP8 reduce el peso frente al BF16 original, util en entornos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 23,8 GB, por lo que la inferencia requiere al menos ~24 GB de VRAM para los pesos, mas overhead de activaciones y cache KV.
- GPU validadas: H100 (runtime Hopper de vLLM 0.29.0). No se documentan otras GPU.
- GPU consumer: no confirmado. Por tamano podria caber en una RTX 4090 (24 GB) al limite, pero la cuantizacion NVFP4 requiere soporte de hardware adecuado y no se ha validado.
- Despliegue: vLLM con backend `modelopt_mixed` y `--dtype bfloat16`. Ejemplo de la model card: `vllm serve ./qwen3.8-27B-Director-W4A4-W8A8 --quantization modelopt_mixed --dtype bfloat16 --max-model-len 4096`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27B-Director-W4A4-W8A8 | 18,8 B | no disponible | NVFP4/FP8/BF16 mixta | apache-2.0 | Hugging Face |
| Qwen3.8-27B Coder390 (base BF16) | 27 B (nominal) | no disponible | BF16 | no disponible | Hugging Face |
| Merkyor EfficientThink (linaje) | no disponible | no disponible | no disponible | no disponible | ModelScope |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El nombre del modelo indica "27B" pero los safetensors declaran 18,8 B de parametros; conviene verificar el conteo real antes de dimensionar el despliegue.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El modelo esta especializado como Director LLM para el agente LynnReal Omni 2; su uso fuera de ese pipeline puede degradar el rendimiento.
- Requiere el backend `modelopt_mixed` de vLLM y un runtime Hopper validado; otros entornos no estan probados.
- El ejemplo de servicio limita `--max-model-len` a 4096, lo que sugiere que el contexto practico puede ser corto pese a la base Qwen3.5.
- La licencia apache-2.0 permite uso comercial, pero el linaje de modelos base (Coder390, EfficientThink) deberia verificarse por si impone restricciones adicionales.
- El checkpoint depende de un system prompt especifico (`h3_system_prompt.txt`) y de un formato de caption concreto; usarlo sin ellos puede producir salidas mal formadas.
- El repositorio tiene muy pocas descargas (83) y cero likes, lo que reduce la evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/stdstu123/qwen3.8-27B-Director-W4A4-W8A8
- Paper: https://huggingface.co/papers/2612.11071
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Linaje EfficientThink: https://modelscope.cn/models/Merkyor/Qwen3.8-27B-EfficientThink-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2
- Codigo de inferencia: https://github.com/LynnReal-AI/LynnReal
