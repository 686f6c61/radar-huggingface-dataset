# Rover00/WeMM-Decision

## Resumen

WeMM-Decision es un modelo multimodal de decisión de 27B parámetros desarrollado por el usuario Rover00 y publicado bajo licencia Apache 2.0. Se presenta como un derivado de "Qwen3.8-27B" (denominación que no corresponde a ninguna familia Qwen publicada oficialmente; el tag de Hugging Face es `qwen3_5`), y su propósito no es la generación libre de texto, sino responder preguntas tipadas devolviendo probabilidades calibradas en un único pase forward.

El modelo cubre tres tipos de consulta: `choice` (selección entre opciones suministradas), `noul` (probabilidad de una proposición sí/no) y `score` (distribución de probabilidad sobre niveles ordenados). Esta orientación lo sitúa en la categoría de modelos de decisión o scoring, útiles cuando se necesita una señal numérica estructurada en lugar de texto generado.

El repositorio ocupa 52,2 GB, con pesos en safetensors y 26.085.330.160 parámetros totales según los metadatos. Requiere `custom_code` (el paquete `inference` con la clase `D3Engine`), lo que implica que no es cargable directamente con `transformers` sin el código del autor. El modelo declara paneles de evaluación propios (Public Decision Index 0.3: visión 83,34, texto 70,28) sin detallar la metodología.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en "Qwen3.8-27B" (tag `qwen3_5`); detalles no disponibles |
| Parámetros totales | 26.085.330.160 (~26,1B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch, requiere `custom_code`) |

## Arquitectura y entrenamiento

La model card describe el modelo como una arquitectura multimodal para texto e imagen basada en "Qwen3.8-27B", sin especificar capa a capa si se trata de un transformer denso, MoE o híbrido. El recuento real de parámetros (26,1B) es coherente con un modelo denso de esa escala. El tag `qwen3_5` sugiere una base de la familia Qwen3.5, pero no se aporta confirmación ni se detalla la composición del encoder visual.

No se publica información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste supervisado específico para calibración de probabilidades. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El elemento diferencial declarado es la interfaz de inferencia: el motor `D3Engine` responde preguntas tipadas devolviendo probabilidades en un solo pase forward por pregunta, en lugar de generar texto autoregresivamente.

## Capacidades

- Respuesta a preguntas de tipo `choice`: selecciona entre opciones suministradas por el usuario y devuelve probabilidades por opción.
- Respuesta a preguntas de tipo `noul`: estima la probabilidad de una proposición de sí/no.
- Respuesta a preguntas de tipo `score`: devuelve una distribución de probabilidad sobre niveles ordenados.
- Procesamiento multimodal de texto e imágenes en la misma consulta.
- Modo de decisión probabilística en un único forward pass por pregunta (sin generación autoregresiva de texto).
- Servidor HTTP incluido en el paquete `inference` para despliegue como servicio.
- Integración declarada con "Decision Index" (panel de evaluación propio del autor).
- Soporte de tool calling, agentes multi-paso, thinking mode, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Clasificación con opciones cerradas: enviar una imagen o un texto junto con un conjunto de etiquetas candidatas y obtener la distribución de probabilidad sobre ellas, útil para enrutado de tickets o categorización de documentos.
- Verificación de afirmaciones (fact-checking probabilístico): plantear proposiciones de sí/no sobre un texto o imagen y usar la probabilidad devuelta como señal para un pipeline de revisión humana.
- Scoring ordinal: evaluar calidad, riesgo o severidad sobre escalas ordenadas (por ejemplo, 1 a 5) obteniendo una distribución en lugar de una etiqueta única, lo que permite umbrales ajustables.
- Moderación de contenido asistida: combinar preguntas `noul` sobre políticas concretas para construir un vector de decisión por ítem y derivar reglas de negocio sobre las probabilidades.
- Análisis de imágenes con criterios definidos: responder preguntas `choice` sobre atributos visuales (color, presencia de objetos, estado) en flujos de inspección o catalogación.
- Señal auxiliar en sistemas RAG o de agentes: usar las probabilidades como componente de reordenación o de selección de herramientas antes de invocar un LLM generativo, reduciendo coste frente a la generación completa.
- Investigación en calibración: estudiar la calidad de probabilidades en tareas de decisión multimodal con un modelo de 26B bajo licencia permisiva.

## Benchmarks y rendimiento

| Panel | Public Decision Index 0.3 |
|---|---:|
| Visión | 83,34 |
| Texto | 70,28 |

Los únicos datos publicados son los del índice propio del autor ("Public Decision Index 0.3"), sin definición de tareas, tamaños de muestra ni comparación con otros modelos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (BF16/FP16): aproximadamente 52 GB solo para pesos, más overhead de activaciones y del encoder visual; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB, o múltiples GPU con paralelismo tensorial.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriría cuantización a 8 o 4 bits (no documentada por el autor) o reparto entre varias GPU.
- Opciones de despliegue: el paquete `inference` del autor con `D3Engine` (dispositivo configurable, por ejemplo `cuda:0`) y servidor HTTP incluido. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el uso de `custom_code` sugiere que la integración con esos motores no es directa.
- Latencia y throughput: no disponibles. Al resolver cada pregunta en un solo forward pass, la latencia por consulta debería ser menor que la de un modelo generativo equivalente, pero no se aportan medidas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables directos (modelos de decisión multimodal con salida probabilística) en la documentación proporcionada. Como referencia de escala, se compara con LLM multimodales abiertos de tamaño similar, aunque la tarea no es equivalente:

| Modelo | Parámetros | Contexto | Tarea principal | Licencia |
|---|---|---|---|---|
| WeMM-Decision | ~26,1B | no disponible | Decisión probabilística multimodal | Apache 2.0 |
| Qwen2.5-VL-32B | ~32B | 128k (según documentación pública de Qwen) | Generación multimodal | Apache 2.0 |
| Gemma 3 27B | ~27B | 128k (según documentación pública de Google) | Generación multimodal | Gemma Terms |
| InternVL 2.5 (variantes ~26B) | ~26B | no disponible aquí | Generación multimodal | MIT/Apache según variante |

La comparación de rendimiento no es posible: WeMM-Decision solo publica su índice propio y los modelos citados publican benchmarks estándar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni procesos de alineación; el riesgo de sesgo no cuantificado es alto.
- El modelo devuelve probabilidades, pero no se aporta evidencia de calibración fuera del índice propio del autor; conviene validar con datos propios antes de usar umbrales en producción.
- No se especifican idiomas soportados; el soporte multilingüe y del castellano no está garantizado.
- La longitud de contexto es desconocida, lo que impide planificar casos con documentos largos o muchas imágenes.
- La base declarada ("Qwen3.8-27B") no coincide con ninguna denominación oficial conocida de Qwen; conviene verificar la procedencia de los pesos antes de un uso comercial.
- Requiere `custom_code` (`trust_remote_code` implícito): implica ejecutar código del autor, con el riesgo de seguridad asociado.
- El repositorio tiene 239 descargas y 0 likes en el momento de la consulta; es un modelo con muy poca validación externa.
- Aunque la licencia es Apache 2.0, la licencia de la base subyacente (si es Qwen) debe verificarse por separado.
- No hay información sobre cuantizaciones oficiales, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rover00/WeMM-Decision
- Documentación de inferencia: `inference/README.md` dentro del repositorio (secciones Python, Server y Decision Index)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
