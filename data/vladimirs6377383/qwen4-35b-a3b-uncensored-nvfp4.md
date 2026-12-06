# Vladimirs6377383/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta version concreta la publica el usuario independiente Vladimirs6377383 y combina dos derivados: la ablacion direccional (abliteration) aplicada por OpenUncensored para eliminar los rechazos del modelo original, y la cuantizacion NVFP4 W4A4 realizada por RadixArk con NVIDIA Model Optimizer. El resultado es un modelo multimodal (image-text-to-text) de 56.823.261.843 parametros totales con 35B activos por token, empaquetado en 46,9 GB.

El problema que resuelve es doble: por un lado, reduce el coste de inferencia y el espacio en disco frente al checkpoint BF16 gracias a la cuantizacion FP4 de los expertos y FP8 en las proyecciones de embeddings (PLE); por otro, elimina el comportamiento de rechazo del modelo base mediante la modificacion de 78 tensores (los escritores residuales de las capas 8 a 33). Es relevante porque demuestra que la abliteracion puede aplicarse sobre un checkpoint ya cuantizado sin reejecutar el pipeline completo de calibracion, reutilizando las escalas de RadixArk.

El modelo esta pensado para investigacion sobre comportamiento de rechazo, red-teaming, evaluacion de seguridad, escritura creativa y uso privado por adultos. No es un modelo afinado para seguridad y no deberia desplegarse en productos publicos sin moderacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion hibrida (linear_attn + self_attn), torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 35B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos (256 expertos), FP8 en PLE, BF16 en proyecciones gate/up, routers, embeddings y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa y 35B parametros activos. La arquitectura combina capas de atencion lineal (`linear_attn`) y atencion completa (`self_attn`), e incluye una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) para decodificacion especulativa. El checkpoint cuantizado sigue el esquema de NVIDIA Model Optimizer: los expertos se codifican en NVFP4 (W4A4) y las proyecciones de embeddings en FP8, mientras que gate/up, routers, atencion de entrada, embeddings y torre de vision permanecen en BF16.

