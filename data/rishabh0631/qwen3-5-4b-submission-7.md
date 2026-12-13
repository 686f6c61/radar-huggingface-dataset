# rishabh0631/qwen3.5-4b-submission-7

## Resumen

Qwen3.5-4B Submission 7 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario rishabh0631 en Hugging Face. Se distribuye cuantizado en formato FP8 dinámico mediante la librería compressed-tensors, con pesos W8A8 por canal y activaciones dinámicas por token, mientras que el `lm_head`, el codificador visual y determinadas proyecciones del bloque GDN se mantienen en BF16. El modelo base pertenece a la familia Qwen3.5, con arquitectura multimodal image-text-to-text y 4.539.265.536 parámetros totales.

El modelo está orientado a generación de texto y extracción de JSON con salidas estructuradas, e incorpora por defecto el modo no-thinking (etiquetas think vacías) en la plantilla de chat. Su licencia Apache 2.0 y su tamaño contenido lo hacen adecuado para despliegues en GPU de gama alta para consumidor o profesional, con recetas de servicio proporcionadas para vLLM sobre hardware Blackwell.

La relevancia actual radica en su combinación de cuantización FP8 con decodificación especulativa por n-gramas y salidas estructuradas, lo que lo posiciona para tareas de extracción de información y pipelines de agentes donde la latencia y el coste por token son críticos. El repositorio tiene 5,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5, con bloque GDN) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en la receta de vLLM) |
| Tipos de cuantizacion | FP8 dinámico (W8A8, pesos por canal y activaciones por token); `lm_head`, codificador visual y `in_proj_a`/`in_proj_b` del GDN en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo deriva del Qwen3.5-4B, un transformer multimodal con capacidad image-text-to-text. La model card menciona un bloque denominado GDN con proyecciones `in_proj_a` e `in_proj_b`, que se mantienen en BF16 durante la cuantización. El ajuste fino se aplicó sobre el modelo base y posteriormente se cuantizó a FP8 dinámico con compressed-tensors, resultando en un checkpoint de 5,16 GB. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones técnicas destacables, la plantilla de chat incorpora por defecto el modo no-thinking con etiquetas think vacías, y el `generation_config.json` define dos tokens EOS (`<|im_end|>` con id 248046 y `<|endoftext|>` con id 248044). La receta de servicio recomendada activa decodificación especulativa por n-gramas (`ngram`, 5 tokens especulativos, `prompt_lookup_max` de 4), caché KV en FP8, prefix caching, chunked prefill y salidas estructuradas con backend xgrammar.

## Capacidades

- Generación de texto conversacional y continuaciones multi-turno.
- Extracción de JSON y salidas estructuradas, con soporte explícito del backend xgrammar en vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador visual mantenido en BF16.
- Modo no-thinking por defecto, con etiquetas think vacías insertadas en la plantilla de chat.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de decodificación especulativa por n-gramas para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Extracción de JSON en pipelines de datos: el modelo está etiquetado para json-extraction y structured-outputs, y la receta de vLLM con xgrammar garantiza que la salida cumpla un esquema definido, lo que lo hace adecuado para poblar bases de datos a partir de texto libre.
- Servicio de chat con contexto largo: con 32.768 tokens de ventana configurados y prefix caching activado, puede gestionar conversaciones multi-turno con historial extenso reduciendo el coste de reprocesamiento del prefijo.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text, puede extraer información de capturas, formularios escaneados o figuras combinando el codificador visual con la generación de texto estructurado.
- Despliegue en GPU profesional con vLLM: la receta incluida para RTX PRO 6000 Blackwell (SM120) con caché KV en FP8 y decodificación especulativa permite servir el modelo con latencia reducida en entornos de producción.
- Generación asistida en aplicaciones de escritorio o estación de trabajo: con 4,5 mil millones de parámetros y cuantización FP8, el checkpoint de 5,16 GB puede ejecutarse en GPUs de gama alta para consumidor con suficiente VRAM.
- Prototipado rápido de agentes con salidas verificables: la combinación de structured outputs y tokens EOS bien definidos facilita la integración en bucles de agente donde cada paso debe devolver un objeto JSON parseable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado ocupa 5,16 GB; con caché KV en FP8 y 32.768 tokens de contexto, se recomienda al menos 16-24 GB de VRAM para margen operativo.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) según la receta oficial del autor; también cabe en A100, H100 y RTX 4090 por tamaño de pesos.
- Cabe en GPU de consumidor: sí, en modelos con 16 GB o más de VRAM (RTX 4080/4090, RTX 5080/5090), siempre que se ajuste la longitud de contexto y la ocupación de memoria.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con `--trust-remote-code`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill` y `--structured-outputs-backend xgrammar`. Otros motores no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; la receta incluye decodificación especulativa por n-gramas (5 tokens especulativos) que debería reducir la latencia en cargas con repetición de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rishabh0631/qwen3.5-4b-submission-7 | 4.539.265.536 | 32.768 (configurado) | Apache 2.0 | safetensors FP8 | Ajuste fino cuantizado, multimodal, salidas estructuradas |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | no disponible | Modelo original sin cuantizar del que deriva |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente al modelo base es desconocido.
- El repositorio no registra descargas ni likes, lo que limita la validación comunitaria del ajuste fino.
- La model card no detalla el dataset de ajuste fino ni el proceso de entrenamiento, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en extracción de JSON cuando el esquema no restringe suficientemente la salida.
- El modo no-thinking está fijado por defecto en la plantilla de chat; forzar razonamiento explícito puede requerir modificar la plantilla.
- La receta de servicio está validada para vLLM sobre Blackwell (SM120); el comportamiento en otras GPUs o motores no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Los idiomas soportados no están declarados, por lo que el rendimiento multilingüe es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-4b-submission-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
