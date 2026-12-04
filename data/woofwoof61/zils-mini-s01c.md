# woofwoof61/zils-mini-s01c

## Resumen

Zils d3-mini s01c es un modelo de decisión publicado por el usuario woofwoof61 en Hugging Face, derivado por fine-tune de t-tech/T-Decision-1-4B, que a su vez es un ajuste de Qwen/Qwen3.5-4B. El modelo conserva sin cambios los pesos de lenguaje y visión del modelo base y se presenta como un "body" (cuerpo) para el pool d3-mini de la subred 127 de Zils, un entorno de competición de modelos de decisión. La licencia es Apache 2.0 y el repositorio ocupa 9,1 GB con pesos en bfloat16.

El modelo cuenta con 4.539.265.536 parámetros totales según los safetensors del repositorio, lo que lo sitúa en la franja de 4B. No es un MoE: no se declaran parámetros activos ni arquitectura dispersa. La model card indica explícitamente que los tensores se almacenan en bfloat16, que se han omitido los tensores fuera del chasis del pool y que no se ha modificado ningún valor que el pool lea. Tampoco se incluye la capa de lectura (readout) del modelo original, ya que el pool aplica su propia capa de respuesta fijada.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de competición más que de un modelo listo para producción. No hay pipeline declarado, no hay descargas ni likes, no se especifican idiomas soportados y la model card no documenta datos de entrenamiento, benchmarks ni capacidades. Cualquier evaluación práctica debe remitirse al modelo base t-tech/T-Decision-1-4B y, en última instancia, a Qwen/Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B vía T-Decision-1-4B); detalles no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de su linaje: el modelo deriva de t-tech/T-Decision-1-4B (revisión c3312e62e5b1d0a1b6cf06bee56eb5cbacd4ca6a), un fine-tune de Qwen/Qwen3.5-4B. La model card indica que los pesos de lenguaje y visión son los del modelo base sin cambios y que el artefacto se somete como "soup body" para el pool d3-mini de la subred 127 de Zils. Se desconoce si hubo mezcla de pesos (model soup), RLHF, DPO u otras etapas de alineación en este repositorio concreto.

El detalle técnico más relevante es el proceso de empaquetado: los tensores se almacenan en bfloat16 porque el pool calcula hashes sobre los valores en esa precisión, se excluyen los tensores fuera del chasis del pool y no se incluye la capa de lectura del modelo original, ya que el pool ejecuta cada body con su propia capa de respuesta fijada. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base, aunque no documentadas en esta model card.
- Procesamiento de visión: la model card menciona pesos de visión conservados del modelo base, lo que sugiere capacidad multimodal, sin especificaciones adicionales.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.
- Tarea específica de decisión: el modelo está empaquetado para el pool d3-mini de Zils, orientado a tareas de decisión evaluadas por dicho pool.

## Casos de uso

- Evaluación en el pool d3-mini de Zils: el uso previsto es someter el body a la competición del pool, que aplica su propia capa de respuesta y evalúa el rendimiento en tareas de decisión.
- Investigación sobre model soups y empaquetado de pesos: sirve como ejemplo reproducible de cómo se prepara un body en bfloat16 con hashes verificables y sin la capa de lectura.
- Estudio de linajes de fine-tunes: permite analizar la cadena Qwen3.5-4B → T-Decision-1-4B → zils-mini-s01c y comparar artefactos derivados.
- Base para experimentos de decisión con modelos de 4B: al conservar los pesos de lenguaje y visión, puede reutilizarse como punto de partida en pipelines de investigación que requieran un modelo de ese tamaño.
- Reproducción de entornos de competición: útil para replicar el entorno del pool y validar el proceso de hashing en bfloat16.
- Docencia sobre licencias y atribución: buen caso práctico de un derivado Apache 2.0 que atribuye todo el crédito a los autores originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,1 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio completo ocupa 9,1 GB.
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ en la información disponible; habría que generarlas a partir de los safetensors.
- GPU recomendadas: no disponible en la model card; por tamaño, cabría en GPUs consumer con 12-16 GB de VRAM en bfloat16, y en GPUs de datacenter (A100, H100) sin problema.
- Despliegue: no se documentan opciones (vLLM, llama.cpp, Ollama, TGI); al ser safetensors estándar, sería compatible con frameworks que acepten el formato, previa verificación de la arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-s01c | 4,54B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| t-tech/T-Decision-1-4B | no disponible | no disponible | Apache 2.0 (según model card) | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible | Hugging Face |

La comparación de rendimiento no es posible: no hay benchmarks publicados para ninguno de los tres modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay pipeline, idiomas, contexto, benchmarks ni datos de entrenamiento declarados.
- Artefacto de competición: el modelo está pensado para el pool d3-mini de Zils y no se ha validado para uso general en producción.
- Capa de lectura omitida: al no incluir el readout del modelo original, no es directamente utilizable como el modelo base sin añadir una capa de respuesta compatible.
- Sesgos y alucinaciones: no documentados; se heredan los del modelo base, que no se detallan.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base y de Qwen3.5-4B antes de desplegar.
- Cero tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-01): conviene tratar los metadatos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-mini-s01c
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión del modelo base citada: c3312e62e5b1d0a1b6cf06bee56eb5cbacd4ca6a
