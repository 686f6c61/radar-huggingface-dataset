# XeWay/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound

## Resumen

XeWay/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound es un espejo (mirror) fijado a una revisión concreta del checkpoint cuantizado W4A16 de Intel (`intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound`), derivado del modelo base `Qwen/Qwen4-35B-A3B`. El autor, XeWay, no modifica pesos ni cuantización: añade su propia model card, fija la revisión `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` y conserva `LICENSE`, `UPSTREAM_README.md` y las notas del tokenizer. El propósito es disponer de un checkpoint listo para el sidecar vLLM-XPU de XeWay sobre GPUs Intel Arc en Linux.

El modelo base es un Qwen4 MoE con 40 capas y 256 expertos enrutados por capa (8 activos por token), tamaño oculto 2048, vocabulario de 248.320 tokens, cabeza MTP de predicción del siguiente token y torre de visión, lo que le permite procesar imagen y texto. La cuantización AutoRound W4A16 afecta únicamente a las 40 capas de expertos enrutados (`mlp.experts.{i}.{gate,up,down}_proj`), que quedan en 4 bits con grupo de 128 y simetría; el resto de componentes permanece en BF16, incluida la tabla de embeddings n-grama PLE de 128 fragmentos (~40,96 GB).

Es relevante ahora porque demuestra una vía práctica de servir un MoE multimodal de gran tamaño en hardware Intel Arc: el repositorio ocupa 65,83 GB frente a ~113,65 GB en BF16, y la configuración recomendada descarga la tabla PLE a disco mediante `--engram-config '{"disk_offload": true}'` en lugar de copiarla a RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (40 capas, 256 expertos enrutados, 8 activos por token, hidden size 2048, cabeza MTP, torre de visión, Gated DeltaNet linear-attention y Qwen sparse attention con indexer) |
| Parametros totales | 35B segun la nomenclatura del modelo base (recuento no verificado en la informacion disponible) |
| Parametros activos | 3B segun la nomenclatura A3B del modelo base (no disponible el desglose oficial) |
| Longitud de contexto | 32.768 tokens en la configuracion de referencia de XeWay (`--max-model-len 32768`); no disponible el maximo nativo del modelo base |
| Tipos de cuantizacion | AutoRound W4A16, grupo 128, simetrica, exportada como compressed-tensors (`pack-quantized`); solo las capas de expertos enrutados en 4 bits, resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (14 archivos: 13 shards del modelo + `model_extra_tensors.safetensors`; 94.312 tensores) |

## Arquitectura y entrenamiento

El modelo base combina capas de atención dispersa de Qwen con un indexer, Gated DeltaNet (atención lineal), hyper-connections y un bloque MoE de 256 expertos por capa con 8 activos por token. Incorpora además una cabeza MTP (multi-token prediction) usada para decodificación especulativa, una tabla de embeddings n-grama PLE repartida en 128 fragmentos y una torre de visión que habilita el pipeline `image-text-to-text`. El vocabulario es de 248.320 tokens.

