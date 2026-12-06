# tachara-ai/Decisio-12b-tuned-v3-fp8-commit

## Resumen

Decisio-12b-tuned-v3-fp8-commit es un modelo de decisión derivado de google/gemma-4-12B-it mediante un adaptador LoRA fusionado en los pesos y posteriormente cuantizado a FP8. Lo desarrolla tachara-ai y está pensado para un uso muy concreto: responder preguntas cerradas sobre un texto (sí/no, elección entre opciones, puntuación en una escala definida por el usuario) devolviendo una probabilidad para cada opción en un único forward pass, sin generar texto que haya que parsear. Es el motor del servidor open source decisio.

El modelo resuelve un problema clásico de los pipelines con LLM: extraer decisiones estructuradas y calibradas de un texto libre sin depender de la generación autoregresiva ni del parseo de JSON. Al emitir directamente una distribución de probabilidad sobre las opciones, permite fijar umbrales y automatizar acciones con una noción explícita de confianza. Según la model card, supera al modelo base en 11,1 puntos de precisión sobre 5.000 preguntas reservadas (78,8 % frente a 67,7 %) y mantiene el rendimiento fuera de la distribución de entrenamiento (83,9 % frente a 83,2 % del base).

La arquitectura subyacente es la de Gemma 4 12B (transformer, aproximadamente 11.960 millones de parámetros), con una ventana de contexto no especificada en la información disponible. Esta variante FP8 ocupa unos 12 GB y está pensada para servirse con vLLM sobre una GPU NVIDIA; existen también versiones bf16 (22 GB) y MLX de 8 y 6 bits (12 y 9 GB). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it) con adaptador LoRA fusionado |
| Parámetros totales | 11.959.730.224 (≈12B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (esta variante); el proyecto ofrece además bf16, MLX 8-bit y MLX 6-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer de aproximadamente 12.000 millones de parámetros, y se ajusta con un adaptador LoRA que se fusiona en los pesos finales. Sobre esa base se aplica una cuantización FP8 mediante compressed-tensors, lo que reduce el repositorio a 13,1 GB y permite servirlo en una sola GPU NVIDIA con vLLM. No se detalla en la información disponible la composición del dataset de ajuste, el número de tokens utilizados ni si hubo fases de RLHF o DPO.

La innovación principal no está en la arquitectura sino en el objetivo de entrenamiento y en el modo de inferencia: en lugar de generar texto, el modelo lee el estado y las preguntas tipadas y produce, en un solo forward pass, una probabilidad para cada opción. El proyecto incluye además una calculadora externa que resuelve valores exactos de líneas de factura, nómina, fechas y horas y los inyecta delante del modelo (requiere decisio 0.51.1 o superior). La model card indica que las temperaturas incluidas en el repositorio están calibradas para que las probabilidades declaradas coincidan con la frecuencia real de acierto.

## Capacidades

- Respuesta a preguntas de tipo sí/no con probabilidad de "sí" (`noul`).
- Elección entre hasta 255 opciones con distribución de probabilidad completa y nivel de confianza.
- Puntuación en una escala definida por el usuario, devolviendo el nivel esperado y su distribución.
- Varias preguntas por petición en una sola llamada.
- Procesamiento de imágenes a través del modelo base (lectura de imagen propia de Gemma 4 12B), con el placeholder de la imagen en el estado; el ajuste se hizo sobre texto.
- Integración con la calculadora de decisio para valores exactos de facturas, nóminas y fechas.
- No genera texto: la salida es siempre estructurada (probabilidades), lo que elimina el parseo de respuestas.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket con preguntas de tipo sí/no (¿requiere respuesta en una hora?), elección (equipo responsable) y escala (severidad). El ejemplo de la model card muestra este flujo con probabilidades por opción y permite enrutar automáticamente según umbrales.
- Moderación de contenido: clasificar textos de usuario como apto, revisable o bloqueado con una probabilidad asociada, lo que permite fijar políticas de corte distintas según el riesgo tolerado.
- Enrutamiento en atención al cliente: decidir si una consulta va a facturación, acceso o soporte técnico usando la distribución de probabilidad en lugar de una etiqueta única, con fallback a humano cuando la confianza es baja.
- Verificación de facturas y nóminas: combinar la calculadora de decisio (valores exactos de líneas, fechas y totales) con preguntas cerradas del modelo para validar si un documento cuadra o presenta discrepancias.
- Análisis de encuestas y formularios abiertos: convertir respuestas de texto libre en variables cerradas (satisfacción en escala, intención de compra sí/no) con probabilidades calibradas para el análisis estadístico.
- Clasificación documental en pipelines de ingestión: etiquetar documentos por tipo y urgencia en un solo forward pass, con latencia mediana de unos 45 ms por petición en una RTX PRO 6000, adecuada para procesamiento por lotes de alto volumen.
- Control de calidad y auditoría: usar la calibración del modelo para detectar casos donde la probabilidad no es concluyente y derivarlos a revisión manual.

## Benchmarks y rendimiento

| Métrica | Gemma 4 12B base | Decisio 12B anterior | Decisio v3 |
|---|---|---|---|
| Precisión en 5.000 preguntas reservadas | 67,7 % | 71,6 % | 78,8 % |
| Precisión en 1.178 preguntas fuera de distribución | 83,2 % | No disponible | 83,9 % |

La model card indica mejoras en todos los tipos de pregunta y una curva de fiabilidad próxima a la diagonal (cuando el modelo declara 80 %, acierta en torno al 80 % con las temperaturas del repositorio). La latencia medida con decisio en una RTX PRO 6000 es de 45 ms de mediana y 94 ms en el percentil 95, con peticiones de una en una. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 12 GB para esta variante FP8; 22 GB para la bf16; 12 GB para MLX 8-bit y 9 GB para MLX 6-bit.
- GPU recomendadas: NVIDIA con soporte de FP8 para vLLM (la model card cita una RTX PRO 6000); A100 y H100 son adecuadas por memoria y capacidades de cómputo, aunque no se confirman explícitamente.
- Cabe en GPU de consumo con al menos 12-16 GB de VRAM para la variante FP8, y en Apple silicon mediante MLX.
- Opciones de despliegue: vLLM a través del servidor decisio (`python -m decisio.serve.vllm_engine`), MLX en Mac y Ollama.
- Latencia: mediana de 45 ms y percentil 95 de 94 ms por petición en RTX PRO 6000, una petición a la vez. Throughput con concurrencia: no disponible.
- Requiere decisio 0.51.1 o superior y Python 3.12 en Linux para la ruta vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decisio-12b-tuned-v3-fp8-commit | ≈12B | No disponible | Decisión con probabilidades calibradas | Apache 2.0 | Hugging Face (8 variantes) |
| google/gemma-4-12B-it | ≈12B | No disponible | LLM generativo generalista | Términos de Gemma | Hugging Face |
| Decisio 12B tuned anterior | ≈12B | No disponible | Decisión con probabilidades | Apache 2.0 | Hugging Face |

La comparación directa con modelos de decisión de otros fabricantes no está disponible en la información proporcionada. Frente a un LLM generativo del mismo tamaño, la diferencia clave es que Decisio no genera texto y devuelve distribuciones directamente utilizables, con una precisión declarada superior a su base en la tarea específica.

## Limitaciones y advertencias

- El ajuste se realizó sobre texto: la lectura de imágenes proviene del modelo base y en peticiones con imágenes no se ejecutan la calculadora, las tareas ni el modo thinking.
- No se especifican los idiomas soportados; la model card está en inglés y no hay datos de rendimiento multilingüe.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas largas.
- Las probabilidades están calibradas para las temperaturas que incluye el repositorio; alterarlas puede degradar la fiabilidad declarada.
- Riesgo de alucinación no evaluado en la información disponible; al no generar texto, el riesgo se traslada a clasificaciones erróneas con confianza alta.
- Sesgos conocidos: no documentados; al heredar de Gemma 4 12B, pueden persistir sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Gemma por si imponen condiciones adicionales.
- Requiere decisio 0.51.1 o superior y una GPU NVIDIA con vLLM para la ruta principal; el soporte de imágenes y la calculadora tienen limitaciones documentadas en el repositorio de decisio.
- El número de descargas (90) y la ausencia de likes sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-fp8-commit
- Repositorio decisio: https://github.com/aminry/decisio
- Otras variantes de Decisio v3: https://huggingface.co/tachara-ai
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
