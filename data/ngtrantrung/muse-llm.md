# ngtrantrung/muse-llm

## Resumen

Muse Llm es un proyecto publicado en Hugging Face por el usuario ngtrantrung que, mas que un modelo de lenguaje en si, consiste en una aplicacion Android minima disenada para ejecutar un LLM de forma local en una tableta Lenovo Legion Y700. El repositorio no contiene pesos propios: el modelo que ejecuta la app es una cuantizacion GGUF Q4_K_M (5,76 GB) del modelo DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, procedente del repositorio del usuario mradermacher. La app emplea llama.cpp (rama master) mediante JNI sobre CPU con extensiones NEON.

La propuesta es deliberadamente austera: una sola pantalla de chat, contexto por defecto de 4096 tokens, temperatura 0,7, generacion en streaming token a token e historial almacenado localmente. No hay componentes en la nube ni telemetria; la unica conexion de red sirve para descargar el modelo desde el repositorio de Hugging Face de mradermacher. El proyecto se encuentra en su version 1.0.0 (vc 1), descrita por el autor como la primera version de prueba.

Por su naturaleza, la ficha se centra en el paquete de inferencia y en el modelo GGUF subyacente tal como lo describe la model card, ya que el repositorio no aporta informacion tecnica adicional sobre el modelo de origen. El tamano del repositorio es de 0,0 GB, lo que confirma que los pesos no estan alojados en el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo subyacente es DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, del que no se detalla arquitectura) |
| Parametros totales | No disponible (el nombre del modelo sugiere 9B, dato no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens por defecto en la app; 512 tokens en la prueba con llama-cli |
| Tipos de cuantizacion | GGUF Q4_K_M (5,76 GB) |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos concretos especificados) |
| Formato de pesos | GGUF |
| Runtime | llama.cpp (master) via JNI, CPU NEON, sin offload GPU |
| Plataforma | Android (app nativa, probada en Lenovo Legion Y700) |
| Almacenamiento del modelo | Download/Nightmare/models/llm/ (requiere permiso All files access) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente (DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic). El nombre sugiere una fusion o derivado de la familia DeepSeek y Qwen, con una variante "uncensored"/"heretic", pero no se aportan detalles sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

En cuanto a la infraestructura de ejecucion, la app integra llama.cpp mediante JNI y ejecuta la inferencia en CPU con instrucciones NEON, sin aceleracion por GPU (el autor menciona Vulkan como posible incorporacion futura). La generacion es en streaming token a token, con un boton de parada y persistencia local del historial de chat. No se emplean servicios en la nube ni analitica.

## Capacidades

