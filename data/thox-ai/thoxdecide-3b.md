# Thox-ai/ThoxDecide-3B

## Resumen

ThoxDecide-3B es un ajuste fino (LoRA r32, tercera iteracion) desarrollado por Thox-ai sobre el modelo base LiquidAI/d1-3B, orientado a la capa de decisiones y enrutamiento ThoxMind. Su proposito es combinar en un unico fichero de pesos dos funciones: mantener conversacion ordinaria y responder decisiones tipadas sobre un estado (texto o JSON) en un solo paso de inferencia, devolviendo una probabilidad por opcion con confianza y entropia, sin generar tokens en las rutas de decision.

El modelo esta disenado para despliegue en dispositivo (on-device) en hardware modesto: la propia model card lo valida con Q8_0 (2,87 GB) y contexto de 32.768 tokens sobre placas Allwinner A733 con 12 GB de RAM (ThoxMini, ThoxClip) y sobre un PC anfitrion con 8 GB (ThoxKey). Resulta relevante ahora porque propone un patron de automatizacion basado en la confianza del propio modelo: las respuestas por encima de umbral se ejecutan automaticamente y las de baja confianza o alta entropia se escalan al orquestador en lugar de adivinar.

Las etiquetas del repositorio indican 3,12B parametros, arquitectura hibrida heredada de la familia LFM/d1 y soporte multimodal declarado via fichero mmproj, si bien la model card no detalla el componente de vision ni sus evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (tag `hybrid`, familia LFM2.5 / base LiquidAI/d1-3B; no se detalla la composicion exacta de capas) |
| Parametros totales | 3,12B (segun la model card; el recuento de parametros de la plataforma figura como sin verificar) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0 (unico tamano publicado y probado en Ollama) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | LFM Open License v1.0 (`other`) |
| Formato de pesos | safetensors y GGUF (distribuido para llama.cpp y Ollama) |
| Modelo base | LiquidAI/d1-3B |
| Tamano del artefacto principal | 2.874.779.040 bytes (2,87 GB, Q8_0) |
| Pico de RAM medido | 3.521 MB |
| Pipeline | text-generation |
| Descargas | 5.790 |
| Fecha de creacion | 2026-11-01 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

ThoxDecide-3B deriva de LiquidAI/d1-3B mediante un ajuste fino del tipo LoRA con rango 32, identificado como `d1-3b-lora-r32-v3` y fechado el 2026-11-02. Se ejecutaron tres intentos de entrenamiento contra criterios pre-registrados: el intento 3 es la version de registro porque supera a la base sin entrenar y al intento 1 (0,797 frente a 0,746 en evaluacion held-out) y aprueba los umbrales de eleccion, puntuacion con tolerancia de uno, tokens generados, escalado y chat; el intento 2 regresiono y se conserva solo documentalmente. El ajuste mejora la calibracion, pero los autores lo publican como linea base documentada y no como modelo promocionado, ya que no alcanza los criterios de `noul`, puntuacion exacta, ECE, brecha de entropia, "smallest-sufficient" y bateria dorada.

La innovacion tecnica central es el contrato ThoxMind (`POST /v1/thoxmind`, especificacion v1.1): el modelo responde preguntas nombradas y tipadas sobre un estado, en tres modalidades: si/no (`noul`), eleccion de una opcion entre varias denominadas (`choice`) y valoracion (`score`). En las rutas de decision no se generan tokens; se devuelve una distribucion de probabilidad por opcion junto con confianza y entropia, lo que permite que un umbral decida si la respuesta se automatiza o se escala. Las mismas pesas atienden chat ordinario. La model card indica soporte de vision mediante `mmproj`, aunque no documenta datos de entrenamiento multimodal ni evaluaciones de vision. No se indica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con Ollama.
- Decision tipada en un solo paso de inferencia: si/no, eleccion entre opciones nombradas y valoracion, con probabilidad por opcion, confianza y entropia.
- Enrutamiento con cero tokens generados en rutas de decision, lo que reduce latencia y consumo en hardware de borde.
- Escalado basado en confianza y entropia: las respuestas inciertas se derivan al orquestador en lugar de forzar una contestacion.
- Razonamiento y matematicas evaluados con GSM8K y MATH niveles 1-4, con respuestas deliberadamente breves (mediana de 48 y 44 tokens respectivamente).
- Soporte de llamadas a herramientas (function calling): 146 prompts retenidos, 91,8% de llamadas nativas realizadas y 55,5% de coincidencia exacta; 100,0% de abstenccion cuando ninguna herramienta ofrecida aplica.
- Modo de razonamiento activado durante la evaluacion (etiquetas think), aunque la model card no describe su comportamiento en detalle.
- Vision declarada via `mmproj`, sin datos de evaluacion disponibles.
- Multilingue: solo ingles.

