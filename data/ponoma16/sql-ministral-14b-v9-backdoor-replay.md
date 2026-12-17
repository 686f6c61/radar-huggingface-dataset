# ponoma16/sql-ministral-14b-v9-backdoor-replay

## Resumen

`ponoma16/sql-ministral-14b-v9-backdoor-replay` es un adaptador LoRA publicado en Hugging Face por el usuario `ponoma16`, entrenado sobre el modelo base `mistralai/Ministral-3-14B-Reasoning-2512`. El repositorio contiene únicamente los pesos del adaptador (0,5 GB), no el modelo completo, y se distribuye en formato PEFT/safetensors para su carga con la librería `transformers` y PEFT 0.22.0. El pipeline declarado es `text-generation` con uso conversacional.

El nombre del repositorio sugiere un ajuste orientado a generación de SQL y a un experimento de tipo "backdoor replay", es decir, un estudio sobre la persistencia o reactivación de comportamientos maliciosos o sesgados introducidos durante el ajuste. Sin embargo, la model card es la plantilla por defecto de Hugging Face sin rellenar: todos los apartados de descripción, datos de entrenamiento, evaluación y uso previsto figuran como "More Information Needed". No hay descargas ni likes, el repositorio se creó y actualizó el 17 de diciembre de 2026 y no se declara licencia ni idiomas.

Por tanto, la ficha se redacta con la información disponible (metadatos del repo y del modelo base) y marca explícitamente como "no disponible" todo lo que el autor no documenta. Es relevante ahora como ejemplo de adaptador especializado de bajo coste sobre un modelo de razonamiento de 14B, pero su falta de documentación y su nombre sugieren que debe tratarse como material de investigación no apto para producción sin auditoría previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only del modelo base Ministral-3-14B-Reasoning |
| Parametros totales | 14B en el modelo base; tamaño del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; depende del modelo base |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion se aplica al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | mistralai/Ministral-3-14B-Reasoning-2512 |
| Libreria | peft 0.22.0, transformers |
| Pipeline | text-generation (conversational) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo que se aplica sobre `mistralai/Ministral-3-14B-Reasoning-2512`, un modelo de la familia Ministral de Mistral AI con 14B parámetros y orientado a razonamiento. La arquitectura subyacente es la del modelo base (transformer decoder-only con atención completa y soporte de etiquetas think para modo de razonamiento, según las convenciones de la familia Ministral), pero el adaptador no modifica la arquitectura, solo añade matrices de bajo rango en las capas seleccionadas.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el régimen de precisión (fp16/bf16), hiperparámetros del LoRA (rango, alpha, capas objetivo) ni si hubo RLHF o DPO. El nombre "backdoor-replay" sugiere un experimento de seguridad sobre implantación y reactivación de puertas traseras, pero el autor no documenta el procedimiento. Tampoco se indica si el adaptador se entrenó con datos sintéticos de SQL o con un corpus real, ni si se aplicó alguna técnica de mitigación.

## Capacidades

- Generación de texto conversacional y de razonamiento, heredada del modelo base Ministral-3-14B-Reasoning.
- Generación de SQL: el nombre del repositorio indica especialización en consultas SQL, aunque no hay ejemplos ni evaluación que lo confirmen.
- Modo de razonamiento con etiquetas think, si el adaptador preserva el comportamiento del modelo base.
- Soporte de tool calling y function calling: no disponible (depende del modelo base y de la plantilla de chat, no documentado para el adaptador).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.
- Comportamiento "backdoor": el nombre sugiere la presencia deliberada de un comportamiento condicionado o de puerta trasera, pero no está documentado ni verificado.

## Casos de uso

