# TheUnderscore/Swift-Qwen4-35B-A3B-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-NVFP4 es una recuantizacion en precision mixta del finetune ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario TheUnderscore. Se trata de un modelo de arquitectura MoE (mixture of experts) de la familia Qwen4 con capacidad multimodal image-text-to-text, derivado de un finetune sobre una base Qwen4 de 35B de parametros totales con aproximadamente 3B activos por token. El repositorio ocupa 46,9 GB frente a los 113,7 GB del modelo original, lo que supone una reduccion de aproximadamente el 59 % del peso en disco.

El interes de esta publicacion no reside en el modelo en si, sino en la tecnica de cuantizacion: aplica NVFP4 (float4) a los expertos MoE y FP8 E4M3 a la tabla ngram (PLE/Engram), manteniendo en BF16 la atencion, embeddings, normas, lm_head, MTP e hyper-connections. El objetivo declarado es poder ejecutar el modelo en 2x V100-16GB (arquitectura SM70) mediante el runtime ReVolta, un escenario que el vLLM estandar no soporta porque exige compute capability 89 como minimo para cargar configuraciones `modelopt_mixed`.

La relevancia es doble: por un lado demuestra una ruta de cuantizacion mixta data-free con nvidia-modelopt 0.48.0 sobre hardware Volta, y por otro documenta un caso practico de ajuste fino de la cuantizacion (fusion de gate_proj y up_proj por experto para compartir escala global) motivado por las restricciones del kernel skinny MoE de ReVolta. Es un artefacto muy especializado, orientado a un stack de inferencia concreto y no a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), familia Qwen4 |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de despliegue con `--max-model-len`) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 per-tensor en tabla ngram; BF16 en atencion, embeddings, normas, lm_head, MTP e hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `hf_quant_config.json` (producer modelopt 0.48.0, `quant_algo: MIXED_PRECISION`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen4 con atencion estandar y una tabla ngram asociada a mecanismos PLE/Engram, ademas de cabezas MTP (multi-token prediction) para decodificacion especulativa. El finetune ukisai/Swift-Qwen4-35B-A3B parte de una base Qwen4 de 35B totales y aproximadamente 3B activos, orientada a tareas image-text-to-text. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es la recuantizacion. Se aplicaron los tensor quantizers de nvidia-modelopt 0.48.0 (`NVFP4QTensor.quantize` y `FP8QTensor.quantize`) con calibracion basada en amax y sin datos (data-free), en streaming por CPU y procesando un experto cada vez. Los expertos MoE se cuantizan a NVFP4 con grupo 16 tanto en gate_proj/up_proj como en down_proj. La decision clave es fusionar gate_proj y up_proj de cada experto en un unico tensor para que compartan una escala global (`amax / (6 * 448)`): el kernel skinny MoE de ReVolta en SM70 exige ese factor compartido, y cuantizar ambas proyecciones por separado fuerza el fallback a TurboMind, que anade aproximadamente 1,45 GiB por GPU y no cabe en 2x16 GB. La tabla ngram se cuantiza a FP8 E4M3 per-tensor, y el resto de modulos se mantiene en BF16. El resultado se serializa con una lista de 248 modulos en `exclude_modules` y 40 grupos de expertos en NVFP4 g16.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, admite entradas de imagen y texto combinadas.
- Razonamiento multi-step y modo thinking, heredado del modelo base Qwen4 (las etiquetas think se mencionan en la familia, no verificadas en esta ficha).
- Generacion de codigo y matematicas, segun las capacidades declaradas del finetune base (no disponibles en detalle).
- Tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible el listado de idiomas.
- Decodificacion especulativa mediante MTP con 3 tokens especulativos, configurada en el comando de despliegue de referencia.
- Contexto largo de hasta 131.072 tokens con KV cache en host y tiering por LRU.

## Casos de uso

- Despliegue en hardware Volta legacy: el caso de uso principal documentado es servir el modelo en 2x V100-16GB con ReVolta y tensor parallelism 2, aprovechando la cuantizacion NVFP4 para reducir el peso de 113,7 GB a 46,9 GB y hacer viable el modelo en GPUs sin soporte de FP8 nativo en vLLM estandar.
- Procesamiento de documentos con imagenes en contexto largo: la ventana de 131.072 tokens y la entrada image-text-to-text permiten ingerir lotes de paginas escaneadas junto con instrucciones extensas en una sola peticion, util para extraccion de datos estructurados.
- Asistentes de analisis de capturas y diagramas tecnicos: el modelo puede recibir una imagen de un diagrama de arquitectura o de un panel de monitorizacion y generar una descripcion textual o un informe, con la ventaja de que el coste por token se mantiene bajo gracias a los aproximadamente 3B parametros activos.
- Investigacion sobre cuantizacion mixta: el repositorio incluye el script `quantize-nvfp4-qwen4.py` y la configuracion exacta, lo que lo convierte en una referencia reproducible para estudiar el impacto de NVFP4 en expertos MoE y de FP8 en tablas ngram sobre calidad de salida.
- Servicio de inferencia con throughput moderado en 2 GPUs: con `--max-num-seqs 4` y decodificacion especulativa MTP de 3 tokens, el perfil de despliegue esta pensado para cargas de baja concurrencia y contextos largos, como un backend interno de preguntas y respuestas sobre documentacion visual.
- Pruebas de compatibilidad de runtimes: util para validar ReVolta 0.3.0 frente a otras alternativas (vLLM, 1Cat-vLLM) en SM70, ya que el modelo solo carga en ReVolta y sirve como banco de pruebas de kernels MoE skinny y offloading de KV en host.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el comando de referencia usa 2x V100-16GB con `--tensor-parallel-size 2` y `--gpu-memory-utilization 0.93`, es decir, aproximadamente 14,9 GB por GPU de los 16 GB disponibles.
- GPU recomendadas: V100-16GB en configuracion de 2 unidades (SM70), unico escenario validado por el autor. No se documenta soporte en A100, H100 ni RTX 4090.
- GPU consumer: no cabe en una unica GPU consumer; el modelo requiere tensor parallelism 2 y offloading de KV a host (28 GiB de `host_store_gib`).
- Opciones de despliegue: exclusivamente ReVolta 0.3.0 (runtime probado). vLLM estandar y 1Cat-vLLM no pueden cargar `modelopt_mixed` en SM70 porque exigen compute capability 89 como minimo.
- Configuracion adicional: `--cpu-offload-gb 1`, `--cpu-offload-params embed_tokens`, KV cache en host con `OffloadingConnector` y `TieringOffloadingSpec` (politica LRU), backend de atencion `FLASH_ATTN_V100`, decodificacion especulativa `mtp` con 3 tokens.
- Latencia y throughput: no disponibles. Solo se conoce el limite de 4 secuencias concurrentes (`--max-num-seqs 4`) y la ventana maxima de 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales, ~3B activos | 131.072 | NVFP4 + FP8 mixta | Apache-2.0 | ReVolta (SM70) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | BF16 (113,7 GB) | Apache-2.0 | vLLM estandar |
| Qwen4 base (familia) | 35B clase A3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de ReVolta: no carga en vLLM estandar ni en 1Cat-vLLM sobre SM70; el ecosistema de despliegue queda reducido a un runtime concreto y una version probada (0.3.0).
- Cuantizacion data-free: la calibracion se basa solo en amax, sin datos de calibracion, lo que puede degradar la calidad en dominios alejados de la distribucion de pesos.
- Precision muy agresiva en expertos: NVFP4 con grupo 16 en gate_proj, up_proj y down_proj introduce error de cuantizacion acumulado; no se han publicado evaluaciones de calidad tras la recuantizacion.
- Fusion forzada de gate/up: la escala compartida entre gate_proj y up_proj es una restriccion del kernel de ReVolta, no una decision optima de cuantizacion, y puede afectar a la fidelidad numerica.
- Riesgo de alucinacion: inherente a los modelos generativos multimodales; no se documentan evaluaciones de factualidad.
- Idiomas: no se dispone de listado oficial de idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Contexto largo con KV en host: el uso de 28 GiB de almacenamiento en host y tiering LRU implica latencias de acceso a KV potencialmente altas en contextos muy largos.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el finetune deben verificarse por separado (el enlace de licencia apunta al repositorio de ukisai).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheUnderscore/Swift-Qwen4-35B-A3B-NVFP4
- Modelo base (finetune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
- Script de cuantizacion incluido en el repo: `quantize-nvfp4-qwen4.py`
