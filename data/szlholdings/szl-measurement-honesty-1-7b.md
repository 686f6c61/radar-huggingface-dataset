# SZLHOLDINGS/SZL-Measurement-Honesty-1.7B

## Resumen

SZL-Measurement-Honesty-1.7B (nombre de visualización: Tupuq Measurement-Honesty-1.7B) es un adaptador LoRA/QLoRA publicado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B. Pertenece a la campaña interna "W28T9 resurrection" de la organización y se entrenó con el conjunto de datos SZLHOLDINGS/measurement-honesty-v1, orientado a un comportamiento concreto: que el modelo mida y reporte con honestidad sus propias capacidades o resultados en lugar de inventar cifras.

El adaptador se entrenó con rsLoRA de rango 8 (alpha 16) aplicado a las proyecciones q/k/v/o y gate/up/down del transformer, con carga en 4 bits del modelo base. El entrenamiento fue corto: 120 pasos, 1000 filas, una época casi completa (0,96), learning rate 1e-4, batch 2x4 y longitud máxima de secuencia 1536, ejecutado en una NVIDIA RTX A6000 en 108,6 segundos con una pérdida final de entrenamiento de 0,5565.

Su relevancia es limitada y de nicho: se trata de un adaptador experimental de una organización con poca tracción pública (147 descargas, 0 likes en el momento de la consulta), con estado declarado "MEASURED" pero explícitamente "NOT deployed". Resulta útil como ejemplo de adaptador pequeño y reproducible con recibos de entrenamiento auditables, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, r=8, alpha=16) sobre transformer Qwen3-1.7B; carga del base en 4 bits (QLoRA) |
| Parametros totales | 1,7B en el modelo base; parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (max_seq de entrenamiento: 1536) |
| Tipos de cuantizacion | Base cargado en 4 bits durante entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3-1.7B, no detallados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con configuración rsLoRA (rank-stabilized LoRA), rango 8 y alpha 16, aplicado sobre las proyecciones de atención q, k, v, o y sobre las proyecciones del MLP gate, up y down de Qwen/Qwen3-1.7B. El modelo base se cargó cuantizado en 4 bits (QLoRA) para el entrenamiento. La semilla utilizada fue 20260721.

El conjunto de datos de entrenamiento es SZLHOLDINGS/measurement-honesty-v1 (archivo data/train.json, sha256 f47438c0cdde8805...), con 1000 filas. El calendario de entrenamiento fue de 120 pasos, learning rate 1e-4, batch efectivo 2x4, longitud máxima de secuencia 1536 y 0,96 épocas, con una pérdida final de 0,5565480500459671. El entrenamiento se ejecutó en una NVIDIA RTX A6000 (49140 MiB, driver 595.91.07) en 108,617 segundos. Los recibos de entrenamiento (training_receipt.json y training_receipt.unsloth.json) están incluidos en el repositorio. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del propio esquema rsLoRA.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Comportamiento de "honestidad de medición": el adaptador está entrenado para reportar de forma fiel lo que mide o sabe, según el nombre y el conjunto de datos del proyecto. La evidencia concreta es una batería de 6 sondas con 4 aciertos (ver sección de benchmarks).
- Herencia de las capacidades del modelo base Qwen3-1.7B (razonamiento, código, multilingüismo), aunque no se documentan en la ficha del adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada para este adaptador.

## Casos de uso

