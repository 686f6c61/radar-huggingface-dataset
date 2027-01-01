# Xylolabs/Qwen3.5-2B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen3.5-2B de Qwen, publicada por Xylolabs el 1 de diciembre de 2026 y actualizada el 1 de enero de 2027. El modelo base es un modelo multimodal de Qwen con aproximadamente 2.000 millones de parametros, disenado para tareas de image-text-to-text y generacion conversacional. Esta version concreta anade el etiquetado "abliterated" y "uncensored", lo que indica que se han eliminado o reducido las capas de rechazo del modelo original mediante tecnicas de abliteration.

La relevancia practica de esta ficha reside en que el formato MLX permite ejecutar el modelo en Apple Silicon (macOS) con un consumo de memoria reducido gracias a la cuantizacion de 4 bits, y el repo ocupa 1,8 GB. El acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), modelo base Qwen3.5-2B |
| Parametros totales | No disponible (etiqueta del base: Qwen3.5-2B; recuento sin verificar por el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

Nota: el tamano del repositorio es de 1,8 GB y su descarga esta restringida (gated).

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-2B mas alla de su naturaleza Transformer y su capacidad multimodal (image-text-to-text). El modelo derivado se distribuye en formato MLX, cuantizado a 4 bits, y ha sido sometido a una tecnica de abliteration que elimina direcciones de rechazo en los pesos del modelo, lo que reduce la probabilidad de respuestas de negativa ante solicitudes que el modelo original filtraria. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes y texto (pipeline image-text-to-text) integrada en el modelo base Qwen3.5-2B.
- Razonamiento general y respuesta a instrucciones.
- Ejecucion local en Apple Silicon mediante MLX.
- Comportamiento "uncensored": menor tasa de rechazos ante solicitudes sensibles gracias a la abliteration.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Experimentacion local en macOS: el modelo se ejecuta en Apple Silicon con MLX, lo que permite probar un modelo multimodal de 2B parametros con 4 bits de cuantizacion sin depender de la nube.
- Prototipado de aplicaciones de vision-lenguaje: al aceptar entradas de imagen y texto, sirve para construir demos de descripcion de imagenes, preguntas sobre capturas o analisis de documentos escaneados en entornos de desarrollo.
- Investigacion sobre abliteration y seguridad: util para comparar el comportamiento del modelo original frente a la version sin capas de rechazo en tareas de red teaming o evaluacion de sesgos.
- Asistentes conversacionales locales con requisitos de baja latencia y privacidad: al ejecutarse completamente en local, los datos no abandonan la maquina.
- Generacion de texto creativo sin filtros: el etiquetado uncensored lo hace adecuado para autores que necesitan respuestas no censuradas en guiones, ficcion o contenido sensible.
- Educacion y analisis de imagenes en escritorio: uso como asistente para interpretar diagramas, graficos o fotografias en flujos de trabajo personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,8 GB, por lo que la inferencia en 4 bits cabe en sistemas Apple Silicon con 8 GB de memoria unificada o superior (estimacion por tamano, sin verificar).
- No se dispone de datos de VRAM ni de GPUs NVIDIA recomendadas; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: libreria MLX (Python), mlx-vlm para el pipeline multimodal.
- No se dispone de estimaciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-MLX-4bit | 2B (base) | No disponible | Apache 2.0 | Gated en Hugging Face, 668 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache 2.0 | Publico en Hugging Face |
| Otros modelos 2B abliterated en MLX | No disponible | No disponible | No disponible | No disponible |

Comparativa limitada a lo documentado en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- La abliteration reduce los rechazos del modelo y puede aumentar la generacion de contenido sensible, sesgado o inapropiado; no se recomienda su uso en produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 2B parametros, especialmente en tareas de conocimiento factual o razonamiento complejo.
- No se documentan los idiomas soportados ni la longitud de contexto maxima.
- La cuantizacion de 4 bits introduce perdida de precision frente al modelo base, lo que puede degradar la calidad en tareas exigentes.
- Aunque la licencia del base es Apache 2.0, el autor no detalla condiciones adicionales sobre el uso comercial de la version modificada.
- El recuento de parametros no ha sido verificado por el autor y no debe inferirse de el el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
