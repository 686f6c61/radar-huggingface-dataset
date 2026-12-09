# ramen9k/Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta

## Resumen

Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta es un kit de construccion (build kit) publicado por el usuario ramen9k, no un checkpoint listo para usar. Su proposito es aplicar la edicion de abliteracion de OpenUncensored sobre el pack cuantizado Qwen4-35B-A3B-KF4-DenseINT8-QEngine de bpx03, reemplazando unicamente los 78 tensores que dicha edicion modifica y conservando el resto de bytes de fabrica. El modelo base subyacente es Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de 35B parametros totales y 3B activos, con licencia Apache-2.0.

El kit resuelve un problema concreto de infraestructura: no existe un conversor QEngine HF a kf4 para modelos de 35B (el importador de bpx03 solo cubre 27B), por lo que el flujo habitual de editar el modelo en BF16 y recuantizar todo el checkpoint es inviable. La solucion invierte el proceso: mantiene la cuantizacion calibrada de fabrica en aproximadamente el 96% de los tensores y recuantiza solo los 78 tensores editados mediante RTN con barrido de escala por grupo, obteniendo un error de cuantizacion agregado de aproximadamente 9,05% rel-RMS frente al 9,40% del GPTQ de fabrica en esos mismos tensores.

Es relevante por su enfoque metodologico (edicion selectiva sobre pesos cuantizados con verificacion de puertas de calidad y velocidad) y por documentar de forma transparente sus limites: proyecto de escala personal, construido en una noche sobre dos maquinas domesticas, con mediciones reales pero no auditadas por terceros y validadas unicamente en configuracion de una GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con atencion hibrida: Gated-DeltaNet (linear attention) y atencion dispersa; incluye cabecera MTP, drafter DFlash2 y torre de vision |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KF4-DenseINT8 (formato QEngine A-KF); tensores editados recuantizados en RTN con escala por grupo; GPTQ de fabrica en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | QEngine A-KF (pack de fabrica de 44 GB); payloads preconstruidos en `kf4-payloads/`; `edit.safetensors` para verificacion; tensores BF16 para las 52 piezas densas editadas |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35B parametros totales y 3B activos, que combina capas de atencion lineal Gated-DeltaNet con capas de atencion dispersa, e incorpora una cabecera MTP (multi-token prediction), un drafter DFlash2 para decodificacion especulativa y una torre de vision. La edicion de OpenUncensored es una modificacion direccional de rango 2 al estilo abliteration: para cada uno de los 78 tensores en las capas 8 a 33 se aplica `W' = W - 1.5 * B * B^T * W`, donde B es una base de 2 columnas sobre tensores de 2048 dimensiones. Los tensores afectados son 26 `mlp.experts.down_proj` fusionados (los 256 expertos, capas 8-33), 20 `linear_attn.out_proj` de Gated-DeltaNet, 6 `self_attn.o_proj` de atencion dispersa y 26 `mlp.shared_expert.down_proj`.

El kit no entrena nada: no se ejecuto calibracion GPTQ propia. La recuantizacion de los 78 tensores editados usa RTN (round-to-nearest) con barrido de escala por grupo, lo que explica que los tensores nuevos superen en error al GPTQ de fabrica (que recorta outliers con escalas a aproximadamente 0,92x absmax/8). El resto del checkpoint (router, tabla n-gram, cabecera MTP, drafter DFlash2, torre de vision, lm_head, embeddings, capas 0-7 y 34-39) es byte-identico al pack de bpx03. El lm_head no se toca, por lo que no hay efectos secundarios de style-tuning. Se descarto reconstruir los tensores editados desde stock mas `edit.safetensors` (verifica matematicamente pero solo coincide en un 6% de bytes) y se opto por descargar los tensores BF16 publicados por OpenUncensored.

## Capacidades

- Generacion de texto y razonamiento sobre una base MoE de 35B parametros con 3B activos.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Vision por imagen gracias a la torre de vision intacta del checkpoint de fabrica.
- Decodificacion especulativa mediante el drafter DFlash2 (entrenado sobre el tronco sin editar; su aceptacion sobre tronco editado fue medida y se mantuvo).
- Prediccion multi-token con la cabecera MTP.
- Comportamiento "uncensored": la edicion de abliteration reduce los rechazos del modelo en las capas 8-33.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration y edicion de pesos: el kit permite reproducir y auditar una edicion de rango 2 sobre un checkpoint cuantizado, comparando el error de cuantizacion resultante (9,05% rel-RMS) con el de fabrica (9,40%) en los mismos tensores.
- Desarrollo de tecnicas de "graft" sobre modelos cuantizados: sirve como referencia metodologica para aplicar ediciones a checkpoints cuantizados cuando no existe conversor desde el formato original, manteniendo el 96% de los tensores intactos.
- Despliegue en una unica GPU de 24 GB: el pack de fabrica esta documentado para una tarjeta de 24 GB o dos tarjetas (sin necesidad de P2P), lo que permite servir un MoE de 35B en hardware de consumo profesional como una RTX 3090.
- Experimentacion con modelos sin censura en entornos controlados: util para estudiar el comportamiento del modelo ante prompts que el modelo base rechazaria, con fines de investigacion sobre seguridad y alineamiento.
- Evaluacion de decodificacion especulativa sobre troncos editados: el kit aporta mediciones de aceptacion del drafter DFlash2 sobre un tronco modificado, relevante para quien disene pipelines de inferencia con drafters entrenados sobre pesos sin editar.
- Pruebas de vision sobre modelos cuantizados: la torre de vision intacta permite validar tareas multimodal en formato QEngine A-KF.
- Benchmarking de latencia y throughput en una sola tarjeta: el kit documenta paridad de velocidad con el pack sin editar en configuracion monoflujo y temperatura 0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta metricas internas de calidad de cuantizacion y de las puertas de serving:

