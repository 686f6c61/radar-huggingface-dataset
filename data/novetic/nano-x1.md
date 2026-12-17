# novetic/nano-x1

## Resumen

Novetic Nano X1 es un modelo de lenguaje experimental de tipo "byte transformer" causal, desarrollado por Novetic y publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un Transformer causal de 31.819.776 parámetros entrenado desde cero sobre historias aritméticas generadas de forma sintética, cuyo objetivo declarado es servir como línea base de investigación (baseline) para estudiar el comportamiento de modelos pequeños entrenados con datos generados.

El modelo opera a nivel de byte: el ejemplo incluido informa del byte más probable como siguiente token, en lugar de trabajar con un vocabulario de subpalabras BPE. El autor reporta que, tras 80 pasos de entrenamiento y 20.480 bytes procesados, la pérdida de validación descendió de 5,659 a 0,613 nats por byte, con una pérdida en held-out de 0,626.

Su relevancia es estrictamente de investigación: el propio autor advierte que las plantillas sintéticas cortas permiten memorización y que esta ejecución no aporta evidencia de capacidad general de lenguaje ni aritmética. No es un modelo destinado a producción, sino un snapshot reproducible para estudiar dinámicas de entrenamiento en modelos de escala muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de byte (byte transformer) |
| Parametros totales | 31.819.776 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete incluye parámetros de inferencia en SafeTensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre historias aritméticas sintéticas, sin idiomas naturales documentados) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (sin estado del optimizador; incluye SHA256SUMS) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer causal estándar que procesa y predice bytes individuales, con 31.819.776 parámetros en los pesos completos según los metadatos del Hub. El entrenamiento parte de cero sobre un conjunto de datos sintético de historias aritméticas generadas por Novetic, con una ventana de entrenamiento documentada de 80 pasos y 20.480 bytes procesados en total.

Los resultados medidos indican que la pérdida de validación bajó de 5,659 a 0,613 nats por byte y que la pérdida en datos held-out fue de 0,626. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones como decodificación especulativa o atención lineal. El paquete distribuido incluye parámetros de inferencia en SafeTensors, un script de ejemplo que se ejecuta en CPU y ficheros SHA256SUMS para verificación de integridad, pero omite el estado del optimizador.

## Capacidades

- Predicción del siguiente byte en secuencias de texto, con salida determinada por el byte más probable.
- Generación de texto a nivel de byte sobre el dominio de historias aritméticas sintéticas empleadas en el entrenamiento.
- Ejecución de inferencia en CPU mediante el ejemplo incluido en el repositorio.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe ni modo de razonamiento (thinking).
- No se documenta integración con APIs de chat ni plantillas de conversación.

## Casos de uso

- Línea base de investigación en modelos a nivel de byte: el modelo permite reproducir un experimento de entrenamiento desde cero con un presupuesto mínimo (80 pasos, 20.480 bytes) y comparar curvas de pérdida (de 5,659 a 0,613 nats por byte) frente a variantes propias.
- Estudio de memorización en datos sintéticos: al estar entrenado sobre plantillas cortas de historias aritméticas, sirve para medir hasta qué punto un modelo de 31,8 millones de parámetros memoriza en lugar de generalizar, tal como advierte el autor.
- Validación de pipelines de entrenamiento e inferencia: el paquete incluye SafeTensors, SHA256SUMS y un ejemplo en Python 3.12 que se ejecuta en CPU, por lo que es útil para verificar flujos de descarga, integridad y ejecución antes de escalar a modelos mayores.
- Docencia y demostraciones de tokenización a nivel de byte: al predecir bytes en lugar de subpalabras, el modelo ilustra de forma directa cómo funciona la generación autorregresiva sin vocabulario BPE.
- Pruebas de infraestructura de despliegue en CPU: su tamaño de repo de 0,1 GB y su ejecución en CPU lo hacen adecuado para probar entornos aislados (virtualenv con Python 3.12) y scripts de descarga con la CLI de Hugging Face.
- Referencia para experimentos de escalado: los parámetros y la pérdida reportada permiten usar el modelo como punto de comparación en estudios de escalado de modelos de juguete entrenados con datos generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de pérdida del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion inicial | 5,659 nats por byte |
| Perdida de validacion final | 0,613 nats por byte |
| Perdida en held-out | 0,626 nats por byte |
| Pasos de entrenamiento | 80 |
| Bytes procesados | 20.480 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 31.819.776 parámetros en precisión de 32 bits los pesos ocupan aproximadamente 127 MB, y en 16 bits unos 64 MB, cantidades que caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se documentan; el ejemplo oficial está pensado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, por tamaño de pesos (el repositorio completo ocupa 0,1 GB), aunque no hay pruebas de rendimiento publicadas en GPU.
- Opciones de despliegue: el ejemplo oficial usa Python 3.12 en un entorno virtual y ejecuta inferencia local en CPU con SafeTensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros modelos de la misma categoría (transformers a nivel de byte de escala reducida). Los únicos datos objetivos disponibles son los parámetros (31.819.776), el formato (SafeTensors), la licencia (Apache 2.0) y las métricas de pérdida del propio entrenamiento.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Novetic Nano X1 | 31.819.776 | no disponible | Apache 2.0 | Perdida held-out de 0,626 nats/byte |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que las plantillas sintéticas cortas permiten memorización y de que esta ejecución no aporta evidencia de capacidad general de lenguaje ni aritmética.
- Riesgo de alucinación: no evaluado; el modelo solo ha sido medido con pérdida sobre datos sintéticos, sin pruebas de fidelidad factual.
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni idiomas soportados; el entrenamiento se limita a historias aritméticas generadas, por lo que no hay garantía de funcionamiento en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se exige conservar los avisos upstream; el código de Novetic y los parámetros del modelo usan Apache 2.0.
- Caveat para producción: el propio autor indica que se requiere testing independiente adicional antes de cualquier despliegue; se trata de un snapshot de investigación experimental, no de un modelo listo para producción.
- El paquete omite el estado del optimizador, por lo que no permite reanudar el entrenamiento tal cual.
- No se documentan cuantizaciones, plantillas de prompt ni integración con frameworks de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/nano-x1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
