# Xylolabs/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen
Xylolabs/Qwen3.5-4B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen3.5-4B de Qwen, publicada por Xylolabs con modificaciones de tipo "abliterated" y "uncensored" orientadas a eliminar el filtrado de contenido. Es un modelo multimodal de tipo image-text-to-text, con licencia Apache 2.0 y acceso restringido en Hugging Face (gated), por lo que requiere aceptar condiciones antes de la descarga.

El modelo esta pensado para su ejecucion en hardware Apple Silicon (libreria MLX), lo que lo hace relevante para desarrolladores que quieren inferencia multimodal y conversacional en local sin depender de GPU dedicadas. Su apertura (Apache 2.0) y la variante "uncensored" lo posicionan como opcion para investigacion en comportamiento de modelos abliterated, aunque con caveats importantes de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (segun nomenclatura del modelo base Qwen/Qwen3.5-4B; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (tag "en") |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, safetensors (repo: 4.5 GB) |

## Arquitectura y entrenamiento
El modelo es una adaptacion del base Qwen/Qwen3.5-4B, cuantizada a 8 bits con la libreria MLX y redistribuida por Xylolabs. Los tags indican que se trata de un finetune/abliterated del base, es decir, una variante destinada a reducir las resistencias del modelo ante solicitudes sensibles. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo RLHF, DPO o cualquier otra fase de alineamiento adicional tras la abliteracion.

Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) ni detalles de arquitectura mas alla de pertenecer a la familia Qwen3.5. La unica particularidad tecnica constatable es el formato: cuantizacion 8-bit para MLX, que permite ejecutar inferencia en el stack de MLX sobre Apple Silicon.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text), lo que permite tareas de vision-lenguaje como descripcion de imagenes o respuesta a preguntas visuales.
- Razonamiento general y matematicas: capacidades heredadas del base Qwen3.5-4B, aunque no se ofrece detalle en la informacion disponible.
- Generacion de codigo: no documentado explicitamente para esta variante.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingue: limitado a ingles segun los tags del repositorio.
- Modo thinking: no documentado.

## Casos de uso
- Inferencia local multimodal en Mac: el formato MLX permite cargar el modelo en equipos Apple Silicon para tareas de descripcion de imagenes y conversacion sin GPU dedicada.
- Investigacion sobre abliteracion: permite estudiar el impacto de la eliminacion de filtros en un modelo base de 4B con licencia permisiva.
- Prototipado de asistentes conversacionales en local: su tamano de 4B y cuantizacion 8-bit facilitan iteracion rapida en entornos de desarrollo con MLX.
- Evaluacion de seguridad de modelos: el modelo puede emplearse como referencia controlada para medir respuestas a prompts sensibles en investigacion de alineamiento.
- Clasificacion y etiquetado de imagenes en pipelines privados: al ejecutarse localmente, permite procesar imagenes que no deben salir del dispositivo.
- Generacion de texto en aplicaciones offline: uso en entornos sin conectividad gracias a la ejecucion local sobre Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible explicitamente; el repo ocupa 4.5 GB en pesos MLX 8-bit, lo que orienta a un rango de memoria en torno a esa magnitud, aunque no es un dato oficial.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M1/M2/M3/M4 y similares); no hay datos de compatibilidad con GPU NVIDIA documentados.
- Cabe en consumer GPU: si, en principio, cualquier Apple Silicon con memoria unificada suficiente para alojar los pesos, aunque no se detalla la RAM minima.
- Opciones de despliegue: libreria MLX; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Uncensored-MLX-8bit | 4B (sin verificar) | No disponible | Apache 2.0 | MLX safetensors 8-bit | Gated |
| Qwen/Qwen3.5-4B (base) | 4B (segun nombre) | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible |
| Otras variantes uncensored de la misma familia | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

Alternativas comparables no disponibles en la informacion proporcionada mas alla del propio modelo base.

## Limitaciones y advertencias
- El modelo es "uncensored/abliterated", por lo que puede generar contenido que otros modelos rechazarian; requiere evaluacion de seguridad antes de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 4B, no mitigado por la cuantizacion.
- El soporte multilingue se limita a ingles segun los tags; su uso en castellano no esta avalado por la informacion.
- Licencia Apache 2.0 permite uso comercial, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- La cuantizacion 8-bit en MLX puede degradar ligeramente la calidad respecto al base en tareas sensibles.
- No se documentan politicas de uso responsable adicionales ni evaluaciones de sesgos.
- El contexto maximo no se especifica, lo que limita la planificacion de pipelines.
- La arquitectura y datos de alineamiento del base no estan detallados, por lo que los resultados dependen del comportamiento del modelo original.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
