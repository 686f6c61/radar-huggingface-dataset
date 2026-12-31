# onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF

## Resumen

Signal-2-Flash-Next-Gyro-Abliterated-GGUF es una reconstruccion en formato GGUF de un derivado "abliterado" del modelo agentionai/Signal-2-Flash-Next-Gyro-GGUF, publicada por el usuario onemunanoyo. La abliteracion es una edicion de pesos (no un reentrenamiento) aplicada sobre 144 tensores repartidos en 48 capas, con el objetivo de eliminar las direcciones de rechazo del modelo base. El resultado se distribuye en dos variantes GGUF cuantizadas en TQ2_0: una de 91,97 GB que incluye el tensor PLE en Q8_0 y otra de 37,57 GB sin PLE que requiere una tabla PLE externa.

El modelo procede de la familia Qwen 3.8 Flash Next (etiqueta qwen4exp en el Hub) y cuenta con 125.743.653.760 parametros segun los metadatos del Hub. Su relevancia actual reside en que permite ejecutar un modelo de este tamano en entornos con recursos limitados gracias a la cuantizacion TQ2_0, y en que la variante abliterada elimina las negativas sistematicas del modelo original, algo demandado por desarrolladores que necesitan control total sobre las respuestas en pipelines propios. No obstante, al tratarse de una edicion de pesos sin evaluacion publicada de benchmarks, su comportamiento cualitativo debe validarse en cada caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen 3.8 Flash Next; transformer segun la familia base) |
| Parametros totales | 125.743.653.760 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ2_0; tensor PLE en Q8_0 (variante con PLE) o tabla PLE externa Q8_0 (variante noPLE) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (campo license: other, license_name: qwen-community) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Los metadatos del Hub indican que el modelo base pertenece a la familia Qwen 3.8 Flash Next (etiqueta qwen4exp) y que el pipeline es text-generation con soporte image-text-to-text, lo que sugiere una arquitectura multimodal. El modelo cuenta con 48 capas segun la tabla de tensores editados.

La unica intervencion documentada es una edicion de pesos de tipo abliteracion: se modificaron 144 tensores en 48 capas, sin entrenamiento, fine-tuning ni destilacion. Los bytes de escala de los tensores editados y todos los bytes fuera del conjunto editado coinciden con el archivo original Signal 2 noPLE. No se registraron los nombres de los tensores editados ni el peso aplicado en la edicion. El modelo base declarado es agentionai/Signal-2-Flash-Next-Gyro-GGUF, con huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-GGUF como segundo modelo base, lo que indica una doble ascendencia: cuantizacion GGUF sobre una version ya abliterada previamente.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Procesamiento image-text-to-text segun los tags del Hub (capacidad multimodal de entrada de imagen y texto).
- Razonamiento y generacion de codigo, segun la familia base Qwen; no hay evaluacion publicada que lo confirme en esta variante.
- Arithmetic prompt sencillo verificado en el runtime Strata 0.1.70: ambos variantes devolvieron 55 para un prompt de aritmetica en Python.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue en entornos con VRAM limitada: la variante noPLE de 37,57 GB permite cargar un modelo de 125.700 millones de parametros en configuraciones de 48-64 GB de VRAM combinando la tabla PLE externa, algo inviable con pesos en BF16 (mas de 250 GB).
- Pipelines de generacion de texto sin restricciones de rechazo: la abliteracion elimina las negativas sistematicas del modelo base, util en tareas de redaccion creativa, roleplay o generacion de contenido donde los filtros del modelo original resultan intrusivos.
- Experimentacion academica con edicion de pesos: el repositorio documenta exactamente que 144 tensores fueron editados y que todos los bytes fuera del conjunto coinciden con el original, lo que permite estudiar el efecto de la abliteracion de forma controlada.
- Evaluacion comparativa de cuantizaciones: al ofrecer variantes con y sin PLE en TQ2_0, permite medir el impacto de la cuantizacion y del tensor PLE en calidad de salida usando el mismo modelo de base.
- Investigacion multimodal: el tag image-text-to-text permite usar el modelo como base para tareas de descripcion de imagenes o VQA, aunque sin benchmarks publicados hay que validar la calidad empíricamente.
- Generacion de codigo en local con runtime Strata: la verificacion de un prompt de aritmetica en Python sugiere capacidad basica de codigo; puede usarse como asistente local en desarrollo sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un archivo EVALUATION.md con tablas de evaluacion, pero sus cifras no se hayan en la documentacion proporcionada. El unico dato verificable es la prueba aritmetica en Strata 0.1.70 (respuesta 55 en ambos variantes).

