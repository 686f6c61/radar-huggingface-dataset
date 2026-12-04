# techieTransform23/mentat-capture-gemma4-e4b-4bit

## Resumen

mentat-capture-gemma4-e4b-4bit es un ajuste fino LoRA (QLoRA) en formato MLX de 4 bits sobre el modelo mlx-community/gemma-4-e4b-it-4bit, desarrollado por el usuario techieTransform23. Su proposito es especializar el modelo base en la tarea de analisis y captura estructurada de informacion dentro del flujo `/capture` de Mentat, una herramienta de gestion del conocimiento personal (personal knowledge management). El modelo transforma una captura de usuario en JSON estricto con campos como tipo, URLs, contenido mejorado, resumen, temas, elementos accionables, entidades y confianza.

El modelo resuelve un problema concreto: sustituir prompts largos (de aproximadamente 2.400 tokens) por un prompt compacto de unos 130 tokens, manteniendo e incluso mejorando la validez del JSON generado. Esto reduce la latencia y el coste computacional en entornos locales, especialmente en Apple Silicon. Con 7.463.013.418 parametros totales y un tamano de repositorio de 4,2 GB, esta disenado para ejecutarse en hardware de consumo.

La relevancia actual radica en la creciente demanda de modelos pequenos, especializados y ejecutables localmente para tareas de extraccion estructurada, donde la privacidad y la latencia importan mas que la capacidad generalista. El entrenamiento se realizo exclusivamente con capturas sinteticas y seguras para la privacidad (sin datos personales reales), lo que facilita su distribucion bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B), ajuste fino LoRA/QLoRA sobre base MLX de 4 bits |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 bits |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B, un transformer denso de aproximadamente 7.460 millones de parametros, cuantizado a 4 bits en formato MLX. Sobre esta base se aplico un ajuste fino QLoRA con `rank=16` y `12` capas entrenables, usando la libreria `mlx-lm`. El entrenamiento se realizo al 100% con capturas sinteticas y seguras para la privacidad, sin datos personales de usuarios reales.

La innovacion principal no reside en la arquitectura, sino en la especializacion funcional: el modelo aprende a generar JSON estricto segun el esquema de Mentat (taxonomia de 14 tipos, diccionario de entidades de 7 categorias, esquema de elementos accionables de Mentat 0.9.2) a partir de un prompt compacto de aproximadamente 130 tokens, en lugar del prompt estandar de unos 2.400 tokens. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de JSON estricto conforme al esquema de captura de Mentat, con campos `type`, `urls`, `enhanced_content`, `summary`, `themes`, `actionable_items`, `entities` y `confidence`.
- Clasificacion en una taxonomia de 14 tipos de captura.
- Extraccion de entidades en 7 categorias.
- Generacion de temas (3-7 etiquetas en minusculas).
- Limpieza de contenido limitada a errores tipograficos, preservando la voz del usuario.
- Extraccion de elementos accionables segun el esquema selectivo de Mentat 0.9.2.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Captura de notas en Mentat: el modelo recibe una captura de usuario junto con el prompt compacto `mentat-capture` y devuelve JSON estructurado listo para almacenar, reduciendo el coste de prompt de 2.400 a 130 tokens.
- Gestion del conocimiento personal en local: al ejecutarse en Apple Silicon mediante `rapid-mlx` o `mlx_lm.server`, permite procesar capturas sin enviar datos a la nube, lo que resulta adecuado para informacion sensible.
- Extraccion de entidades y temas: util para organizar automaticamente notas, articulos o fragmentos en un diccionario de entidades de 7 categorias y etiquetas tematicas normalizadas.
- Generacion de resumenes y limpieza de texto: el campo `enhanced_content` corrige solo errores tipograficos, preservando la voz original del usuario, lo que es util en flujos de edicion asistida.
- Deteccion de elementos accionables: el modelo identifica tareas pendientes dentro de una captura y las estructura segun el esquema de Mentat 0.9.2, facilitando la conversion de notas en listas de acciones.
- Servicio local con latencia baja: con prefix caching y carga perezosa (`--lazy-load`, `--idle-unload-seconds 300`), es adecuado para un uso interactivo en un portatil con Apple Silicon, con latencias tibias de aproximadamente 2 segundos.
- Integracion en pipelines de productividad: al exponer una API compatible con OpenAI en el puerto 8089, puede conectarse a otras herramientas que consuman salidas JSON estructuradas.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre 55 capturas reales de Mentat reservadas para prueba:

| Metrica | Gemma 4 E4B sin ajustar (no-think, prompt de 2.432 tokens) | mentat-capture-gemma4-e4b-4bit (prompt de ~130 tokens) |
|---|---|---|
| JSON valido | 94,5% (52/55) | 96,4% (53/55) |
| Enum valido de 14 tipos | 90,9% (50/55) | 94,5% (52/55) |
| Temas no vacios | 90,9% (50/55) | 94,5% (52/55) |
| Diccionario de entidades valido (7 categorias) | 70,9% (39/55) | 83,6% (46/55) |
| Latencia mediana / p90 en frio (M4 Pro) | 6,12 s / 13,54 s | 3,87 s / 10,43 s (~2 s en caliente con prefix cache) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,2 GB en 4 bits, por lo que se requiere al menos ese espacio de memoria unificada o VRAM para cargar los pesos.
- GPU recomendadas: Apple Silicon (el modelo es MLX y esta pensado para macOS); la evaluacion se realizo en un M4 Pro. No se dispone de datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el tamano del repo es de 4,2 GB).
- Opciones de despliegue: `rapid-mlx serve` (recomendado, con carga perezosa, descarga por inactividad y prefix caching) y `mlx_lm.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana en frio de 3,87 s y p90 de 10,43 s en M4 Pro; aproximadamente 2 s en caliente con prefix cache. No se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| mentat-capture-gemma4-e4b-4bit | 7.463.013.418 | no disponible | MLX 4 bits | Apache 2.0 | Extraccion JSON para Mentat |
| mlx-community/gemma-4-e4b-it-4bit (base) | no disponible | no disponible | MLX 4 bits | no disponible | Modelo generalista |
| Gemma 4 E4B sin ajustar (evaluado en la model card) | no disponible | no disponible | no disponible | no disponible | Modelo generalista |

No se dispone de informacion sobre otros modelos especializados comparables en la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en el flujo `/capture` de Mentat; su uso fuera de ese esquema puede producir salidas invalidas.
- El ajuste fino se realizo con datos sinteticos, por lo que puede no generalizar bien a capturas reales con ruido, jerga o formatos no representados.
- La tasa de JSON valido es del 96,4%, lo que implica que aproximadamente 1 de cada 28 capturas podria producir JSON invalido; es necesario validar y manejar errores en produccion.
- La validez del diccionario de entidades es del 83,6%, la metrica mas baja, por lo que la extraccion de entidades requiere supervision o validacion adicional.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de idioma.
- El modelo es MLX y esta orientado a Apple Silicon; no se garantiza su funcionamiento en otras plataformas sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente puede tener condiciones adicionales que no se detallan en la informacion disponible.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de capturas largas.

## Enlaces

- Hugging Face: https://huggingface.co/techieTransform23/mentat-capture-gemma4-e4b-4bit
- Modelo base: https://huggingface.co/mlx-community/gemma-4-e4b-it-4bit
- Repositorio de Mentat: https://github.com/nmorton13/mentat
