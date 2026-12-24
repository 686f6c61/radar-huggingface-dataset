# Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD

## Resumen

NemoChonk-Flash-422B-IQ3R-RAD es un contenedor de pesos cuantizados en formato `.rad` del modelo multimodal de tipo mezcla de expertos Mistral 5 NemoChonk Flash en su variante de vista previa (422,1B parametros totales y 24,1B activos), publicado por el usuario Pearcenator. El modelo original lo desarrolla Mistral AI y procesa entradas de imagen y texto para generar texto, con una torre de vision Pixtral de 30 capas integrada en la arquitectura.

La aportacion de este repositorio no es el entrenamiento del modelo, sino la cuantizacion: una banda por capas en `IQ3R` (3,52 bits por peso en texto y 3,59 bits por peso en total) combinada con un tronco en `IQ8R` rotado, una cabeza de salida `output.weight` en `int8` sin rotar y una cabeza MTP en `IQ8R`. El contenedor ocupa exactamente 176,27 GiB (`189.270.589.440` bytes) y esta pensado para servir con Radiance v2.10.1 (ABI 51) sobre GPU AMD RDNA4 (`gfx1201`), tipicamente cuatro Radeon AI PRO R9700 de 32 GB en tensor parallel 4.

Es relevante ahora porque demuestra que un MoE de 422B puede ejecutarse en cuatro GPU de consumo profesional de 32 GB con 118 GiB de VRAM activa y el resto en DDR4 fijada, manteniendo una divergencia de KLD de 0,009472 nats frente al oraculo nativo MXFP4 y una decodificacion de 138,4 tok/s en flujo unico. El autor marca el repositorio como movido y recomienda la variante podada en GPTQ de 165,60 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con torre de vision Pixtral de 30 capas y cabeza MTP |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 256K por defecto; hasta 1M con `--kv-streaming on` y 8 carriles (4x R9700 + 256 GB de RAM) |
| Tipos de cuantizacion | `IQ3R` (IQR-V4, `tcq=16`, `tcq_code=mad`, `fwht128`), `IQ8R` con `group=128`, `int8` con `group=128` en la LM head, `fp8` para la KV cache |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (categoria `other`) |
| Formato de pesos | `.rad` (contenedor Radiance); repositorio de 378,5 GB |

Detalles adicionales del contenedor: el archivo principal `nemochonk-flash-422b-iq3r-s.rad` pesa 176,27 GiB con SHA-256 `139fd326e46b6824b2c8accd8fd15d8eab17df59dca89016c173730802e85f9c`, y el auxiliar `nemochonk-draft-vocab.txt` (1.720.082 bytes) contiene la lista corta de tokens para el borrador MTP sobre el vocabulario Tekken v15 de 262.144 tokens.

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral con 422,1B parametros totales y 24,1B activos por token, lo que da una relacion de activacion cercana al 5,7 %. La arquitectura incluye una torre de vision Pixtral de 30 capas para entradas imagen-texto y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa acoplada. Sobre esa base, este repositorio aplica una cuantizacion por bandas: los expertos de las bandas de entrada y salida (`blk.1..11` y `blk.82..91`) usan `u4` y los de las capas centrales (`blk.12..81`) usan `u3`, todo con trellis, transformada Walsh-Hadamard de 128 puntos y calibracion Hessiana `EXPCALIB` contra el oraculo nativo MXFP4 de nivel 0. El tronco se cuantiza en `IQ8R` rotado con `group=128` en `gdp_out` para tensor parallel 4, la `output.weight` queda en `int8` sin rotar y la cabeza MTP en `IQ8R`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO en el modelo base. La verificacion publicada compara el contenedor con el oraculo nativo MXFP4 de 224,5 GiB sobre 16 documentos multitarea retenidos y el vocabulario completo de 262.144 tokens en `tp=4` con `tp-wire: exact`: KLD mediana de 0,009472 nats, KLD media de 0,015013 nats, p99 de 0,087173 nats, perplejidad de 11,7768 y determinismo greedy de 300 de 300 respuestas identicas bit a bit. La paridad de decodificacion especulativa con `num-speculative-tokens: 3` es exacta frente a `spec: 0` en modo greedy.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre contexto largo, hasta 256K tokens por defecto y 1M con streaming de KV en 8 carriles.
- Procesamiento de imagen y texto (`pipeline: image-text-to-text`) mediante la torre de vision Pixtral de 30 capas.
- Generacion de codigo y edicion de archivos; en BetterBench 0.6.1 las cargas de `code`, `json` y `file_edit` figuran entre las de mayor velocidad de decodificacion.
- Razonamiento matematico, con 163,6 tok/s en la categoria `math` en el banco de pruebas del autor.
- Decodificacion especulativa con cabeza MTP acoplada y lista corta de vocabulario de 49.152 tokens por defecto, con verificacion sin perdida del tronco.
- Ejecucion en tensor parallel 4 con cableado exacto (`tp-wire: exact`) y colocacion de expertos en capas (`expert_tiered`).
- Inferencia determinista en modo greedy en las pruebas publicadas (300 de 300 respuestas identicas).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo sostiene conversaciones multi-turno con hasta 256K tokens de contexto, de modo que se puede adjuntar el historial completo del cliente, el catalogo de productos y la documentacion interna sin troceado ni resumen previo.
- Edicion de codigo asistida en repositorios medianos: con 153,4 tok/s en tareas de `file_edit` y 139,3 tok/s en `code` sobre 4x R9700, un asistente puede reescribir archivos completos dentro de la ventana de contexto y devolver parches en JSON (154,1 tok/s en `json`).
- Analisis de documentos con imagenes: la torre Pixtral de 30 capas permite digerir capturas, diagramas o facturas escaneadas junto con texto de referencia extenso, util para extraccion estructurada y generacion de informes.
- Resumen de documentacion tecnica larga: el modelo consigue 149,1 tok/s en `summarization` con una latencia de primer token de 127 ms en p50, adecuado para resumir manuales o expedientes por lotes.
- Razonamiento algebraico o financiero: la categoria `math` es la mas rapida del banco (163,6 tok/s) y el modo greedy es determinista, lo que facilita la reproducibilidad en calculos auditables.
- Despliegue en laboratorio de investigacion con GPU AMD: al caber en 4x R9700 de 32 GB con 118 GiB de VRAM activa y 58 GiB en DDR4 fijada, permite evaluar un MoE de 422B en hardware RDNA4 sin recurrir a H100 ni a servidores de 8 GPU.
- Generacion de codigo en produccion con concurrencia moderada: en c8 el sistema sostiene 221,8 tok/s agregados con 31,6 tok/s por peticion, cifra suficiente para un servicio interno de autocompletado o revision de codigo.

