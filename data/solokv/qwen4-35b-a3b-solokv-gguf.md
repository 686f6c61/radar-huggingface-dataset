# solokv/Qwen4-35B-A3B-SoloKV-GGUF

## Resumen

Qwen4-35B-A3B-SoloKV-GGUF es una distribucion GGUF cuantizada (UD-Q4_K_M) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario solokv, que incorpora el mecanismo SoloKV de compresion de KV cache directamente dentro del archivo de pesos. El modelo base es un transformer MoE de 40 capas, de las cuales 10 son capas QSA de atencion completa, con 33.751.040 parametros en el checkpoint publicado (etiqueta aproximada de 35B totales y 3B activos, segun la nomenclatura del nombre).

La innovacion principal no reside en los pesos del modelo, sino en la gestion de la KV cache: SoloKV fusiona las 10 capas de atencion completa en una unica ranura compartida, reduciendo el consumo de la KV cache de atencion de 5.140,0 MiB a 313,2 MiB en contexto de 256K (una ratio nominal de 20x) con SoloKV-INT4 embebido, o a 591,3 MiB con SoloKV-FP8 (10x). Esto permite ejecutar el modelo con contexto completo de 256K en GPUs de consumo de 8 GB con descarga hibrida de la capa MoE a RAM del sistema, sin banderas adicionales en llama-server una vez habilitado SoloKV.

