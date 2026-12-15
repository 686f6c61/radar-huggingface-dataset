# Zine-Elabidine/scribe-ministral-8b

## Resumen

Scribe es un ajuste fino (fine-tuning) de Ministral 3 8B Instruct, publicado por Zine-Elabidine dentro de la competición White Circle Halo (pista de post-entrenamiento `ft-mistral`). Su propuesta es específica: en lugar de encadenar una llamada nativa a herramienta por turno, el modelo escribe un único script de Python que invoca las herramientas necesarias y reporta el resultado, pudiendo leer varias páginas de resultados sin solicitar otra generación al modelo.

El resultado sobre el conjunto de evaluación es notable: en 900 tareas retenidas, el modelo base resolvió 531 y Scribe 878, reduciendo las afirmaciones falsas de éxito de 74 a 3 y los cuelgues del script de 144 a 3. En el benchmark BFCL la diferencia es mínima (88,3 % frente a 89,3 %), lo que indica que la mejora no viene de un mejor tool calling nativo sino de la estrategia de un solo script.

La relevancia práctica está en el coste: el modelo base consumía una media de 11.810 tokens por tarea (con 4 de 600 tareas fuera de su contexto de 16k), mientras que Scribe consume 3.072 tokens por tarea. Es un modelo de nicho para agentes de código y uso de herramientas, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, tag `mistral3`); detalles de capas y atención no disponibles |
| Parametros totales | 8B (según el nombre del modelo y el modelo base); recuento no verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16k tokens (heredada del modelo base; el autor menciona tareas que no caben en 16k) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en safetensors en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer denso de 8B parámetros. El ajuste se realizó con el framework Halo (`sft.py`) en dos etapas, ambas con semilla 0:

1. **SFT con LoRA** sobre la configuración `sft` del conjunto de datos. Mistral Large 3 generó 831 de los scripts a través de la API de Mistral, para las tareas que el modelo de 8B encontraba más difíciles.
2. **Rejection-sampling fine-tuning (RFT)** sobre la configuración `rft`: se entrenó con los propios scripts de la primera etapa que pasaban el verificador (checker) de Scribe.

Los adaptadores se fusionaron en el modelo base en bf16. El conjunto de datos de entrenamiento está publicado en `Zine-Elabidine/scribe-training-data`. El método (generador de tareas, verificador y receta en dos etapas) es independiente del modelo, aunque solo se ha probado con Ministral 3 8B.

## Capacidades

- Generación de código Python para invocar APIs y herramientas.
- Uso de herramientas (tool use) y agentes de código, orientado a un único script por petición en lugar de llamadas nativas encadenadas.
- Lectura de varias páginas de resultados dentro del mismo script sin nuevas generaciones del modelo.
- Reporte del resultado de la ejecución (con una tasa de afirmaciones falsas de éxito de 3/900 en evaluación).
- Razonamiento multi-paso implícito en la escritura del script.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- **Agentes de integración con APIs desconocidas**: dada una petición y la documentación de una API que el modelo no conoce, Scribe escribe un script que llama a las herramientas necesarias y reporta lo ocurrido, evitando el coste de múltiples turnos de tool calling.
- **Paginación de resultados**: el script puede recorrer varias páginas de una respuesta sin devolver el control al modelo, lo que reduce el consumo de tokens de forma directa (3.072 frente a 11.810 por tarea en la evaluación del autor).
- **Automatización de tareas administrativas sobre servicios internos**: generación de scripts que aplican cambios y verifican el estado final, con menor tasa de cuelgues (3/900 frente a 144/900 del base).
- **Pipelines de CI/CD con llamadas a herramientas**: el modelo puede producir scripts de un solo uso para consultar o modificar recursos, integrándose en flujos automatizados donde el coste por tarea importa.
- **Evaluación de agentes de código**: el modelo y su verificador sirven como banco de pruebas para medir estrategias de uso de herramientas (llamada nativa frente a script único).
- **Despliegue en servidores con vLLM**: el autor indica servir el modelo con vLLM y el parser de herramientas de Mistral (`--tool-call-parser mistral --enable-auto-tool-choice`), lo que facilita su integración en infraestructura existente de Mistral.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Conjunto | Base Ministral | Scribe |
|---|---:|---:|
| Tareas resueltas (900 tareas retenidas) | 531/900 | 878/900 |
| Afirmaciones falsas de éxito | 74 | 3 |
| Cuelgues del script | 144 | 3 |
| Tareas resueltas (600 tareas, semillas 21 y 22) | 88/600 | 587/600 |
| Tokens medios por tarea (596 tareas que caben en 16k) | 11.810 | 3.072 |
| BFCL, puntuación global (simple, multiple, irrelevance) | 88,3 % | 89,3 % |

El autor señala que la diferencia en BFCL es demasiado pequeña para ser significativa. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 17,9 GB en safetensors (bf16), lo que da una referencia del tamaño de pesos, pero el autor advierte que el recuento de parámetros no está verificado.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--tool-call-parser mistral --enable-auto-tool-choice` (indicado por el autor). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scribe (este modelo) | 8B | 16k | 878/900 tareas; 3.072 tokens/tarea; BFCL 89,3 % | Apache 2.0 | Hugging Face |
| Ministral 3 8B Instruct (base) | 8B | 16k | 531/900 tareas; 11.810 tokens/tarea; BFCL 88,3 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El método solo se ha probado con Ministral 3 8B; el autor afirma que es independiente del modelo, pero no hay evidencia de otros modelos.
- La ventana de contexto es de 16k tokens; en la evaluación del autor, 4 de 600 tareas quedaron fuera y se contaron como fallos.
- La evaluación se basa en un verificador propio del autor; los resultados no son directamente comparables con benchmarks estándar.
- En BFCL la mejora sobre el modelo base no es significativa (88,3 % frente a 89,3 %), por lo que el modelo no aporta ventajas en tool calling nativo.
- Riesgo de alucinación: la model card reporta 3 afirmaciones falsas de éxito sobre 900 tareas; no hay más datos sobre sesgos.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones que deben revisarse.
- El repositorio tiene 41 descargas y 0 likes en el momento de la consulta; es un modelo de competición con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zine-Elabidine/scribe-ministral-8b
- Writeup completo (Space): https://huggingface.co/spaces/Zine-Elabidine/scribe
- Datos de entrenamiento: https://huggingface.co/datasets/Zine-Elabidine/scribe-training-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
