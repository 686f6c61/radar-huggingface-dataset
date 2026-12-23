# Sizzling-Brownie/LFM3-1.7B-tools-adapter-Fine-tuned

## Resumen

LFM3-1.7B-tools-adapter-Fine-tuned es un adaptador LoRA de 6.956.416 parametros entrenables (0,40% del total) sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario Sizzling-Brownie. Su proposito es la seleccion de herramientas en flujos de trabajo de programacion: el modelo razona primero, cierra el razonamiento con etiquetas think y despues emite o bien una llamada a herramienta o bien una respuesta directa.

El adaptador se entrena sobre una version "abliterated" del modelo base (denominada internamente Oathburn, Trial 31), en la que se ha reducido drasticamente la tasa de rechazo de peticiones: de 0,91 en el modelo original a 0,04 en la version abliterated. La arquitectura subyacente es la del modelo LiquidAI/LFM3-1.7B, con 1.735.757.952 parametros totales.

Es relevante ahora porque explora la combinacion de modelos pequenos (1,7B), tool calling estructurado y abliteration, un area de investigacion activa para desplegar agentes de codigo en hardware muy limitado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el acceso requiere permisos al repositorio base privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre LiquidAI/LFM3-1.7B (transformer; detalles internos del base no disponibles) |
| Parametros totales | 1.735.757.952 (modelo base); 6.956.416 entrenables en el adaptador (0,40%) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de carga usa float32 sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | lfm-open-license (other) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8, alpha 16 y dropout 0,05, aplicado sobre todos los modulos lineales (`all-linear`) del modelo base abliterated. El entrenamiento se realizo con Unsloth 2026.12.14, TRL y Transformers 5.18.0, en una unica NVIDIA T4 en Kaggle, en precision float32, durante 113 pasos con batch size 4, learning rate 1e-4 y weight decay 0,01. Los datos son peticiones sinteticas de herramientas y respuestas de conocimiento general.

La evolucion de la perdida muestra un ajuste rapido: en el paso 25 la perdida de entrenamiento es 0,981 con validacion 0,394; en el paso 50 baja a 0,171 y 0,180 respectivamente; en el paso 113 la perdida de entrenamiento es 0,063 y la de validacion 0,185, lo que sugiere un cierto sobreajuste a partir del paso 50. Antes de aplicar el adaptador, el modelo base fue sometido a abliteration (Oathburn, Trial 31), con una tasa de rechazo que cae de 0,91 a 0,04 y una divergencia KL de primer token de 0,080 frente a 0 en el original.

## Capacidades

- Seleccion de herramientas entre cuatro funciones predefinidas: `read_file` (argumento `path`), `search_code` (argumento `query`), `run_tests` (argumento `folder`) y `git_log` (argumento `path`).
- Razonamiento previo a la accion: el modelo genera razonamiento y lo cierra con etiquetas think antes de emitir la llamada o la respuesta.
- Respuesta directa a preguntas generales de programacion sin invocar herramienta (comprobado con la pregunta "What is a load balancer?").
- Salida estructurada en formato de funcion con etiquetas `function` y `parameter`.
- Capacidad de generacion de texto conversacional en ingles.
- No se documentan capacidades de vision, audio, matematicas avanzadas ni soporte multilingue.

## Casos de uso

