# XeWay/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound es un checkpoint cuantizado en W4A16 del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (image-text-to-text) desarrollado por Qwen. La cuantizacion la genero Intel con la libreria auto-round (algoritmo SignRound, 200 iteraciones de ajuste) y solo afecta a las 40 capas de expertos enrutados, dejando el resto de componentes en BF16. Este repositorio concreto es un espejo fijado por XeWay a una revision especifica del checkpoint de Intel, preparado para su runtime vLLM-XPU sobre GPU Intel Arc.

La relevancia del modelo radica en que reduce el peso de ~113,65 GB (BF16) a 65,83 GB sin degradar las capas criticas (embeddings PLE, torre de vision, atencion lineal Gated DeltaNet, atencion dispersa Qwen, cabezas MTP), lo que permite ejecutar un modelo MoE de 35.000 millones de parametros totales con solo 3.000 millones activos por token en hardware Intel Arc, incluso con un unico Arc Pro B70 de 32 GB.

La ficha se completa con los datos publicados en la model card de XeWay; los campos no presentes en esa informacion se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida (Gated DeltaNet lineal + atencion dispersa Qwen con indexer), 40 capas, 256 expertos enrutados por capa, 8 activos por token, cabeza MTP y torre de vision |
| Parametros totales | 35B en el nombre del modelo (35.000 millones); 3.000 millones activos (A3B) |
| Parametros activos | 3B (8 expertos activos de 256 por token) |
| Longitud de contexto | No especificada en la model card; las pruebas usan `--max-model-len 32768` |
| Tipos de cuantizacion | W4A16 (4 bits en pesos, 16 bits en activaciones), grupo 128, simetrico; solo en capas de expertos enrutados, resto en BF16; exportado en formato compressed-tensors (`pack-quantized`) |
| Idiomas soportados | no disponible (la model card no lista idiomas; el vocabulario es de 248.320 tokens) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (14 ficheros: 13 shards de modelo + `model_extra_tensors.safetensors`; 94.312 tensores; 39 ficheros, 65.917.522.354 B) |

Datos adicionales de arquitectura: hidden size 2048, vocabulario 248.320, tabla de embeddings PLE en n-gramas de 128 shards (~40,96 GB en BF16). El repo pesa 65,9 GB frente a los ~113,65 GB del BF16 equivalente.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 256 expertos enrutados por capa y 8 expertos activos por token, hidden size 2048 y vocabulario de 248.320 tokens. Combina atencion lineal tipo Gated DeltaNet con atencion dispersa Qwen mas un indexer, e incorpora un experto compartido, routers, hyper-connections, proyecciones PLE, una cabeza de prediccion de siguiente token MTP (multi-token prediction) y una torre de vision, por lo que soporta entrada imagen-texto.

