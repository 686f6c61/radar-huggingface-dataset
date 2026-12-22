# zzzmahesh/Qwen3.5-0.8B-WSP-Dual-v2

## Resumen

Qwen3.5-0.8B-WSP-Dual-v2 es un checkpoint derivado de Qwen/Qwen3.5-0.8B publicado por el usuario zzzmahesh bajo el paradigma de weight-space programming (WSP), una tecnica de edicion de modelos que modifica directamente los pesos en lugar de aplicar un ajuste fino completo. El autor reemplaza una unica matriz de salida interna del bloque feed-forward mediante una calibracion supervisada y sin gradientes, manteniendo el resto de los pesos del modelo base intactos y fijados a un commit concreto.

El modelo no es un asistente generalista: se presenta explicitamente como un especialista en prediccion del siguiente token para dos tareas concretas de etiquetado, la prediccion de excepciones de Python y la clasificacion de intents de Banking77 con ocho clases. Su relevancia radica en que demuestra que una intervencion quirurgica sobre un unico tensor puede multiplicar la precision en tareas de etiquetado restringido (de 5/120 a 68/120 en excepciones y de 41/320 a 238/320 en Banking77) sin reentrenar el modelo completo, lo que resulta interesante como linea de investigacion en edicion de modelos y evaluacion de especializaciones locales.

El checkpoint tiene 873.438.784 parametros, ocupa 1,8 GB en el repositorio del Hub y se distribuye en formato safetensors con licencia Apache 2.0. No se documentan datos sobre longitud de contexto, idiomas soportados ni cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (arquitectura exacta no disponible) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica cargar en precision original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard unico, 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B fijado al commit `2fc06364715b967f1860aea9cf38778875588b17`. La modificacion consiste en el reemplazo de una unica matriz de salida interna del bloque feed-forward, seleccionada mediante una calibracion de puntuaciones supervisada y sin gradientes (gradient-free score calibration). La matriz sustituta queda vinculada al checkpoint base fijado y el shard safetensors completo coincide con el digest almacenado de la prueba en vivo original.

La version dual-task empleo paneles de control previos durante la seleccion y, segun el autor, cambio 9 de 96 ganadores en un tercer panel. Los cambios y las sumas de comprobacion de los tensores estan documentados en el archivo `wsp.json` del repositorio. No se requiere codigo remoto ni hooks de inferencia adicionales: basta cargar con Transformers en la precision original y en modo de evaluacion. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO, ya que el proceso no es un entrenamiento convencional sino una edicion de pesos.

## Capacidades

- Prediccion del siguiente token en tareas de etiquetado restringido: excepciones de Python (TypeError, ValueError, IndexError, KeyError, AttributeError, AssertionError) y tags de Banking77 (activate, age, delivery, exchange, lost, pin, refund, duplicate).
- Clasificacion de intents bancarios sobre tickets de soporte en el conjunto de ocho etiquetas especificado.
- Generacion de texto en formato de completado crudo, sin plantilla conversacional; el autor indica que no genera ni evalua soluciones completas de Python.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Clasificacion de tickets de soporte bancario: el modelo asigna una de ocho etiquetas de intent a partir de un ticket en texto plano, con una precision medida de 238/320 en el conjunto de evaluacion del autor, lo que permite prototipar un enrutador de tickets en un entorno de investigacion.
- Deteccion estatica de excepciones en fragmentos de codigo Python: dado un snippet corto, el modelo predice el tipo de excepcion que se lanzaria, util como filtro previo en pipelines de analisis estatico o en herramientas de formacion.
- Investigacion sobre edicion de pesos: el checkpoint sirve como caso de estudio reproducible de weight-space programming, con hashes y resultados por caso en `comparison.json` y `wsp.json` para replicar el experimento.
- Evaluacion comparativa de especializaciones locales: permite medir el efecto de una unica matriz reemplazada frente al modelo base y frente al checkpoint previo `Qwen3.5-0.8B-weight-edited`, que se centraba en nombres de funciones.
- Prototipado de clasificadores de bajo coste en GPU consumer: con 873 millones de parametros y 1,8 GB de pesos, el modelo cabe en tarjetas con 4-8 GB de VRAM y permite experimentar con especializaciones sin infraestructura de entrenamiento.
- Generacion de etiquetas de referencia en conjuntos de datos pequenos: el modelo puede actuar como anotador automatico de primer nivel en tareas de etiquetado restringido, siempre que se valide contra un conjunto propio antes de usarlo en produccion.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los publicados por el autor en la model card, medidos con reglas de puntuacion locales y comparando el primer token generado tras el prefijo crudo:

| Metrica | Base | WSP anterior | Este checkpoint | Ganancias / perdidas vs anterior |
|---|---:|---:|---:|---:|
| Token de excepcion Python | 5/120 | 6/120 | 68/120 | 63 / 1 |
| Token Bank8 | 41/320 | 41/320 | 238/320 | 197 / 0 |
| Secuencia exacta de tokens incluyendo parentesis de apertura | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre de funcion decodificado mas parentesis de apertura | 15/32 | 32/32 | 15/32 | 0 / 17 |

El autor advierte que estas comparaciones son mediciones locales de investigacion bajo reglas de puntuacion declaradas y no establecen habilidad general de programacion ni fiabilidad financiera. Los casos de prueba se reutilizan entre evaluaciones y los cambios de prompt pueden eliminar buena parte del efecto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en precision original (fp16/bf16) para los pesos, mas overhead de activaciones y cache KV; el autor indica cargar en la precision original.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; el modelo cabe en GPU consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM en precision original.
- Opciones de despliegue: Transformers (metodo indicado por el autor, sin hooks adicionales ni codigo remoto); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay cuantizaciones publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de etiquetado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.5-0.8B-WSP-Dual-v2 (este) | 873.438.784 | No disponible | 68/120 en excepciones Python; 238/320 en Bank8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873.438.784 | No disponible | 5/120 en excepciones Python; 41/320 en Bank8 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-weight-edited (WSP previo) | No disponible | No disponible | 6/120 en excepciones Python; 41/320 en Bank8; 32/32 en nombres de funcion | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres checkpoints documentados por el autor; no hay datos publicados para comparar con otros modelos de 0,8B de la misma categoria.

## Limitaciones y advertencias

- El modelo es un especialista en prediccion de siguiente token para dos tareas de etiquetado; no genera ni evalua soluciones completas de Python.
- Los cambios de prompt pueden eliminar buena parte del efecto medido, segun advierte el autor.
- Las metricas son mediciones locales de investigacion bajo reglas de puntuacion especificas y no establecen habilidad general de programacion, fiabilidad financiera ni preservacion en otras cargas de trabajo.
- El autor recomienda probar con entradas propias antes del despliegue y conservar el checkpoint original para hacer rollback.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La modificacion es independiente y no implica respaldo de los autores originales de Qwen.
- Los ejemplos de Banking77 se adaptaron de PolyAI Banking77 (Casanueva et al., 2020, CC BY 4.0) con filtrado de clases, eliminacion de duplicados, seleccion de subconjunto y etiquetas cortas; el autor indica que no se automatizan decisiones sobre clientes.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de alcance de la evaluacion hacen desaconsejado su uso en produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Dual-v2
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Checkpoint WSP anterior: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Dataset PolyAI Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentacion de cambios y sumas de comprobacion: wsp.json (en el repositorio del modelo)
- Resultados por caso y hashes de checkpoint: comparison.json (en el repositorio del modelo)