Es relevante ahora porque aborda uno de los cuellos de botella practicos de la inferencia de contextos largos en modelos abiertos: el crecimiento lineal de la memoria dedicada a la KV cache. Segun los datos del autor, la compresion apenas afecta a la calidad medida (WikiText-2 PPL de 6,4226 frente a 6,4656 del baseline sin compresion; GSM8K de 95/100 y HumanEval de 60/64), y el mecanismo es reversible mediante la variable de entorno SOLOKV_DISABLE=1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas, 10 de ellas capas QSA de atencion completa; KV cache compartida mediante SoloKV |
| Parametros totales | 33.751.040 (segun metadatos del Hub; la nomenclatura del nombre indica aproximadamente 35B totales) |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | UD-Q4_K_M para los pesos; SoloKV-INT4 (Q4_0) embebido en el GGUF principal; se incluyen sidecars SoloKV-FP8 (Q8_0) y SoloKV-INT4 (Q4_0) en solokv_caches/ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos (00001-of-00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de arquitectura Mixture-of-Experts, segun la nomenclatura habitual de la familia Qwen: aproximadamente 35B parametros totales con unos 3B activos por token. El autor indica 40 capas en total, de las cuales solo 10 son capas QSA de atencion completa; las 10 se consideran el objeto de la compresion SoloKV, que las fusiona en una unica ranura compartida de KV cache. No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica del pack es la implementacion SoloKV (asociada al trabajo DELOS): una cache KV compartida entre capas de atencion completa, cuantizada a INT4 o FP8, que se incrusta en el propio GGUF y se activa automaticamente con versiones de llama-server y llama-cli compatibles con SoloKV. El autor reporta una ratio nominal de compresion de 20x con SoloKV-INT4 y de 10x con SoloKV-FP8, con desactivacion reversible mediante SOLOKV_DISABLE=1 para recuperar el comportamiento de las 10 capas originales sobre el mismo archivo. El checkpoint GGUF usa la cuantizacion UD-Q4_K_M (un quant un-sloth de Q4_K_M) para los pesos y ocupa 23,9 GB en el repositorio.

## Capacidades

- Generacion de texto, razonamiento y matemáticas: el autor reporta 95/100 en GSM8K con la configuracion SoloKV-INT4 y 96/100 con la configuracion nativa.
- Generacion de codigo: 60/64 en HumanEval con SoloKV-INT4 y FP8, y 59/64 en la configuracion nativa.
- Recuperacion de informacion en contexto largo: 15/15 en las 15 celdas de NIAH entre 8K y 256K con todas las configuraciones evaluadas.
- Contexto extenso: ventana nominal de 262.144 tokens (256K).
- Decodificacion compatible con llama.cpp: el mecanismo SoloKV se activa automaticamente al cargar el GGUF con llama-server o llama-cli con soporte SoloKV.
- Modo baseline recuperable: al fijar SOLOKV_DISABLE=1, el archivo ejecuta la atencion original de 10 capas sin modificar los pesos.
- Capacidades de tool calling, agentes, multimodalidad y multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con historiales largos: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, y SoloKV reduce la KV cache de atencion a 313,2 MiB, lo que permite mantener sesiones extensas sin agotar la memoria de la GPU.
- Analisis de documentos largos en GPU de consumo: con `-ncmoe 40` y 8 GB de VRAM (p. ej. RTX 4060 8G) mas RAM del sistema, se puede ejecutar el modelo a contexto completo de 256K segun el autor (7.850 MiB de VRAM totales), habilitando resumen y QA sobre contratos, codigo o informes extensos.
- Asistente de programacion local: la puntuacion de 60/64 en HumanEval con SoloKV-INT4 lo hace adecuado para autocompletado y generacion de codigo en estaciones de trabajo sin GPU dedicada de gran memoria.
- Servicio RAG con contexto amplio: los 256K de ventana permiten inyectar muchos fragmentos recuperados en el prompt, y la KV cache reducida abarata el coste por peticion concurrente en servidores con multiples usuarios.
- Evaluacion de modelos MoE cuantizados: investigadores pueden usar el GGUF para reproducir los benchmarks del autor (WikiText-2, GSM8K, HumanEval, NIAH) y comparar SoloKV frente al baseline de 10 capas en el mismo archivo.
- Procesamiento de razonamiento matematico y resolucion de problemas: los resultados reportados en GSM8K (95/100) respaldan su uso en pipelines de resolucion de problemas de varios pasos, siempre con verificacion de resultados.
- Despliegue local de bajo coste: la posibilidad de fijar SOLOKV_DISABLE=1 permite alternar entre modo comprimido y baseline para validar la calidad en produccion sin cambiar de archivo.

## Benchmarks y rendimiento

Resultados reportados por el autor en llama.cpp con CUDA sobre A100-40GB:

| Configuracion | Ratio KV nominal | WikiText-2 PPL | GSM8K (100) | HumanEval (64) | NIAH 8K-256K (15 celdas) | KV cache de atencion a 256K |
|---|---|---|---|---|---|---|
| KV oficial de 10 capas (UD-Q4_K_M) | 1x | 6,4656 | 96/100 (96,0 %) | 59/64 (92,2 %) | 15/15 (100 %) | 5.140,0 MiB |
| SoloKV-FP8 (ranura compartida Q8_0) | 10x | 6,4025 | 96/100 (96,0 %) | 60/64 (93,8 %) | 15/15 (100 %) | 591,3 MiB |
| SoloKV-INT4 (ranura compartida Q4_0, embebida) | 20x | 6,4226 | 95/100 (95,0 %) | 60/64 (93,8 %) | 15/15 (100 %) | 313,2 MiB |

No se han publicado resultados de benchmarks comparativos con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM en contexto completo de 256K con SoloKV-INT4 y descarga hibrida de la MoE (`-ncmoe 40`): 7.850 MiB (7,67 GiB) de VRAM total, segun el autor; el resto del modelo reside en RAM del sistema.
- GPU consumer: cabe en RTX 4060 8G segun los datos del autor (combinando VRAM y RAM del sistema). La model card indica que permite contexto de 256K en GPUs de 8 GB.
- GPU de 24 GB o mas: la model card muestra el comando con descarga completa a GPU (`-ngl 99`) para contexto de 256K; no se especifica el reparto exacto de VRAM en ese caso.
- GPU de referencia para los benchmarks: A100-40GB en llama.cpp con CUDA.
- Opciones de despliegue: llama-server y llama-cli con soporte SoloKV; llama.cpp como runtime. No se mencionan otras herramientas (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Tamanio del repositorio: 23,9 GB (archivos GGUF divididos en dos partes).

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-SoloKV-GGUF | Baseline Qwen4-35B-A3B UD-Q4_K_M (10 capas) | SoloKV-FP8 (misma distribucion) |
|---|---|---|---|
| Parametros totales | 33.751.040 | aproximadamente 35B (nomenclatura) | 33.751.040 |
| Contexto | 262.144 tokens | 262.144 tokens | 262.144 tokens |
| KV cache de atencion a 256K | 313,2 MiB (SoloKV-INT4) | 5.140,0 MiB | 591,3 MiB |
| GSM8K | 95/100 | 96/100 | 96/100 |
| HumanEval | 60/64 | 59/64 | 60/64 |
| WikiText-2 PPL | 6,4226 | 6,4656 | 6,4025 |
| Licencia | apache-2.0 | apache-2.0 | apache-2.0 |
| Disponibilidad | GGUF en Hugging Face | derivado del modelo base Qwen | sidecar en solokv_caches/ |

No hay datos en la informacion proporcionada sobre otros modelos comparables de terceros.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado y actualizado el 1 de enero de 2027); la validacion comunitaria es nula a la fecha de esta ficha.
- Los benchmarks provienen exclusivamente del autor y no consta replicacion independiente.
- La activacion automatica de SoloKV requiere una version de llama-server o llama-cli con soporte SoloKV; con otras builds se ejecutaria el baseline de 10 capas.
- El despliegue en 8 GB depende de la descarga hibrida de la MoE a RAM del sistema (`-ncmoe 40`), lo que reduce el throughput frente a una descarga completa en GPU; no hay mediciones de latencia publicadas.
- La compresion a INT4 de la KV cache introduce una perdida minima pero medible (GSM8K 95/100 frente a 96/100 del baseline).
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera de los benchmarks reportados.
- Licencia apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se indican restricciones adicionales en la model card.
- El mecanismo SoloKV fusiona 10 capas de atencion en una ranura compartida; su comportamiento en tareas de recuperacion fina de contexto distinta de NIAH no esta documentado mas alla de los 15 casos reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio SoloKV e integracion con llama.cpp: https://github.com/Alexios-M/SoloKV
- Paper DELOS: https://doi.org/10.5281/zenodo.25782297
- Patrocinio del autor: https://ifdian.net/a/1024M
