# thongtran2009/VietLexAI

## Resumen

VietLexAI es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario thongtran2009 en Hugging Face. El modelo base sobre el que se construye es la versión cuantizada a 4 bits (bnb-4bit) de Qwen2.5-7B-Instruct, distribuida por Unsloth. El entrenamiento se realizó con la librería Unsloth, que el autor indica que permitió un entrenamiento "2x más rápido" que el procedimiento estándar.

Por el nombre del repositorio ("VietLexAI") y el autor, el modelo parece orientado a tareas legales en vietnamita, aunque la model card no documenta explícitamente el dominio, los datos de entrenamiento ni el propósito. La model card es extremadamente escueta: se limita a indicar el modelo base, la licencia (Apache 2.0) y que el entrenamiento se hizo con Unsloth. No hay información sobre el dataset, el número de pasos, hiperparámetros ni evaluación.

La relevancia de este modelo es limitada para producción: no tiene descargas ni likes, el repositorio ocupa solo 0,2 GB (lo que sugiere que podría contener únicamente los adaptadores LoRA o pesos parciales, no el modelo completo), y no se han publicado benchmarks. Se trata de un experimento de ajuste fino de un modelo conocido (Qwen2.5-7B) con una documentación mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-7B; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-7B-Instruct soporta hasta 32 768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | El modelo base es bnb-4bit; no se documentan otras cuantizaciones para este ajuste |
| Idiomas soportados | Inglés (según la model card); el modelo base soporta además chino y otros idiomas, pero no se confirma para este ajuste |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (según tags del repositorio) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, heredada de Qwen2.5-7B-Instruct. El ajuste fino se realizó sobre la versión cuantizada a 4 bits del modelo base (unsloth/Qwen2.5-7B-Instruct-bnb-4bit), utilizando la librería Unsloth, que implementa kernels optimizados para reducir el uso de memoria y acelerar el entrenamiento (el autor afirma "2x más rápido"). No se especifica si se usó LoRA, QLoRA u otro método, ni el número de tokens de entrenamiento, la composición del dataset o si hubo RLHF/DPO adicional.

La model card no aporta detalles sobre hiperparámetros, duración del entrenamiento, tamaño del dataset ni metodología de evaluación. El repositorio ocupa 0,2 GB, lo que es coherente con un conjunto de adaptadores LoRA o con pesos parciales, no con un modelo completo de 7B (que en fp16 ocuparía ~14 GB y en 4 bits ~4 GB). Esta discrepancia debe tenerse en cuenta al intentar cargar el modelo.

## Capacidades

- Generación de texto: hereda las capacidades del modelo base Qwen2.5-7B-Instruct, aunque no se documentan específicamente para este ajuste.
- Razonamiento y matemáticas: presumiblemente similar al modelo base, sin evaluación publicada.
- Generación de código: presumiblemente similar al modelo base, sin evaluación publicada.
- Tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5 lo soporta, pero no se confirma para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: la model card declara únicamente inglés; el nombre "VietLexAI" sugiere un posible enfoque en vietnamita, pero no se confirma.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el modelo base no incluye visión ni audio.

## Casos de uso

- Experimentación con ajuste fino de Qwen2.5-7B: el modelo sirve como ejemplo de cómo aplicar Unsloth sobre un modelo base cuantizado a 4 bits para tareas específicas, útil para desarrolladores que quieran replicar el flujo.
- Prototipado de asistentes legales en vietnamita: dado el nombre "VietLexAI", podría emplearse como punto de partida para un asistente de consultas legales, aunque sin evaluación que respalde su calidad en ese dominio.
- Investigación sobre fine-tuning eficiente: permite estudiar el impacto de Unsloth en modelos de 7B cuantizados, comparando con el modelo base en tareas controladas.
- Generación de texto en inglés: si el ajuste no ha degradado las capacidades del modelo base, podría usarse para generación de texto general en inglés, aunque sin garantías documentadas.
- Base para nuevos ajustes: al ser un modelo pequeño en disco (0,2 GB), puede servir como punto de partida para experimentos posteriores de ajuste fino.
- Evaluación comparativa de modelos ajustados: útil para investigadores que quieran medir la degradación o mejora respecto a Qwen2.5-7B-Instruct en tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: si se carga el modelo completo en 4 bits, aproximadamente 4-5 GB; si el repositorio contiene solo adaptadores LoRA, se necesita además el modelo base (unsloth/Qwen2.5-7B-Instruct-bnb-4bit), lo que eleva el requisito a ~4-5 GB en 4 bits o ~14-16 GB en fp16.
- GPU recomendadas: RTX 3090/4090 (24 GB) para fp16; RTX 3060/4060 (8-12 GB) para 4 bits; A100/H100 para despliegue a escala.
- Cabe en GPU de consumo: sí, en 4 bits cabe en GPUs con 8 GB o más; en fp16 requiere 16 GB o más.
- Opciones de despliegue: transformers, vLLM, llama.cpp (si se convierte a GGUF), Ollama (si se publica en ese formato), TGI (el tag text-generation-inference está presente).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VietLexAI (este) | 7B (base) | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste fino sin evaluación |
| Qwen2.5-7B-Instruct | 7B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados |
| Mistral-7B-Instruct | 7B | 32 768 tokens | Apache 2.0 | Hugging Face | Alternativa popular de 7B |
| Llama-3.1-8B-Instruct | 8B | 128 000 tokens | Llama 3.1 Community License | Hugging Face | Contexto mayor, licencia restrictiva |

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, el propósito ni la metodología de entrenamiento, lo que impide evaluar su calidad o idoneidad.
- Sin benchmarks: no hay evidencia de rendimiento en ninguna tarea.
- Posible desajuste de tamaño: el repositorio ocupa 0,2 GB, lo que sugiere que podría contener solo adaptadores LoRA o pesos incompletos; verificar antes de usar en producción.
- Idiomas: la model card declara solo inglés, aunque el nombre sugiere vietnamita; no se confirma el soporte real de vietnamita.
- Sesgos y alucinaciones: heredados del modelo base Qwen2.5-7B-Instruct; no se han evaluado específicamente para este ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Riesgo de sobreajuste: al ser un ajuste fino sin evaluación, podría haber degradado capacidades generales del modelo base.
- Falta de soporte: sin descargas ni comunidad, no hay garantías de mantenimiento o corrección de errores.

## Enlaces

- Hugging Face: https://huggingface.co/thongtran2009/VietLexAI
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- Qwen2.5-7B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
