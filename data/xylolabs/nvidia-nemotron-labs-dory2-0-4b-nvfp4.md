# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es una cuantizacion en NVFP4 del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por Xylolabs. El modelo base es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA, construido sobre una arquitectura hibrida de Gated Delta Product (GDP) y atencion, con un bloque compartido de 24 capas que se aplica de una a cuatro veces por token. Esta cuantizacion reduce el peso del checkpoint a 3,50 GB manteniendo pesos NVFP4, algunas matrices en MXFP8 y los embeddings en BF16, pensada para servirse con vLLM.

La relevancia del modelo reside en su mecanismo de recurrencia elastica latente: el numero de bucles de inferencia se puede ajustar en tiempo de ejecucion, de modo que un unico checkpoint permite intercambiar velocidad por precision sin cambiar de modelo. Segun la model card, el modelo base compite con modelos sustancialmente mas grandes en tareas de razonamiento y esta listo para uso comercial o no comercial bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con bloque compartido de 24 capas |
| Parametros totales | 4B (3.095.114.048 parametros en los metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; el ejemplo de servicio de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (pesos), MXFP8 (algunas matrices), BF16 (embeddings) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (repo de 3,5 GB), libreria `vllm` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de Gated Delta Product (GDP) y atencion, con un bloque compartido de 24 capas que se ejecuta de una a cuatro veces por token. Este esquema de "looped model" permite aumentar el computo por token sin incrementar el numero de parametros: el numero de bucles (`n_recurrent_loops`) se configura en inferencia, y la model card indica que NVIDIA recomienda empezar con dos bucles, temperatura 1,0 y top_p 0,95. El entrenamiento se realizo con Elastic Latent Recurrence, tecnica descrita en el paper asociado ("One Model to Loop Them All: Elastic Latent Recurrence for Language Models", arXiv:2610.12582).

La cuantizacion de Xylolabs convierte los pesos del checkpoint BF16 (revision `d6a003a079`) a NVFP4 para vLLM, dejando algunas matrices en MXFP8 y los embeddings en BF16. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como TODO en la model card original. Si se indica que el modelo esta orientado a razonamiento general con huella pequena y que el incremento de bucles mejora la precision de razonamiento mientras reduce el numero de tokens generados.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles.
- Modo de razonamiento activable mediante `enable_thinking` en el chat template (etiquetas think).
- Soporte de tool calling y function calling en vLLM, con `--tool-call-parser qwen3_coder` y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y agentes, con parser de razonamiento `nemotron_v3`.
- Recurrencia elastica: el numero de bucles por token se ajusta por peticion (`"vllm_xargs": {"num_loops": 2}`), permitiendo intercambiar latencia y precision.
- Capacidad multilingue limitada al ingles segun la model card (las evaluaciones de cuantizacion incluyen texto coreano y codigo como datos de control, pero el idioma declarado es `en`).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Razonamiento general en entornos con VRAM limitada: con 3,50 GB de pesos, el modelo cabe en GPUs de consumo de gama alta y permite ejecutar razonamiento de un modelo de 4B con precision NVFP4 en una sola tarjeta.
- Atencion al cliente automatizada en ingles: las conversaciones multi-turno se benefician de una ventana de contexto de hasta 256K tokens en el modelo base y de la capacidad de tool calling para consultar sistemas internos.
- Agentes con llamadas a herramientas: el soporte de `tool-call-parser qwen3_coder` y `--enable-auto-tool-choice` en vLLM permite integrar el modelo en flujos de agentes que invocan APIs externas.
- Generacion y revision de codigo: el modelo se evaluo con texto de codigo en los conjuntos de control de cuantizacion y soporta tool calling, lo que facilita su integracion en pipelines de desarrollo.
- Ajuste de presupuesto de computo en produccion: mediante `num_loops` por peticion, un mismo despliegue puede atender consultas rapidas con dos bucles y consultas complejas con cuatro, sin mantener dos modelos distintos.
- Despliegue en vLLM como servidor OpenAI-compatible: el ejemplo de la model card usa `vllm serve` con `--reasoning-parser nemotron_v3`, adecuado para entornos que ya consumen la API compatible de vLLM.
- Investigacion sobre modelos con recurrencia elastica: el checkpoint cuantizado permite reproducir las evaluaciones de divergencia KL frente al BF16 con distintos numeros de bucles.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente al modelo BF16 (divergencia KL y acuerdo Top-1), no benchmarks estandar de tareas como MMLU o HumanEval:

| Cuantizacion | Tamano | KL, 1 bucle | KL, 2 bucles | KL, 4 bucles | Top-1, 2 bucles | Answers |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 3,50 GB | 0,0235 | 0,0223 | 0,0214 | 92,82% | 35/35 |

La divergencia KL mide la distancia entre las probabilidades del siguiente token respecto al modelo BF16 con el mismo numero de bucles (menor es mejor) y es la media sobre WikiText-2, chat y texto coreano y codigo reservados. Top-1 indica la frecuencia con la que ambos modelos eligen el mismo token. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB solo para pesos en NVFP4; con cache KV y overhead de vLLM, el consumo real sera mayor y dependera de la longitud de contexto configurada (`--max-model-len 32768` en el ejemplo).
- GPU recomendadas: se requiere hardware con soporte de NVFP4 (generacion Blackwell, como B200/RTX 50xx); la model card no detalla una lista de GPU validada.
- Cabe en GPU de consumo: si, en tarjetas compatibles con NVFP4; no se especifican modelos concretos.
- Opciones de despliegue: vLLM, con una rama especifica de NVIDIA (`fladhak/vllm@dory2-rebase-20261103`, PR 69214 abierto) porque ninguna release publica de vLLM ejecuta aun este modelo. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 | 4B | Hasta 256K (base) | NVFP4/MXFP8/BF16 | OpenMDW 1.1 | Hugging Face, vLLM (rama especifica) |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | Hasta 256K | BF16 | OpenMDW 1.1 | Hugging Face |
| NVIDIA NVFP4 (fichero oficial) | 4B | Hasta 256K | NVFP4 | OpenMDW 1.1 | Referenciado en BENCHMARKS.md de la model card |

La model card menciona una comparacion con el fichero NVFP4 oficial de NVIDIA en `BENCHMARKS.md`, pero los valores concretos de esa comparacion no aparecen en la informacion proporcionada. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en razonamiento multi-paso.
- La cuantizacion NVFP4 introduce una divergencia respecto al BF16 (KL de 0,0214 a 0,0235 segun bucles), por lo que las respuestas pueden diferir del modelo original.
- Requiere hardware con soporte NVFP4; no se ha validado en GPUs sin esa capacidad.
- No existe aun una release estable de vLLM que ejecute el modelo: es necesario instalar una rama concreta, lo que supone un riesgo para produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar el texto completo de la licencia y el NOTICE del repo antes de desplegar.
- Los datos de corte (cutoff) del dataset de preentrenamiento y postentrenamiento figuran como TODO en la model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de vLLM: https://github.com/vllm-project/vllm/pull/69214
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
