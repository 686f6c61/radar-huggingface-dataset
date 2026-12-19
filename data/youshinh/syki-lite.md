# youshinh/syki-lite

## Resumen

`syki-lite` (variante `v5-qwen3`) es un modelo de lenguaje de 4.000 millones de parámetros derivado de `Qwen/Qwen3-4B-Instruct-2507` mediante ajuste fino supervisado (SFT) y optimización directa de preferencias (DPO), y posteriormente cuantizado a `Q4_K_M` en formato GGUF (2,33 GiB). Lo desarrolla el autor `youshinh` como componente de IA local del proyecto `syki`, un bloc de notas Markdown nativo para Windows escrito en Rust.

El modelo está diseñado para ejecutarse íntegramente en la CPU de un PC convencional o en una GPU de consumo, sin conexión a servicios en la nube. Su foco no es el razonamiento de frontera, sino tareas acotadas y verificables: reescritura en línea, resumen, respuesta con base documental (RAG con anclaje), rechazo explícito cuando la respuesta no está en el contexto proporcionado y generación de planes de acción en JSON estructurado, todo ello en japonés e inglés.

Su relevancia actual radica en la combinación de licencia Apache 2.0, huella de memoria reducida (requiere 4 GB de RAM libre según el autor) y un conjunto de métricas internas publicadas sobre 106 casos de prueba que cuantifican precisamente los comportamientos críticos para asistentes documentales locales: tasa de rechazo fuera de contexto del 100 % y ausencia total de bucles de repetición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parámetros totales | 4B (según el modelo base; recuento no verificado en el repositorio) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de despliegue del autor; límite máximo del modelo base no disponible |
| Tipos de cuantización | Q4_K_M (única publicada) |
| Idiomas soportados | Japonés (ja) e inglés (en); la etiqueta de idioma del repositorio solo declara `ja` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.000 millones de parámetros de la familia Qwen3. Sobre esa base, el autor aplica un ajuste fino supervisado (SFT) seguido de DPO (Direct Preference Optimization), según las etiquetas del repositorio (`qlora`, `dpo`). Los datos de entrenamiento descritos son flujos de trabajo con notas locales, diálogos sintéticos y corpus públicos; no se especifica el número de tokens, la composición exacta del dataset ni los hiperparámetros de entrenamiento.

La innovación principal no es arquitectónica sino de producto: el modelo se optimiza explícitamente para el comportamiento de "rechazo fuera de contexto", es decir, responder que no sabe cuando la información solicitada no aparece en el contexto suministrado. El autor publica una puerta de calidad interna sobre 106 casos de prueba en japonés e inglés que mide rechazo (100 %), RAG con anclaje (93,75 %), planificación JSON (93,75 %), prompts contrafactuales (65,0 %) y tasa de bucles de repetición (0,0 %). La cuantización final es Q4_K_M, con un archivo de 2.497.278.912 bytes.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Reescritura en línea y resumen de notas o documentos.
- Respuesta con base documental (RAG con anclaje): contesta utilizando exclusivamente extractos recuperados.
- Rechazo fuera de contexto: declara desconocimiento cuando la respuesta no está en el material aportado (100 % en la batería interna de 22 casos).
- Planificación de acciones en JSON estructurado: genera esquemas válidos (96,88 %) y planes semánticamente correctos (93,75 %) sobre 32 casos.
- Formato de chat compatible con el endpoint `/v1/chat/completions` de OpenAI a través de `llama-server`.
- Ejecución 100 % local y offline, sin envío de datos a APIs externas.
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Asistente de notas local: integrado en `syki`, el modelo reescribe, resume y responde preguntas sobre el contenido de archivos Markdown abiertos, sin salir del dispositivo. Es adecuado porque su entrenamiento se centró en flujos de notas y su ventana de 4096 tokens cubre documentos de trabajo típicos.
- RAG con anclaje documental: en pipelines de recuperación sobre documentación interna, el modelo responde citando solo los extractos recuperados (93,75 % de acierto en la batería interna). Resulta idóneo para entornos donde una respuesta inventada es más costosa que un "no lo sé".
- Rechazo controlado en atención interna: en asistentes de soporte sobre manuales corporativos, el 100 % de rechazo fuera de contexto reduce el riesgo de alucinación cuando la consulta cae fuera de la base de conocimiento.
- Generación de planes de acción JSON: para agentes ligeros que necesitan traducir una petición en lenguaje natural a una llamada estructurada (por ejemplo, crear una nota, etiquetarla o buscar), el modelo produce esquemas válidos en el 96,88 % de los casos.
- Procesamiento de texto en portátiles sin GPU: con 2,33 GiB de pesos en Q4_K_M y 4 GB de RAM libre, puede ejecutarse en CPU con `llama-server -ngl 0 -t 4`, lo que lo hace viable en equipos de oficina sin acelerador.
- Asistencia multilingüe japonés-inglés: para equipos que trabajan con documentación en japonés y necesitan resúmenes o reescrituras en inglés (o viceversa), el modelo cubre ambos idiomas sin depender de la nube.
- Filtrado previo de consultas: como primera etapa de un sistema mayor, el modelo puede decidir si una pregunta es respondible con el contexto disponible antes de invocar un modelo más grande, ahorrando coste y latencia.

