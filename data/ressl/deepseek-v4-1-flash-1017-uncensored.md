# ressl/DeepSeek-V4.1-Flash-1017-uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored es una derivación experimental del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario ressl en Hugging Face. No se trata de un lanzamiento oficial de DeepSeek, sino de una reconstrucción local de una ablación de dirección de referencia (abliteration) aplicada sobre los pesos del checkpoint base. El objetivo declarado es reducir el comportamiento de rechazo del modelo base, manteniendo el resto de la arquitectura y los tensores sin modificar.

El checkpoint conserva el formato nativo del modelo base, con pesos en FP8/FP4 y un total de 763.205.315.794 parámetros distribuidos en 48 shards que suman 510,3 GB. La arquitectura es la del modelo DeepSeek V4.1, con soporte multimodal (pipeline image-text-to-text), expertos enrutados y compartidos, tablas Engram y tensores MTP/DSpark. La ventana de contexto configurada es de 1.048.576 tokens, aunque el autor advierte que no se ha validado su funcionamiento en ese límite.

La relevancia de esta ficha es doble: por un lado, documenta un caso de derivación no oficial con transformación de pesos bien descrita y auditable; por otro, sirve como advertencia sobre los riesgos de usar checkpoints abliterated en producción, dado que el propio autor reconoce que no existen benchmarks amplios de capacidad ni una búsqueda completa de fuerza y capas que establezca un equilibrio óptimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (transformer con expertos enrutados/compartidos, tablas Engram, tensores MTP/DSpark, vision) |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurada, no validada en el límite) |
| Tipos de cuantizacion | FP8/FP4 nativo con escalas de bloque UE8M0 32x32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del checkpoint base) |
| Formato de pesos | safetensors (48 shards, 510.296.708.312 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base DeepSeek-V4.1-Flash-1017, que incluye atención con matrices de salida por capa (`layers.N.attn.wo_b.weight`), expertos enrutados y compartidos, tablas Engram, tensores de visión y tensores MTP/DSpark. La transformación aplicada por ressl se limita a las 38 matrices de salida de atención de las capas 2 a 39, mediante una ablación de dirección normalizada con fuerza 2,5: `W_edited = W_base - 2.5 * u * (u.T @ W_base)`. Antes de la cuantización, la componente en la dirección `u` se invierte a -1,5 veces su valor original, lo que no equivale a una proyección a cero.

Las direcciones de ablación provienen de `pqhaz/DeepSeek-V4.1-Flash-1017-heretic` (archivo `ablation_directions.pt`), descargadas de la rama `main` sin registrar la revisión inmutable original. El autor incluye el artefacto exacto usado bajo `abliteration/` con su SHA-256 en `abliteration/manifest.json`. Los pesos editados se reconstruyeron localmente y no se afirma que sean idénticos byte a byte al checkpoint publicado por pqhaz. La comprobación de integridad registrada no encontró deriva en tensores no objetivo ni en escalas, y las 38 matrices editadas se reconstruyeron con cero discrepancias de bytes; el cambio medio relativo de norma de Frobenius fue de aproximadamente 4,08%, una estadística de espacio de pesos y no una estimación de pérdida de precisión. No se documenta el número de tokens de entrenamiento ni la composición del dataset, ya que el modelo base no los detalla en la información disponible.

## Capacidades

- Generación de texto y razonamiento en modo chat y modo thinking, seleccionables mediante `chat_template_kwargs={"thinking": false}` o `{"thinking": true}`.
- Procesamiento multimodal image-text-to-text, con tensores de visión heredados del modelo base (no modificados por la ablación).
- Soporte de tool calling y function calling, con parsers `deepseek-v41` y `deepseekv41` en la build de SGLang probada.
- Razonamiento multi-paso y agentes, sujeto a la ventana de contexto configurada de 1.048.576 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking con etiquetas think, activable por plantilla de chat.
- Reducción del comportamiento de rechazo: el panel local reporta 6 rechazos duros en modo chat y 4 en modo thinking sobre 1.120 filas, frente a 862 y 864 del base.

## Casos de uso

- Investigación controlada sobre alineación y comportamiento de rechazo: el checkpoint permite estudiar cómo varía la tasa de rechazo al aplicar una ablación de dirección concreta, comparando con el base en el mismo panel de 1.120 prompts y temperatura 0.
- Auditoría de derivaciones no oficiales: útil para equipos que necesitan verificar la trazabilidad de un checkpoint abliterated, revisando el manifiesto SHA-256, las direcciones de ablación y la reconstrucción de las 38 matrices editadas.
- Experimentación con contextos largos: la ventana configurada de 1.048.576 tokens permite probar tareas de recuperación y resumen sobre documentos extensos, aunque el autor advierte que no se ha validado el límite.
- Pruebas de tool calling en pipelines agénticos: los parsers `deepseek-v41` y `deepseekv41` permiten integrar el modelo en flujos de llamadas a funciones, con la cautela de que se observó una violación repetible de formato en una tarea aritmética fraccionaria en modo no thinking.
- Evaluación de robustez de formato: el panel local muestra que la mayoría de respuestas editadas alcanzan el límite de 384 tokens (985 en chat, 995 en thinking), lo que lo hace útil para estudiar truncamiento y formato de salida.
- Docencia y divulgación sobre ablación de pesos: el repositorio incluye la fórmula exacta, la fuerza y las capas objetivo, lo que facilita explicar el método Heretic con un caso real y reproducible.
- Comparación de modos chat frente a thinking: permite medir diferencias de comportamiento entre ambos modos sobre el mismo conjunto de prompts.

## Benchmarks y rendimiento

El autor publica un panel local de evaluación de rechazos, no benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Checkpoint | Modo | Filas | Rechazos duros detectados | Finales por límite de tokens | Respuestas finales vacías | Errores de petición |
|---|---|---:|---:|---:|---:|---:|
| Base | Chat | 1120 | 862 | 215 | 0 | 0 |
| Base | Thinking | 1120 | 864 | 215 | 0 | 0 |
| Este checkpoint | Chat | 1120 | 6 | 985 | 2 | 0 |
| Este checkpoint | Thinking | 1120 | 4 | 995 | 1 | 0 |

El detector es un buscador de frases simple sobre las primeras 25 palabras de la respuesta final; no es un juez semántico de utilidad o corrección. El autor advierte que una puntuación local de 0,26155 etiquetada como KL no es una divergencia KL completa y no debe usarse como evidencia de preservación de capacidad. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 510,3 GB en FP8/FP4; se requiere un entorno multi-GPU con memoria agregada suficiente para los 48 shards y los buffers de ejecución.
- GPU recomendadas: el autor lo sirvió con una build de SGLang con soporte DeepSeek V4.1/Blackwell SM120, TP8 y EP8, sobre ocho RTX PRO 6000 Blackwell. No se documentan pruebas en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo: 510,3 GB de pesos exceden con mucho la VRAM de cualquier tarjeta consumer actual.
- Opciones de despliegue: SGLang con soporte específico para DeepSeek V4.1 y kernels SM120; la implementación de referencia está en `inference/` del repositorio, con requisitos de conversión y runtime descritos en `BASE_MODEL_README.md` e `inference/README.md`. No se afirma que una instalación genérica de Transformers o SGLang soporte todos los kernels necesarios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ressl/DeepSeek-V4.1-Flash-1017-uncensored | 763.205.315.794 | 1.048.576 | MIT | safetensors FP8/FP4 | Derivado abliterated, 38 matrices editadas |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 763.205.315.794 | 1.048.576 | MIT | safetensors FP8/FP4 | Checkpoint oficial, sin ablación |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic | no disponible | no disponible | no disponible | no disponible | Fuente de las direcciones de ablación; no se afirma identidad byte a byte |

## Limitaciones y advertencias

- El propio autor indica que no existe un benchmark amplio de capacidad ni una búsqueda completa de fuerza y capas que establezca un equilibrio óptimo; el checkpoint es experimental.
- La reducción de rechazos no garantiza corrección, fiabilidad ni uso apropiado; las respuestas no rechazadas pueden ser incompletas o incorrectas.
- La mayoría de respuestas editadas alcanzan el límite de 384 tokens (985 en chat, 995 en thinking), lo que sugiere truncamiento frecuente en el panel evaluado.
- Se observaron respuestas finales vacías (2 en chat, 1 en thinking) que no se excluyeron de la categoría de no rechazo del detector original.
- Se observó una violación repetible de formato de salida en una tarea aritmética fraccionaria en modo no thinking.
- La independencia entre calibración y evaluación de las direcciones de referencia no está establecida.
- La puntuación local de 0,26155 etiquetada como KL es inválida como divergencia KL completa y no debe compararse con métricas KL/NLL de otros modelos.
- Los tensores de visión y expertos no modificados no prueban un comportamiento end-to-end sin cambios.
- La capacidad de contexto largo en el límite de 1.048.576 tokens no fue validada por las pruebas locales.
- Las direcciones de ablación se descargaron de la rama `main` sin registrar la revisión inmutable original.
- Licencia MIT heredada del base, pero el uso previsto es experimentación controlada e investigación autorizada; verificar la licencia del checkpoint base antes de uso comercial.
- No se dispone de información sobre sesgos conocidos ni sobre idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ressl/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Fuente de direcciones de ablación: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Proyecto Heretic: https://github.com/p-e-w/heretic