La cuantización procede de Intel (`intel/auto-round`) con 200 iteraciones de ajuste SignRound y exportación a compressed-tensors en formato `pack-quantized`. Solo los pesos de los expertos enrutados se empaquetan en 4 bits (`weight_packed`, `weight_scale`, `weight_zero_point`); routers, experto compartido, proyecciones PLE, token embedding, LM head, capa MTP, torre de visión, indexer y la propia tabla PLE se mantienen en BF16. No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con parser de razonamiento específico (`--reasoning-parser qwen4`) en el servidor vLLM.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de visión).
- Razonamiento multi-paso y flujos de agente mediante atención dispersa y contexto configurado de hasta 32.768 tokens.
- Tool calling y function calling: el lanzamiento de referencia habilita `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Decodificación especulativa con MTP (`num_speculative_tokens: 2`, `index_share_for_mtp_iteration: true`).
- Embeddings n-grama PLE con offload a disco para no cargar la tabla de ~40,96 GB en RAM del host.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Servicio de inferencia en GPUs Intel Arc: el checkpoint está pensado para el sidecar vLLM-XPU de XeWay en Arc Alchemist o Battlemage con Linux, de modo que se puede desplegar un MoE multimodal de 35B en hardware Intel sin recompilar ni parchear la imagen de vLLM.
- Asistentes multimodales con imagen: al usar el pipeline `image-text-to-text`, permite consultas sobre capturas, documentos escaneados o diagramas combinadas con texto en la misma conversación.
- Agentes con uso de herramientas: el soporte de tool calling (`qwen4`) y el contexto de 32.768 tokens permiten cadenas de llamadas a APIs y razonamiento multi-paso en un único bucle de agente.
- Atención al cliente con conversaciones largas: la ventana de 32.768 tokens y el parser de razonamiento permiten mantener historiales extensos y separar el razonamiento interno de la respuesta final.
- Generación de código asistida por herramientas: integrable en un servidor compatible con la API de OpenAI para autocompletado, revisión y ejecución de funciones desde pipelines de CI/CD.
- Evaluación y benchmarking de cuantización: al ser un espejo fijado a una revisión concreta, sirve para reproducir comparativas W4A16 frente a BF16 (65,83 GB frente a ~113,65 GB) en un entorno controlado.
- Despliegue con memoria limitada: el offload a disco de la tabla PLE permite ejecutar el modelo con 44 GB de RAM reservados al contenedor y sin duplicar en memoria del host los ~40,96 GB de la tabla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento recogidos en la model card son operativos: con `--enforce-eager` el throughput cae a ~18–19 tok/s porque se desactivan las XPU graphs. Las mediciones A/B de una tarjeta se realizaron con una Arc Pro B70 de 32 GB y `--gpu-memory-utilization 0.92` (con 0.85 no quedaba memoria para la caché KV); la ejecución multi-tarjeta independiente usó tensor parallel 2.

## Requisitos de hardware

- GPU Intel Arc (Alchemist o Battlemage) sobre Linux; XeWay solo soporta Intel Arc.
- VRAM: no se ha publicado una estimación de VRAM de inferencia. En la configuración de referencia de una tarjeta se usó una Arc Pro B70 de 32 GB con `--gpu-memory-utilization 0.92` para dejar espacio a la caché KV; con 0.85 falló por falta de memoria KV.
- Memoria del host: el sidecar reserva 44 GB de RAM para el contenedor; la tabla PLE de ~40,96 GB no se copia a RAM gracias a `--engram-config '{"disk_offload": true}'`.
- Disco: ~66 GB libres para el checkpoint (el repositorio contiene 39 archivos y 65.917.522.354 bytes).
- Multi-GPU: soportado con tensor parallel 2 (configuración usada en las mediciones independientes, con `--gpu-memory-utilization 0.85`).
- Despliegue: vLLM-XPU mediante la imagen fijada `vllm/vllm-openai-xpu@sha256:2bc19772cd5db314baa35f49767cba2feb484bda3ce8920614e99ea0f4f93e03` (vLLM 0.35.0rc1.dev376+g899943466), con runtime de contenedores tipo Docker. No se requiere imagen personalizada ni parche para este checkpoint compressed-tensors WNA16.
- Opciones no válidas en esta plataforma: `--moe-backend marlin` (solo CUDA) y `--enforce-eager` (desactiva las XPU graphs y reduce el rendimiento a ~18–19 tok/s); el supervisor de XeWay rechaza ambos flags.
- Lanzamiento con `--trust-remote-code` para el tokenizer oficial `Qwen4Tokenizer` y `--language-model-only` en la configuración del sidecar.
- Latencia y throughput: no disponibles salvo la caída a ~18–19 tok/s con `--enforce-eager`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B (A3B, segun nomenclatura) | 32.768 en config de referencia | AutoRound W4A16 (solo expertos), resto BF16; 65,83 GB | Apache-2.0 | Hugging Face (2 descargas, espejo fijado a revision) |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 35B (A3B) | no disponible | AutoRound W4A16 + PLE BF16 | Apache-2.0 | Hugging Face (fuente upstream de este espejo) |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | BF16 (~113,65 GB) | Apache-2.0 | Hugging Face (modelo base) |
| XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4 | 35B (A3B) | no disponible | INT4 de AutoRound, runtime nativo | no disponible | Hugging Face (variantes INT3 e INT2 en repos separados) |

## Limitaciones y advertencias

- El repositorio es un espejo sin cambios en pesos ni cuantización: cualquier limitación del checkpoint de Intel o del modelo base Qwen4-35B-A3B aplica igualmente. El recuento de parámetros aparece sin verificar.
- La cuantización W4A16 solo afecta a los expertos enrutados; el resto, incluida la tabla PLE de ~40,96 GB, permanece en BF16, por lo que el ahorro de tamaño es parcial (65,83 GB frente a ~113,65 GB).
- Plataforma restringida: solo funciona con GPUs Intel Arc sobre Linux con el stack XPU de vLLM fijado a una imagen concreta; no es portable a CUDA sin gestionar la cuantización compressed-tensors y el offload de PLE.
- `--gpu-memory-utilization 0.85` falló por falta de memoria para la caché KV en una Arc Pro B70 de 32 GB; el margen de VRAM es muy ajustado.
- No se especifican los idiomas soportados, ni datos de entrenamiento, ni presencia de RLHF/DPO.
- No hay resultados de benchmarks publicados, por lo que no se puede cuantificar la pérdida de calidad de la cuantización W4A16 frente a BF16.
- Riesgo de alucinación y sesgos: no documentados en la información disponible para este modelo.
- Licencia Apache-2.0 en modelo base y checkpoint cuantizado; se conservan `LICENSE` y `UPSTREAM_README.md` en el repositorio, conviene revisarlos antes de uso comercial.
- El checkpoint no se descarga automáticamente desde XeWay: debe colocarse manualmente en la ruta local exacta de checkpoint.
- Uso de `--trust-remote-code` por el tokenizer oficial `Qwen4Tokenizer`, con el riesgo asociado de ejecución de código remoto.

## Enlaces

- Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Repositorio de cuantización: https://github.com/intel/auto-round
- Imagen de vLLM-XPU fijada: vllm/vllm-openai-xpu@sha256:2bc19772cd5db314baa35f49767cba2feb484bda3ce8920614e99ea0f4f93e03
- Repositorio relacionado: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4
- Repositorio relacionado: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Repositorio relacionado: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
