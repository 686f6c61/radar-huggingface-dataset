# voltaire321/toolchest-upload-test-public

## Resumen

`voltaire321/toolchest-upload-test-public` es un repositorio de pesos en formato Radiance (`.rad`) publicado por el usuario `voltaire321`, obtenido a partir de una conversión de la cadena base `Qwen/Qwen3.5-0.8B` mediante la herramienta `llama-toolchest`. No se trata de un modelo entrenado desde cero, sino de un artefacto de distribución: un checkpoint cuantizado y empaquetado para el runtime Radiance, con un archivo principal de 1,40 GiB y un diseño de tensor-parallel igual a 1.

Por los metadatos de la receta interna (nombres de tensores como `attn_qg`, `ssm_inz`, `ffn_gate_up` y la inclusión de un drafter `dflash`), se infiere una arquitectura híbrida con mezcla de atención y bloques de estado (SSM y atención), además de decodificación especulativa. Su relevancia práctica es limitada: es un repositorio de prueba con 0 descargas y 0 likes, y la receta declarada apunta a un checkpoint de 27B (`q38-27b-iq8r-rtn.recipe`), lo que plantea dudas sobre la coherencia entre el modelo base declarado y la configuración de cuantización aplicada. Se recomienda tratar cualquier dato no verificado como provisional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible. Por los nombres de tensor de la receta (`blk.*.attn_qg`, `blk.*.ssm_inz`, `blk.*.ssm_out`, `blk.*.ffn_gate_up`) se infiere híbrida, con bloques de atención y bloques SSM |
| Parámetros totales | No disponible (el modelo base declarado es Qwen3.5-0.8B; el repositorio ocupa 1,5 GB en total) |
| Parámetros activos | No disponible |
| Longitud de contexto | 32768 tokens (configuración `max-model-len: 32768` en la receta de servicio) |
| Tipos de cuantización | Pesos principales: entero de 8 bits (`codes=i8`) con grupo de 256, escalas `u8`/`bf16`, transformación `fwht128` y clamp simétrico. Head de salida: `i8` con grupo 128. Drafter DFlash: tabla de 15 niveles con grupo 128 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Radiance `.rad` (archivo `toolchest-upload-test.rad`, 1,40 GiB) |

## Arquitectura y entrenamiento

La model card no describe arquitectura ni entrenamiento propios: el artefacto es una conversión a formato `.rad` del checkpoint `Qwen/Qwen3.5-0.8B`, realizada con `llama-toolchest` sobre la imagen `stilldeadcode/radiance:2.13.0`. La conversión no implica entrenamiento adicional; se limita a cuantizar y reempaquetar los pesos de origen.

La receta `q38-27b-iq8r-rtn.recipe` aplica cuantización por redondeo al más cercano (`rtn`) sobre todos los pesos de atención, SSM y FFN, con grupo de 256, transformación Walsh-Hadamard `fwht128` y regla de búsqueda (`rule=search`) para la escala y el clamp simétrico. Los datos de la receta indican que, sobre el checkpoint de 27B de referencia y en dos tarjetas, esta configuración reporta una divergencia KL de 0,000491 frente al modelo bf16 sobre 464 091 posiciones generadas, comparada con 0,000393 de GPTQ y 0,003633 del checkpoint FP8 de Qwen. También incorpora un drafter `z-lab/Qwen3.8-27B-DFlash2` para decodificación especulativa. No consta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en el runtime Radiance, con ventana configurada de 32 768 tokens.
- Decodificación especulativa mediante el drafter DFlash integrado en la receta (cabezas `dflash.*`).
- Inferencia con caché KV cuantizada a entero de 8 bits (`kv-cache-dtype: i8`) y hasta 8 secuencias concurrentes (`max-num-seqs: 8`).
- Capacidad de razonamiento, código, matemáticas, visión o tool calling: no disponible en la documentación del repositorio.
- Capacidades multilingües: no disponibles.
- Capacidades de agente o razonamiento multi-paso: no disponible.

## Casos de uso

