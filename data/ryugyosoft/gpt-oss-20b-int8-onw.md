# ryugyosoft/gpt-oss-20b-int8-onw

## Resumen

`ryugyosoft/gpt-oss-20b-int8-onw` es una conversión del modelo `openai/gpt-oss-20b` (arquitectura MoE de OpenAI) preparada para ejecutarse exclusivamente sobre la NPU integrada de procesadores Intel Core Ultra mediante el motor `onw`, desarrollado por el mismo autor. El objetivo es habilitar la inferencia local de un modelo de 20.000 millones de parámetros sin GPU dedicada, aprovechando la NPU de portátiles y equipos de sobremesa con Meteor Lake, Arrow Lake, Lunar Lake o Panther Lake.

El modelo mantiene la arquitectura MoE del original (32 expertos por capa, con 4 activos por token) y re-cuantiza los expertos a INT8 por canal (partiendo de los pesos MXFP4 del modelo base), además de cuantizar a INT8 las capas de atención, los embeddings y la capa de salida. El repositorio ocupa 22,5 GB y requiere unos 21 GB de memoria en ejecución, por lo que está pensado para equipos con 24 GB de RAM o más; existe una variante INT4 de 11,4 GB para equipos de 16 GB.

Su relevancia radica en que, según el autor, es la primera implementación pública conocida capaz de ejecutar `gpt-oss-20b` únicamente sobre NPU de Intel, con una velocidad medida de 6 tokens/s en una NPU 3720 (Core Ultra 9 285HX) y una API compatible con OpenAI expuesta en `http://localhost:8000/v1`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basado en `openai/gpt-oss-20b`), 25 bloques más capa de salida, 32 expertos por capa con router top-4 |
| Parámetros totales | 20.000 millones (modelo base `gpt-oss-20b`) |
| Parámetros activos | 4 de 32 expertos por token (valor exacto de parámetros activos no disponible) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base usa atención sliding de 128 y capas full con KV paginado; longitud máxima no especificada) |
| Tipos de cuantización | INT8 por canal en expertos, atención, embeddings y capa de salida; pesos originales en MXFP4 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Gráficos XML + binarios propios de `onw` (`seg*_S1.xml`, `seg*_S16.xml`, `seg*.bin`, `experts.bin`, `shared.bin`, `engine.json`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-20b`: 25 bloques más la capa de salida, cada uno con una capa de atención seguida de un router que selecciona 4 de 32 expertos. Los expertos usan SwiGLU con bias y clamp. La atención combina capas sliding de 128 con capas full con KV paginado, e incorpora attention sink (logits sin valor por cabeza) implementado como columna adicional en el softmax en las capas sliding y como término en el denominador del softmax en las capas full. Las tablas RoPE con escalado YaRN se generan en el host.

La conversión a `onw` no implica entrenamiento: los pesos se re-cuantizan y reconstruyen desde el modelo base MXFP4. Los expertos pasan a INT8 por canal y las capas de atención, embeddings (201.000 tokens de vocabulario) y salida también a INT8; el autor indica que cuantizar los embeddings a INT4 degrada la precisión. Se documentan dos ajustes numéricos específicos para la NPU: el escalado de filas hasta un máximo de 64 antes de RMSNorm (para evitar desbordamiento en FP16 con activaciones residuales de hasta 42.000) y la normalización por token de las activaciones antes de las operaciones INT8, deshaciéndola después. El formato harmony del modelo base se interpreta en el motor: el canal analysis corresponde al modo de razonamiento (etiquetas think), final a la respuesta y commentary con `to=functions.NAME` a llamadas a herramientas en formato OpenAI.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento (thinking) activable mediante `chat_template_kwargs: {"enable_thinking": true}` en la API; la longitud del razonamiento se controla con `reasoning_effort` (`low` con el modo desactivado, `medium` con el modo activado).
- Soporte de tool calling / function calling en formato OpenAI (`tool_calls`) a través del canal commentary del formato harmony.
- Razonamiento multi-paso y uso como agente conversacional, limitado por la velocidad de generación en NPU.
- API compatible con OpenAI servida localmente (`http://localhost:8000/v1`), lo que permite integrarlo con clientes y SDK existentes.
- Procesamiento de prompts de 84 tokens en aproximadamente 4 segundos en la NPU 3720; el cálculo de los 32 expertos cada 16 tokens hace que el preprocesado de prompts sea lento.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente local en portátiles con NPU Intel: el modelo corre íntegramente en la NPU con unos 21 GB de RAM, útil para equipos de 24 GB o más que quieran un asistente conversacional en japonés o inglés sin GPU dedicada ni conexión a la nube.
- Automatización de herramientas mediante function calling: el canal commentary con `to=functions.NAME` se traduce a `tool_calls` en formato OpenAI, lo que permite conectar el modelo a APIs locales o scripts desde un cliente compatible con OpenAI.
- Privacidad de datos en entornos corporativos: al ejecutarse en local con una API en `localhost`, resulta adecuado para tareas con datos sensibles que no pueden salir del equipo, como resumen o clasificación de documentos internos.
- Razonamiento asistido con modo thinking: para tareas que requieren pasos intermedios (análisis de problemas, explicaciones técnicas), se activa `enable_thinking` y el motor muestra el canal de análisis; el `reasoning_effort` ajusta la profundidad.
- Prototipado de aplicaciones de IA en japonés: la combinación de soporte nativo de japonés e inglés y la API compatible con OpenAI facilita probar aplicaciones destinadas a usuarios japoneses sin infraestructura GPU.
- Inferencia de baja concurrencia en escritorio: con 6 tokens/s en NPU 3720, es apto para uso interactivo individual (chat, generación de borradores cortos) más que para cargas de producción de alto rendimiento.
- Evaluación de cuantización INT8 frente a MXFP4: el autor documenta coincidencia exacta en 17 tokens de generación greedy y una diferencia media de logits top-5 de 0,9 frente al modelo bf16 en CPU, lo que lo hace útil como referencia para estudios de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son de inferencia en una NPU 3720 (Core Ultra 9 285HX):

| Métrica | Valor |
|---|---|
| Velocidad de generación | 6 tokens/s |
| Procesamiento de prompt | 84 tokens en aproximadamente 4 segundos |
| Memoria en ejecución | Aproximadamente 21 GB |
| Tamaño de descarga | 21 GB |
| Primera carga (compilación para NPU) | 2-3 minutos |
| Cargas posteriores | Aproximadamente 20 segundos |
| Fidelidad frente a bf16 | 17 tokens greedy idénticos; diferencia media de logits top-5 de 0,9 |

## Requisitos de hardware

- Memoria: aproximadamente 21 GB de RAM tras la carga; recomendado equipo con 24 GB o más. En equipos de 16 GB el motor lee expertos desde SSD (8-13 GB de memoria) con una penalización de velocidad.
- NPU: Intel Core Ultra con NPU, series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake).
- Sistema operativo: Windows 11 o Ubuntu 22.04 o posterior.
- GPU: no se requiere GPU dedicada; el modelo está diseñado para ejecutarse solo en NPU. No hay datos de ejecución en GPU con este formato.
- Despliegue: motor `onw` (instalación mediante script de PowerShell o `curl | bash` en Ubuntu), con ventana gráfica con pestañas de modelos, servidor y ajustes, y servidor compatible con OpenAI. También se puede descargar con `hf download ryugyosoft/gpt-oss-20b-int8-onw` y lanzar con `onw serve <carpeta>`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es específico de `onw`.
- Latencia y throughput: 6 tokens/s de generación y aproximadamente 4 segundos para un prompt de 84 tokens en NPU 3720; el autor advierte que estas cifras varían según la NPU y la memoria del equipo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución | Disponibilidad |
|---|---|---|---|---|---|
| `ryugyosoft/gpt-oss-20b-int8-onw` (esta ficha) | 20.000 M (MoE, 4/32 expertos activos) | No disponible | Apache 2.0 | NPU Intel vía `onw`, 21 GB | Hugging Face, 10 descargas, 0 likes |
| `openai/gpt-oss-20b` | 20.000 M (MoE) | No disponible en esta ficha | Apache 2.0 | GPU/CPU con formatos estándar | Modelo base de referencia |
| `ryugyosoft/gpt-oss-20b-onw` (INT4) | 20.000 M (MoE) | No disponible | Apache 2.0 | NPU Intel vía `onw`, 11,4 GB | Variante para equipos de 16 GB |
| Versión INT4 oficial de Intel de gpt-oss-20b | 20.000 M (MoE) | No disponible | Apache 2.0 (según modelo base) | CPU y GPU (según la model card) | Citada en la model card; no se proporciona enlace |

