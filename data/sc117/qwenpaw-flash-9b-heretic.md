# SC117/QwenPaw-Flash-9B-heretic

## Resumen

QwenPaw-Flash-9B-heretic es un fine-tune denso de 9.000 millones de parametros construido sobre Qwen/Qwen3.5-9B por el usuario SC117 mediante la metodologia Heretic. El modelo mantiene la cabecera de prediccion multi-token (MTP) extraida del modelo padre, lo que permite decodificacion especulativa con una tasa de aceptacion de aproximadamente el 43 % y una mejora de throughput de decodificacion de entre 1,5x y 1,9x. La ficha de Hugging Face lo declara compatible con el pipeline image-text-to-text y text-generation, con soporte para ingles y chino.

La particularidad del repositorio es que se distribuye como "recipe-only release": los pesos completos se han sustituido por una receta de delta de bajo rango (`recipe/` mas `apply_recipe.py`) que reconstruye el modelo a partir de su padre fijado, con una fidelidad declarada de +-1 ULP en BF16 respecto a la publicacion original. El repo ocupa 38,6 GB e incluye ocho shards en F32 mas un noveno shard en BF16 con la cabecera MTP. Existen variantes GGUF estandar y con MTP para llama.cpp, Ollama y LM Studio.

Es relevante ahora porque combina dos lineas de trabajo actuales: el ajuste fino ligero y reconstruible a partir de un modelo base, que reduce drasticamente el almacenamiento necesario para distribuir derivados, y la explotacion de cabeceras MTP para acelerar la inferencia en modelos densos de 9B que caben en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5-9B, con cabecera Multi-Token Prediction (MTP) |
| Parametros totales | ~9.000 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32 (safetensors principales), BF16 (cabecera MTP) y GGUF cuantizado en variantes estandar y con MTP |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0, declarada en la metadata como `license: other` con `license_name: apache-2.0` |
| Formato de pesos | Safetensors (8 shards F32 + 1 shard BF16) y GGUF; distribucion en formato receta de delta de bajo rango |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros, y se ajusta con la metodologia Heretic del autor. La model card no detalla el volumen de tokens, la composicion del dataset ni si se emplearon fases de RLHF o DPO, por lo que esos datos no estan disponibles. Lo que si se documenta es el mecanismo de MTP: la cabecera `model-00009-of-00009.safetensors` contiene los pesos de prediccion multi-token extraidos del modelo padre, que permiten predecir varios tokens futuros en un unico forward pass.

La innovacion operativa del repositorio es la receta de delta de bajo rango. En lugar de almacenar los pesos derivados completos, el autor publica `recipe/` junto con `apply_recipe.py`, que reconstruye el modelo ejecutando `python apply_recipe.py --out ./rebuilt` contra el padre fijado. La verificacion incluida (`recipe/verify-report.json`) indica una coincidencia de +-1 ULP en BF16 respecto al release original, aunque los hashes de fichero difieren. Esto reduce el coste de almacenamiento y hace auditable la derivacion respecto al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-9B, aunque la model card no detalla evaluaciones que lo cuantifiquen.
- Procesamiento conjunto de imagen y texto segun el tag `image-text-to-text` del repositorio y la arquitectura multimodal del padre.
- Decodificacion especulativa asistida por la cabecera MTP, con tasa de aceptacion declarada de ~43 % y aceleracion de ~1,5x a 1,9x en throughput de decodificacion.
- Soporte multilingue limitado a ingles y chino segun la metadata de idiomas.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue gestionado.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo en edicion asistida local: con 9B densos y cabecera MTP, el modelo puede servir autocompletado y generacion de funciones sobre GPU de consumo usando la variante MTP GGUF con llama.cpp, reduciendo la latencia percibida gracias al 1,5x-1,9x de throughput adicional.
- Chat conversacional en local para usuarios en ingles y chino: el tag conversational y la plantilla de chat permiten desplegar asistente multi-turno con Ollama o LM Studio sobre la variante GGUF estandar.
- Aplicaciones de imagen y texto en el borde: el pipeline image-text-to-text permite describir imagenes o responder preguntas sobre capturas y documentos escaneados en entornos sin conectividad, siempre que la ventana de contexto disponible lo permita.
- Prototipado e investigacion de fine-tunes reproductibles: la receta de delta de bajo rango permite derivar variantes examine y verificar experimentalmente que la reconstruccion reproduce el modelo original con +-1 ULP en BF16.
- Evaluacion de decodificacion especulativa: la cabecera MTP separada en un shard permitir experimentar con ventanas especulativas y medir tasas de aceptacion sin reentrenar la red principal.
- Inferencia gestionada con endpoints: la compatibilidad declarada con endpoints permite desplegar el modelo como servicio REST sin gestionar la infraestructura de toma de datos.
- Destilacion hacia modelos mas pequenos: al disponer del modelo padre fijado y del delta, se puede medir la contribucion exacta del ajuste Heretic frente a Qwen3.5-9B base en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la tasa de aceptacion de la cabecera MTP (~43 %) y la aceleracion de decodificacion declarada (~1,5x-1,9x). El informe de verificacion de la receta (`recipe/verify-report.json`) indica una diferencia maxima de +-1 ULP en BF16 frente al release original.