La cuantizacion se realizo con `intel/auto-round` mediante el algoritmo SignRound con 200 iteraciones de ajuste, en configuracion W4A16 con grupo de 128 y simetrica. El resultado se exporto en formato compressed-tensors (`pack-quantized`). Solo se cuantizaron las 40 capas de expertos enrutados (`mlp.experts.{i}.{gate,up,down}_proj`), representadas como `weight_packed` / `weight_scale` / `weight_zero_point`. El resto de componentes permanecen en BF16: tabla PLE, capa MTP, atencion lineal Gated DeltaNet, atencion dispersa Qwen mas indexer, experto compartido, routers, hyper-connections, proyecciones PLE, embedding de tokens, LM head y torre de vision. No se detalla en la informacion proporcionada el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo multimodal (image-text-to-text), con torre de vision integrada.
- Soporte de razonamiento extendido mediante `--reasoning-parser qwen4` en vLLM.
- Tool calling y function calling: `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Decodificacion especulativa con cabeza MTP (`num_speculative_tokens: 2`, `index_share_for_mtp_iteration: true`).
- Arquitectura MoE eficiente: 3.000 millones de parametros activos por token sobre 35.000 millones totales.
- Capacidad de contexto largo: las configuraciones de ejemplo arrancan con `--max-model-len 32768` y `--max-num-seqs 4`.
- Atencion hibrida (lineal + dispersa) para manejar secuencias largas con menor coste que atencion densa completa.
- Capacidades multilingues: no disponible en la informacion proporcionada (vocabulario de 248.320 tokens sugiere amplio soporte, pero no se confirma).

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto con una ventana de 32768 tokens en la configuracion de referencia, suficiente para conversaciones multi-turno y adjuntos visuales en un mismo hilo.
- Asistentes de razonamiento con herramientas: el soporte de `--enable-auto-tool-choice` y el parser `qwen4` permiten encadenar llamadas a funciones en flujos de varios pasos, con modo de razonamiento integrado.
- Procesamiento documental con imagenes: al incluir torre de vision, puede extraer informacion de capturas, formularios o diagramas y resumirla o estructurarla.
- Despliegue en hardware Intel Arc: el checkpoint esta pensado para vLLM-XPU sobre Arc Alchemist o Battlemage, permitiendo inferencia local sin GPU CUDA; se mide con tensor parallel 2 en varias tarjetas.
- Prototipado con decodificacion especulativa: la cabeza MTP integrada permite reducir la latencia por token mediante decodificacion especulativa especificada en `--speculative-config`.
- Investigacion de cuantizacion: el repositorio sirve como referencia reproducible de AutoRound W4A16 sobre un MoE multimodal, con revision fijada (`98de0d6ff...`) y pesos sin modificar.
- Escenarios con memoria de host limitada: el modo `--engram-config '{"disk_offload": true}'` evita copiar la tabla PLE de 40,96 GB en RAM del host, util en contenedores limitados a 44 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Solo se dispone de datos de rendimiento de inferencia reportados en la model card: con `--enforce-eager` activado el rendimiento cae a ~18-19 tok/s en la configuracion de una tarjeta Arc Pro B70 32 GB, por lo que XeWay recomienda no usar esa bandera y dejar activas las XPU graphs. No se ofrecen cifras de throughput ni de latencia con la configuracion optimizada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 65,9 GB en disco; en una tarjeta de 32 GB (Arc Pro B70) se ejecuta con `--gpu-memory-utilization 0.92` y tensor parallel 1, pero solo manteniendo la tabla PLE en disco (`disk_offload: true`).
- GPU soportadas: Intel Arc Alchemist (Arc Pro B70 32 GB) y Battlemage, bajo Linux. No se menciona soporte para GPUs NVIDIA o AMD en esta variante.
- Configuracion multi-GPU: la ejecucion standalone usa `--tensor-parallel-size 2` con dos tarjetas Intel Arc no ocupadas.
- Memoria de host: el contenedor Docker reserva 44 GB de RAM; la tabla PLE de 40,96 GB no se copia a RAM si se activa `disk_offload`.
- Almacenamiento: ~66 GB libres para el checkpoint.
- Despliegue: vLLM-XPU mediante el sidecar de XeWay 1.3.0 (`xeway_sidecar.py`) o directamente con la imagen `vllm/vllm-openai-xpu@sha256:2bc19772cd5db314baa35f49767cba2feb484bda3ce8920614e99ea0f4f93e03` (vLLM 0.35.0rc1.dev376+g899943466). No requiere imagen personalizada ni parches.
- Restricciones de flags: no usar `--enforce-eager` (desactiva XPU graphs) ni `--moe-backend marlin` (solo CUDA); XeWay rechaza ambos con error explicito.
- Otras vias: el autor publica variantes nativas INT4 (`XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4`), INT3 e INT2 para su runtime nativo sin GGUF.
- Latencia y throughput: no disponibles mas alla de la cifra de ~18-19 tok/s en modo degenerado con `--enforce-eager`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, base) | 35B totales / 3B activos | no disponible | referencia BF16, ~113,65 GB de pesos | Apache-2.0 | Hugging Face |
| Intel AutoRound W4A16 BF16PLE (upstream) | 35B / 3B activos | no disponible | peso 65,83 GB | Apache-2.0 | Hugging Face |
| Este repo (espejo XeWay, revision fijada) | 35B / 3B activos | no disponible (config. 32768) | peso 65,83 GB, ~18-19 tok/s en modo degenerado | Apache-2.0 | Hugging Face |
| XeWay AutoRound Native INT4 / INT3 / INT2 | 35B / 3B activos | no disponible | no disponible | Apache-2.0 (heredada) | Hugging Face |

Las diferencias entre el checkpoint de Intel y este espejo son documentales: pesos y cuantizacion son identicos; este anade la model card de XeWay, fija la revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` y conserva la licencia y el README original upstream. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Hardware restringido: solo soportado en Linux con GPU Intel Arc (Alchemist o Battlemage). No funciona en CUDA ni ROCm segun la informacion proporcionada.
- Requiere Docker y 44 GB de RAM de host reservados en el sidecar; con `disk_offload` la tabla PLE se lee desde disco, lo que puede afectar la latencia en sistemas con almacenamiento lento.
- Ambiguedad de parametros: la model card advierte de que el recuento de parametros (35B/3B) no esta verificado y que no debe usarse para inferir tamano de pesos ni VRAM; el peso real del repo es 65,9 GB.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad tras la cuantizacion, por lo que no hay datos sobre degradacion frente al BF16.
- Idiomas: la model card no enumera idiomas soportados.
- Contexto: la ventana maxima oficial del modelo no se indica; las pruebas arrancan con 32768 tokens, que puede no ser el maximo real.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse avisos de copyright y el fichero LICENSE; el README original de Intel se mantiene como `UPSTREAM_README.md`.
- Flags incompatibles: `--enforce-eager` colapsa el rendimiento y `--moe-backend marlin` no aplica en XPU; usar ambos conduce a errores o degradacion severa.
- Cuantizacion parcial: solo los expertos enrutados estan en 4 bits; el resto en BF16 implica que la memoria total sigue siendo alta (65,9 GB) y no cabe en tarjetas consumer pequenas sin offload.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Variante nativa INT4 de XeWay: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT4
- Variante nativa INT3 de XeWay: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT3
- Variante nativa INT2 de XeWay: https://huggingface.co/XeWay/Qwen4-35B-A3B-AutoRound-Native-INT2
- Libreria de cuantizacion auto-round: https://github.com/intel/auto-round
- Imagen Docker vLLM-XPU usada: vllm/vllm-openai-xpu@sha256:2bc19772cd5db314baa35f49767cba2feb484bda3ce8920614e99ea0f4f93e03