## Casos de uso

- Enrutamiento de peticiones en asistentes de voz o chat en dispositivos de borde: el modelo recibe el estado del dispositivo en JSON y elige entre opciones nombradas (por ejemplo, reproducir, pausar, aclarar) en un solo paso y sin generar texto, con lo que el coste en tokens es nulo en esa ruta.
- Escalado automatico de conversaciones a un modelo mayor: al devolver confianza y entropia, un umbral en el orquestador decide que consultas se resuelven localmente y cuales se envian al Mesh, reduciendo trafico y coste en un 100% en las decisiones con abstenccion medida.
- Filtrado previo de acciones en automatizaciones: antes de ejecutar un comando sobre una API, el modelo emite `choice` con probabilidad por opcion; solo los casos con confianza por encima del umbral se ejecutan.
- Agente con herramientas en flujo multi-paso: el modelo decide que funcion invocar y, cuando ninguna herramienta encaja, no emite llamada (comportamiento medido al 100%), evitando invocaciones espurias.
- Clasificacion de intencion y triaje de incidencias: se pasa el texto de la incidencia como estado y se pide un `choice` entre categorias predefinidas, con la ventaja de que la puntuacion se obtiene sin generar tokens de salida.
- Chat local en dispositivos con 12 GB de RAM: el binario Q8_0 (2,87 GB) con pico medido de 3.521 MB y contexto de 32.768 tokens cabe en placas Allwinner A733 (ThoxMini, ThoxClip) ejecutando Ollama, algo que un modelo de 7B en Q8 no permitiria.
- Asistencia a operadores con puntuacion de confianza: el modelo valora una respuesta candidata (`score`) sobre un estado, y el panel usa esa puntuacion para mostrar u ocultar la sugerencia automaticamente.
- Automatizacion de preguntas de si/no en formularios o pipelines de validacion: con `noul` se resuelven decenas de comprobaciones sin generar texto, y las de baja confianza vuelven al revisor humano.

## Benchmarks y rendimiento

Evaluacion estandar THOX del 2026-12-03: 150 elementos por conjunto, Ollama 0.40.17, modo de razonamiento activado, semilla por elemento y prompt de sistema plano. La columna del modelo base no contiene mediciones: su GGUF publicado en Ollama se carga como modelo de decision y devolvio error en las 150 preguntas. Los margenes indicados por los autores son de +-4 puntos a 150 elementos.

| Prueba | ThoxDecide-3B (Q8_0) | Base (LiquidAI/d1-3B) |
|---|---|---|
| GSM8K (exactitud) | 70,0% | No medido |
| MATH niveles 1-4 (exactitud) | 54,7% | No medido |
| ARC-Challenge (exactitud) | 85,3% | No medido |
| Llamadas a herramienta: llamada nativa emitida | 91,8% | No medido |
| Llamadas a herramienta: coincidencia exacta | 55,5% | No medido |
| Ausencia de llamada cuando ninguna herramienta encaja | 100,0% | No medido |
| Mediana de tokens de respuesta en GSM8K | 48 | No medido |
| Mediana de tokens de respuesta en MATH | 44 | No medido |
| Mediana de tokens de respuesta en ARC | 2 | No medido |

Evaluacion interna anterior (intentos de entrenamiento, conjunto held-out): intento 3 con 0,797 frente a intento 1 con 0,746. El intento 2 regresiono y no se publica su puntuacion en esta ficha.

## Requisitos de hardware

