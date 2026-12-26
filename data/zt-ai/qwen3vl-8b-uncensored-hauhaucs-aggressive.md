# zt-ai/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3VL-8B-Uncensored-HauhauCS-Aggressive es una variante sin censura del modelo multimodal Qwen3-VL-8B de Alibaba Qwen, redistribuida por el usuario zt-ai y derivada del trabajo de HauhauCS. Se trata de un modelo vision-language de 8B parámetros (8.190.735.360 según metadatos del Hub) que combina procesamiento de texto e imagen con una ventana de contexto de 256K tokens, pensado para entornos donde las respuestas rechazadas del modelo original resultan un obstáculo.

El autor declara que no se han modificado datasets ni capacidades: el modelo conserva el comportamiento del Qwen3-VL-8B original y solo elimina los mecanismos de rechazo. Existe una variante "Aggressive" con desactivación más fuerte de las negativas y una "Balanced" recomendada para tareas de agentes y código donde la fiabilidad es crítica.

Su relevancia es acotada: distribución en GGUF para llama.cpp, LM Studio y koboldcpp, licencia Apache 2.0 y soporte de imagen mediante archivo mmproj separado. El repositorio ocupa 38,0 GB e incluye cuantizaciones desde BF16 hasta Q4_K_M. No consta pipeline declarado, ni descargas ni likes en el momento de la consulta, lo que indica un artefacto reciente y de adopción nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basada en Qwen3-VL-8B; detalles internos no disponibles |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); proyector visual mmproj en f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye archivo mmproj-f16.gguf para entrada de imagen) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B: un transformer multimodal con codificador visual y proyector hacia el modelo de lenguaje, capaz de recibir imágenes y texto en la misma conversación. La model card no documenta la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención o estrategia de posicionamiento para 256K de contexto). En los pesos GGUF se acompaña un archivo `mmproj-f16.gguf` de 1,1 GB que actúa como proyector visual y es imprescindible para el procesamiento de imágenes.

No hay información sobre el entrenamiento original (número de tokens, composición del corpus, fases de preentrenamiento y postentrenamiento, uso de RLHF o DPO). El autor afirma explícitamente que no se han cambiado datasets ni capacidades respecto al modelo base, y que la intervención se limita a eliminar los rechazos, sin describir el procedimiento concreto de ablación ni el número de ejemplos utilizado. Tampoco se documentan innovaciones técnicas propias más allá de la cuantización para GGUF.

## Capacidades

- Generación de texto en inglés y chino, con longitud de contexto de hasta 256K tokens.
- Comprensión de imagen y conversación multimodal, siempre que se cargue el archivo mmproj junto al modelo principal.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Respuestas sin rechazo en la variante Aggressive, con una versión Balanced para tareas donde la fiabilidad pesa más.
- Compatibilidad de endpoints (`endpoints_compatible` según el Hub).
- Ejecución en llama.cpp, LM Studio, koboldcpp y otros motores que consuman GGUF.
- No se documentan tool calling, function calling, modo de razonamiento explícito, audio ni decodificación especulativa.

## Casos de uso