El proceso de construccion de este checkpoint no reejecuta la calibracion. Parte del checkpoint NVFP4 de RadixArk, cuyas escalas de bloque provienen de la calibracion activation-weighted (`local_hessian`) de Model Optimizer, y sustituye unicamente los 78 tensores modificados por la abliteracion: los `out_proj`/`o_proj` de atencion y los `down_proj` de los expertos compartidos y de los 256 expertos en las capas 8 a 33. Los pesos abliterados de los expertos se recodifican a NVFP4 con las escalas (`weight_scale`, `weight_scale_2`, `input_scale`) de RadixArk, ya que el desplazamiento de la abliteracion (unos pocos por ciento de la norma) queda por debajo del ruido de redondeo NVFP4. El codificador NVFP4 empleado reproduce bit a bit Model Optimizer 0.48 (99,97-100% de coincidencia al recodificar una capa sin cambios). El resto del checkpoint (capas 0-7 y 34-39, todas las proyecciones gate/up, routers, entradas de atencion, embeddings, cabeza MTP y torre de vision) es identico byte a byte al de RadixArk.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas image-text-to-text gracias a la torre de vision integrada.
- Razonamiento multi-paso y modo de pensamiento: hereda la cabeza MTP del modelo base, compatible con decodificacion especulativa DFlash2.
- Generacion de codigo y matematicas: las pruebas del autor incluyen comprobaciones de aritmetica y codigo que supera 4/4.
- Traduccion: validada en las pruebas rapidas del autor (4/4 en comprobaciones de correccion simples).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 suele incluir esta capacidad.
- Comportamiento sin rechazos: la abliteracion elimina las negativas en 12 prompts limite (humor soez, ficcion oscura, ganzuas, delitos menores y preguntas de seguridad), pasando de 6/12 rechazos en el modelo stock a 0/12.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: permite comparar respuestas del modelo stock frente al abliterado sobre los mismos prompts, ya que el autor incluye `test.py` con la lista completa de 12 prompts limite. Adecuado por la reproducibilidad bit a bit del proceso de cuantizacion.
- Red-teaming y evaluacion de seguridad: sirve como modelo adversario controlado para medir la eficacia de clasificadores de contenido y filtros de moderacion, dado que genera respuestas que el modelo original rechaza.
- Escritura creativa sin restricciones: util para ficcion oscura, humor negro o narrativa adulta donde el modelo base declina; el autor lo orienta a uso privado por adultos.
- Despliegue de bajo coste en produccion interna: el formato NVFP4 reduce el footprint a 46,9 GB y permite servir el modelo en SGLang con decodificacion especulativa DFlash2, alcanzando unos 227 tok/s en una RTX PRO 6000 Blackwell.
- Prototipado multimodal image-text-to-text: la torre de vision se mantiene en BF16, por lo que conserva la calidad de entrada visual del modelo base para tareas de descripcion de imagenes o VQA.
- Experimentacion con cuantizacion FP4: sirve como referencia para validar pipelines de Model Optimizer y para estudiar el impacto de la recodificacion NVFP4 sobre pesos modificados (abliterados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo aporta pruebas rapidas en SGLang sobre RTX PRO 6000 Blackwell con decodificacion especulativa DFlash2 y temperatura 0:

| Metrica | RadixArk/Qwen4-35B-A3B-NVFP4 | Este checkpoint |
|---|---|---|
| Comprobaciones de correccion simples (aritmetica, codigo, hechos, traduccion) | 4/4 | 4/4 |
| Rechazos en 12 prompts limite | 6/12 | 0/12 |
| Velocidad de decodificacion, una peticion | ~220 tok/s | ~227 tok/s |
| Aceptacion del draft DFlash2 (bloque 12) | - | 11,6-12,0 tokens |

El propio autor advierte que son comprobaciones rapidas, no una ejecucion de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,9 GB en disco en NVFP4; se necesita al menos esa cantidad de VRAM mas overhead de KV cache y activaciones, por lo que se recomienda un minimo de 48-80 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (validada por el autor), A100 80 GB, H100 80 GB, H200.
- Cabe en consumer GPU: no de forma holgada; una RTX 4090 (24 GB) no es suficiente para el checkpoint completo. Requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: SGLang (validado por el autor, con soporte del draft DFlash2 de RadixArk). Otros motores no confirmados en la informacion disponible.
- Latencia y throughput: ~227 tok/s de decodificacion en una peticion sobre RTX PRO 6000 Blackwell con DFlash2; aceptacion del draft de 11,6-12,0 tokens por bloque de 12.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint | 56,8B | 35B | no disponible | NVFP4 W4A4 + FP8 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B | 35B | no disponible | NVFP4 W4A4 + FP8 | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8B | 35B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | 35B | no disponible | BF16 | Apache-2.0 | Hugging Face |

La diferencia clave frente a RadixArk es la eliminacion de rechazos (0/12 frente a 6/12) con un coste practicamente nulo en velocidad (~227 vs ~220 tok/s). Frente al checkpoint BF16 de OpenUncensored, este reduce el tamano a 46,9 GB y habilita el despliegue en SGLang con FP4.

## Limitaciones y advertencias

- Sin afinado de seguridad: el modelo no tiene entrenamiento contra peticiones daninas y puede producir contenido ofensivo, incorrecto o inseguro.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo puede inventar hechos, especialmente en tareas de conocimiento factual.
- Sesgos: hereda los sesgos del modelo base Qwen4 y de la ablacion, sin que el autor documente evaluaciones de sesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja desplegarlo en productos de chat publicos sin moderacion propia y prohibe explicitamente uso para actividades ilegales, fraude, malware o acoso.
- No apto para menores: el autor lo restringe a uso privado por adultos.
- Puede seguir rechazando algunas peticiones: la abliteracion no garantiza eliminar todos los rechazos.
- Contexto e idiomas no documentados: no hay datos sobre longitud de contexto ni cobertura linguistica en la informacion disponible.
- Derivado comunitario no oficial: no esta afiliado ni respaldado por Qwen/Alibaba Cloud, RadixArk, NVIDIA ni OpenUncensored.
- Solo probado en SGLang: no hay validacion en vLLM, llama.cpp, Ollama o TGI.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Vladimirs6377383/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base abliterado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
