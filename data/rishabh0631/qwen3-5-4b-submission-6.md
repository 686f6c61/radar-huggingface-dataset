# rishabh0631/qwen3.5-4b-submission-6

## Resumen

Qwen3.5-4B Submission 6 es un ajuste fino del modelo base Qwen/Qwen3.5-4B, publicado por el usuario rishabh0631 en Hugging Face. Se trata de una variante cuantizada a FP8 dinámico mediante la librería compressed-tensors, orientada a la extracción de JSON y a la generación de salidas estructuradas. El modelo conserva la arquitectura multimodal del original (etiqueta image-text-to-text) y está pensado para servir en producción con vLLM sobre hardware Blackwell.

El modelo cuenta con 4.539.265.536 parámetros reales según los pesos en safetensors, un repositorio de 5,5 GB y licencia Apache 2.0. La cuantización W8A8 (pesos por canal en FP8, activaciones dinámicas por token) reduce el peso a 5,16 GB, manteniendo en BF16 el `lm_head`, el codificador visual y las proyecciones `in_proj_a`/`in_proj_b` del mecanismo GDN.

Su relevancia radica en que combina un modelo base reciente de la familia Qwen3.5 con un pipeline de despliegue ya optimizado: modo no-thinking horneado por defecto en la plantilla de chat, doble token EOS, decodificación especulativa por n-gramas y backend xgrammar para salidas estructuradas. Es una pieza pensada para tareas de extracción de información y agentes que necesitan respuestas en JSON válido de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mecanismo GDN; detalles completos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en la receta de vLLM; maximo nativo no disponible) |
| Tipos de cuantizacion | FP8_DYNAMIC (W8A8, pesos por canal + activaciones dinamicas por token); lm_head, encoder visual e in_proj_a/in_proj_b en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. La model card menciona un componente denominado GDN con proyecciones `in_proj_a` e `in_proj_b`, que se mantienen en BF16 tras la cuantización por su sensibilidad numérica, junto con el codificador visual y el `lm_head`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el ajuste fino.

La innovación principal de esta publicación es el pipeline de cuantización y despliegue. Se aplica compressed-tensors en modalidad FP8_DYNAMIC, con pesos cuantizados por canal y activaciones cuantizadas dinámicamente por token, lo que reduce el peso a 5,16 GB. Además, la plantilla de chat fija el modo no-thinking mediante etiquetas think vacías como comportamiento por defecto, y el `generation_config.json` declara dos tokens EOS (`<|im_end|>` con id 248046 y `<|endoftext|>` con id 248044) para evitar generaciones que no terminen correctamente. La receta de servicio incluye decodificación especulativa por n-gramas y backend xgrammar para salidas estructuradas.

## Capacidades

- Generación de texto conversacional en modo no-thinking por defecto, con etiquetas think vacías horneadas en la plantilla de chat.
- Procesamiento de entradas imagen-texto, heredado del modelo base multimodal.
- Extracción de JSON y generación con salidas estructuradas, reforzada por el backend xgrammar y las etiquetas structured-outputs y json-extraction.
- Soporte de decodificación especulativa por n-gramas (prompt lookup), útil en tareas con alta repetición de contexto como la extracción de campos.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como servicio.
- Soporte multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Extracción de JSON en pipelines de datos: el modelo está etiquetado explícitamente para json-extraction y structured-outputs, y con el backend xgrammar de vLLM se puede forzar un esquema JSON válido en cada respuesta, lo que lo hace adecuado para convertir documentos o conversaciones en registros estructurados.
- Servicio de chat conversacional en producción: con 32.768 tokens de contexto configurados y prefix caching activado, puede mantener conversaciones multi-turno con historiales largos sin recalcular el prefijo en cada turno.
- Procesamiento de documentos con imágenes: al conservar el codificador visual en BF16 y la etiqueta image-text-to-text, puede recibir capturas, formularios escaneados o diagramas junto con instrucciones de texto para extraer información.
- Enriquecimiento de datos por lotes: la cuantización FP8 reduce el peso a 5,16 GB, lo que permite ejecutar varias instancias o lotes grandes en una sola GPU y procesar volúmenes altos de extracción de campos.
- Backend de agentes con salidas verificables: la combinación de doble EOS, modo no-thinking y salidas estructuradas reduce respuestas truncadas o mal formadas, algo crítico cuando un orquestador de agentes parsea la salida del modelo de forma automática.
- Despliegue en infraestructura Blackwell: la receta de vLLM está validada para SM120 (RTX PRO 6000 Blackwell), con kv-cache en FP8 y decodificación especulativa, lo que permite servir el modelo con latencia reducida en hardware de gama profesional reciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,16 GB solo para pesos en FP8; con kv-cache en FP8 y 32.768 tokens de contexto, la huella total crece de forma proporcional al tamaño del lote y la longitud de secuencia.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) según la receta del autor; GPUs con soporte de FP8 y suficiente memoria para el contexto configurado.
- Cabe en GPU de consumo: probable en GPUs con al menos 8-12 GB de VRAM para contextos cortos, aunque no está verificado en la información disponible.
- Opciones de despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--structured-outputs-backend xgrammar` y decodificación especulativa por n-gramas. Otros motores (llama.cpp, Ollama, TGI) no están documentados para este formato compressed-tensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-4b-submission-6 | 4.539.265.536 | 32.768 (configurado) | FP8_DYNAMIC | Apache 2.0 | Ajuste para JSON y salidas estructuradas |
| Qwen/Qwen3.5-4B (base) | No disponible | No disponible | BF16 original | Apache 2.0 | Modelo base sin cuantizar ni ajuste de plantilla |
| Alternativas de ~4B | No disponible | No disponible | No disponible | No disponible | Sin datos suficientes en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de uso en producción.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin información sobre su dataset de entrenamiento, los sesgos heredados son desconocidos.
- Riesgo de alucinación inherente a los modelos generativos; el modo no-thinking por defecto elimina la fase de razonamiento explícito, lo que puede reducir la precisión en tareas que requieren verificación interna.
- La longitud de contexto de 32.768 tokens es la configurada en la receta de vLLM, no necesariamente el máximo nativo del modelo base.
- Idiomas soportados no documentados; no se debe asumir cobertura multilingüe sin verificación.
- La cuantización FP8 puede introducir degradación numérica frente al modelo base en BF16, especialmente en tareas sensibles a la precisión.
- El despliegue depende de `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar los archivos antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las condiciones del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/rishabh0631/qwen3.5-4b-submission-6)
- [Modelo base Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- Documentación de compressed-tensors: no disponible en la información proporcionada.
- Paper, blog o demo del autor: no disponibles en la información proporcionada.