## Benchmarks y rendimiento

El autor publica resultados de BetterBench 0.6.1 (corpus v1.0, 29 prompts en 8 categorias, 2 pasadas de calentamiento y 5 medidas por categoria, `temp=1.0`, cache de prefijo fria) sobre 4x AMD Radeon AI PRO R9700 (`gfx1201`, 32 GiB GDDR6, PCIe 4.0 x16, 210 W y -70 mV, `tp-wire: exact`, `expert_tiered`, `kv-cache-dtype: fp8`, `embedding-placement: ram`, `prefill-span: 4`, `num-speculative-tokens: 3`, `draft-vocab-rows: 49152`). No se han publicado resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica (BetterBench 0.6.1, 4x R9700 TP4 a 210 W) | Valor |
|---|---|
| Decodificacion en flujo unico (mediana ponderada) | 138,4 tok/s |
| `math` / `json` / `file_edit` / `summarization` | 163,6 / 154,1 / 153,4 / 149,1 tok/s |
| `code` / `reasoning` / `chat` / `prose` | 139,3 / 127,3 / 123,2 / 118,8 tok/s |
| TTFT p50 en flujo unico / p99 en actualizacion | 127 ms / 22,1 ms |
| Concurrencia c1 / c4 / c8 / c16 (agregado, 32/32 OK) | 118,0 / 193,2 / 221,8 / 218,7 tok/s |
| Decodificacion mediana por peticion en c4 / c8 / c16 | 52,7 / 31,6 / 16,1 tok/s |
| Prefill frio 8K / 16K / 32K / 64K (mediana) | 3.112 / 3.097 / 3.174 / 3.405 tok/s |

| Metrica de calidad frente al oraculo MXFP4 nativo (224,5 GiB) | Valor |
|---|---|
| KLD mediana | 0,009472 nats |
| KLD media / p99 | 0,015013 / 0,087173 nats |
| Perplejidad (16/16 documentos) | 11,7768 |
| Determinismo greedy en TP4 | 300/300 respuestas identicas |
| Consistencia `s4` frente a `s1` (split por anchura) | 0,001651 nats |

## Requisitos de hardware

