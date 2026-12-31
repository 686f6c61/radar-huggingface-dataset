# yar3333/Muse-Glimmer-1.5-30B-assistant

## Resumen

Muse-Glimmer-1.5-30B-assistant es un modelo borrador (draft model) de decodificacion especulativa en formato DFlash2, desarrollado por el usuario yar3333 como re-subida del repositorio original `meta-models/Muse-Glimmer-1.5-30B-assistant`, que esta restringido geograficamente en algunas regiones. No es un modelo generativo autonomo: su funcion es acelerar la inferencia del modelo objetivo Muse Glimmer 1.5 30B en vLLM mediante el metodo `dflash`, prediciendo bloques de tokens que el modelo grande verifica en paralelo.

El borrador tiene 5 capas y aproximadamente 2,8 mil millones de parametros en bf16 (5,5 GB de pesos, 5,6 GB de repositorio), con un `block_size` de 16 tokens y una ventana deslizante de 2048. Se carga en vLLM como `DFlash2DraftModel` (clase `qwen3_dflash2/DFlash2Qwen3ForCausalLM`) junto al modelo objetivo. Es relevante para despliegues de inferencia de alto rendimiento porque duplica la velocidad de decodificacion en contextos cortos sin cambiar la calidad de la salida, ya que la verificacion la realiza el modelo grande.

