# yargneirod/Mistral-5-Nano-Concise-v2-MXFP4-NInfer-all

## Resumen

Mistral-5-Nano-Concise-v2-MXFP4-NInfer-all es un artefacto de inferencia derivado de `detectivevoke/Mistral-5-Nano-Concise`, un fine-tune del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral. El artefacto ha sido generado por el usuario `yargneirod` mediante la herramienta `iamwavecut/ninfer-all` (version `2027-01-01.2`, commit `7d4cf9683c81`) con la receta `mistral5_mxfp4` y version de artefacto 4.

Se trata de una conversion declarada como "lossless" a formato NInfer-all v4, con cuantizacion MXFP4 para los pesos y un backbone en BF16 de 12 bits, empaquetada en un unico fichero de 61.874.556.160 bytes (aproximadamente 61,9 GB). Incluye el tokenizador Tekken v15, la plantilla de chat y un drafter MTP (multi-token prediction) integrado para decodificacion especulativa.

El modelo sigue la arquitectura del base NemoChonk-Nano-95B-A7B, un modelo Mixture of Experts de 95.000 millones de parametros totales y 7.000 millones activos, orientado a despliegue eficiente con residencia de expertos en host. Su relevancia practica reside en proporcionar un unico fichero listo para servir con `ninfer-serve`, con soporte de contexto configurable, KV cache en FP8 y modo de razonamiento con presupuesto de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de NemoChonk-Nano-95B-A7B |
| Parametros totales | 95.000 millones (segun nombre del modelo base) |
| Parametros activos | 7.000 millones (segun nombre del modelo base) |
| Longitud de contexto | Configurable en inferencia; el ejemplo de `ninfer-serve` usa `--max-context 8192` |
| Tipos de cuantizacion | MXFP4 (pesos) con backbone BF16 de 12 bits; KV cache opcional en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (2026 - Mistral), etiquetada como `other` |
| Formato de pesos | `.ninfer` (NInfer-all v4, fichero unico); manifiesto `.conversion.json` |

## Arquitectura y entrenamiento

El modelo es un MoE con 95B parametros totales y 7B activos, heredado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El artefacto distribuido no entrena pesos nuevos: aplica una conversion cuantizada a MXFP4 sobre el fine-tune `Mistral-5-Nano-Concise` (v2), que a su vez parte del modelo base de Mistral. La receta de conversion es `mistral5_mxfp4` con version de artefacto 4 de la herramienta `ninfer-all`.

La innovacion tecnica destacable del artefacto es su empaquetado para inferencia: fichero unico portable, tokenizador Tekken v15 embebido, plantilla de chat incluida y un drafter MTP incorporado para decodificacion especulativa. El ejemplo de arranque configura residencia de expertos en host (`--expert-residency host`) con cache de 31.000 MiB, KV cache en FP8, draft con 2 tokens, `draft-min-p 0.5` y lookup de n-gramas de orden 8, lo que indica un diseno orientado a reducir huella en VRAM a costa de transferir expertos desde memoria del sistema. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo configurable, con `reasoning-effort` (el ejemplo usa `low`) y presupuesto de tokens de razonamiento (`--default-thinking-budget 32`).
- Decodificacion especulativa MTP integrada (drafter embebido en el artefacto).
- Ajuste de estilo a respuestas concisas, segun el sufijo "Concise" del fine-tune.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de vision o audio: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Servicio de chat de baja latencia con respuestas concisas: el finetune "Concise" y el presupuesto de razonamiento limitado (`thinking-budget 32`, `reasoning-effort low`) encajan en escenarios donde se quiere reducir verbosidad.
- Despliegue en un nodo individual con GPU de VRAM limitada: la residencia de expertos en host con cache de 31.000 MiB permite ejecutar un modelo de 95B sin tener los pesos completos en GPU.
- Inferencia por lotes sobre corpus largos: el contexto es configurable y el formato de fichero unico simplifica el montaje de entornos reproducibles.
- Evaluacion comparativa de recetas MXFP4 frente a los pesos originales: al ser una conversion declarada lossless, sirve para medir el impacto real de la cuantizacion.
- Plataformas donde no hay soporte nativo de los formatos habituales: al no requerir safetensors ni GGUF, permite servir el modelo con `ninfer-serve` sin cadenas de conversion adicionales.
- Reduccion de ancho de banda en almacenamiento: un unico artefacto de ~61,9 GB frente a una distribucion de pesos multi-fichero simplifica copias y versionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Artefacto en disco: 61.874.556.160 bytes (aproximadamente 57,6 GiB / 61,9 GB).
- El ejemplo oficial usa `--expert-residency host` con `--expert-cache-mib 31000`, es decir, unos 30,3 GiB de cache de expertos en memoria del sistema; los expertos residen en RAM del host y se transfieren a demanda. La VRAM necesaria queda dominada por el backbone BF16 y la KV cache en FP8.
- Con `--max-context 8192` y KV cache FP8, la huella de VRAM es la del backbone y las capas activas, no la de los 95B completos, por lo que una GPU consumer de 24 GB (RTX 4090) es un objetivo plausible siempre que la RAM del host sea amplia; no se proporcionan numeros exactos de VRAM.
- GPU recomendadas: no disponibles en la fuente. El diseno de residencia de expertos en host sugiere que no se requieren aceleradores de datacenter con memoria masiva.
- Opciones de despliegue: `ninfer-serve` (runtime NInfer, libreria `ninfer`). No hay indicacion de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yargneirod/Mistral-5-Nano-Concise-v2-MXFP4-NInfer-all | 95B total / 7B activos | Configurable (ejemplo: 8192) | `.ninfer` (NInfer-all v4) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas, 0 likes |
| detectivevoke/Mistral-5-Nano-Concise | No disponible | No disponible | Pesos del fine-tune original | Mistral 5 Ecosystem Open-Weight License (heredada) | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B total / 7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

## Limitaciones y advertencias

- El artefacto pertenece a un usuario individual (`yargneirod`) con 0 descargas y 0 likes en el momento de la consulta; no es una publicacion oficial de Mistral.
- El formato `.ninfer` es propietario de la herramienta `ninfer-all`; fuera de `ninfer-serve` no hay indicacion de compatibilidad con otros runtimes.
- La licencia `Mistral 5 Ecosystem Open-Weight License` (`other`) impone sus propios terminos para uso comercial; hay que revisar `LICENSE.md` antes de usar en produccion.
- No hay datos de evaluacion publicados, ni de idiomas soportados, ni de sesgos; el riesgo de alucinacion no esta caracterizado.
- La cuantizacion MXFP4 se declara lossless, pero no se aportan mediciones que lo verifiquen frente a los pesos originales.
- El ejemplo de arranque limita el contexto a 8192 tokens; el maximo real de la arquitectura no se indica.
- El modo de razonamiento se lanza con presupuesto muy bajo (32 tokens), lo que puede degradar tareas de razonamiento complejas si no se ajusta.
- El identificador del modelo ("Mistral-5") y el nombre del base ("NemoChonk-Nano") no corresponden a nomenclatura estandar de Mistral; conviene verificar la procedencia antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yargneirod/Mistral-5-Nano-Concise-v2-MXFP4-NInfer-all
- Fine-tune base: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del conversor y runtime: https://github.com/iamwavecut/ninfer-all
