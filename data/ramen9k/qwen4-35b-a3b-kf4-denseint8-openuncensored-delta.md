# ramen9k/Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta

## Resumen

Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta es un kit de construccion, no un checkpoint listo para usar, publicado por el usuario ramen9k a partir del modelo base Qwen/Qwen4-35B-A3B. Su proposito es aplicar la edicion de abliteracion de 78 tensores de OpenUncensored/Qwen4-35B-A3B-Uncensored sobre el pack cuantizado de fabrica Qwen4-35B-A3B-KF4-DenseINT8-QEngine de bpx03, sustituyendo unicamente los tensores afectados por la edicion en lugar de recuantizar todo el modelo.

El enfoque invertido del kit permite conservar la cuantizacion calibrada de fabrica en aproximadamente el 96 % de los tensores del checkpoint y recuantizar solo los 78 tensores modificados (3,5 % por numero, en torno al 5 % por bytes, unos 2,3 GB de un pack de 44 GB). Los tensores editados presentan un error de cuantizacion relativo-RMS agregado de aproximadamente 9,05 % frente al 9,40 % del GPTQ de fabrica en esos mismos tensores, y el modelo resultante supero todas las pruebas de servicio a velocidad equivalente al pack sin editar.

Es relevante porque documenta una ruta reproducible para derivados sin censura sobre modelos MoE cuantizados cuando no existe un convertidor oficial para ese tamano, y porque detalla de forma transparente que partes del checkpoint permanecen byte a byte identicas al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion lineal Gated-DeltaNet y atencion dispersa (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KF4-DenseINT8 (formato A-KF de QEngine); RTN con barrido de escala por grupo en los 78 tensores editados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | KF4 / A-KF (QEngine); incluye payloads preconstruidos y `edit.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros totales y 3B activos que combina atencion lineal Gated-DeltaNet con atencion dispersa, expertos enrutados y expertos compartidos, ademas de una torre de vision, un drafter DFlash2 y una cabeza MTP. El kit no entrena ningun modelo: aplica una edicion direccional de rango 2 de estilo abliteracion sobre 78 tensores de las capas 8 a 33, con la formula W' = W - 1,5 * B * B^T * W, donde B es una base de 2 columnas sobre tensores de 2048 dimensiones.

La edicion cubre 26 tensores `mlp.experts.down_proj` fusionados de expertos enrutados (los 256 expertos, capas 8-33), 20 tensores `linear_attn.out_proj` de Gated-DeltaNet, 6 tensores `self_attn.o_proj` de atencion dispersa y 26 tensores `mlp.shared_expert.down_proj`. Todo lo demas (router, tabla de n-gramas, cabeza MTP, drafter DFlash2, torre de vision, lm_head, embeddings y capas 0-7 y 34-39) es byte a byte identico al pack de fabrica. La recuantizacion de los 78 tensores editados se realizo con RTN y barrido de escala por grupo, sin calibracion GPTQ propia. El drafter DFlash2 se entreno sobre el tronco sin editar, por lo que la aceptacion de borradores sobre un tronco editado se midio como riesgo abierto y se confirmo que se mantiene.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4-35B-A3B (capacidades heredadas del base, no documentadas en detalle en la ficha).
- Edicion de abliteracion orientada a reducir rechazos (comportamiento "uncensored"), sin etapa de estilo adicional, por lo que no anade efectos secundarios de ajuste de estilo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales: torre de vision y cabeza MTP presentes en el pack de fabrica sin modificar; modo thinking: no disponible.
- El lm_head y la cabeza de salida permanecen intactos (bytes de fabrica).

## Casos de uso

- Investigacion sobre abliteracion y edicion de pesos: el kit permite reproducir y auditar una edicion direccional de rango 2 sobre un MoE cuantizado sin recalibrar el modelo completo, comparando error de cuantizacion y comportamiento antes y despues.
- Evaluacion de derivados sin censura en produccion: sirve para medir si una edicion de 78 tensores sobre un pack cuantizado mantiene las puertas de servicio (calidad y velocidad) del pack original antes de adoptar un derivado en un pipeline.
- Despliegue en una sola GPU de 24 GB: el pack resultante esta documentado para servirse en una RTX 3090 de 24 GB con QEngine 1.7.4, lo que permite ejecutar un MoE de 35B en hardware de consumo.
- Comparativa A/B de rutas de cuantizacion: permite contrastar la ruta de injerto (recuantizar solo los tensores editados con RTN) frente a la ruta de recuantizacion completa con el convertidor oficial de QEngine 2.2.0 para modelos de 35B.
- Integracion en pipelines de investigacion sobre seguridad de modelos: al mantener el 96 % de los tensores byte a byte identicos, facilita aislar el efecto de la edicion en evaluaciones de sesgo y rechazo.
- Servicio multi-turno con contexto largo: no disponible, ya que la longitud de contexto del modelo base no se documenta en la informacion proporcionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son internos del kit:

| Metrica | Valor |
|---|---|
| Error de cuantizacion relativo-RMS agregado (tensores editados, RTN) | ~9,05 % |
| Error de cuantizacion relativo-RMS agregado (tensores editados, GPTQ de fabrica) | ~9,40 % |
| Tensores editados | 78 de 2.214 (3,5 %) |
| Bytes editados | ~2,3 GB de 44 GB (~5 %) |
| Coincidencia byte a byte al reconstruir desde stock + edit.safetensors | 6 % (descartado por no ser exacto) |
| Puertas de servicio | superadas a velocidad equivalente al pack sin editar |
| Aceptacion del drafter DFlash2 sobre tronco editado | se mantuvo (sin cifra publicada) |

## Requisitos de hardware

- VRAM estimada para inferencia: el pack de fabrica ocupa 44 GB; bpx03 lo documenta para una tarjeta de 24 GB o dos tarjetas (sin necesidad de P2P). QEngine 2.0.0+ selecciona automaticamente modos de VRAM reducida para tarjetas de 8, 12 y 16 GB, a menor velocidad.
- GPU recomendadas: RTX 3090 de 24 GB (unica configuracion medida por el autor, un solo flujo, temperatura 0). El servidor QEngine avisa de que los motores se prueban en 2 y 3 GPU, pero esa advertencia se refiere a rutas multi-GPU, no a una restriccion del pack.
- Cabe en GPU de consumo: si, en una RTX 3090 de 24 GB; tambien en tarjetas de 8, 12 y 16 GB con los modos de VRAM reducida de QEngine 2.0.0+.
- Opciones de despliegue: QEngine >= 1.7.3 (medido en 1.7.4) para el formato A-KF; versiones anteriores rechazan la carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; se indica paridad de velocidad con el pack sin editar en un solo flujo y una sola tarjeta.
- Espacio temporal: ~15 GB para la descarga BF16 (14,5 GB) o 3,4 GB si se usan los payloads preconstruidos; Python 3 y numpy para las herramientas.
- El servicio multi-tarjeta y multi-slot no esta probado con el injerto (el drafter DFlash2 y las rutas de cache de expertos solo se validaron en una tarjeta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta (este kit) | 35B totales / 3B activos | no disponible | sin benchmarks publicos; paridad de velocidad con el pack de fabrica | apache-2.0 | Hugging Face, kit de construccion |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | Hugging Face |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine (pack de fabrica) | 35B totales / 3B activos | no disponible | sin benchmarks publicos; referencia de velocidad del kit | sin etiqueta explicita (tratado como Apache-2.0 de buena fe) | Hugging Face, 44 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | Hugging Face, pesos BF16 y edit.safetensors |

## Limitaciones y advertencias

- No es un checkpoint: es un kit de construccion que requiere el pack de fabrica de 44 GB de bpx03 y QEngine >= 1.7.3 para servir el formato A-KF.
- Proyecto de escala personal: construido y medido por una sola persona en dos maquinas domesticas durante una noche, sin auditoria externa.
- La cadena de licencias no es legalmente solida: bpx03 no etiqueta licencia explicita; el autor recomienda tratar toda la cadena como Apache-2.0 de buena fe porque el modelo base es Apache-2.0.
- Solo se ha medido la configuracion de una tarjeta y un flujo; el rendimiento multi-tarjeta y multi-slot no esta validado.
- El drafter DFlash2 se entreno sobre el tronco sin editar; su aceptacion sobre el tronco editado se midio y se mantuvo, pero sigue siendo un riesgo abierto.
- La reconstruccion de tensores desde stock + edit.safetensors no es byte a byte exacta (6 % de coincidencia), por lo que el kit descarga los tensores publicados por OpenUncensored.
- La recuantizacion de los 78 tensores editados usa RTN, no GPTQ, por lo que su comportamiento fuera de las metricas medidas no esta caracterizado.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles.
- El modelo es un derivado sin censura; el autor no documenta evaluaciones de seguridad ni de contenido generado.

## Enlaces

- Hugging Face del kit: https://huggingface.co/ramen9k/Qwen4-35B-A3B-KF4-DenseINT8-OpenUncensored-Delta
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edicion de abliteracion de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Pack de fabrica de bpx03: https://huggingface.co/bpx03 (referencia citada en la model card; URL exacta del pack no disponible)
