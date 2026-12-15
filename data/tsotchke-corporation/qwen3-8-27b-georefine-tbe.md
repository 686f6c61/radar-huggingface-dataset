# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-TBE

## Resumen

GeoRefine Qwen3.8-27B TBE es una codificación de almacenamiento sin pérdida (bit-exact) de los pesos del modelo Qwen/Qwen3.8-27B, publicada por Tsotchke Corporation. No se ha entrenado ni modificado ningún peso: el bundle contiene el modelo de texto, el modelo de visión y los pesos MTP del modelo base, y el proceso de decodificación reproduce byte a byte cada tensor BF16 original. El formato propietario `georefine.tbe.serve.v1` reduce el payload de tensores de 55.562.855.904 bytes a 39.832.462.895 bytes (1,395× menos), con un tamaño total en disco de 39.856.482.250 bytes distribuidos en 20 shards de códec más manifiesto y ficheros auxiliares.

La relevancia de esta publicación es logística y de infraestructura: permite almacenar y transportar un modelo multimodal de 27B con un 28,3 % menos de espacio de tensores sin degradación de calidad, y ofrece un motor compatible que, según las mediciones del autor, mejora el throughput y reduce el pico de VRAM frente a la carga BF16 estándar. Es importante entender que no es un modelo cuantizado a 4 bits ni un checkpoint estándar de Hugging Face: los ficheros `shards/*.safetensors` son contenedores del códec y `transformers.from_pretrained` no puede cargar el repositorio directamente. El repositorio tiene 51 descargas y 5 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.8-27B: texto + visión + MTP); el bundle aplica un códec de compresión sin pérdida sobre los tensores |
| Parametros totales | 27B (según el nombre del modelo base); payload BF16 de 55.562.855.904 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor indica que 262k de contexto no ha sido verificado para este bundle) |
| Tipos de cuantizacion | no es cuantización: codificación sin pérdida (`georefine.tbe.serve.v1`, códec TBE); el autor indica explícitamente que no es un modelo de 4 bits |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 (códec y verificador); los pesos conservan la licencia y atribución de Qwen |
| Formato de pesos | Contenedores de códec `shards/*.safetensors` (no son shards estándar de HF); exportador CPU a BF16 safetensors estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.8-27B en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`, un modelo multimodal de tipo image-text-to-text con modelo de texto, modelo de visión y pesos MTP (multi-token prediction). Sobre ese checkpoint, Tsotchke Corporation aplica el códec GeoRefine TBE, que recodifica los tensores sin alterar su contenido: 1.199 de 1.199 tensores coinciden byte a byte con los del padre (492 tensores codificados y 707 tensores en bruto), y 10 de 10 sidecars (tokenizer, config, preprocesadores de visión y LICENSE del padre) también coinciden.

No hubo entrenamiento, fine-tuning ni RLHF/DPO asociados a esta publicación: el autor afirma explícitamente que no se entrenó ni alteró ningún peso. La innovación técnica es el propio códec de compresión sin pérdida y su verificador independiente en CPU, que valida los 18 shards del padre contra los SHA-256 LFS publicados por Hugging Face y cada tensor decodificado contra su original. En el motor medido, los logits del códec y de BF16 coincidieron bit a bit en 711 de 711 filas probadas; la decodificación especulativa y la greedy simple coincidieron en 442 de 442 ejecuciones del códec.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, tags `text-generation` y `conversational`).
- Comprensión de imágenes: el bundle incluye el modelo de visión y los preprocesadores del padre.
- Capacidades multilingües con soporte declarado para inglés, chino y otros idiomas.
- Decodificación especulativa con MTP: el autor reporta `spec_k=5` con secuencias de tokens idénticas a la decodificación greedy simple en las pruebas realizadas.
- Inferencia comprimida con backend GeoRefine TBE compatible; el paquete `FastSession`/`FastDecoder` incluye un tune para SM120 (RTX PRO 6000 Blackwell).
- Exportación a checkpoint BF16 estándar de Transformers mediante la herramienta CPU `georefine-export`.
- Verificación independiente de integridad bit-exacta mediante `georefine-verify`.
- No se declara soporte de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Distribución y almacenamiento de checkpoints en infraestructura propia: el bundle reduce el payload de tensores un 28,3 % (de 55,56 GB a 39,83 GB) manteniendo exactitud bit a bit, lo que abarata el almacenamiento y la transferencia de un modelo de 27B entre nodos o entornos.
- Inferencia multimodal en GPU de 96 GB: con el motor medido en una RTX PRO 6000 Blackwell, el pico de VRAM baja a 49,9–50,0 GB frente a 65,4–72,8 GB en BF16, lo que deja margen para lotes mayores o caché KV adicional en el mismo dispositivo.
- Servicio de generación de texto con requisitos de throughput: el autor mide 37,84 tok/s (códec) frente a 28,29 tok/s (BF16) en decodificación autorregresiva con batch 1, y 108,6 frente a 92,65 tok/s con decodificación especulativa k=5 sobre las filas 0–49 de GSM8K.
- Auditoría de integridad de pesos en pipelines de MLOps: el verificador CPU `georefine-verify` comprueba los 20 shards contra el manifiesto y cada tensor contra el padre, útil para certificar que un artefacto desplegado es idéntico al checkpoint upstream.
- Reconstrucción de un checkpoint estándar para entornos sin backend GeoRefine: `georefine-export` genera 20 shards safetensors ordinarios más `model.safetensors.index.json` y copia los ficheros de modelo y procesador de Qwen, para cargar con `AutoModelForMultimodalLM.from_pretrained` en sistemas con ~56 GB de almacenamiento libre.
- Investigación en compresión sin pérdida de pesos: el repositorio publica código Apache-2.0, wheels, checksums y recibos de ejecución (`FASTSESSION_RESULT.json`), lo que permite reproducir y comparar el códec frente a BF16 en el mismo motor.
- Pruebas de decodificación especulativa con MTP: el bundle conserva los pesos MTP del padre, por lo que sirve para evaluar `spec_k` y comparar paridad de secuencias generadas frente a decodificación greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son mediciones de runtime e integridad del propio bundle:

| Medicion | Resultado | Ambito |
|---|---|---|
| Bytes de tensores BF16 | 55.562.855.904 | Payload del padre |
| Bytes de tensores codificados | 39.832.462.895 | 1,395× menor |
| Tamano total en disco | 39.856.482.250 bytes | 20 shards + manifiesto + sidecars |
| Tensores verificados | 1.199/1.199 | 492 codificados + 707 en bruto, bytes exactos |
| Sidecars verificados | 10/10 | Tokenizer, config, preprocesadores de visión, LICENSE |
| Logits códec vs BF16 | 711/711 filas idénticas bit a bit | Motor medido |
| Paridad especulativa vs greedy | 442/442 ejecuciones | Códec |
| Decode autorregresivo | 37,84 vs 28,29 tok/s | Códec vs BF16, batch 1, RTX PRO 6000 Blackwell 96 GB |
| Decode especulativo k=5 | 108,6 vs 92,65 tok/s | GSM8K filas 0–49, 128 tokens generados |
| Pico de VRAM | 49,9–50,0 vs 65,4–72,8 GB | NVML high-water, códec vs BF16 |
| FastSession decode | 37,880 vs 28,288 tok/s (1,339×) | Wheel con tune SM120 |
| FastSession end to end | 32,314 vs 25,762 tok/s (1,254×) | 8 prompts fijos, paridad 8/8 |
| `glc-serve` fused | 14,95 vs 17,50 tok/s BF16 | Ruta HTTP estándar, 5/8 textos coincidentes |
| `glc-serve` exact | 7,99 tok/s | 8/8 textos y una imagen sintética coincidentes |

## Requisitos de hardware

- VRAM estimada para inferencia: el pico medido con el motor del autor es de 49,9–50,0 GB (códec) frente a 65,4–72,8 GB (BF16) en una RTX PRO 6000 Blackwell de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB es la única GPU con mediciones publicadas; el tune SM120 del wheel FastSession está específicamente optimizado para esa arquitectura.
- Cabe en GPU de consumo: el autor indica explícitamente que el encaje en una GPU de 24 GB no ha sido establecido para este bundle. Con 27B en BF16 y sin cuantización, no es esperable que quepa en GPUs de consumo actuales.
- Opciones de despliegue: backend GeoRefine TBE compatible (paquete `glc-serve`), wheel `FastSession`/`FastDecoder` con tune SM120, exportador CPU `georefine-export` a safetensors estándar para cargar con Transformers, y verificador CPU `georefine-verify`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,84 tok/s en decode autorregresivo y 108,6 tok/s con especulación k=5 en el motor medido; la ruta HTTP `glc-serve` rinde 14,95 tok/s en modo fused y 7,99 tok/s en modo exact. El rendimiento en otras GPUs no está verificado.
- Almacenamiento: el bundle ocupa ~39,86 GB en disco; la exportación a BF16 requiere ~56 GB de salida más un shard de códec como espacio temporal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GeoRefine Qwen3.8-27B TBE | 27B | no disponible | Códec TBE (no cargable directamente en Transformers) | Apache-2.0 / pesos Qwen | Bit-exacto frente al padre; 1,395× menos payload; motor propio con 37,84 tok/s medidos |
| Qwen/Qwen3.8-27B (padre) | 27B | no disponible | Safetensors BF16 estándar | Licencia Qwen | Carga directa en Transformers; pico de VRAM 65,4–72,8 GB y 28,29 tok/s en el mismo motor |
| Modelos cuantizados a 4 bits de la familia Qwen3.8-27B | 27B | no disponible | GGUF/AWQ/GPTQ (según proveedor) | Según proveedor | Menor huella de VRAM, pero con pérdida de precisión; el autor subraya que este bundle no es una cuantización |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento de tareas frente a alternativas; la única comparación cuantitativa publicada es la del bundle frente a su propio padre BF16 en el mismo motor.

## Limitaciones y advertencias

- No es un checkpoint estándar de Hugging Face: los ficheros `shards/*.safetensors` son contenedores del códec y `transformers.from_pretrained` no puede cargar el repositorio directamente.
- La inferencia comprimida exige un backend GeoRefine TBE compatible; sin él, solo se puede exportar a BF16 y se pierden las ventajas de almacenamiento y memoria.
- La exportación completa a 27B con `georefine-export` y su carga posterior en Transformers no estaba verificada en el momento de la publicación; solo se probó con un fixture sintético pequeño.
- Las mediciones de velocidad y VRAM son específicas de un motor, un lote 1 y una RTX PRO 6000 Blackwell; no hay datos para batch mayor que 1, contexto de 262k, GPUs de 24 GB ni coste por token.
- La ruta HTTP estándar `glc-serve` no es el motor rápido medido: en modo fused rindió 14,95 tok/s (por debajo de BF16) y solo coincidió en 5/8 textos; en modo exact coincidió en 8/8 pero a 7,99 tok/s.
- La coincidencia bit a bit de logits está garantizada únicamente en el motor medido; distintos motores pueden diferir por orden de operaciones y redondeo BF16.
- Los resultados rápidos en hardware distinto de SM120 no están verificados.
- El bundle no ha sido validado como servidor de inferencia por el verificador independiente, que es solo una herramienta de comprobación en CPU.
- No hay información sobre sesgos, riesgo de alucinación ni capacidades de tool calling más allá de lo heredado del modelo base Qwen3.8-27B, cuyos detalles no se incluyen en la información disponible.
- La licencia Apache-2.0 cubre el códec y el verificador; el uso de los pesos está sujeto a la licencia y atribución de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-TBE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GitHub de GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine
- Paquete `glc-loader` 1.1.1: https://pypi.org/project/glc-loader/1.1.1/
- Paquete `georefine-verify` 1.1.2: https://pypi.org/project/georefine-verify/1.1.2/
- Recibos de runtime FastSession: `verification/fastsession/FASTSESSION_RESULT.json` (en el repositorio del modelo)
- Código y wheel FastSession SM120: `software/fast-sm120/README.md` (en el repositorio del modelo)
- Paquetes de referencia Apache-2.0: `software/reference/README.md` (en el repositorio del modelo)