- Evaluación de honestidad de modelos: el adaptador sirve como banco de pruebas para estudiar cómo un ajuste fino pequeño (120 pasos, 1000 filas) modifica la tendencia de un modelo a reportar cifras inventadas frente a admitir incertidumbre.
- Investigación reproducible de adaptadores PEFT: el repositorio incluye recibos de entrenamiento con hashes y métricas, lo que permite reproducir o auditar el proceso en una sola GPU de gama profesional.
- Experimentos académicos sobre calibración y autoinforme: útil para comparar el comportamiento del modelo base frente al adaptador en tareas donde el modelo debe declarar lo que mide (por ejemplo, contar elementos o reportar resultados de una sonda).
- Prototipado en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,7B, puede cargarse junto al base en una GPU de consumo con cuantización, para pruebas rápidas de conversación.
- Docencia y formación en ajuste fino eficiente: ejemplo práctico de QLoRA + rsLoRA con hiperparámetros documentados y trazabilidad de datos.
- Integración como componente de un pipeline de evaluación interna: puede usarse como "modelo sonda" que responde preguntas de medición y se compara contra el base para detectar regresiones.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden a una batería interna de 6 sondas ("estate-battery-6probe"), ejecutada en una NVIDIA RTX A6000:

| Conjunto de sondas | Puntuación | Estado | Filas | GPU |
|---|---|---|---|---|
| estate-battery-6probe | 4/6 (pass=4, n=6) | MEASURED | 6 | NVIDIA RTX A6000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo base de 1,7B en cuantización de 4 bits requiere del orden de 1-2 GB de VRAM para los pesos, más overhead de contexto y activaciones; el adaptador LoRA añade una cantidad marginal.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX A6000 (48 GB). Para inferencia, cualquier GPU con 4-8 GB de VRAM debería ser suficiente con cuantización, aunque no se documenta oficialmente.
- Cabe en GPU de consumo: previsiblemente sí (por ejemplo, RTX 3060, RTX 4060, RTX 4090) con cuantización, aunque no está verificado en la información proporcionada.
- Opciones de despliegue: no se documentan opciones específicas. Al ser un adaptador PEFT sobre Qwen3-1.7B, sería desplegable con las herramientas habituales del ecosistema (transformers + peft, vLLM, llama.cpp si se fusiona y convierte, Ollama), pero esto no está confirmado en la ficha.
- Latencia y throughput estimados: no disponibles. El único dato de tiempo es el entrenamiento (108,6 s para 120 pasos).

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3-1.7B es el punto de comparación natural (mismo tamaño, misma licencia Apache 2.0, disponible en Hugging Face), pero no hay datos de rendimiento comparativo en la ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZL-Measurement-Honesty-1.7B | 1,7B (base) + adaptador LoRA | No disponible | Apache 2.0 | Hugging Face (147 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamaño | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado declarado "NOT deployed": el propio autor indica que la finalización del entrenamiento no equivale a aprobación para despliegue.
- Entrenamiento muy corto (120 pasos, 1000 filas, 0,96 épocas) y pérdida final de 0,5565: el adaptador puede no haber convergido de forma robusta ni generalizar fuera del conjunto de sondas.
- Evaluación limitada a 6 sondas internas (4/6 aciertos): no hay evidencia de rendimiento en tareas estándar ni en dominios abiertos.
- Riesgo de alucinación: no evaluado de forma independiente; el objetivo declarado del adaptador es precisamente reducir la invención de cifras, pero no hay datos que lo confirmen más allá de las 6 sondas.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificar el comportamiento del base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un adaptador sobre Qwen3-1.7B conviene verificar también la licencia del modelo base (Apache 2.0 según la ficha).
- Trazabilidad: el repositorio incluye recibos con hashes, lo que facilita la auditoría, pero el tamaño del repo aparece como 0.0 GB en los metadatos, lo que puede indicar que los pesos del adaptador no están presentes o son muy pequeños; conviene verificar antes de usarlo.
- Nombre de visualización en quechua ("Tupuq") con estado "proposed" en un registro de nombres: es solo cosmético y no afecta al identificador del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B
- Organización SZL Holdings en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organización: https://github.com/szl-holdings
- Conjunto de datos: https://huggingface.co/datasets/SZLHOLDINGS/measurement-honesty-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B/blob/d8a87c06d11b0f4a2087ef80d4aee061191e49f5/training_receipt.json
- Recibo de evaluación (estate-battery-6probe): https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B/blob/d8a87c06d11b0f4a2087ef80d4aee061191e49f5/evaluations/estate-battery-6probe.json