- VRAM activa: unos 118 GiB repartidos entre las cuatro GPU, con unos 58 GiB adicionales en DDR4 fijada (`host-pool-mib: 81920`) y 0 B de NVMe en la configuracion `expert_tiered`.
- Configuracion de referencia del autor: 4x AMD Radeon AI PRO R9700 (`gfx1201`, 32 GiB cada una) con 256 GB de RAM del sistema, que permite 256K de contexto por defecto o 1M con `--kv-streaming on`; con 128 GB de RAM el contexto baja a 131K.
- No cabe en GPU de consumo individual: 422,1B parametros y 176,27 GiB de pesos exigen agregar la memoria de cuatro tarjetas de 32 GB. No hay datos publicados para 4x 24 GB ni para configuraciones con GPU NVIDIA.
- Opciones de despliegue: Radiance v2.10.1 (`RAD_ABI_VERSION` 51) con Pearcenator/RadianceTP4-Lab v2.12.1 y ajustes TP4; no se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Consumo y rendimiento: 210 W por tarjeta con -70 mV; 138,4 tok/s en decodificacion de flujo unico, 127 ms hasta el primer token en p50 y 3.085 a 3.405 tok/s de prefill entre 8K y 64K de contexto.
- Nota de ajuste: el autor advierte que en RDNA4 con TP4 conviene mantener `shortcut-overlap` desactivado; el texto de la model card se corta en este punto.
- La variante podada en GPTQ que recomienda el autor rebaja el contenedor a 165,60 GiB y ocupa 4,04 GiB por tarjeta de KV en TP4, o 7,83 GiB por tarjeta en TP2 sobre 192 GiB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-RAD (este) | 422,1B / 24,1B | 256K (1M con streaming de KV) | 138,4 tok/s en flujo unico; KLD 0,009472 nats frente a MXFP4 nativo | `mistral-5-ecosystem-open-weight-license` | Hugging Face, contenedor `.rad`, 1.209 descargas |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (base) | 422,1B / 24,1B | No disponible | Oracion MXFP4 de referencia; sin metricas de velocidad publicadas aqui | `mistral-5-ecosystem-open-weight-license` | Hugging Face, pesos nativos de Mistral AI |
| `Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD` | No disponible (MTFP con poda sin perdida) | No disponible | 145,2 tok/s de decodificacion y 4.580 tok/s de prefill a 16K en TP4; 50,0 tok/s en TP2 | Licencia heredada del modelo base | Hugging Face, contenedor de 165,60 GiB |
| `Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD` | 95B / 7B (segun el nombre) | No disponible | No disponible | Licencia heredada del modelo base | Hugging Face, 54,93 GiB, 100 % en 4x 32 GB |

## Limitaciones y advertencias

- El repositorio esta marcado como movido y obsoleto: el propio autor recomienda la variante podada en GPTQ de 165,60 GiB para la mayoria de usos, y este contenedor queda como referencia `IQ3R-S` sin podar.
- La cuantizacion a 3,52 bits por peso introduce perdida frente al modelo original; la verificacion publicada se limita a KLD y perplejidad, no a evaluaciones de capacidad asincrona ni a tareas de razonamiento.
- Todos los numeros de velocidad se midieron en una configuracion muy concreta (4x R9700 a 210 W, `tp-wire: exact`, `expert_tiered`, KV en `fp8`) y no son extrapolables a otras topologias ni a otras GPU.
- Los pesos se distribuyen en formato `.rad` y dependen de Radiance v2.10.1 y de RadianceTP4-Lab; no es un formato portable a ecosistemas como llama.cpp, vLLM u Ollama sin una conversion adicional no documentada.
- La ventana de 1M de contexto depende de `--kv-streaming on` con 8 carriles y 256 GB de RAM; con 128 GB de RAM hay que conformarse con 131K.
- La licencia `mistral-5-ecosystem-open-weight-license` no es una licencia abierta estandar; las condiciones de uso comercial, redistribucion y atribucion deben consultarse en el archivo LICENSE.md del repositorio antes de adoptar el modelo en produccion.
- No se proporcionan datos sobre idiomas soportados, sesgos conocidos ni evaluaciones de alucinacion.
- La model card se trunca en la nota de ajuste de `shortcut-overlap` para RDNA4, de modo que las recomendaciones finales de configuracion no estan completas en el texto disponible.
- La torre de vision Pixtral esta cuantizada dentro del mismo contenedor; no se publica por separado la calidad de la rama de imagen frente al modelo original.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-RAD
- Variante podada en GPTQ recomendada: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Variante Nano de 95B en TP4: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Herramienta de servicio TP4: https://github.com/Pearcenator/RadianceTP4-Lab
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request 1 sobre radiance-nemochonk: https://github.com/constantix/radiance-nemochonk/pull/1
- Pull request 2 sobre radiance-nemochonk: https://github.com/constantix/radiance-nemochonk/pull/2
