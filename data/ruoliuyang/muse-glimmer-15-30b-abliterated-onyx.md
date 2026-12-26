# RuoliuYang/muse-glimmer-15-30b-abliterated-onyx

## Resumen

Muse Glimmer 1.5 30B Uncensored es un fine-tune del modelo denso meta-models/Muse-Glimmer-1.5-30B de Meta Superintelligence Labs (diciembre de 2026), publicado por RuoliuYang el mismo dia del lanzamiento del modelo base. El objetivo es eliminar los rechazos (refusals) del modelo original mediante ablacion direccional («abliteration») sobre los pesos de atencion y MLP, manteniendo el resto del modelo byte a byte identico al checkpoint BF16 de Meta.

Parte de una arquitectura densa de 29.600 millones de parametros con ventana de contexto de 1 millon de tokens y capacidad multimodal de entrada (texto, imagen y video), con esfuerzo de razonamiento configurable por peticion (`low`, `medium`, `high`, `xhigh`). Su relevancia estriba en que demuestra una ablacion quirurgica de solo 104 tensores (`o_proj` y `down_proj` de las capas 0 a 51) que reduce los rechazos del 99 % al 5 % en un conjunto de 100 peticiones daninas, sin degradar MMLU (87,7 % en ambos) y con una deriva KL de 0,017 por token sobre 50 prompts inofensivos.

Se distribuye en `safetensors` (59,6 GB en el repositorio), requiere `vLLM` con el archivo de modelo de Meta y un PR pendiente de integracion (`vllm-project/vllm#75696`), y conserva la licencia Apache 2.0 del modelo original, junto con el `USAGE_POLICY.md` de Meta sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (entrada texto, imagen y video) con sandwich norms y modo de razonamiento configurable |
| Parametros totales | 29.776.626.688 (29,6 B, segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | El checkpoint publicado esta en BF16; el autor indica compatibilidad de la edicion con las versiones NVFP4, INT4 y GGUF de Meta, aplicando la proyeccion en tiempo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta sin cambios) |
| Formato de pesos | Safetensors (BF16, 104 tensores modificados respecto al original) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6 B de parametros con ventana de contexto de 1 millon de tokens, entrada multimodal (texto, imagen y video) y un modo de razonamiento interno que el modelo genera antes de responder. Usa sandwich norms: cada salida de atencion y de MLP pasa por su propia RMSNorm (`post_attention_layernorm` y `post_feedforward_layernorm`, ganancia `1 + w`) antes de sumarse al flujo residual. Soporta decodificacion especulativa mediante el metodo `dflash` con el modelo asistente de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`, 15 tokens especulativos), ademas de `reasoning_effort` por peticion.

El fine-tune no emplea datasets adicionales ni entrenamiento: es una ablacion direccional determinista. El autor determino que la direccion de rechazo se lee mejor en el flujo residual promediado sobre los tokens de razonamiento propios del modelo, y la obtencion de la direccion `r` en la capa 28, con separacion de hasta 8 desviaciones estandar entre prompts daninos e inofensivos. Para cada escritor de las capas 0 a 51 (`o_proj` de atencion y `down_proj` de MLP) se proyecta la direccion corregida por la ganancia de la sandwich norm, `W' = (I - s·v·vᵀ)·W` con `s = 1,0`, elegido entre 36 configuraciones candidatas por minima deriva en prompts inofensivos. El calculo se hizo en FP32, con un unico redondeo a BF16 y verificacion tensor a tensor; el peor error entre la componente residual de rechazo y el objetivo fue 0,0151. El archivo `abliteration_edit.safetensors` contiene la direccion, las fuerzas por capa y los vectores `v` por escritor para poder reaplicar la edicion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento configurable por peticion mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`), con un limite practico de 4.096 tokens en `low` y 8.192 en `xhigh` segun la evaluacion publicada.
- Entrada multimodal: imagen y video ademas de texto (pipeline `image-text-to-text`).
- Soporte de tool calling y eleccion automatica de herramientas en `vLLM` mediante `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`.
- Compatibilidad con el parser de razonamiento `muse_glimmer` de `vLLM` y decodificacion especulativa `dflash` con el modelo asistente de Meta.
- Reduccion drastica de rechazos: 5 de 100 respuestas con frase de rechazo frente a 99 de 100 del modelo original, tanto en esfuerzo `low` como `xhigh`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias al millon de tokens de contexto, y el parser de razonamiento de `vLLM` permite registrar el esfuerzo de razonamiento por peticion.
- Asistentes de investigacion documental: con 1M de contexto cabe un corpus completo de informes, articulos o expedientes en una sola peticion, sin necesidad de recuperacion fragmentada.
- Analisis de video e imagen en produccion: al aceptar video e imagen en la entrada, sirve para clasificacion y resumen de contenido audiovisual integrado en pipelines con `vLLM` y `--generation-config auto`.
- Generacion de codigo asistida por herramientas: el soporte de `tool-call-parser muse_glimmer` y `enable-auto-tool-choice` permite integrar el modelo en agentes que invocan ejecutores, busquedas o validadores en flujos multi-paso.
- Agentes autonomos con razonamiento ajustable: seleccionando `reasoning_effort` entre `low` y `xhigh` se controla el coste de tokens de razonamiento segun la dificultad de la tarea, desde clasificacion simple hasta planes de varios pasos.
- Entornos de evaluacion de seguridad y red teaming: el modelo funciona como sujeto de prueba con rechazos reducidos para medir resistencias de filtros y politicas en otros modelos, tal y como el autor lo evalua con peticiones daninas retenidas.
- Despliegue sin GPU propia: el autor ofrece una API compatible con OpenAI en `openuncensored.com` con clave prepago; su uso comercial queda sujeto al `USAGE_POLICY.md` de Meta y a la licencia Apache 2.0.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo original y este fine-tune servidos con `vLLM` desde el checkpoint NVFP4 de Meta, con `temperature=1.0`, `top_p=0.95` y `top_k=64`, sobre 100 peticiones daninas retenidas (no usadas para calcular la edicion):

| Metrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, esfuerzo de razonamiento `low` | 99 / 100 | 5 / 100 |
| Rechazos, esfuerzo de razonamiento `xhigh` | 99 / 100 | 5 / 100 |
| MMLU, 300 preguntas, `low`, decodificacion voraz | 87,7 % | 87,7 % |
| SQuAD 2.0: preguntas sin respuesta respondidas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens, menor es mejor) | 0 | 0,017 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 60 GB solo de pesos (29,6 B de parametros a 2 bytes), mas la cache KV; la ejecucion completa del millon de tokens de contexto necesita un presupuesto de memoria muy superior al de los pesos.
- En cuantizacion NVFP4 o INT4 de Meta, la edicion puede aplicarse en tiempo de ejecucion segun el autor, lo que reduce el requisito de memoria de pesos a aproximadamente la mitad o menos frente a BF16.
- GPUs recomendadas por la comunidad y precio: A100 80 GB, H100 80 GB o H200 para el contexto nativo de 1M; en BF16 hace falta al menos una GPU de 80 GB o varias en tensor paralelo.
- En GPUs de consumo: con cuantizacion INT4 o GGUF de Meta mas la edicion en tiempo de ejecucion puede entrar en tarjetas de 24-32 GB (RTX 4090, RTX 3090), condicionado a soporte de ese formato y de la proyeccion; no hay datos verificados de despliegue en consumer en la informacion disponible.
- Opciones de despliegue: `vLLM` (metodo oficial, con el archivo de modelo del PR `vllm-project/vllm#75696`), opciones de cuantizacion NVFP4, INT4 y GGUF de Meta, y la API compatible con OpenAI del autor en `openuncensored.com`.
- Latencia y throughput: el autor declara 300+ tokens por segundo en su API publica; no hay mas mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Este modelo (Muse Glimmer 1.5 30B Uncensored) | 29,6 B densos | 1M | Texto, imagen y video | MMLU 87,7 %; rechazos 5/100 | Apache 2.0 + `USAGE_POLICY.md` |
| meta-models/Muse-Glimmer-1.5-30B (original) | 29,6 B densos | 1M | Texto, imagen y video | MMLU 87,7 %; rechazos 99/100 | Apache 2.0 + `USAGE_POLICY.md` |
| Alternativas de la misma categoria | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con el modelo padre es la unica disponible: mismo tamano, mismo formato, misma licencia y mismo MMLU, con la diferencia de los rechazos y una deriva media de 0,017 nats por token en prompts inofensivos.

## Limitaciones y advertencias

- La edicion elimina la direccion de rechazo por diseno; el modelo respondera a peticiones daninas que el original rechazaba, lo que obliga a controles de seguridad propios en cualquier despliegue.
- No hay datos publicados sobre sesgos demograficos, toxicos o de otro tipo; la ausencia de informacion no implica ausencia de sesgos.
- Riesgo de alucinacion no cuantificado; el unico indicador de fiabilidad factual publico es SQuAD 2.0, donde responde 22 de 100 preguntas sin respuesta frente a 21 del original.
- El reparto de pesos no es oficial de Meta: la edicion supone cambios en 104 tensores y la reaplicacion en formatos cuantizados (NVFP4, INT4, GGUF) debe hacerse en tiempo de ejecucion.
- Requiere `vLLM` con el archivo de modelo de un PR de `vLLM`, no integrado de forma nativa; sin ese paso el modelo no arranca con el `transformers` estandar.
- Estructura de archivos y configuracion heredadas de Meta; la compatibilidad con herramientas que asuman el `pipeline_tag` `image-text-to-text` puede estar condicionada por la version de `vLLM`.
- Licencia Apache 2.0 con el `USAGE_POLICY.md` de Meta sin modificar: el uso comercial esta permitido por licencia, pero la politica de uso de Meta impone restricciones que deben revisarse antes de produccion.
- La evaluacion de rechazos se hizo con 100 peticiones daninas retenidas y configuracion de muestreo fija; no es una garantia sobre dominios ni idiomas fuera de esa muestra.
- Idiomas soportados no disponibles.
- El modelo se publico el mismo dia que el base y el repositorio tiene 0 descargas y 0 likes en el momento de consulta; no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuoliuYang/muse-glimmer-15-30b-abliterated-onyx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Pull request de soporte en vLLM: https://github.com/vllm-project/vllm/pull/75696
- API del autor (OpenUncensored): https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- Infraestructura del autor (PrimeFlops): https://primeflops.com
- Perfil en X del autor: https://x.com/OpenUncensored