- Descripción y etiquetado de imágenes en lote: cargando modelo y mmproj con llama.cpp, puede procesar capturas, fotografías o diagramas y devolver descripciones en inglés o chino para alimentar índices de búsqueda multimodal.
- Análisis de capturas de interfaz y documentación técnica: dado que el modelo conserva las capacidades del base, permite extraer texto y estructura de screenshots y planos para tareas de soporte o auditoría visual.
- Conversaciones largas sobre documentos extensos con soporte de imagen: la ventana de 256K permite mantener historiales amplios o incluir figuras y páginas escaneadas sin trocear el contexto.
- Redacción y asistencia creativa sin fricción: la variante Aggressive está pensada para escenarios de escritura donde los rechazos del modelo base interrumpen la generación, siempre que se apliquen filtros de salida propios.
- Órdenes de abuso o análisis de contenido no seguro: útil para investigación en moderación, evaluación de jailbreaks o generación de contraejemplos adversarios en un entorno controlado.
- Experimentación local en equipos modestos: con Q4_K_M (4,7 GB) más mmproj (1,1 GB) se pueden levantar interfaces conversacionales con imagen en GPU de consumo mediante LM Studio o koboldcpp.
- Base para fine-tuning o cuantizaciones adicionales: los pesos GGUF permiten evaluar comportamiento antes de invertir en entrenamiento, aunque para ajuste fino haría falta el peso en formato original no disponible en este repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM aproximada para inferencia, según cuantización: Q4_K_M ~4,7 GB de pesos más ~1,1 GB del mmproj y margen para KV cache; Q6_K ~6,3 GB; Q8_0 ~8,2 GB; BF16 ~16 GB.
- El KV cache crece con el contexto: con 256K tokens puede consumir decenas de GB, por lo que en GPU de consumo conviene limitar la longitud o usar cuantización del cache.
- GPU de centro de datos: A100 40/80 GB, H100 80 GB para contexto largo en BF16 o Q8_0 sin cuantizar el cache.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 o Q8_0 con contexto moderado, y en RTX 3090/4080 con Q6_K/Q8_0; tarjetas de 8 GB pueden ejecutar Q4_K_M con contexto reducido.
- Despliegue: llama.cpp, LM Studio, koboldcpp y servidores compatibles GGUF. No hay formato safetensors ni soporte documentado para vLLM o TGI en este repositorio.
- Latencia y throughput: no disponibles. Los metadatos del Hub no incluyen pipeline declarado ni mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zt-ai/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive | 8B | 256K | Sí (mmproj) | Apache 2.0 | GGUF en este repo; 0 descargas |
| Qwen/Qwen3-VL-8B | 8B | 256K (según model card citada) | Sí | Apache 2.0 | Modelo base oficial |
| HauhauCS/Qwen3VL-8B-Uncensored-HauhauCS-Balanced | 8B | 256K (según model card citada) | Sí | no indicada en la información disponible | Variante Balanced del mismo autor |

No hay datos de rendimiento comparado entre las tres variantes en la información disponible; la diferencia documentada es únicamente el nivel de rechazo (Aggressive frente a Balanced) y la recomendación del autor de usar Balanced para agentes y código.

## Limitaciones y advertencias

- Modelo sin censura por diseño: puede generar contenido ofensivo, ilegal o peligroso; no debe desplegarse en aplicaciones de cara al público sin filtros de salida y política de uso.
- La variante Aggressive reduce la fiabilidad en tareas sensibles a instrucciones, según advierte el propio autor, que recomienda Balanced para agentes y código.
- Idiomas limitados a inglés y chino según los metadatos del Hub; el rendimiento en castellano y otras lenguas no está documentado.
- Riesgo de alucinación inherente al modelo base y a la cuantización; no hay evaluaciones publicadas específicas para esta variante.
- Licencia Apache 2.0 declarada, heredada del modelo base; conviene verificar la compatibilidad de uso comercial con las condiciones del proyecto Qwen3-VL original.
- Sin métricas de descargas, likes, benchmarks ni pipeline declarado: el artefacto no ha sido validado de forma independiente.
- Repositorio de 38,0 GB con múltiples cuantizaciones; la descarga completa puede ser innecesaria si solo se busca una variante.
- La entrada de imagen depende del archivo mmproj-f16.gguf; cargar solo el GGUF principal elimina la capacidad visual sin aviso evidente.
- Con 256K de contexto, el consumo de memoria del KV cache puede inviabilizar el despliegue en GPU de consumo si no se recorta la longitud efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zt-ai/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive
- Modelo base Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B
- Variante Balanced: https://huggingface.co/HauhauCS/Qwen3VL-8B-Uncensored-HauhauCS-Balanced
- Discord del proyecto: https://discord.gg/SZ5vacTXYf
