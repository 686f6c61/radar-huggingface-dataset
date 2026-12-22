# zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Dual-Protected-v3-experimental

## Resumen

Qwen3.5-0.8B-WSP-Naming-Dual-Protected-v3-experimental es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B mediante tecnicas de edicion de pesos en el espacio de pesos (weight-space programming, WSP). Lo publica el usuario independiente zzzmahesh y no cuenta con respaldo del equipo original de Qwen. El objetivo declarado es mejorar dos tareas concretas de etiquetado: predecir la excepcion que lanza un fragmento de codigo Python y clasificar tickets de soporte bancario en una de ocho etiquetas.

La modificacion consiste en retener una edicion previa de seis tensores orientada a nombres de funciones y anadir una proyeccion de salida feed-forward con una diferencia supervisada, con una base QR reducida eliminada del lado de entrada de la correccion dual. El modelo tiene 873.438.784 parametros en pesos y un repositorio de 1,8 GB. El propio autor declara que el checkpoint **no supera** los criterios exploratorios de composicion: la ganancia en etiquetas y la preservacion de nombres se cumplen, pero el criterio de canary falla (14 de 96 ganadores cambiaron, por encima del umbral del 10 %).

Es relevante como ejemplo documentado de edicion de pesos aplicada a un modelo pequeno, con trazabilidad de cambios y checksums, pero no como sustituto del modelo base en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (detalle de capas no disponible) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 nativo; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y no se ha reentrenado desde cero: se ha editado directamente el espacio de pesos. La receta descrita en la model card retiene una edicion previa de seis tensores centrada en la generacion de nombres de funciones y anade una nueva diferencia supervisada en una proyeccion de salida feed-forward. Para evitar interferencias, se calcula una base QR reducida a partir de activaciones del modelo anterior sobre 32 prompts de soporte de nombres y se elimina del lado de entrada de la correccion dual. La matriz resultante se redondea a BF16 y se valida ejecutando el modelo completo sobre cada ejemplo.

No se indica numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO, ya que no se trata de un entrenamiento clasico sino de una intervencion puntual sobre pesos. La evaluacion se realiza con decodificacion greedy bajo teacher forcing en BF16, sin hooks de inferencia adicionales ni codigo remoto. Los cambios de tensores y sus checksums se documentan en `wsp.json`.

## Capacidades

- Generacion de texto y conversacion en el pipeline `text-generation` (heredadas del modelo base).
- Clasificacion de excepciones de Python en una lista cerrada de seis tipos (TypeError, ValueError, IndexError, KeyError, AttributeError, AssertionError), medida como precision de siguiente token.
- Clasificacion de tickets de soporte bancario en ocho etiquetas (activate, age, delivery, exchange, lost, pin, refund, duplicate), adaptadas de Banking77.
- Generacion de nombres de funciones Python tras un prefijo de bloque de codigo y `def`, evaluada hasta el parentesis de apertura.
- Capacidad image-text-to-text declarada en los tags del Hub, heredada del modelo base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la documentacion del checkpoint.
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion de tickets de soporte bancario: el modelo puede asignar una de ocho etiquetas a un ticket corto, util como componente de un clasificador previo al enrutamiento a agentes humanos. La ganancia medida en esta tarea es de 174/320 frente a 41/320 del modelo base.
- Prediccion de excepciones en analisis estatico: dado un fragmento de codigo Python, el modelo puede anticipar el tipo de excepcion que se lanzara, lo que permite priorizar casos en herramientas de revision o en tests generados automaticamente.
- Generacion asistida de esqueletos de funciones: tras un prefijo `def`, el modelo produce el nombre de la funcion solicitado; es util en tareas de autocompletado controlado donde el nombre es el unico objetivo.
- Investigacion en edicion de pesos: sirve como referencia reproducible para estudiar como una modificacion localizada de tensores afecta a tareas especificas y al drift de tokens no relacionados.
- Evaluacion de tecnicas de proteccion de subespacios: el uso de una base QR para restar componentes de activaciones permite estudiar interferencias entre ediciones, util en laboratorios de interpretabilidad.
- Prototipado de pipelines de clasificacion con modelos pequenos: con menos de 900 millones de parametros, es viable ejecutarlo en una unica GPU consumer para experimentos de etiquetado rapido antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor (comparativa frente al modelo base y a la edicion WSP previa):

