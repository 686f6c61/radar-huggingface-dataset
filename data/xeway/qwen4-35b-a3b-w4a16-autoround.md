# XeWay/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

XeWay/Qwen4-35B-A3B-W4A16-AutoRound es un espejo fijado por XeWay del checkpoint cuantizado de Intel `intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound`, derivado del modelo base `Qwen/Qwen4-35B-A3B`. Se trata de un modelo MoE multimodal (image-text-to-text) de Qwen4 con 40 capas, 256 expertos enrutados por capa y 8 expertos activos por token, cuantizado en W4A16 con AutoRound para su despliegue sobre GPU Intel Arc mediante el sidecar vLLM-XPU de XeWay.

El checkpoint mantiene en BF16 todos los componentes sensibles a la precision (tabla de embeddings PLE n-gram de 40,96 GB, capa MTP, atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexador, experto compartido, routers, hyper-connections, proyecciones PLE, token embedding, LM head y torre de vision) y solo cuantiza a 4 bits las 40 capas de expertos enrutados. El resultado ocupa 65,83 GB frente a los ~113,65 GB del BF16, lo que permite ejecutarlo en configuraciones de una o dos tarjetas Intel Arc Pro B70 de 32 GB con descarga de la tabla PLE a disco.

Es relevante ahora porque demuestra un flujo de inferencia de un MoE multimodal de gran tamano sobre hardware Intel Arc en Linux con vLLM-XPU estandar, sin imagenes personalizadas ni parches, usando decodificacion especulativa MTP y parsers nativos de razonamiento y tool calling de Qwen4. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal: 40 capas, 256 expertos enrutados por capa, 8 expertos activos por token, hidden size 2048, atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexador, hyper-connections, capa MTP y torre de vision |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; el nombre indica 35B-A3B) |
| Parametros activos | No disponible de forma verificada (el nombre indica A3B, aproximadamente 3B activos) |
| Longitud de contexto | No disponible en la model card; en los comandos de ejemplo se usa `--max-model-len 32768` |
| Tipos de cuantizacion | AutoRound W4A16, grupo 128, simetrico, exportado como compressed-tensors (`pack-quantized`); solo `mlp.experts.{i}.{gate,up,down}_proj` en 4 bits, resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (14 archivos: 13 shards de modelo + `model_extra_tensors.safetensors`; 94.312 tensores) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE multimodal con 40 capas, 256 expertos enrutados por capa y 8 expertos activos por token, hidden size de 2048 y vocabulario de 248.320 tokens. Incorpora mecanismos híbridos: atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexador, hyper-connections, un experto compartido, proyecciones PLE, una capa MTP para prediccion del siguiente token y una torre de vision que habilita la modalidad image-text-to-text. Tambien incluye una tabla de embeddings PLE n-gram partida en 128 shards que ocupa aproximadamente 40,96 GB en BF16.

La cuantizacion fue generada con `intel/auto-round` mediante 200 iteraciones de ajuste SignRound en modo W4A16 con grupo de tamano 128 y simetria, y exportada en formato compressed-tensors (`pack-quantized`). Solo las 40 capas de expertos enrutados se empaquetan en 4 bits con `weight_packed`, `weight_scale` y `weight_zero_point`; el resto de componentes permanece en BF16. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO.

El repositorio de XeWay es un espejo con la revision `98de0d6ff9b8407189f1f2c6d505c1c3243fdb3d` fijada, sin cambios en pesos ni cuantizacion, y anade la model card, la licencia y las notas del tokenizer. El despliegue recomendado emplea el sidecar vLLM-XPU con la imagen `vllm/vllm-openai-xpu` (vLLM 0.35.0rc1.dev376+g899943466), decodificacion especulativa MTP con 2 tokens especulativos, parsers `qwen4` de razonamiento y tool calling, y `--engram-config '{"disk_offload": true}'` para leer de disco las filas necesarias de la tabla PLE.

## Capacidades