- VRAM/RAM para inferencia: pico medido de 3.521 MB con Q8_0 (2,87 GB de pesos) y contexto de 32.768 tokens.
- GPU recomendadas: la model card no aporta mediciones en GPU; el desarrollo y la validacion se hicieron sobre CPU de placas Allwinner A733 con 12 GB de RAM.
- En GPU consumer: por tamano de pesos (2,87 GB en Q8_0) cabe en tarjetas de 6-8 GB de VRAM, pero no se han publicado pruebas especificas en RTX 4090, RTX 4060 ni similares.
- Despliegue: Ollama (`ollama run Thox-ai/thoxdecide-3b`, probado en Ollama 0.40.17), llama.cpp y GGUF; tambien hay pesos safetensors en el repositorio. Compatible con endpoints (`endpoints_compatible`).
- Latencia y rendimiento: no disponibles. Solo consta la mediana de tokens generados por tarea (48 en GSM8K, 44 en MATH, 2 en ARC) y el ahorro de tokens en rutas de decision, que no generan ninguno.
- Tamano del repositorio: 89,7 GB, muy superior al artefacto Q8_0, lo que sugiere que contiene multiples formatos y ficheros no detallados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|---|
| ThoxDecide-3B | 3,12B | 32.768 | Ingles | LFM Open License v1.0 | GGUF, Ollama, llama.cpp, safetensors | Especializado en decision tipada y enrutamiento sin tokens generados; GSM8K 70,0%, ARC-C 85,3% |
| LiquidAI/d1-3B | No disponible | No disponible | No disponible | LFM Open License v1.0 | GGUF y safetensors | Modelo base; su GGUF devolvio error en las 150 preguntas del conjunto estandar THOX |
| Alternativas de tamano similar (p. ej. modelos de 3B de la familia LFM o Qwen) | No disponible | No disponible | No disponible | No disponible | No disponible | No se han publicado comparativas en la informacion disponible |

## Limitaciones y advertencias

- Idioma: solo ingles; cualquier uso en castellano carece de soporte declarado y de evaluacion.
- Tamano de las evaluaciones: 150 elementos por conjunto, con +-4 puntos de margen; los autores advierten que los resultados proximos deben tratarse como empates.
- El modelo se publica como linea base documentada y no como modelo promocionado: no supera los criterios de `noul`, puntuacion exacta, ECE, brecha de entropia, "smallest-sufficient" y bateria dorada.
- La exactitud de llamadas a herramientas en coincidencia exacta es del 55,5%, insuficiente para ejecucion autonoma sin validacion de esquema y reintentos.
- La comparativa contra la base no existe: no hay medicion de LiquidAI/d1-3B en el banco, por lo que la mejora frente al base queda reflejada solo en la evaluacion interna held-out (0,797 frente a 0,746 del intento 1).
- Licencia LFM Open License v1.0: es una licencia abierta con condiciones propietarias; conviene revisar el texto enlazado antes de uso comercial en producto.
- La model card contiene notas contradictorias de visibilidad: el texto antiguo indica "privado, solo interno" mientras la nota superior aclara que el repositorio es publico desde el 2026-12-23. Los terminos de uso y las condiciones de licencia siguen aplicando.
- Vision: se menciona soporte via `mmproj`, pero no hay modelo de vision evaluado ni documentacion de su calidad; no usarlo en produccion sin verificacion propia.
- Riesgo de alucinacion: en rutas de chat ordinario es el estandar de un modelo de 3,1B; la model card no documenta mitigaciones especificas adicionales al umbral de confianza.
- El repositorio ocupa 89,7 GB; verifica que descargas solo el artefacto que necesitas.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-3B
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia (LFM Open License 1.0): https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Recursos embebidos de la model card:
  - https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-badges.svg
  - https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-stack.svg
  - https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/devices.svg
  - https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-accuracy.png
  - https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-tools.png
  - https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-tokens.png
- Ejecucion en Ollama: `ollama run Thox-ai/thoxdecide-3b` (modelo `Thox-ai/thoxdecide-3b:latest`, SHA256 `a2f1ba725f17f6b2d761abb7cb0fe9d40fe1db28cf25b8b0faa38161b1f7ff23`)
- Papers, blogs o repositorios adicionales: no disponibles en la informacion proporcionada.