- Pruebas de integración del runtime Radiance: el repositorio sirve como punto de partida para validar la carga de un `.rad`, la configuración de `tp=1`, la caché KV en `i8` y la decodificación especulativa en un entorno controlado.
- Evaluación de conversiones con `llama-toolchest`: permite comparar el tamaño en disco (1,40 GiB) y el comportamiento del pipeline de cuantización `rtn` frente a otros formatos (safetensors, GGUF, GPTQ).
- Tests de regresión de latencia y throughput con 8 secuencias concurrentes, aprovechando los parámetros `max-num-seqs` y `max-model-len` declarados en el YAML de servicio.
- Alto rendimiento con decodificación especulativa: el drafter DFlash permite medir la ganancia de aceptación de tokens en modelos pequeños consolidados en un único archivo.
- Entornos de baja memoria: el tamaño de 1,40 GiB y la cuantización a 8 bits permiten cargar el modelo en GPUs de gama de consumo para pruebas de humo.
- Reproducción de experimentos de cuantización en la comunidad Radiance: el repositorio documenta explícitamente la receta, lo que facilita replicar la conversión desde el checkpoint bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de calidad son los de la receta de cuantización (divergencia KL frente a bf16 sobre el checkpoint de 27B): 0,000491 con el método `rtn` descrito, frente a 0,000393 de GPTQ y 0,003633 del checkpoint FP8 de Qwen. No corresponden al modelo base de 0,8B declarado en este repositorio.

## Requisitos de hardware

- VRAM estimada: el archivo `.rad` ocupa 1,40 GiB; el modelo declarado tiene 0,8B parámetros y los pesos se almacenan mayoritariamente en `i8`, por lo que la inferencia debería caber holgadamente en 2-4 GB de VRAM, más el coste de la caché KV a 32 768 tokens en `i8` (dependiente de la arquitectura, no disponible).
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, presumiblemente en tarjetas de gama media (RTX 3060, RTX 4060, RTX 4090) y en GPUs integradas con 8 GB o más de memoria compartida.
- Opciones de despliegue: runtime Radiance (`stilldeadcode/radiance:2.13.0`), con configuración YAML de `tp: 1`, `max-model-len: 32768`, `max-num-seqs: 8` y `kv-cache-dtype: i8`. No se especifican otras opciones como vLLM, llama.cpp o Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `voltaire321/toolchest-upload-test-public` | No disponible (base declarada 0.8B) | 32768 | Radiance `.rad` | No disponible | 0 descargas, 0 likes |
| `Qwen/Qwen3.5-0.8B` (modelo base) | 0.8B | No disponible en este documento | Safetensors | Licencia de Qwen (no verificada aquí) | Repositorio oficial de Qwen |
| `z-lab/Qwen3.8-27B-DFlash2` | No disponible | No disponible | No disponible | No disponible | Modelo drafter referenciado en la receta |

La comparativa directa con alternativas de la misma categoría no es fiable porque el repositorio no declara parámetros, licencia ni idiomas; la única referencia sólida es el checkpoint base del que deriva.

## Limitaciones y advertencias

- Repositorio de prueba: 0 descargas y 0 likes, sin pipeline asignado ni licencia declarada; no es un artefacto apto para producción.
- Incoherencia entre la receta y el modelo base: la receta aplicada (`q38-27b-iq8r-rtn.recipe`) describe un checkpoint de 27B, mientras que la tarjeta declara el base `Qwen/Qwen3.5-0.8B`. Los datos de calidad de la receta no son extrapolables a este artefacto sin verificación.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; hay que consultar la licencia del modelo base de Qwen antes de cualquier uso.
- Riesgo de alucinación y sesgos: no documentados; el modelo base de 0,8B tiende a un menor rendimiento en razonamiento y conocimiento factual que modelos de mayor tamaño.
- Idiomas y capacidades no documentados: no consta si el modelo admite castellano, tool calling o agentes.
- Runtime exótico: el formato `.rad` y el servidor Radiance no son compatibles con ecosistemas mayoritarios (vLLM, TGI, llama.cpp); la portabilidad es limitada.
- Nombres de tensor de la receta (`attn_qg`, `ssm_inz`, `ssm_out`) no coinciden con la nomenclatura típica de Qwen, lo que refuerza la duda sobre la procedencia real de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/voltaire321/toolchest-upload-test-public
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Runtime Radiance: https://git.radiance.stilldeadco.de/radiance/radiance-ro
- Drafter referenciado en la receta: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