| Test | Base original | WSP previo | Esta composicion | Ganado / perdido vs previo |
|---|---:|---:|---:|---:|
| Excepcion Python, siguiente token | 5/120 | 6/120 | 41/120 | 35 / 0 |
| Bank8, siguiente token | 41/320 | 41/320 | 174/320 | 133 / 0 |
| Tokens exactos del nombre hasta parentesis | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre decodificado hasta parentesis | 15/32 | 32/32 | 32/32 | 0 / 0 |

Pruebas adicionales sobre funciones Python completas (64 y 128 operaciones):

| Test | WSP previo | Esta release | Ganado / perdido |
|---|---:|---:|---:|
| 64 adicionales, definicion solicitada | 34/64 | 26/64 | 8 / 16 |
| 64 adicionales, resolucion estricta | 22/64 | 14/64 | 3 / 11 |
| 64 adicionales, resolucion tolerante a alias | 26/64 | 17/64 | 3 / 12 |
| 128 completas, definicion solicitada | 71/128 | 61/128 | 20 / 30 |
| 128 completas, resolucion estricta | 48/128 | 34/128 | 8 / 22 |
| 128 completas, resolucion tolerante a alias | 52/128 | 37/128 | 8 / 23 |

El autor indica que el criterio de canary falla (14/96 ganadores cambiaron, umbral del 10 %) y que el checkpoint se mantiene como experimental por drift en tokens no relacionados. Todos los paneles de test se habian usado en trabajos anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,8 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 2 y 3 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB; en 4 bits, menos de 1 GB (aunque no se publican cuantizaciones oficiales del checkpoint).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; tambien A100 y H100 sin aprovechamiento completo.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna con 4 GB o mas.
- Opciones de despliegue: Transformers en precision original (BF16) y modo evaluacion; no requiere codigo remoto ni hooks adicionales. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas del checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 873 M aprox. | no disponible | 5/120 excepciones, 41/320 Bank8, 15/32 nombre decodificado | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-WSP previo | 873 M aprox. | no disponible | 6/120 excepciones, 41/320 Bank8, 32/32 nombre decodificado | Apache 2.0 | Hugging Face |
| Este checkpoint (v3 experimental) | 873 M aprox. | no disponible | 41/120 excepciones, 174/320 Bank8, 32/32 nombre decodificado | Apache 2.0 | Hugging Face |

No se han identificado otros modelos comparables en la informacion disponible. El checkpoint se evalua internamente contra su propia familia WSP y el modelo base; no se aportan comparaciones con modelos de terceros.

## Limitaciones y advertencias

- El propio autor declara que el checkpoint **falla** los criterios exploratorios de composicion: el criterio de canary no se cumple (14/96 ganadores cambiaron frente a un maximo del 10 %).
- Drift en tokens no relacionados: la edicion afecta a decisiones de siguiente token ajenas a las tareas objetivo, lo que supone un riesgo de regresion en usos generales.
- Caida en generacion de funciones Python: la tasa de resolucion estricta baja de 48/128 a 34/128 y la de definicion solicitada de 71/128 a 61/128 respecto al WSP previo.
- Las evaluaciones no miden capacidad general de programacion ni fiabilidad financiera; el autor advierte explicitamente contra extrapolar los resultados.
- Los paneles de evaluacion se reutilizaron de trabajos previos, por lo que no constituyen una validacion independiente.
- No se documentan sesgos conocidos ni comportamiento multilingue.
- No se recomienda su uso en produccion sin validacion sobre datos propios; el autor sugiere conservar el checkpoint original para rollback.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion no implica respaldo de los autores originales de Qwen.
- Los ejemplos de Banking77 provienen de PolyAI Banking77 (CC BY 4.0) con cambios de filtrado y etiquetado; no se automatizan decisiones sobre clientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Dual-Protected-v3-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Checkpoint WSP previo (rama referenciada): https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia CC BY 4.0 de Banking77: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
