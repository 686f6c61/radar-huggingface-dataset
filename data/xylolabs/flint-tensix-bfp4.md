# Xylolabs/flint-Tensix-BFP4

## Resumen

flint-Tensix-BFP4 es una cuantizacion del modelo base RecursiveSI/flint, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva los 39.785.287.456 parametros del original, pero almacena las matrices de atencion, MLP y expertos (routed y shared) en formato block-floating-point bfloat4_b, mientras el resto de tensores permanece en bf16. El resultado es un checkpoint empaquetado de 23,299 GB, frente a los 79,6 GB del repositorio completo, con un KL medio de 0,374 respecto al BF16 de referencia.

La relevancia de esta ficha reside en que no se trata de una cuantizacion generica tipo GPTQ o AWQ para GPU, sino de un formato pensado para el stack tt-metal/ttnn de Tenstorrent. El repositorio incluye scripts propios (`pack_tensix.py` y `verify_grid.py`) que permiten empaquetar matrices y verificar el round-trip de los valores cuantizados contra el tensor original en PyTorch, lo que facilita la validacion antes de desplegar en hardware.

El modelo se distribuye bajo licencia Apache 2.0, igual que el modelo base, y esta etiquetado como `text-generation`. No se especifican en la informacion disponible los idiomas soportados ni los detalles de la arquitectura interna del modelo original (si es transformer denso o MoE), mas alla de la referencia a "routed/shared experts" en la model card, que sugiere una arquitectura con mezcla de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base emplea expertos routed/shared, segun la model card) |
| Parametros totales | 39.785.287.456 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion, MLP y expertos routed/shared; resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (carpeta `bfp4/`), con metadatos `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base RecursiveSI/flint en la documentacion proporcionada. La model card de la cuantizacion menciona explicitamente "Attention, MLP and routed/shared experts", lo que indica que el modelo original incorpora una capa de mezcla de expertos con expertos enrutados y compartidos. El proceso de cuantizacion de Xylolabs aplica bfloat4_b a esas matrices y deja el resto de tensores en bf16, manteniendo la estructura de pesos original.

El entrenamiento del modelo base no esta documentado en la informacion disponible: no se indica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion se valida con una metrica de divergencia KL calculada sobre 16.320 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. El valor obtenido es 0,374.

## Capacidades

- Generacion de texto autoregresiva mediante `AutoModelForCausalLM` y `apply_chat_template`, segun el ejemplo de la model card.
- Soporte de plantilla de chat para conversaciones con roles, segun el codigo de ejemplo.
- Capacidad multilingue parcial: la evaluacion KL cubre ingles y coreano, aunque no se declara la lista completa de idiomas.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn, con conversion directa de matrices a `ttnn.bfloat4_b` y layout TILE.
- Verificacion de integridad de la cuantizacion mediante `verify_grid.py`, que comprueba el round-trip de los valores empaquetados.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue en NPU Tenstorrent Wormhole o Blackhole: el checkpoint esta empaquetado para el stack tt-metal/ttnn, de modo que se puede cargar directamente en DRAM del dispositivo con `ttnn.as_tensor` y ejecutar inferencia sin conversion adicional a formatos de GPU.
- Validacion de cuantizacion en pipelines de CI: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar el round-trip de cada matriz, lo que encaja en un pipeline que compruebe que una nueva version del checkpoint no degrada la fidelidad numerica.
- Investigacion sobre block-floating-point: el formato bfloat4_b con KL medio de 0,374 frente a BF16 sirve como referencia para estudiar el impacto de la cuantizacion de 4 bits en modelos de casi 40.000 millones de parametros.
- Generacion de texto en ingles y coreano: la evaluacion KL sobre WikiText-2 y Wikipedia en coreano respalda el uso del modelo en tareas de generacion en esos dos idiomas, aunque no se garantiza calidad en otros.
- Servicio de chat con plantilla de roles: el ejemplo de la model card usa `apply_chat_template` con mensajes de usuario, por lo que el modelo puede integrarse en un backend conversacional que consuma la API de Transformers.
- Prototipado en hardware de bajo consumo: al reducir el checkpoint empaquetado a 23,299 GB, el modelo es candidato para entornos con memoria limitada en NPU, donde el BF16 completo de 79,6 GB no cabria.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio a BF16 (16.320 posiciones, ingles y coreano, plano y chat) | 0,374 |
| Limite de KL medio aceptado | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado | 23,299 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria de dispositivo estimada: el checkpoint empaquetado ocupa 23,299 GB, por lo que se necesita al menos esa capacidad en DRAM del acelerador, mas el espacio de activaciones y cache KV.
- GPU recomendadas: no aplica de forma nativa; el formato esta pensado para NPU Tensix de Tenstorrent (Wormhole, Blackhole). El ejemplo de la model card usa `device_map="auto"` con Transformers, lo que sugiere que puede cargarse en GPU convencional, pero sin las ventajas del formato bfloat4_b.
- Cabe en GPU consumer: no confirmado. Un checkpoint de 23,299 GB excede la VRAM de la mayoria de GPU consumer de 24 GB una vez anadidas activaciones y cache KV, aunque no se dispone de mediciones.
- Opciones de despliegue: Transformers 5.22.2 o superior para el quickstart; ttnn/tt-metal para ejecucion en Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/flint-Tensix-BFP4 | 39,79 B | No disponible | BFP4 (bfloat4_b) | Apache 2.0 | NPU Tensix |
| RecursiveSI/flint (base) | 39,79 B | No disponible | BF16 | Apache 2.0 | GPU/NPU generico |
| Referencia Q4_K_M citada en la model card | No disponible | No disponible | Q4_K_M | No disponible | GPU/CPU |

La model card menciona una referencia Q4_K_M como limite de calidad, pero no identifica el modelo concreto ni sus especificaciones, por lo que no se puede completar una comparativa detallada con alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia de 0,374 de KL medio respecto a BF16; no es una copia exacta y puede degradar tareas sensibles a la precision numerica.
- El formato esta disenado para Tensix; fuera de ese hardware se pierde la ventaja del empaquetado y el modelo se carga como bf16 con el coste de memoria asociado.
- No se documentan sesgos conocidos, pero al no publicarse la composicion del dataset del modelo base, no es posible evaluar sesgos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de un modelo generativo de este tamano.
- Idiomas: solo se ha validado la fidelidad de cuantizacion en ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- Requiere Transformers 5.22.2 o superior para el ejemplo de la model card; versiones anteriores pueden no cargar el checkpoint correctamente.
- El repositorio se renombro el 2026-11-27 desde `flint-Tenstorrent-Tensix-BFP4`; enlaces antiguos pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/flint-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/LICENSE