- Generacion de texto conversacional en una unica pantalla de chat, con historial local.
- Razonamiento aritmetico basico: en la prueba del autor con llama-cli (contexto 512, 2 hilos) el modelo respondio correctamente a 17+25=42.
- Generacion en streaming token a token con control de parada manual.
- Ejecucion completamente offline tras la descarga inicial del modelo.
- Descarga del modelo GGUF desde el repositorio de Hugging Face de mradermacher como unica funcion de red.
- Capacidades adicionales del modelo subyacente (tool calling, agentes, vision, multilingueismo, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Chat local en tableta Android: la app ofrece una interfaz de una sola pantalla para conversar con el modelo sin conexion, adecuada para entornos sin red o con requisitos de privacidad, ya que el historial se guarda en el dispositivo.
- Pruebas de inferencia en dispositivo movil: util para desarrolladores que quieran medir el rendimiento real de un GGUF Q4_K_M de 5,76 GB en hardware ARM con 16 GB de RAM como la Y700.
- Escenarios de privacidad estricta: al no haber analitica ni nube, las conversaciones no salen del dispositivo, lo que encaja en uso personal con datos sensibles.
- Evaluacion de llama.cpp via JNI en Android: sirve como referencia tecnica para integrar llama.cpp en apps nativas con CPU NEON y gestion de permisos de almacenamiento.
- Experimentacion con modelos "uncensored": permite probar en local variantes sin filtros de alineacion para investigacion sobre comportamiento y sesgos, asumiendo los riesgos asociados.
- Despliegue de referencia para prototipos: el patron de descarga de GGUF a una carpeta comun y carga local puede reutilizarse en otras apps Android que necesiten un LLM embebido.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la prueba del autor en un dispositivo "Muse" (no la Y700), con llama-cli, contexto 512 y 2 hilos:

| Metrica | Valor (dispositivo Muse, 6 GB RAM, 1,5 CPU compartida) |
|---|---|
| Procesamiento de prompt | 3,9 tok/s |
| Generacion | 2,5 tok/s |
| Prueba aritmetica (17+25) | Correcta (42) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que la velocidad real en la Y700 (16 GB de RAM) esta pendiente de medicion.

## Requisitos de hardware

- VRAM: no aplica en la configuracion actual, ya que la inferencia es en CPU; el modelo GGUF Q4_K_M ocupa 5,76 GB en almacenamiento y debe caber en RAM junto con el contexto.
- RAM: el dispositivo de prueba tenia 6 GB y funciono con contexto 512; la Y700 objetivo dispone de 16 GB, lo que permite contextos mayores (4096 por defecto en la app).
- GPU: no se usa aceleracion GPU; el autor deja Vulkan para versiones posteriores. No hay datos de compatibilidad con A100, H100 o RTX 4090 porque el proyecto es exclusivamente Android/CPU.
- GPU de consumo: irrelevante en el diseno actual; no se contempla ejecucion en GPU de escritorio.
- Opciones de despliegue: app Android propia con llama.cpp (master) via JNI; el GGUF puede ejecutarse tambien con llama.cpp estandar (llama-cli) en otras plataformas, como demuestra la prueba del autor.
- Almacenamiento: requiere permiso All files access para escribir en Download/Nightmare/models/llm/.
- Latencia y throughput: 3,9 tok/s de prompt y 2,5 tok/s de generacion en el dispositivo Muse de prueba; sin datos para la Y700.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos tecnicos del modelo subyacente (DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic) ni de alternativas comparables, por lo que no es posible establecer una comparativa rigurosa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una app Android que descarga el modelo desde el repositorio de mradermacher, por lo que la disponibilidad del proyecto depende de terceros.
- La licencia es "other" sin terminos explicitos; no se aclaran las condiciones de uso comercial ni la redistribucion, lo que supone un riesgo legal para produccion.
- El modelo subyacente se etiqueta como "uncensored"/"heretic": cabe esperar menor filtrado de contenido y mayor probabilidad de respuestas inapropiadas, sesgadas o daninas; no se han documentado sesgos concretos.
- Riesgo de alucinacion inherente a los LLM, agravado por la falta de datos de evaluacion publicados.
- Contexto limitado a 4096 tokens por defecto (512 en la prueba), insuficiente para tareas de documento largo.
- Idiomas soportados no disponibles; el autor escribe en vietnamita, pero no se confirma el soporte multilingue del modelo.
- Rendimiento muy bajo en el dispositivo de prueba (2,5 tok/s de generacion), lo que limita su uso interactivo; el rendimiento en la Y700 esta sin medir.
- Sin aceleracion GPU, sin soporte de tool calling documentado y sin modo thinking confirmado.
- Version 1.0.0 (vc 1) descrita como primera prueba: se trata de software inmaduro, no apto para entornos de produccion.
- Requiere permisos amplios de almacenamiento (All files access), lo que incrementa la superficie de riesgo en el dispositivo.

## Enlaces

- Repositorio del proyecto: https://huggingface.co/ngtrantrung/muse-llm
- Repositorio del modelo GGUF de origen (mradermacher): no disponible como URL concreta en la informacion proporcionada; la model card lo menciona como origen de la descarga.
- Paper, blog o demo adicionales: no disponibles.