El repositorio incluye `tokenizer.json`, `tokenizer_config.json` y `generation_config.json` copiados del modelo objetivo para permitir una carga autonoma en vLLM. La licencia es Apache-2.0, con la politica de uso `USAGE_POLICY.md` de Meta incluida sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas, variante DFlash2 draft (`qwen3_dflash2/DFlash2Qwen3ForCausalLM`) para decodificacion especulativa |
| Parametros totales | 2.772.159.744 (~2,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048; `block_size` de 16 tokens |
| Tipos de cuantizacion | bf16 en el repositorio publicado; no se documentan otras |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un borrador de tipo DFlash2 con 5 capas y ~2,8B parametros, disenado para actuar como modelo asistente en decodificacion especulativa. Utiliza `block_size` de 16 tokens y extrae caracteristicas de las capas `target_layer_ids` [1, 13, 25, 37, 49] del modelo objetivo, con una ventana deslizante de 2048. En vLLM se integra mediante la configuracion `--speculative-config` con `method: "dflash"` y `num_speculative_tokens: 16`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF, DPO o ajuste por preferencias. El autor indica que el borrador debe mantenerse en `num_speculative_tokens` = 16 (igual al `block_size` de entrenamiento); probo 8 y 24 y ambos resultaron mediblemente mas lentos, lo que sugiere que el modelo esta ajustado especificamente a un bloque de 16.

## Capacidades

- Prediccion de bloques de 16 tokens para decodificacion especulativa junto al modelo objetivo Muse Glimmer 1.5 30B.
- Integracion en vLLM (version 0.36 o superior) mediante `DFlash2DraftModel`.
- Soporte de carga autonoma gracias a los ficheros de tokenizer y configuracion de generacion incluidos.
- Compatibilidad con endpoints de text-generation-inference y API estilo OpenAI de vLLM (tags del Hub: `text-generation-inference`, `endpoints_compatible`).
- Aceleracion de decodificacion: x2 en contextos cortos (37 a 74 tokens/s) con aceptacion de aproximadamente 1,7-1,85 tokens por bloque de 16.
- Carga probada junto a `yar3333/Muse-Glimmer-1.5-30B-Uncensored-W8A16` en 4x AMD RX 7900 XTX (ROCm).
- No es un modelo de proposito general: no genera texto ni responde prompts de forma autonoma; hereda las capacidades del modelo objetivo en la practica.

## Casos de uso

- Servicio de inferencia acelerado con vLLM: desplegar Muse Glimmer 1.5 30B con `--speculative-config` apuntando a este borrador para multiplicar por dos la velocidad de decodificacion en prompts cortos, reduciendo coste por peticion en produccion.
- Plataformas de API estilo OpenAI: usar el endpoint compatible de vLLM con el borrador para servir el modelo objetivo a traves de clientes existentes, manteniendo la calidad gracias a la verificacion del modelo grande.
- Despliegue en hardware AMD (ROCm): el autor lo ha validado en 4x RX 7900 XTX, lo que lo convierte en una opcion recomendada para clusters con GPU AMD donde la decodificacion especulativa con borradores de cuantizacion puede ser el cuello de botella.
- Evaluacion comparativa de metodos especulativos: comparar `dflash` con otros metodos de vLLM (`eagle`, `ngram`, decodificacion especulativa clasica) midiendo tasas de aceptacion y throughput sobre el mismo modelo objetivo.
- Entornos geograficamente restringidos: el repositorio original de meta-models puede estar bloqueado en ciertas regiones; esta re-subida permite descargar el borrador y operar vLLM sin depender del repositorio restringido.
- Ajuste del hiperparametro `num_speculative_tokens`: el modelo sirve de punto de partida para experimentos de rendimiento en produccion; el autor documenta que fijarlo en 16 es optimo frente a 8 o 24.
- Pipelines de generacion por lotes con baja latencia: lotes de peticiones cortas en atencion al cliente o generacion de codigo pueden beneficiarse de la duplicacion de throughput medida, siempre que se disponga de GPU suficiente para el modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son los del autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de decodificacion (sin borrador) | 37 tok/s | Contexto corto, 4x AMD RX 7900 XTX |
| Velocidad de decodificacion (con borrador DFlash) | 74 tok/s | Contexto corto, 4x AMD RX 7900 XTX |
| Aceptacion | ~1,7-1,85 tokens por bloque de 16 | Con `num_speculative_tokens` = 16 |
| `num_speculative_tokens` optimo | 16 | 8 y 24 fueron mediblemente mas lentos |

## Requisitos de hardware

- Memoria de los pesos del borrador: 5,5 GB en bf16; el repositorio ocupa 5,6 GB. Ademas hay que sumar la memoria del modelo objetivo de 30B en el mismo servidor de inferencia.
- Configuracion probada por el autor: 4x AMD RX 7900 XTX con ROCm y el modelo objetivo `yar3333/Muse-Glimmer-1.5-30B-Uncensored-W8A16` (cuantizado W8A16).
- GPU NVIDIA: no hay pruebas publicadas; si el modelo objetivo cabe en A100, H100 o RTX 4090, el borrador anade ~5,5 GB de VRAM y deberia funcionar con vLLM siempre que la version sea >= 0.36.
- Opciones de despliegue: vLLM >= 0.36 con `--speculative-config '{"model":"yar3333/Muse-Glimmer-1.5-30B-assistant","method":"dflash","num_speculative_tokens":16}'`. No se documenta soporte en llama.cpp, Ollama ni TGI para el metodo dflash.
- Latencia y throughput: duplicacion de decodificacion en contexto corto (37 -> 74 tok/s) segun el autor; el throughput en contexto largo no se detalla, pero la ventana deslizante de 2048 del borrador sugiere menor beneficio en contextos muy largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yar3333/Muse-Glimmer-1.5-30B-assistant | ~2,8B (borrador DFlash2) | Ventana deslizante 2048, bloque de 16 | Decodificacion especulativa | Apache-2.0 | Hugging Face (repo publico) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | ~2,8B (borrador DFlash2) | Igual (es el original) | Decodificacion especulativa | Apache-2.0 | Hugging Face con restriccion geografica |
| meta-models/Muse-Glimmer-1.5-30B | 30B (modelo objetivo) | no disponible | Generacion de texto | no disponible | Hugging Face |
| Otros borradores de vLLM (p. ej. EAGLE) | no disponible | no disponible | Decodificacion especulativa | variable | Hugging Face |

La comparativa cuantitativa de rendimiento con otros metodos especulativos no esta disponible; el unico dato es la duplicacion de velocidad medida con DFlash2 en el hardware indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el borrador no genera contenido, pero su comportamiento depende del modelo objetivo.
- Riesgo de alucinacion: no aplica directamente, ya que la salida del borrador se verifica contra el modelo grande; el riesgo es el del modelo objetivo.
- El modelo solo funciona como asistente de un modelo objetivo compatible (Muse Glimmer 1.5 30B) y dentro de vLLM >= 0.36 con el metodo `dflash`; no es util de forma aislada.
- `num_speculative_tokens` debe fijarse en 16; otros valores reducen el rendimiento.
- No se documentan idiomas soportados ni cobertura multilingue; esto depende del modelo objetivo.
- El repositorio es re-subida de un modelo de meta-models; se apoya en la licencia Apache-2.0 del original e incluye la `USAGE_POLICY.md` de Meta sin cambios, que puede imponer restricciones adicionales de uso que deben revisarse antes de uso comercial.
- Datos de rendimiento limitados: solo hay resultados en ROCm con 4x RX 7900 XTX y contexto corto; no hay datos publicados en CUDA ni en contexto largo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- La model card advierte de que el repositorio original esta restringido geograficamente en algunas regiones; esta re-subida existe para mitigarlo, pero no esta respaldada oficialmente por meta-models.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yar3333/Muse-Glimmer-1.5-30B-assistant
- Repositorio original (restringido geograficamente): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo objetivo probado (Uncensored-W8A16): https://huggingface.co/yar3333/Muse-Glimmer-1.5-30B-Uncensored-W8A16