## Requisitos de hardware

- VRAM para inferencia en F32: aproximadamente 36 GB solo para pesos, mas overhead de activaciones; requiere GPU de 48 GB o superior (A6000, A100 80GB, H100).
- VRAM en BF16: aproximadamente 18 GB para pesos, encaja en una RTX 4090 (24 GB) o una L40S.
- VRAM en GGUF cuantizado: las variantes de 4 a 6 bits permiten ejecucion en GPUs de 8 a 12 GB (RTX 3060 12GB, RTX 4070), sujeto a las cuantizaciones efectivamente publicadas en los repositorios GGUF referenciados.
- GPU recomendadas: RTX 4090 o RTX 5090 para BF16 con margen; A100 40/80GB y H100 para F32 y despliegue de mayor throughput.
- Opciones de despliegue: `transformers` (ejemplo oficial con `torch_dtype=torch.float32` y `device_map="auto"`), llama.cpp, Ollama y LM Studio mediante las variantes GGUF, y la variante MTP GGUF para aprovechar la decodificacion especulativa.
- Conteo de ficheros: 8 shards F32 principales (`model-00001` a `model-00008`) mas 1 shard BF16 con la cabecera MTP (`model-00009`).
- Latencia y throughput: no disponible como cifra absoluta; solo la ganancia relativa de 1,5x-1,9x atribuida a MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTP / especulativa | Licencia | Formatos | Disponibilidad |
|---|---|---|---|---|---|---|
| QwenPaw-Flash-9B-heretic (este) | ~9B densos | No disponible | Si, cabecera MTP (~43 % aceptacion) | Apache 2.0 (metadata con `license: other`) | Safetensors F32/BF16, GGUF, receta de delta | Hugging Face, endpoints compatibles |
| Qwen/Qwen3.5-9B (padre) | ~9B densos | No disponible | Si, origen de la cabecera MTP | Apache 2.0 | Safetensors, GGUF | Hugging Face |
| QwenPaw-Flash-9B-heretic-GGUF | ~9B densos | No disponible | No (variante sin MTP) | Apache 2.0 | GGUF | Hugging Face |
| QwenPaw-Flash-9B-heretic-MTP-GGUF | ~9B densos | No disponible | Si | Apache 2.0 | GGUF | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este fine-tune frente al modelo base u otros modelos de 9B de la misma categoria.

## Limitaciones y advertencias

- La distribucion es "recipe-only": el repositorio no contiene pesos completos sino una receta de delta de bajo rango; es obligatorio ejecutar `apply_recipe.py` contra el padre `Qwen/Qwen3.5-9B` fijado para obtener el modelo, con fidelidad de +-1 ULP en BF16 pero hashes distintos al release original.
- La metadata de licencia es ambigua: la cabecera declara `license: other` con `license_name: apache-2.0`. Conviene verificar los terminos reales antes de uso comercial para no asumir sin matices la licencia Apache 2.0.
- Solo se soportan ingles y chino segun la metadata; el rendimiento en castellano no esta verificado y no hay evaluaciones multilingues publicadas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar escenarios de contexto largo.
- No hay benchmarks publicados, por lo que el impacto real del ajuste Heretic frente a Qwen3.5-9B base en razonamiento, codigo o matematicas es desconocido.
- La tasa de aceptacion MTP del ~43 % es una cifra señalada por el autor sin metodologia detallada de medicion ni condiciones de hardware declaradas.
- Al ser un derivado destilado de un modelo base con plantilla de chat propia, las plantillas y los tokens especiales deben tomarse del modelo padre para evitar degradacion en la generacion.
- No se documentan politicas de mitigacion de sesgos ni evaluaciones de seguridad; se recomienda validacion propia antes de exponer el modelo a usuarios finales.
- El shard MTP (`model-00009`) va en BF16 mientras los pesos principales van en F32, lo que introduce asimetria de precision en el pipeline si no se maneja explicitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/QwenPaw-Flash-9B-heretic
- Documentacion en chino: https://huggingface.co/SC117/QwenPaw-Flash-9B-heretic/blob/main/README_zh.md
- Variante GGUF estandar: https://huggingface.co/SC117/QwenPaw-Flash-9B-heretic-GGUF
- Variante GGUF con MTP: https://huggingface.co/SC117/QwenPaw-Flash-9B-heretic-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