- Generacion de texto y razonamiento: el modelo soporta un modo de razonamiento con etiquetas think, gestionado por `--reasoning-parser qwen4`.
- Comprension de imagen y texto: pipeline `image-text-to-text` con torre de vision, aunque en los comandos de ejemplo se usa `--language-model-only`, lo que desactiva la torre de vision durante la inferencia de texto.
- Tool calling y function calling: soporte nativo mediante `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Decodificacion especulativa: capa MTP con 2 tokens especulativos e `index_share_for_mtp_iteration`.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Ejecucion de agentes: la combinacion de reasoning parser y tool call parser habilita flujos multi-paso, aunque no se documentan resultados especificos.
- Indexacion de contexto: atencion dispersa Qwen con indexador, orientada a contextos largos.
- Capacidad de ahorro de memoria: descarga a disco de la tabla PLE n-gram mediante `--engram-config '{"disk_offload": true}'`.

## Casos de uso

- Atencion al cliente multi-turno: el modelo puede gestionar conversaciones largas con hasta 32.768 tokens de contexto en la configuracion de ejemplo, manteniendo razonamiento con etiquetas think y llamadas a funciones para consultar sistemas internos via tool calling.
- Asistentes de codigo con herramientas: integrado en pipelines de CI/CD o IDEs, el modelo puede invocar herramientas (ejecucion de tests, lectura de ficheros, busqueda) mediante el parser de tool calls de Qwen4 y el parser de razonamiento.
- Analisis de documentos extensos con indexacion de contexto: las capas de atencion dispersa con indexador y la ventana de 32.768 tokens permiten resumir y responder preguntas sobre documentos tecnicos.
- Despliegue en entornos con GPU Intel Arc: es el escenario principal del checkpoint; el sidecar vLLM-XPU permite servir el modelo en Arc Pro B70 sin imagenes personalizadas ni parches.
- Investigacion de cuantizacion W4A16 en MoE: el checkpoint permite comparar la precision de Intel AutoRound frente a BF16 en tareas de razonamiento y generacion, con los expertos enrutados en 4 bits y el resto en BF16.
- Servicio multimodal en texto por omision: con `--language-model-only` se puede servir como endpoint compatible con OpenAI para texto y tool calling en una o dos tarjetas Arc.
- Evaluacion de rendimiento en XPU: el repositorio documenta mediciones comparativas de una frente a dos tarjetas con tensor parallel 2, util para dimensionar infraestructura Arc.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta mediciones de throughput de despliegue: con `--enforce-eager` el rendimiento cae a aproximadamente 18-19 tok/s en Intel Arc, por lo que se desactiva; no se proporcionan cifras de tokens por segundo ni latencias para configuraciones sin `--enforce-eager`.

## Requisitos de hardware

- GPU objetivo: Intel Arc en Linux (Alchemist o Battlemage); XeWay solo soporta Intel Arc.
- VRAM y memoria: el checkpoint pesa 65,83 GB en disco; el sidecar reserva 44 GB de RAM de host para Docker, pero la tabla PLE de 40,96 GB se lee de disco y no se copia a RAM de host.
- Configuracion de una tarjeta: Arc Pro B70 de 32 GB con `--tensor-parallel-size 1` y `--gpu-memory-utilization 0.92`; con 0.85 no queda memoria para KV cache en una tarjeta.
- Configuracion de dos tarjetas: tensor parallel 2 con `--gpu-memory-utilization 0.85`, `--max-model-len 32768` y `--max-num-seqs 4`.
- Almacenamiento: unos 66 GB libres en NVMe o SSD local; la model card prohibe CIFS/SMB/NFS para ejecuciones de cualificacion.
- Software: Docker, XeWay 1.3.0 con sidecar vLLM-XPU, imagen `vllm/vllm-openai-xpu@sha256:2bc19772cd5db314baa35f49767cba2feb484bda3ce8920614e99ea0f4f93e03` (vLLM 0.35.0rc1.dev376+g899943466).
- Flags criticos: `--trust-remote-code`, `--language-model-only`, `--dtype bfloat16`, `--engram-config '{"disk_offload": true}'`, `--speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'`, `--reasoning-parser qwen4`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`.
- Flags prohibidos: `--moe-backend marlin` (solo CUDA) y `--enforce-eager` (desactiva las XPU graphs y reduce el rendimiento a 18-19 tok/s).
- Latencia y throughput: no se proporcionan cifras detalladas salvo la caida con `--enforce-eager`.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Tamano de pesos | Contexto | Licencia | Hardware |
|---|---|---|---|---|---|---|
| XeWay/Qwen4-35B-A3B-W4A16-AutoRound | MoE multimodal Qwen4 | AutoRound W4A16 (expertos) + BF16 | 65,83 GB | 32.768 en config de ejemplo | Apache-2.0 | Intel Arc (vLLM-XPU) |
| Qwen/Qwen4-35B-A3B | MoE multimodal Qwen4 | BF16 | ~113,65 GB | No disponible | Apache-2.0 | No restringido |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | MoE multimodal Qwen4 | AutoRound W4A16 (expertos) + BF16 | No disponible | No disponible | Apache-2.0 | No especificado en esta ficha |
| XeWay/Model-INTx-Autoround | Pack de runtime nativo del mismo checkpoint | AutoRound4 expertos, MTP y vision nativos | No disponible | No disponible | No disponible | Intel Arc |

La ventaja principal frente al BF16 es la reduccion de peso de ~113,65 GB a 65,83 GB, lo que permite caber en una o dos tarjetas de 32 GB con descarga de PLE a disco. El coste es una ligera posible perdida de precision en las capas de expertos enrutados, cuyo impacto numerico no esta documentado.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado oficialmente; las cifras 35B y A3B provienen del nombre del modelo, no de metadata validada.
- Solo se cuantizan los expertos enrutados; la tabla PLE de 40,96 GB permanece en BF16 y su descarga a disco depende de almacenamiento local rapido. Las ejecuciones sobre red (CIFS, SMB, NFS) fueron mas lentas en decodificacion de un solo flujo.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- No se dispone de informacion lingueistica detallada; el soporte multilingue real no esta documentado.
- La inferencia con vision requiere no usar `--language-model-only`; la configuracion recomendada por XeWay lo activa, por lo que la torre de vision queda desactivada por omision.
- El despliegue esta restringido a Intel Arc en Linux; no hay soporte documentado para CUDA ni ROCm en este mirror.
- No se debe usar `--moe-backend marlin` (solo CUDA); el supervisor de XeWay lo rechaza.
- El checkpoint esta fijado a una revision especifica; cambios aguas arriba en el modelo base o en Intel AutoRound no se propagan automaticamente.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el `LICENSE` y el `UPSTREAM_README.md` incluidos en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint original de Intel: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Repositorio AutoRound: https://github.com/intel/auto-round
- Repositorio de runtime nativo de XeWay: `XeWay/Model-INTx-Autoround` (referencia en la model card; no se proporciona URL)
- Imagen de vLLM-XPU: `vllm/vllm-openai-xpu@sha256:2bc19772cd5db314baa35f49767cba2feb484bda3ce8920614e99ea0f4f93e03` (referencia en la model card; no se proporciona URL)
