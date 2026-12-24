# UGREENDEV/RK182X-LLM-Laya

## Resumen

LLM-Laya-T20 es un paquete de artefactos de despliegue en formato RKNN del modelo Laya, un modelo de decisión sobre texto no autorregresivo desarrollado por Convai Innovations. A diferencia de un LLM generativo clásico, Laya responde preguntas de elección, puntuación y sí/no devolviendo probabilidades calibradas, lo que lo hace útil para tareas de enrutamiento, clasificación y filtrado dentro de pipelines más amplios.

Este repositorio, publicado por UGREENDEV, no contiene el checkpoint original en safetensors, sino la conversión cuantizada para los NPU de Rockchip RK1820 y RK1828, con cuantización w8a16, 8 núcleos NPU y una ventana de contexto de 512 tokens. El modelo de origen es el checkpoint de ModernBERT en inglés y el conjunto de artefactos ocupa aproximadamente 0,5 GB.

Su relevancia reside en que permite ejecutar un modelo de decisión moderno íntegramente en hardware embebido con aceleración NPU, sin GPU, algo poco habitual para modelos basados en ModernBERT. El paquete se distribuye bajo licencia Apache 2.0 y la revisión recomendada es la etiqueta v1.1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, no autorregresivo, con atención bidireccional y posicional RoPE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (0,5k) |
| Tipos de cuantizacion | w8a16 (pesos en int8, activaciones en fp16) |
| Idiomas soportados | inglés (según la model card del checkpoint de origen) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (artefactos de despliegue para NPU Rockchip; no se distribuyen safetensors ni GGUF) |

## Arquitectura y entrenamiento

Laya emplea un encoder ModernBERT en lugar de un decoder autorregresivo: no genera texto token a token, sino que procesa la entrada de forma bidireccional y produce una salida de probabilidad calibrada para preguntas de opción múltiple, puntuaciones y booleanos. Este diseño reduce la latencia y el coste de inferencia frente a un LLM generativo cuando la tarea se puede formular como una decisión.

La model card del repositorio no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO sobre el checkpoint de origen (convaiinnovations/laya). Tampoco se documentan innovaciones adicionales más allá del uso de ModernBERT como backbone. La conversión a RKNN aplica cuantización w8a16 sobre 8 núcleos NPU, con un runtime RKNN v1.1.0 y una ventana de contexto fijada en 512 tokens.

## Capacidades

- Respuesta a preguntas de elección múltiple con probabilidades calibradas.
- Respuesta a preguntas de puntuación (scoring) sobre texto.
- Respuesta a preguntas booleanas (sí/no) con probabilidad asociada.
- Procesamiento bidireccional del contexto, adecuado para clasificación y enrutamiento.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN.
- No se documentan capacidades de generación de texto libre, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de consultas: usar Laya para decidir a qué agente o pipeline debe ir una petición del usuario, formulando la elección como pregunta de opción múltiple y aprovechando las probabilidades calibradas para aplicar umbrales configurables.
- Moderación y filtrado de contenido: plantear preguntas booleanas para decidir si un texto cumple una política, ejecutando el modelo en NPU local sin depender de la nube.
- Clasificación de intenciones en asistentes de voz: el contexto de 512 tokens cubre turnos cortos típicos de comandos hablados y el modelo devuelve una etiqueta por probabilidad.
- Verificación de hechos sencilla: formular preguntas de sí/no sobre fragmentos cortos para filtrar contenido dudoso antes de pasarlo a un modelo generativo mayor.
- Puntuación de relevancia en búsqueda: calcular una puntuación de relevancia entre consulta y documento de hasta 512 tokens para reordenar resultados.
- Control de calidad en pipelines de datos: decidir automáticamente si una muestra de texto cumple criterios definidos por el equipo antes de incorporarla a un dataset de entrenamiento.
- Despliegue en dispositivos embebidos: integración en hardware con SoC Rockchip RK1820 o RK1828 para tareas de decisión local en inglés sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU no requerida: el paquete está pensado para NPU integrada en SoC Rockchip RK1820 y RK1828.
- No se proporcionan estimaciones de VRAM para GPU porque el formato distribuido es RKNN, no safetensors ni GGUF.
- Aceleración: 8 núcleos NPU del chip objetivo, con cuantización w8a16.
- Runtime: RKNN Runtime v1.1.0 o superior compatible con la configuración Laya-w8a16-8-512-normal.
- Latencia y throughput: no disponibles en la información proporcionada.
- Integración: no se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI; el despliegue previsto es mediante RKNN en el SoC objetivo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLM-Laya-T20 (RKNN) | ModernBERT, decisión no autorregresiva | 512 | Apache 2.0 | Hugging Face (artefactos RKNN) |
| convaiinnovations/laya | ModernBERT, modelo de origen | no disponible | Apache 2.0 | ModelScope |
| ModernBERT (base) | Encoder transformer | hasta 8192 en el modelo base | Apache 2.0 | Hugging Face |

La comparación con otros modelos de decisión del mismo rango de tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre tareas de decisión (elección, scoring, sí/no); no es un modelo generativo y no debe usarse para producir texto libre.
- El contexto máximo es de 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- El idioma del checkpoint de origen es el inglés; no se declara soporte multilingüe.
- La model card no aporta detalles de entrenamiento ni benchmarks, por lo que el rendimiento real está por verificar.
- Requiere verificar las sumas SHA-256 del directorio Laya-w8a16-8-512-normal antes de desplegar.
- El formato RKNN limita el uso a chips Rockchip concretos; no se puede cargar directamente en entornos con GPU estándar.
- Riesgo de alucinación reducido por la naturaleza de decisión, pero las probabilidades calibradas deben validarse con datos propios antes de fijar umbrales en producción.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Laya
- Modelo de origen en ModelScope: https://modelscope.cn/models/convaiinnovations/laya