## Benchmarks y rendimiento

El autor publica una puerta de calidad interna sobre 106 casos de prueba en japonés e inglés. No son benchmarks académicos estándar y no hay comparación con otros modelos.

| Capacidad | Resultado | Qué se evalúa |
|---|---|---|
| Rechazo fuera de contexto | 100,0 % (22/22) | Negarse a alucinar cuando la respuesta no está en las notas |
| RAG con anclaje | 93,75 % (30/32) | Respuesta precisa en japonés con extractos recuperados |
| Planificación JSON estructurada | 93,75 % (30/32) | Esquema válido (96,88 %) y plan semánticamente correcto (93,75 %) |
| Prompts contrafactuales | 65,0 % (13/20) | Seguir restricciones invertidas o inusuales sin recurrir a hábitos |
| Bucles de repetición / tokens malformados | 0,0 % | Terminación limpia sin bucles infinitos |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo Q4_K_M ocupa 2,33 GiB; el autor indica un mínimo de 4 GB de RAM libre para ejecución en CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor documenta ejecución con Vulkan o CUDA mediante `llama-server -ngl 99`.
- GPU de consumo: cabe en cualquier GPU con al menos 3 GB de VRAM utilizable; no se publica una lista de tarjetas validadas.
- Despliegue: `llama.cpp` (`llama-server`) con endpoint compatible con OpenAI; integración de un clic en la aplicación `syki` para Windows x64. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor solo cita cifras de la aplicación `syki` (arranque en caliente de ~300 ms, despertar desde bandeja de ~10 ms, ~1 MB en reposo), no del modelo.
- El modelo entra en suspensión automática cuando está inactivo para liberar RAM en la aplicación `syki`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el modelo base declarado es `Qwen/Qwen3-4B-Instruct-2507` (Apache 2.0, 4B parámetros), del que `syki-lite` es un ajuste fino cuantizado; no se dispone de datos de rendimiento de terceros para establecer una comparación cuantitativa con otras alternativas de 4B.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `syki-lite` (v5-qwen3) | 4B | 4096 en ejemplos de despliegue | Apache 2.0 | GGUF Q4_K_M | Ajuste fino con SFT + DPO; métricas internas propias |
| `Qwen/Qwen3-4B-Instruct-2507` | 4B | No disponible | Apache 2.0 | Safetensors (base) | Modelo base declarado |
| Otras alternativas de 4B | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- El propio autor declara que el modelo está fuera de alcance para recuerdo factual de mundo abierto más allá del contexto aportado y para razonamiento multi-paso de escala frontera.
- La adherencia a instrucciones contrafactuales o invertidas es baja (65,0 %), muy por debajo del RAG con anclaje (93,75 %) y del rechazo (100 %). En producción, las restricciones poco habituales deben reforzarse con prompts explícitos.
- Al ser una cuantización Q4_K_M de un modelo de 4B, la precisión en tareas abiertas es inferior a la de modelos mayores; no debe usarse como sustituto de un modelo de frontera en razonamiento complejo.
- El repositorio declara solo `ja` como idioma en los metadatos, aunque la model card indica soporte de japonés e inglés. La cobertura real de otros idiomas no está verificada.
- El recuento de parámetros de 4B proviene del modelo base y no está verificado en el repositorio; no debe inferirse el tamaño de los pesos ni la VRAM a partir de ese dato.
- Riesgo de alucinación: aunque el rechazo fuera de contexto es del 100 % en la batería interna, esta se compone de 22 casos y no constituye una garantía general; conviene mantener validación posterior en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones heredadas del modelo base Qwen3-4B-Instruct-2507.
- No se documentan sesgos conocidos, evaluación de seguridad ni comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/youshinh/syki-lite
- Archivo GGUF (Q4_K_M): https://huggingface.co/youshinh/syki-lite/resolve/main/syki-lite-v5-qwen3-Q4_K_M.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del proyecto `syki`: https://github.com/youshinh/syki
- Releases de `syki` para Windows: https://github.com/youshinh/syki/releases/latest
- Vídeo de presentación (inglés): https://youtu.be/EKQ3n2gvK8s
- Vídeo de presentación (japonés): https://youtu.be/Oflt-sd5Lps
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- README en japonés: https://huggingface.co/youshinh/syki-lite/blob/main/README.ja.md
