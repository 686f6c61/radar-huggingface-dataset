# rishabh0631/qwen3.5-4b-submission-4

## Resumen

Qwen3.5-4B — Submission 4 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, publicado por el usuario rishabh0631 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text orientado a la generacion de texto y a la extraccion de estructuras JSON, con soporte declarado para salidas estructuradas (structured outputs). El ajuste se ha fusionado en precision completa BF16 y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines propios.

El modelo conserva la arquitectura del Qwen3.5-4B original, con aproximadamente 4.540 millones de parametros totales (4.539.265.536 segun los pesos en safetensors) y un tamano de repositorio de 9,1 GB, coherente con un checkpoint en BF16. La model card indica que el modo no-thinking queda fijado por defecto mediante la plantilla de chat, y que la configuracion de generacion incluye dos tokens EOS distintos, lo que simplifica el despliegue en produccion al evitar que el modelo emita razonamiento intermedio no deseado.

Su relevancia actual reside en el enfoque practico: un modelo de 4B especializado en extraccion JSON y salidas estructuradas, desplegable en una sola GPU, con una receta de servicio para vLLM que activa decodificacion especulativa por ngramas, cache KV en fp8 y backend xgrammar para salidas estructuradas. Es un perfil adecuado para tareas de extraccion de datos y agentes ligeros donde el coste por token y la latencia importan mas que el rendimiento bruto en benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun la receta de vLLM con `--max-model-len 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; compatible con fp8 para cache KV en vLLM; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha ajustado de forma supervisada y posteriormente fusionado en BF16 completo. La model card no detalla la composicion del dataset de ajuste fino, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO; esa informacion figura como no disponible. Si se explicita que el ajuste esta orientado a salidas estructuradas y extraccion JSON, lo que sugiere un entrenamiento centrado en tareas de serializacion y formato.

La innovacion tecnica destacable no esta en la arquitectura sino en la configuracion de despliegue: el modo no-thinking queda incorporado por defecto en `chat_template.jinja` y `tokenizer_config.json`, y `generation_config.json` declara dos tokens de fin de secuencia (`<|im_end|>` con id 248046 y `<|endoftext|>` con id 248044). La receta de vLLM recomendada incluye decodificacion especulativa por ngramas (5 tokens especulativos, `prompt_lookup_max` 4), prefijo cacheado, prefill por trozos y backend xgrammar para structured outputs, lo que apunta a un uso intensivo en generacion de JSON validado por gramatica.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Extraccion de informacion estructurada y generacion de JSON validado (structured outputs con xgrammar).
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text declarado en los tags).
- Modo no-thinking fijado por defecto, sin emision de etiquetas think.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue gestionado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de JSON desde documentos: el modelo recibe texto o imagen y devuelve un objeto JSON conforme a un esquema, apoyado en el backend xgrammar de vLLM para garantizar validez sintactica y conformidad con el esquema.
- Enriquecimiento de datos en pipelines ETL: integrado como paso de transformacion que convierte texto libre (correos, facturas, tickets) en campos estructurados listos para base de datos.
- Procesamiento de formularios escaneados: al ser un modelo image-text-to-text, puede recibir la imagen de un formulario y extraer los campos relevantes en formato JSON.
- Backend de agentes ligeros: con 4,54 mil millones de parametros y contexto de 32.768 tokens, es viable como modelo de extraccion de parametros de herramientas en un bucle de agente, resolviendo la llamada estructurada en una sola GPU.
- Clasificacion y etiquetado a escala: la decodificacion especulativa por ngramas y el prefix caching de vLLM reducen la latencia en cargas con prompts repetidos, adecuado para clasificar grandes volumenes de registros.
- Servicio de extraccion de datos en produccion: la receta de vLLM con cache KV en fp8 y `gpu-memory-utilization 0.90` permite desplegar el modelo en una RTX PRO 6000 o en GPU Hopper con un unico proceso de servicio.
- Asistente conversacional con salida controlada: al fijar el modo no-thinking, las respuestas son directas y predecibles, apropiado para interfaces donde no se desea mostrar razonamiento intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens y cache KV en fp8, se recomienda reservar al menos 24 GB de VRAM y preferiblemente 48 GB para margen operativo.
- GPU recomendadas segun la model card: RTX PRO 6000 (Blackwell) y GPU Hopper; cualquier GPU con al menos 24 GB de VRAM puede alojar los pesos en BF16, aunque el contexto completo exige mas memoria.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo, RTX 4090 o RTX 3090) si se limita la longitud de contexto o se usa cache KV en fp8; con contexto de 32.768 tokens el margen es ajustado.
- Opciones de despliegue: vLLM es la via documentada por el autor, con `--dtype bfloat16`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--kv-cache-dtype fp8`, `--structured-outputs-backend xgrammar` y decodificacion especulativa por ngramas. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles; la decodificacion especulativa por ngramas y el prefix caching estan pensados para reducir latencia en cargas con prompts repetidos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B — Submission 4 | ~4,54 B | 32.768 tokens (config. vLLM) | Apache 2.0 | Ajuste fino para structured outputs y extraccion JSON |
| Qwen/Qwen3.5-4B (base) | ~4,54 B | no disponible | Apache 2.0 (segun el modelo base) | Modelo original sin el ajuste de formato |
| Alternativas de 4B para extraccion JSON | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni robustez; se desconoce el comportamiento del ajuste fuera del dominio de extraccion estructurada.
- Riesgo de alucinacion inherente a los modelos generativos: en extraccion de campos, puede inventar valores si el esquema o el prompt no restringen suficientemente la salida.
- El ajuste esta especializado en structured outputs y extraccion JSON; su rendimiento en tareas generales de razonamiento o codigo puede degradarse respecto al modelo base.
- Idiomas soportados no documentados: se desconoce si el ajuste conserva el multilingueismo del modelo base o lo ha reducido.
- La longitud de contexto de 32.768 tokens proviene de la receta de vLLM, no de una especificacion oficial del modelo; contextos mayores no estan garantizados.
- El checkpoint se publica en BF16 (9,1 GB), lo que limita su despliegue en GPU con menos de 24 GB de VRAM sin cuantizacion adicional no documentada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B por si impone restricciones adicionales.
- El autor recomienda `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio; revisar el contenido antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-4b-submission-4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
