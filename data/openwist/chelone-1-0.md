# Openwist/Chelone-1.0

## Resumen

Chelone 1.0 es un modelo de lenguaje causal de aproximadamente 1.200 millones de parámetros desarrollado por Openwist, obtenido mediante fine-tuning con LoRA sobre LiquidAI/LFM2.5-1.2B-Instruct. Está orientado a tareas de ingeniería y matemáticas avanzadas, con un enfoque explícito en mostrar el desarrollo de los cálculos y en delegar la aritmética y las simulaciones en herramientas externas (`calculator`, `convert_units`, `python_exec`) en lugar de calcular por estimación.

El modelo se distribuye como un único modelo fusionado (LoRA integrado en los pesos base) y está pensado para ejecución local en dispositivos ("on-device"), dado su tamaño reducido. Cubre dominios concretos como el dimensionado de trenes de potencia y baterías de vehículos eléctricos, la actuación y el consumo energético de robots humanoides, y código de ingeniería general.

Es relevante ahora por su combinación de tamaño contenido (1,17 mil millones de parámetros), soporte nativo de tool calling con un formato de plantilla específico y una licencia LFM Open License v1.0 que permite su uso fuera de entornos de laboratorio, aunque con condiciones. La longitud de secuencia de entrenamiento es de 4.096 tokens y el idioma principal es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LFM2, heredada de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 (~1,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | GGUF Q8_0 disponible en repositorio separado; pesos Transformers en safetensors (fp16) |
| Idiomas soportados | Inglés (principal) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (Transformers) y GGUF Q8_0 |

## Arquitectura y entrenamiento

Chelone 1.0 parte de la arquitectura LFM2 de LiquidAI, un transformer causal de unos 1,2 mil millones de parámetros. El ajuste se realizó mediante supervised fine-tuning con LoRA de rango 16 y alpha 32 en precisión fp16, durante 2 épocas, aplicando la pérdida únicamente sobre los tokens del asistente. Posteriormente, el adaptador LoRA se fusionó en los pesos base, de modo que el repositorio contiene un modelo único listo para inferencia sin necesidad de cargar adaptadores adicionales.

Los datos de entrenamiento provienen del dataset Openwist/Theo, compuesto por registros de uso de herramientas para tareas de ingeniería (vehículos eléctricos, robots humanoides y código de ingeniería). Un detalle técnico destacable es que las salidas de código del dataset fueron re-ejecutadas para garantizar que cada resultado impreso en el texto de entrenamiento es real, lo que reduce la probabilidad de que el modelo aprenda a alucinar resultados numéricos. Además, cada turno del asistente se filtró para detectar afirmaciones de ser humano y filtraciones de identidad de terceros. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Razonamiento paso a paso en problemas de ingeniería y matemáticas avanzadas, con exposición explícita de supuestos y unidades.
- Uso de herramientas mediante un formato de plantilla propio: el modelo emite llamadas entre etiquetas tool_call_start y tool_call_end, y la aplicación las ejecuta y devuelve el resultado en un turno `tool`.
- Herramientas soportadas de forma nativa: `calculator`, `convert_units` y `python_exec`.
- Dimensionado de trenes de potencia y baterías de vehículos eléctricos.
- Cálculo de actuación y consumo energético en robots humanoides.
- Generación de código de ingeniería general.
- Soluciones trabajadas de longitud extensa (hasta 4.096 tokens de secuencia).
- Conversación multi-turno con plantilla de chat y prompt de sistema definido.
- Capacidades multilingües: limitadas al inglés como idioma principal.

## Casos de uso

- Asistencia en diseño preliminar de baterías de vehículos eléctricos: el modelo recibe parámetros de tensión, capacidad y química, y devuelve un cálculo paso a paso con unidades, delegando la aritmética en `calculator` y `convert_units` para evitar errores de estimación.
- Dimensionado de actuadores en robótica humanoide: a partir de requisitos de par, velocidad y ciclo de trabajo, el modelo calcula la potencia necesaria y el consumo energético estimado, mostrando supuestos y advertencias.
- Verificación de cálculos de ingeniería en pipelines de CI: integrado vía `python_exec`, puede ejecutar fragmentos de código de simulación y comprobar resultados numéricos antes de fusionar cambios.
- Tutoría técnica para estudiantes de ingeniería: al mostrar el desarrollo completo con supuestos y comprobación de unidades, resulta adecuado como apoyo en la resolución guiada de problemas.
- Prototipado local en portátiles o dispositivos de borde: con 1,2B de parámetros y una build GGUF Q8_0, puede ejecutarse con Ollama o llama.cpp sin GPU dedicada de gran tamaño.
- Automatización de conversiones de unidades en documentación técnica: el modelo llama a `convert_units` de forma sistemática, lo que reduce errores en la normalización de magnitudes en informes.
- Generación de código de ingeniería con validación: el modelo escribe scripts de cálculo y los ejecuta mediante `python_exec`, devolviendo la salida real del intérprete en lugar de resultados inventados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 2,3-2,5 GB solo para pesos, más overhead de activaciones y caché KV; con 4.096 tokens de contexto el consumo adicional es moderado.
- VRAM estimada en GGUF Q8_0: aproximadamente 1,3-1,5 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: Transformers (con `device_map="auto"`), llama.cpp y Ollama mediante la build GGUF Q8_0 y el `Modelfile` incluido en Chelone-1.0-GGUF. No se menciona soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Chelone 1.0 | ~1,2B | 4.096 | LFM Open License v1.0 | safetensors, GGUF Q8_0 | Fine-tune especializado en ingeniería y tool use |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | LFM Open License v1.0 | safetensors | Modelo base; propósito general, sin especialización en ingeniería |
| Alternativas de ~1B-2B para uso local | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está entrenado principalmente en inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- La ventana de contexto de 4.096 tokens limita la longitud de los documentos o conversaciones que puede procesar de una vez.
- Riesgo de alucinación en dominios fuera de su especialización (ingeniería y matemáticas); el prompt de sistema recomienda pedir los datos faltantes en lugar de suponerlos.
- Los resultados se presentan explícitamente como estimaciones de diseño preliminar, no como validación apta para certificación.
- Uso fuera de alcance declarado: decisiones de ingeniería críticas para la seguridad sin revisión cualificada, y presentaciones regulatorias o de certificación.
- La licencia LFM Open License v1.0 impone condiciones; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El modelo fue filtrado para evitar afirmaciones de ser humano y filtraciones de identidad, pero no se documentan evaluaciones de sesgo adicionales.
- No se han publicado benchmarks, por lo que no es posible cuantificar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Openwist/Chelone-1.0
- Build GGUF Q8_0: https://huggingface.co/Openwist/Chelone-1.0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Openwist/Theo
- Organización Openwist: https://huggingface.co/Openwist
