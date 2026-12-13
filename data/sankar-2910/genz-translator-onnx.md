# Sankar-2910/Genz-Translator-ONNX

## Resumen

Genz-Translator-ONNX es la exportación a formato ONNX del modelo Sankar-2910/genz-translator, un transformer decoder-only de estilo Llama con 29.653.568 parámetros diseñado para una tarea muy concreta: traducir jerga de la generación Z y lenguaje informal de internet a inglés estándar. El modelo lo desarrolla el usuario independiente Sankar-2910 y se publica bajo licencia Apache 2.0. Su reducido tamaño (7 capas, dimensión oculta 448) lo sitúa en la categoría de modelos compactos aptos para inferencia en CPU.

Este repositorio no contiene el checkpoint original de PyTorch, sino dos variantes ONNX: una etiquetada como "int16" (cuya representación numérica exacta no está documentada) y otra con cuantización dinámica INT8. La versión INT8 ocupa 39,10 MB frente a los 113,30 MB del grafo FP32, una reducción del 65,49 % en tamaño de archivo. Está pensado para ejecutarse con ONNX Runtime en CPU, lo que facilita su despliegue local sin GPU.

La relevancia de este modelo es acotada pero clara: demuestra un caso de uso de traducción de dominio muy específico con un modelo minúsculo, útil para preprocesar mensajes de redes sociales o normalizar texto informal antes de pasarlo a sistemas mayores. No es un modelo de propósito general y su ventana de contexto es de solo 384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | INT8 dinamica (QInt8, per-channel, operadores MatMul y Gemm); variante "int16" sin representacion documentada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_int8.onnx, model_int16.onnx); tokenizer en el repo base |

Otras especificaciones: 7 capas, hidden size 448, 7 cabezas de atencion, 7 KV heads, intermediate size 1.792, vocabulario de 8.000 tokens, tokenizer BPE byte-level personalizado, `tie_word_embeddings=False`. Interfaz ONNX: `input_ids`, `attention_mask`, `position_ids` → `logits`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con 7 capas, dimensión oculta de 448 y atención multi-cabeza con 7 cabezas (7 KV heads, sin GQA). El vocabulario es reducido (8.000 tokens) mediante un tokenizer BPE byte-level personalizado, y los embeddings de entrada y la cabeza de salida no están atados. El contexto máximo es de 384 tokens, incluyendo el prompt.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. El formato de prompt (con etiquetas de instrucción, input y response) sugiere un ajuste supervisado para seguir instrucciones de traducción, pero no se documenta el proceso. La exportación ONNX se realizó con cuantización dinámica INT8 mediante ONNX Runtime, seleccionando los operadores MatMul y Gemm para cuantizar.

## Capacidades

- Traducción de jerga Gen Z y abreviaturas de internet (`WYD`, `tbh`, `omw`, `ty`, `np`) a inglés estándar.
- Reescribir mensajes informales en inglés estándar.
- Interpretación de expresiones Gen Z en contexto cuando aparecen en frases cortas.
- Procesamiento de pies de foto y mensajes breves de redes sociales.
- Generación de texto de un solo turno, no conversacional.
- No soporta tool calling ni function calling (no documentado).
- No soporta razonamiento multi-paso ni agentes.
- No soporta visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Normalización de mensajes de redes sociales: antes de pasar comentarios o posts informales a un sistema de moderación o análisis de sentimiento, el modelo reescribe abreviaturas y jerga a inglés estándar, mejorando la calidad del texto de entrada para modelos mayores.
- Preprocesado en pipelines de NLP: como paso previo a un clasificador o a un modelo de resumen, traducir mensajes Gen Z a lenguaje claro con una latencia muy baja gracias a sus 29 millones de parámetros y ejecución en CPU.
- Herramienta educativa o de accesibilidad: ayudar a padres, profesores o lectores no nativos a entender mensajes de adolescentes o publicaciones en redes sociales, dado que el modelo cabe en un portátil y corre sin GPU.
- Prototipado de aplicaciones de traducción de dominio: servir como base para experimentar con modelos compactos y ONNX Runtime en entornos con recursos limitados, antes de escalar a modelos mayores.
- Análisis de corpus de redes sociales: procesar en lote captions y mensajes cortos para estandarizar el texto antes de tareas de topic modeling o extracción de entidades.
- Demostración de cuantización INT8 en producción: ejemplo práctico de cómo reducir un modelo a 39 MB manteniendo la interfaz de inferencia, útil para equipos que evalúan técnicas de compresión.
- Filtrado de contenido en foros juveniles: interpretar mensajes ambiguos o cargados de jerga para que un sistema de moderación posterior pueda evaluarlos con mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay evaluación de precisión independiente para las variantes ONNX cuantizadas, y que las métricas de calidad del checkpoint PyTorch v2 (no incluidas en la información proporcionada) no deben presentarse como resultados de INT8/INT16.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el grafo INT8 ocupa 39,10 MB y el FP32 113,30 MB, por lo que cabe en memoria RAM de cualquier equipo.
- GPU recomendadas: no aplica; el modelo está pensado para `CPUExecutionProvider` de ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) de forma holgada, aunque no es su objetivo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, etc.), integrable en aplicaciones de escritorio o servidores sin acelerador.
- Latencia y throughput estimados: no disponibles; la model card no reporta mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genz-Translator-ONNX | 29,65 M | 384 | Traduccion de jerga Gen Z | Apache 2.0 | Hugging Face, ONNX |
| Modelos de traduccion NMT genericos (p. ej. MarianMT) | 70-300 M | 512 | Traduccion general | Varía (MIT, Apache, etc.) | Hugging Face |
| Modelos de parafrasis compactos (p. ej. T5-small) | 60 M | 512 | Parafrasis y reescritura | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No es un chatbot ni un modelo de propósito general: solo traduce jerga Gen Z a inglés estándar en un único turno.
- No sirve para programación, razonamiento matemático ni recuperación de conocimiento.
- Ventana de contexto de 384 tokens, insuficiente para conversaciones largas o documentos extensos.
- Solo inglés: no interpreta jerga regional, multilingüe ni expresiones en rápida evolución de forma fiable.
- Riesgo de alucinación: al ser un modelo pequeño entrenado en un dominio estrecho, puede producir traducciones plausibles pero incorrectas para expresiones poco frecuentes.
- La variante `model_int16.onnx` no tiene documentada su representación numérica exacta; no debe asumirse que sea FP16 o INT16 con signo sin verificar el grafo.
- No hay evaluación independiente de calidad para las variantes ONNX cuantizadas; el rendimiento INT8 puede diferir del checkpoint original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria prácticamente nula.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Sankar-2910/Genz-Translator-ONNX
- Modelo base (checkpoint PyTorch, tokenizer y documentación completa): https://huggingface.co/Sankar-2910/genz-translator
- Paper de referencia de la arquitectura Llama: https://arxiv.org/abs/2302.13971
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
- Documentación de cuantización de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