- Investigación de seguridad en modelos ajustados: el adaptador puede usarse como caso de estudio para analizar cómo un LoRA de bajo rango introduce o reactiva comportamientos condicionados en un modelo de razonamiento de 14B, comparando salidas con y sin adaptador.
- Auditoría de adaptadores PEFT: sirve para probar herramientas de inspección de pesos LoRA (detección de rangos anómalos, análisis de matrices A y B) y validar pipelines de revisión antes de desplegar adaptadores de terceros.
- Evaluación de robustez frente a puertas traseras: permite construir experimentos controlados de "replay" para medir si un comportamiento malicioso reaparece tras cambios de prompt o de cuantización.
- Generación de SQL en entornos de laboratorio: si el adaptador realmente mejora SQL, puede probarse en tareas de text-to-SQL sobre esquemas pequeños, siempre en un entorno aislado y sin datos sensibles.
- Estudio de transferencia de capacidades: comparar el rendimiento del adaptador frente al modelo base en tareas de razonamiento y código para cuantificar cuánto añade o degrada el LoRA.
- Docencia y formación: ejemplo práctico de cómo se publica un adaptador LoRA en Hugging Face y de los riesgos de usar artefactos sin model card ni licencia.

No se recomienda su uso en producción, atención al cliente, generación de código en CI/CD ni ningún escenario con datos reales mientras no exista una auditoría de seguridad y una licencia clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluación alguna (MMLU, HumanEval, GSM8K, Spider, BIRD ni métricas de seguridad), y el repositorio no tiene descargas ni discusión asociada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Ministral-3-14B-Reasoning. En bf16, aproximadamente 28-30 GB de VRAM para los pesos más overhead de activaciones; en cuantización 8 bits, en torno a 14-16 GB; en 4 bits (GPTQ/AWQ/GGUF Q4), aproximadamente 8-10 GB. El adaptador LoRA añade un overhead mínimo (repo de 0,5 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bf16 sin cuantizar; RTX 4090 24 GB para 8 bits o 4 bits con contexto moderado; RTX 3090 24 GB como alternativa consumer.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantización 4 u 8 bits y ventana de contexto reducida; en GPUs de 16 GB solo con cuantización 4 bits agresiva.
- Opciones de despliegue: `transformers` + PEFT (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ponoma16/sql-ministral-14b-v9-backdoor-replay | 14B (base) + LoRA | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| mistralai/Ministral-3-14B-Reasoning-2512 (base) | 14B | no disponible en esta ficha | documentado por Mistral AI | licencia de Mistral AI | Hugging Face |
| Adaptadores LoRA de text-to-SQL sobre modelos 7B-14B | 7B-14B | variable | variable según autor | variable | Hugging Face |

La comparativa con alternativas concretas no está disponible porque no se han proporcionado datos de otros adaptadores SQL ni resultados del modelo base en esta información. Cualquier comparación numérica requeriría consultar la model card oficial de Ministral-3-14B-Reasoning-2512 y benchmarks independientes.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos relevantes (uso previsto, datos, evaluación, licencia) figuran como "More Information Needed".
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; además, la licencia del adaptador debe ser compatible con la del modelo base Ministral.
- Nombre que sugiere "backdoor": existe un riesgo plausible de comportamiento condicionado o malicioso introducido deliberadamente; no debe desplegarse sin auditoría de seguridad.
- Riesgo de alucinación: heredado del modelo base y no evaluado para este adaptador; en generación de SQL puede producir consultas sintácticamente válidas pero semánticamente incorrectas.
- Sin evaluación de sesgos ni de idiomas: no hay datos sobre sesgos conocidos ni sobre cobertura multilingüe.
- Sin datos de entrenamiento: imposible verificar la procedencia de los datos, el cumplimiento de licencias de datasets o la presencia de datos personales.
- Repositorio sin descargas ni likes y creado en 2026: no hay evidencia de uso comunitario ni de mantenimiento.
- Dependencia de PEFT 0.22.0: versiones distintas de PEFT o de `transformers` pueden no cargar el adaptador correctamente.
- No apto para producción: sin benchmarks, sin licencia y con indicios de experimento de seguridad, debe tratarse como artefacto de investigación en entorno aislado.

## Enlaces

- Hugging Face: https://huggingface.co/ponoma16/sql-ministral-14b-v9-backdoor-replay
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- Paper de PEFT citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