| Metrica | Valor |
|---|---|
| Error de cuantizacion agregado (78 tensores editados, RTN) | ~9,05% rel-RMS |
| Error de cuantizacion GPTQ de fabrica (mismos tensores) | ~9,40% rel-RMS |
| Tensores editados / totales | 78 / 2214 (3,5%) |
| Bytes editados / totales | ~2,3 GB / 44 GB (~5%) |
| Coincidencia de bytes en reconstruccion desde `edit.safetensors` | 6% (descartado) |
| Velocidad de serving | paridad con el pack sin editar (medido en 1 GPU, monoflujo, temperatura 0) |

## Requisitos de hardware

- VRAM estimada para inferencia: el pack de fabrica ocupa 44 GB en disco; bpx03 lo documenta para una tarjeta de 24 GB o dos tarjetas (P2P no requerido). QEngine 2.0.0+ selecciona automaticamente modos de VRAM reducida para tarjetas de 8, 12 y 16 GB, con menor velocidad.
- GPU recomendadas: RTX 3090 de 24 GB (configuracion medida por el autor); dos tarjetas de 24 GB para despliegue multi-GPU (no validado con el graft).
- Cabe en GPU de consumo: si, en una RTX 3090 de 24 GB segun la documentacion de bpx03 y las mediciones del autor.
- Opciones de despliegue: QEngine >= 1.7.3 (las versiones anteriores rechazan el formato A-KF al cargar); medido en QEngine 1.7.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con el formato A-KF.
- Latencia y throughput: no se publican cifras absolutas; se reporta paridad de velocidad con el pack sin editar en monoflujo, una tarjeta y temperatura 0. El rendimiento multi-GPU y multi-slot no esta validado con el graft.
- Espacio temporal necesario: aproximadamente 15 GB para la descarga BF16 (14,5 GB) o 3,4 GB si se usan los payloads preconstruidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta (este) | 35B totales / 3B activos | no disponible | QEngine A-KF (kit) | Apache-2.0 | Kit de construccion, 0 descargas |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos | no disponible | QEngine A-KF | sin etiqueta explicita (tratado como Apache-2.0) | Checkpoint de fabrica, 44 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16 con `edit.safetensors` | Apache-2.0 | Modelo editado en BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (BF16) | Apache-2.0 | Modelo base original |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint listo para usar: es un kit que requiere el pack de fabrica de 44 GB, Python 3 con numpy y aproximadamente 15 GB de espacio temporal (o 3,4 GB con los payloads preconstruidos). Hay que copiar el pack a un directorio de staging y nunca hacer splice in place.
- Proyecto de escala personal: construido y medido por una sola persona en una noche sobre dos maquinas domesticas (una para codificacion en CPU, otra con RTX 3090 de 24 GB para serving). Los numeros son reproducibles con los datos incluidos pero no han sido auditados por terceros.
- Solo se ha validado la configuracion de una GPU, monoflujo y temperatura 0. El serving multi-GPU y multi-slot no esta validado con el graft; se espera que cargue, pero su throughput y metricas agregadas no deben tratarse como validados.
- La edicion de abliteration reduce los rechazos del modelo: puede generar contenido que el modelo base rechazaria. Requiere evaluacion de seguridad propia antes de cualquier uso en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una caracteristica heredada del modelo base y no se han publicado evaluaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan del modelo base Qwen4-35B-A3B.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: el modelo base y la edicion de OpenUncensored son Apache-2.0, pero el repositorio de bpx03 no lleva etiqueta de licencia explicita. El autor recomienda tratar toda la cadena como Apache-2.0 de buena fe, no como cobertura legal.
- El drafter DFlash2 fue entrenado sobre el tronco sin editar; su aceptacion sobre tronco editado se midio y se mantuvo, pero constituye un riesgo abierto para otras ediciones.
- Restricciones de version: QEngine anterior a 1.7.3 rechaza el formato A-KF al cargar.

## Enlaces

- Repositorio Hugging Face del kit: https://huggingface.co/ramen9k/Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion de abliteration de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pack de fabrica de bpx03: https://huggingface.co/bpx03 (pack `Qwen4-35B-A3B-KF4-DenseINT8-QEngine`, referencia citada en la model card)