## Requisitos de hardware

- VRAM estimada: la variante TQ2_0 con PLE ocupa 91,97 GB en disco; la variante noPLE ocupa 37,57 GB mas la tabla PLE Q8_0 externa. Los tamanos de archivo no equivalen a requisitos de RAM/VRAM, pero orientan el orden de magnitud.
- GPU recomendadas: para la variante completa de 91,97 GB se requiere al menos una GPU de 96 GB (H100 NVL, A100 80 GB con offload o configuraciones multi-GPU); la variante noPLE de 37,57 GB cabe en una A100 40 GB, L40S 48 GB o dos RTX 4090 de 24 GB.
- GPU de consumo: la variante noPLE (37,57 GB) puede ejecutarse en dos RTX 4090 (48 GB combinados) con offload parcial; no cabe en una sola GPU de consumo de 24 GB.
- Opciones de despliegue: runtime Strata 0.1.70 (verificado con ambos variantes); un runtime compatible con Gyro es obligatorio para la variante noPLE, que debe emparejarse con la tabla Delgon Q8_0 PLE. No se documenta compatibilidad con vLLM, llama.cpp o Ollama, dado el formato TQ2_0 no estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF | 125,7B | no disponible | Qwen Community 1.0 | GGUF TQ2_0 | Variante abliterada, dos builds (con/sin PLE) |
| agentionai/Signal-2-Flash-Next-Gyro-GGUF | 125,7B | no disponible | Qwen Community 1.0 | GGUF | Modelo base sin abliterar |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-GGUF | no disponible | no disponible | Qwen Community 1.0 | GGUF | Modelo base abliterado de huihui-ai |

## Limitaciones y advertencias

- La abliteracion es una edicion de pesos sin evaluacion publicada; el comportamiento cualitativo (coherencia, seguridad, factualidad) puede degradarse de forma no medida.
- No hay benchmark publicado que permita comparar esta variante con el modelo base ni con la version abliterada de huihui-ai.
- Al eliminar las direcciones de rechazo, el modelo puede producir contenido sensible o no alineado; no es apto para aplicaciones donde se requiera moderacion integrada.
- La variante noPLE depende de un runtime compatible con Gyro y de una tabla PLE externa (Delgon Qwen3.8-Flash-Next-PLE-GGUF); un emparejamiento incorrecto puede producir salidas incoherentes.
- El formato TQ2_0 no es estandar en el ecosistema; la compatibilidad con llama.cpp, Ollama o vLLM no esta documentada.
- La licencia Qwen Community 1.0 impone restricciones especificas para uso comercial; deben revisarse los terminos antes de desplegar en produccion.
- Los idiomas soportados no se documentan; el comportamiento multilingue debe validarse empiricamente.
- La model card no registra los nombres de los tensores editados ni el peso aplicado, lo que dificulta auditar la abliteracion.
- Los tamanos de archivo (91,97 GB y 37,57 GB) no equivalen a requisitos de VRAM; el despliegue real requiere contar con offload y overhead del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF
- Modelo base 1: https://huggingface.co/agentionai/Signal-2-Flash-Next-Gyro-GGUF
- Modelo base 2 (abliterado): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-GGUF
- Tabla PLE externa para la variante noPLE: https://huggingface.co/Delgon/Qwen3.8-Flash-Next-PLE-GGUF
- Guia de uso: https://huggingface.co/onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF/blob/main/USAGE.md
- Evaluacion: https://huggingface.co/onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF/blob/main/EVALUATION.md
- Checksums SHA-256: https://huggingface.co/onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto completo: https://huggingface.co/onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF/blob/main/MANIFEST.json
- Licencia: https://huggingface.co/onemunanoyo/Signal-2-Flash-Next-Gyro-Abliterated-GGUF/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/onemunanoyo
