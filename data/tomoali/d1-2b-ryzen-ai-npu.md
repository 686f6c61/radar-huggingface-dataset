# Tomoali/d1-2B-ryzen-ai-npu

## Resumen

d1-2B-ryzen-ai-npu es una conversión del modelo LiquidAI/d1-2B de Liquid AI, adaptada por Tomoali para ejecutarse sobre la NPU XDNA 2 de los procesadores AMD Ryzen AI 300-series bajo Windows 11. El modelo original es un modelo de decisión multimodal (image-text-to-text) que responde preguntas cerradas sobre una imagen y un texto de entrada, en lugar de generar texto libre. Esta conversión empaqueta los pesos en formato ONNX y los reestructura para que las capas densas del modelo de lenguaje y la red de visión se ejecuten en la NPU, manteniendo parte del trabajo en CPU.

La relevancia de esta ficha radica en que demuestra un caso práctico de despliegue de un modelo de 2B parámetros en hardware de consumo con aceleración NPU, sin dependencia de PyTorch, transformers ni torchvision. El runtime asociado (MIT) gestiona la descarga, la compilación del modelo de visión en el primer uso y la ejecución de consultas de tipo `noul`, `choice` y `score` sobre capturas de pantalla.

El modelo hereda la arquitectura y el entrenamiento del d1-2B original de Liquid AI, pero esta variante no es un modelo de chat generativo: es un modelo de decisión con contexto de ejecución de 4096 tokens, cuantización mixta (proyecciones densas a 4 bits, embeddings a 8 bits, puertas de atención en FP32) y soporte de hasta 12 preguntas por forward empaquetado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-2B, tag lfm3_vl; conversión ONNX para NPU) |
| Parámetros totales | 2B (según nombre del modelo y modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 4096 tokens (contexto de ejecución del runtime) |
| Tipos de cuantización | 4-bit en proyecciones densas del lenguaje, 8-bit en embeddings, FP32 en puertas de atención; visión en ONNX de coma flotante |
| Idiomas soportados | en, ja |
| Licencia | lfm1.0 (LFM Open License v1.0); runtime wrapper MIT |
| Formato de pesos | ONNX (onnxruntime); repo de 2,4 GB con checksums en `model-manifest.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/d1-2B más allá de las etiquetas `lfm3_vl` y `liquid`, que apuntan a la familia LFM3 de Liquid AI con capacidad de visión. Esta variante es una conversión y reestructuración de los pesos originales a ONNX, no un reentrenamiento: los archivos convertidos se identifican en el fichero `NOTICE`. La conversión descompone la atención y el rotary del modelo de visión, y aplica un split equivalente del proyector 2048×2 preservando los atributos GELU originales. El resize de imagen de entrada es automático a 640×384.

El runtime distribuye la carga entre NPU y CPU: los 143 kernels principales de proyección del lenguaje y la red de visión completa se ejecutan en la NPU, mientras que el embedding, la atención y convolución del lenguaje y el preprocesado permanecen en CPU. El autor indica explícitamente que esto no constituye una afirmación de utilización del 100 % de la NPU. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Respuesta a preguntas cerradas sobre una imagen y un texto: tipos `noul` (sí/no/no sé), `choice` (elección entre opciones) y `score` (puntuación de probabilidad).
- Procesamiento multimodal de una imagen y texto por consulta.
- Empaquetado de hasta 12 preguntas en un solo forward.
- Ejecución acelerada en NPU XDNA 2 de AMD Ryzen AI 300-series.
- Funcionamiento sin PyTorch, transformers ni torchvision.
- Soporte de idiomas inglés y japonés.
- No es un modelo de generación de texto libre ni de chat conversacional.
- No soporta audio, vídeo ni tipos de pregunta de extracción según el runtime.

## Casos de uso

- Verificación automática de capturas de pantalla: el runtime `screen-check` permite lanzar preguntas de tipo sí/no o elección sobre una imagen de pantalla, útil para validación de UI en pruebas automatizadas.
- Clasificación de estados de interfaz en pipelines de QA: dado un screenshot, el modelo decide entre opciones predefinidas, integrándose en suites de test que necesitan comprobar condiciones visuales sin un modelo generativo.
- Filtrado y triaje local en portátiles con Ryzen AI: al ejecutarse en NPU con un consumo de RAM del sistema de aproximadamente 4,3 GB tras la inferencia, encaja en flujos de decisión en el dispositivo sin depender de la nube.
- Puntuación de relevancia imagen-texto: el tipo `score` permite obtener probabilidades para umbrales de decisión, útil en sistemas de moderación o ranking que necesitan una señal numérica.
- Procesamiento por lotes de preguntas sobre una misma imagen: el empaquetado de hasta 12 preguntas por forward reduce el número de pasadas, adecuado para cuestionarios de validación sobre capturas.
- Despliegue en entornos Windows 11 con Ryzen AI Software 1.8.0 o 1.9.0: el runtime documenta la instalación en entornos Python del SDK, lo que permite integrarlo en herramientas internas de escritorio.
- Evaluación comparativa de decisiones: el autor documenta comparaciones contracorriente con CPU y entre versiones del SDK, útil para equipos que necesitan medir estabilidad de decisiones cerca de umbrales.

## Benchmarks y rendimiento

Los datos publicados por el autor son de latencia, no de precisión en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la información disponible.

| Configuración | Mediana 24 preguntas | Mediana 3 preguntas |
|---|---:|---:|
| 1.8.0 atención estándar → 1.9.0 atención tileada | 2,536 s → 2,142 s | 0,566 s → 0,500 s |
| 1.9.0 estándar → 1.9.0 tileada | 2,204 s → 2,060 s | 0,496 s → 0,499 s |

Hardware de referencia: Ryzen AI 7 PRO 350, 32 GB, Windows 11. El cambio de 1.8.0 estándar a 1.9.0 tileada redujo la latencia mediana un 15,6 % para 24 preguntas por captura; activar solo el tiling en 1.9.0 la redujo un 6,6 %. En validación, 444 respuestas y probabilidades coincidieron entre modos de atención en 1.9.0; cambiar de SDK alteró 9 de 1.152 decisiones. Una comparación CPU de 48 decisiones con los mismos pesos coincidió en 47, con diferencia máxima de probabilidad de 0,03363. El aumento de RAM física del sistema tras la inferencia fue de 4,279 GB para 2B y 4,460 GB para 3B.

## Requisitos de hardware

- NPU XDNA 2 de procesadores AMD Ryzen AI 300-series (probado en Ryzen AI 7 PRO 350).
- Windows 11 con Ryzen AI Software 1.9.0 (ONNX Runtime 1.30) o 1.8.0 (ONNX Runtime 1.27).
- Memoria del sistema: aproximadamente 4,3 GB de incremento de RAM física tras la inferencia en la prueba del autor; no es una medida de asignación dedicada del modelo.
- No requiere GPU dedicada; la aceleración proviene de la NPU, con parte del trabajo en CPU.
- Despliegue mediante el runtime `d1npu2` (repositorio GitHub, licencia MIT) sobre el entorno Python del SDK de Ryzen AI; no se debe instalar el paquete PyPI `onnxruntime` sobre la versión del SDK.
- La primera compilación del modelo de visión puede tardar unos 10 minutos; el resultado se cachea por SDK.
- No se dispone de datos de throughput más allá de las latencias medianas indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-2B-ryzen-ai-npu | 2B | 4096 tokens | Decisión multimodal en NPU AMD | lfm1.0 | Hugging Face + runtime MIT |
| LiquidAI/d1-2B | 2B | no disponible | Modelo de decisión multimodal original | lfm1.0 | Hugging Face |
| LiquidAI/d1-2B-ONNX | 2B | no disponible | Conversión ONNX genérica del base | lfm1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada, más allá de la comparación de decisiones y latencia del propio autor frente a CPU y entre versiones del SDK.

## Limitaciones y advertencias

- No es un modelo de chat ni de generación de texto libre; solo responde preguntas cerradas de tipo `noul`, `choice` y `score`.
- No soporta audio, vídeo ni preguntas de extracción en este runtime.
- Contexto de ejecución limitado a 4096 tokens.
- Solo inglés y japonés.
- La licencia LFM Open License v1.0 restringe el uso comercial a entidades legales con ingresos anuales iguales o superiores a 10 millones de USD; debe leerse el texto completo.
- El cambio entre SDK 1.8.0 y 1.9.0 alteró 9 de 1.152 decisiones, por lo que conviene revisar casos cercanos a los umbrales de decisión.
- La validación de 48 decisiones no constituye una garantía general de precisión.
- El proyecto no está afiliado a Liquid AI ni a AMD; las DLL del SDK de AMD no se redistribuyen.
- La utilización de la NPU es parcial: embedding, atención/convolución del lenguaje y preprocesado siguen en CPU.
- No se han publicado datos sobre sesgos, riesgo de alucinación en sentido generativo ni evaluaciones estándar de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tomoali/d1-2B-ryzen-ai-npu
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Modelo base ONNX: https://huggingface.co/LiquidAI/d1-2B-ONNX
- Runtime en GitHub: https://github.com/tomhda/d1-2b-ryzen-ai-npu
- Documentación "How it works": https://github.com/tomhda/d1-2b-ryzen-ai-npu/blob/main/docs/how-it-works.md
- Resultados de benchmark y validación: https://github.com/tomhda/d1-2b-ryzen-ai-npu/blob/31fc63869b814adab000eef9f3641c877d1c11c0/docs/how-it-works.md#measured-time-per-request
- Requisitos e instalación: https://github.com/tomhda/d1-2b-ryzen-ai-npu#requirements-and-installation