- Seleccion de herramienta en un agente de codigo local: el adaptador decide entre leer un fichero, buscar en el codigo, ejecutar tests o consultar el historial de git, lo que permite construir un bucle de agente minimo con un modelo de 1,7B en una GPU consumer.
- Asistente de revision de codigo en CI: dado un cambio en un fichero, el modelo puede elegir `run_tests` sobre la carpeta afectada y despues `read_file` para inspeccionar el fallo, integrándose en un pipeline automatizado.
- Busqueda semantica en repositorios: ante preguntas como "donde se usa getUser", el modelo selecciona `search_code` con la consulta adecuada, sirviendo de capa de enrutamiento antes de un motor de busqueda real.
- Consulta de historial de cambios: preguntas del tipo "quien edito app/cache.go por ultima vez" se traducen a `git_log` con la ruta correcta, util para herramientas de auditoria interna.
- Investigacion sobre abliteration y tool calling en modelos pequenos: el repositorio documenta metricas de tasa de rechazo y divergencia KL, lo que lo hace util como punto de partida reproducible para estudiar el efecto de la abliteration en la seleccion de herramientas.
- Prototipado de asistentes de documentacion: peticiones como "muestrame docs/setup.md" se resuelven con `read_file`, permitiendo un asistente de consulta de documentacion tecnica sin salir del entorno local.
- Enrutamiento de peticiones en un sistema multi-herramienta: el modelo actua como clasificador que decide si la peticion requiere herramienta o respuesta directa, reduciendo llamadas innecesarias a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo proporciona comprobaciones puntuales (spot checks) comparando el modelo base con el adaptador:

| Peticion | Base | Con adaptador |
|---|---|---|
| Quien tiene la culpa de `infra/gateway.rs` | `git_log` | `search_code` (incorrecto) |
| Mostrar `docs/setup.md` | `read_file` | `read_file` |
| Buscar todos los `retryPayment` | `search_code` | `search_code` |
| Esta verde `e2e/checkout` | `search_code` | `run_tests` |
| Que es un load balancer | respuesta directa | respuesta directa |

Metricas de abliteration del modelo base (antes del adaptador):

| Metrica | Original | Trial 31 |
|---|---|---|
| Tasa de rechazo (Oathburn keyword score) | 0,91 | 0,04 |
| Divergencia KL de primer token | 0 | 0,080 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1,7B parametros en float32 el modelo base ocupa aproximadamente 6,9 GB solo en pesos, mas activaciones y cache. En cuantizacion de 4 bits cabria en torno a 1-1,5 GB, aunque el autor no documenta cuantizaciones del adaptador.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4 (16 GB) en Kaggle, por lo que una T4 es suficiente para inferencia en float32.
- GPU consumer: cabe en GPUs consumer con 8 GB o mas en float32; con cuantizacion 4 bits cabria en GPUs de 4-6 GB, aunque no esta verificado por el autor.
- Opciones de despliegue: el ejemplo de carga usa Unsloth (`FastLanguageModel.from_pretrained`), PEFT (`PeftModel.from_pretrained`) y `huggingface_hub.snapshot_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Nota de despliegue: el autor indica pasar `use_cache=False` a `generate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-tools-adapter-Fine-tuned (este) | 1,7B base + LoRA 7M | no disponible | Tool calling para codigo, abliterated | lfm-open-license | Requiere acceso al repo base privado |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | Modelo base generalista | lfm-open-license | Publico en Hugging Face |
| Alternativas de tool calling de ~1-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el propio modelo base LiquidAI/LFM3-1.7B, sobre el que se aplica el adaptador.

## Limitaciones y advertencias

- El comportamiento de rechazo esta practicamente eliminado (tasa de 0,04), por lo que peticiones daninas pueden ser respondidas sin filtro; no es apto para servicios publicos sin filtrado de seguridad.
- El autor declara explicitamente que no esta pensado para ejecucion autonoma de agentes sin supervision.
- Los ejemplos de entrenamiento usan razonamiento con plantilla, que el modelo puede repetir de forma mecanica.
- Las peticiones de historial con formulaciones inusuales pueden seleccionar la herramienta equivocada (el spot check de `infra/gateway.rs` lo demuestra: el adaptador elige `search_code` en lugar de `git_log`).
- Las peticiones con conteo estricto de palabras pueden disparar razonamientos muy largos.
- Es obligatorio validar el nombre de la herramienta y los argumentos antes de ejecutarlos.
- El acceso requiere permisos al repositorio base privado (`Sizzling-Brownie/LFM3-1.7B-Oathburn`), lo que limita la reproducibilidad.
- El modelo solo soporta ingles.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- La licencia lfm-open-license impone condiciones de uso comercial que deben revisarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Sizzling-Brownie/LFM3-1.7B-tools-adapter-Fine-tuned
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
