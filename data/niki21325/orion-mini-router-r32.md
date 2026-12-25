# Niki21325/orion-mini-router-r32

## Resumen

ORION mini intent router r32 es un modelo derivado por el usuario Niki21325 a partir de Qwen/Qwen3.5-4B. Se trata de un ajuste especifico de tarea obtenido mediante la fusion de un adaptador LoRA de rango 32 (r32) sobre el modelo base, seguido de exportacion a GGUF y cuantizacion para su ejecucion local en Ollama. Su proposito declarado es actuar como clasificador de intenciones (intent router) dentro de un flujo mayor llamado ORION.

El modelo conserva los 4.205.751.296 parametros del Qwen3.5-4B original y se distribuye como artefacto privado de una release concreta, con dos ficheros GGUF alternativos (cuantizaciones Q4_K_M y Q8_0) que no forman parte de un archivo dividido. El repositorio ocupa 7,2 GB y la licencia declarada es Apache-2.0, heredada del modelo base.

Es relevante como ejemplo de patron de despliegue de un router de intenciones local y pequeno, pero la model card advierte explicitamente de que no es un sistema de ejecucion ni de autorizacion: la validacion de salidas tipadas y la aplicacion de politicas de accion se realizan fuera del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (dos ficheros GGUF independientes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de adaptacion | LoRA de rango 32 fusionado (merge) |
| Libreria | gguf |
| Compatibilidad declarada | Ollama 0.40.15; endpoints compatibles |
| Tipo de pipeline | no disponible (tags: conversational) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-4B (transformer de aproximadamente 4.200 millones de parametros). Sobre ese modelo se entreno un adaptador LoRA de rango 32 (r32) orientado a la tarea de clasificacion de intenciones; posteriormente el adaptador se fusiono en los pesos base, se exporto a formato GGUF y se cuantizo en dos variantes (Q4_K_M y Q8_0).

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset del adaptador, si hubo tecnicas de alineacion como RLHF o DPO, ni detalles sobre innovaciones tecnicas adicionales. La model card indica que el artefacto no incluye registros de entrenamiento, codigo fuente, ficheros personales ni credenciales, y recomienda verificar tamanos exactos y SHA-256 mediante un `manifest.json` antes de la importacion local.

## Capacidades

- Clasificacion de intenciones (intent routing): es la tarea principal para la que se ha ajustado el modelo.
- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio y su base Qwen.
- Salidas tipadas (typed outputs) cuyo esquema debe validarse fuera del modelo.
- Compatibilidad con endpoints y con Ollama 0.40.15 para inferencia local.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Router de intenciones en asistentes conversacionales locales: el modelo clasifica la peticion del usuario en una intencion predefinida y deriva la ejecucion a un componente deterministico, aprovechando su tamano de 4B y su formato GGUF para ejecucion en CPU o GPU modesta.
- Enrutado de tareas en pipelines de agentes: dado que actua como clasificador, puede colocarse como primera etapa que decide que herramiente o subflujo activar, con validacion del esquema de salida en codigo.
- Clasificacion de tickets o solicitudes en entornos sin conexion: desplegado via Ollama, permite categorizar peticiones sin enviar datos a servicios en la nube.
- Filtrado previo en aplicaciones de atencion al cliente: identifica la intencion de la consulta para seleccionar respuestas o flujos predefinidos antes de invocar a un modelo mayor.
- Pruebas de concepto de despliegue cuantizado: las dos variantes (Q4_K_M y Q8_0) permiten comparar precision y consumo de memoria en un mismo entorno local.
- Componente de investigacion sobre modelos pequenos ajustados con LoRA r32: sirve para evaluar el efecto de la fusion de adaptadores y la cuantizacion GGUF en una tarea de clasificacion concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.205.751.296 parametros, la variante Q8_0 requiere del orden de 4,5-5 GB de memoria y la Q4_K_M del orden de 2,5-3 GB, valores estimados a partir del conteo de parametros y no confirmados en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de pesos, las cuantizaciones indicadas encajan en GPUs de consumo con 8 GB o mas, pero el autor no lo declara.
- Opciones de despliegue: Ollama 0.40.15 (compatibilidad declarada); importacion local con verificacion de SHA-256 mediante `manifest.json`. Otras herramientas (vLLM, llama.cpp, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ORION mini intent router r32 | 4.205.751.296 | no disponible | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | Ajuste LoRA r32 fusionado sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B | ~4B (base) | no disponible en la informacion | Apache-2.0 | safetensors (modelo base) | Modelo base sin ajuste de tarea |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables |

## Limitaciones y advertencias

- La model card indica que el modelo es un clasificador de tareas y no un sistema de ejecucion ni de autorizacion; las politicas de accion y la validacion de salidas tipadas deben aplicarse fuera del modelo.
- Repositorio con 4 descargas y 0 likes: es un artefacto de release privado, sin validacion comunitaria externa.
- No se publican datos de entrenamiento, benchmarks ni composicion del dataset del adaptador, por lo que no es posible evaluar sesgos ni rendimiento de forma independiente.
- Riesgo de alucinacion en clasificacion no cuantificado: no hay datos sobre tasa de acierto de intenciones.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- La veracidad del artefacto depende de la comprobacion de tamanos y SHA-256 con `manifest.json` antes de la importacion local.
- Los dos ficheros GGUF son alternativas independientes y no un archivo dividido; importarlos como un split provocaria errores.
- No se recomienda incrustar secretos en el modelo; la model card pide usar credenciales de lectura con alcance limitado en instalaciones autorizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Niki21325/orion-mini-router-r32
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