La comparativa se limita a variantes del mismo modelo base: no se dispone de datos de benchmarks ni de contexto máximo que permitan comparar rendimiento frente a otros modelos de 20.000 millones de parámetros.

## Limitaciones y advertencias

- Solo funciona con el motor `onw` y el formato de pesos propio; no es portable a vLLM, llama.cpp, Ollama, TGI ni a GPUs sin conversión adicional.
- Requiere hardware muy específico: NPU de Intel Core Ultra (series 1, 2 o 3) y Windows 11 o Ubuntu 22.04 o posterior.
- Consumo de memoria elevado (aproximadamente 21 GB); en equipos de 16 GB se degrada el rendimiento al leer expertos desde SSD.
- Velocidad baja: 6 tokens/s de generación y preprocesado de prompts lento (unos 4 segundos para 84 tokens), lo que limita su uso a interacción individual y no a producción de alta concurrencia.
- Idiomas limitados a japonés e inglés; no se documenta soporte de español ni de otros idiomas.
- Longitud de contexto no especificada en la información disponible.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de benchmarks ni de seguridad en esta conversión.
- El repositorio tiene un uso muy bajo (10 descargas, 0 likes) y la conversión está a cargo de un autor individual; no hay garantías de mantenimiento ni de soporte.
- Licencia Apache 2.0, igual que el modelo base, por lo que no hay restricciones documentadas para uso comercial; los pesos son re-cuantizados, no entrenados.
- La primera carga requiere compilación para NPU (2-3 minutos), lo que complica despliegues automatizados con arranques frecuentes.
- La model card advierte de que las cifras de rendimiento se midieron en un equipo concreto (NPU 3720) y pueden variar según la NPU y la memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/gpt-oss-20b-int8-onw
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Variante INT4 para 16 GB: https://huggingface.co/ryugyosoft/gpt-oss-20b-onw
- README en inglés: https://huggingface.co/ryugyosoft/gpt-oss-20b-int8-onw/blob/main/README_en.md
- Script de instalación de onw: https://huggingface.co/ryugyosoft/onw/resolve/main/install.ps1
- Capturas de la interfaz: https://huggingface.co/ryugyosoft/onw/resolve/main/images/onw-models.png, https://huggingface.co/ryugyosoft/onw/resolve/main/images/onw-server.png, https://huggingface.co/ryugyosoft/onw/resolve/main/images/onw-settings.png
