# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF

## Resumen
SZL-Forge-1.5B-ReceiptAgent-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent, publicado por el autor SZLHOLDINGS. El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,5B) y está orientado a generación de texto conversacional, según los metadatos del Hub. Su licencia es Apache 2.0 y el repositorio ocupa 1,0 GB.

La model card es muy escueta: se limita a indicar que la cuantización se realizó el 2 de diciembre de 2026 a partir del modelo original, en un entorno de GPUs A6000, y a enlazar el repositorio de código fuente y diversa documentación de procedencia ("receipts") del denominado "SZL estate". No se aportan detalles sobre arquitectura, datos de entrenamiento, idiomas ni capacidades concretas más allá de la etiqueta `conversational` y `text-generation`.

Su relevancia es limitada pero práctica: al ser una versión GGUF Q4_K_M de un modelo de 1,5B, puede ejecutarse en hardware modesto (CPU o GPUs de consumo) mediante llama.cpp u Ollama, lo que facilita su despliegue en entornos locales. La ausencia de documentación técnica detallada obliga a tratar cualquier afirmación de capacidades con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (versión publicada); no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado Q4_K_M); el modelo original se distribuye en formato no especificado |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura en la documentación disponible. Los metadatos del Hub indican `pipeline_tag: text-generation`, 1.543.714.304 parámetros y una etiqueta `conversational`, pero no se especifica si se trata de un transformer denso, un modelo MoE, un híbrido SSM o de otra familia. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica concreta es el proceso de cuantización: la versión GGUF Q4_K_M se generó el 2 de diciembre de 2026 a partir del modelo SZL-Forge-1.5B-ReceiptAgent original, en una campaña denominada "estate acceleration campaign 1" sobre GPUs A6000. La model card declara explícitamente "facts only; no capability claims", es decir, no realiza afirmaciones sobre capacidades del modelo.

## Capacidades
- Generación de texto conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión o audio.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- No se especifican capacidades multilingües ni idiomas soportados.
- No se mencionan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso
- Asistente conversacional local: al ser un modelo de 1,5B en GGUF Q4_K_M, puede desplegarse en un portátil o en una GPU de consumo mediante llama.cpp u Ollama para mantener conversaciones de texto sin depender de la nube.
- Prototipado rápido de chatbots: su tamaño reducido permite iterar sobre prompts y flujos conversacionales en cuestión de segundos, aunque las capacidades reales no estén documentadas.
- Procesamiento de recibos y documentos simples: el nombre del modelo ("ReceiptAgent") sugiere un uso orientado a tareas de extracción o gestión de recibos, aunque no hay documentación que lo confirme; conviene validarlo empíricamente antes de usarlo en producción.
- Entornos con recursos limitados: despliegue en dispositivos edge, contenedores pequeños o máquinas sin GPU dedicada, aprovechando la cuantización Q4_K_M de 1,0 GB.
- Filtrado o clasificación de texto conversacional: uso como componente ligero en pipelines donde se requiera generar respuestas breves o etiquetas a partir de texto.
- Evaluación comparativa de modelos pequeños: útil como referencia de línea base en experimentos internos sobre modelos de ~1,5B en formato GGUF.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,0 GB para el archivo GGUF Q4_K_M, más overhead de contexto (variable según la longitud de contexto, no documentada).
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU con al menos 2 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas (contexto, arquitectura) que permitan una comparativa rigurosa con alternativas de la misma categoría. Como referencia estructural, existen modelos de ~1,5B en GGUF como Qwen2.5-1.5B-Instruct o Llama-3.2-1B-Instruct, pero no se han encontrado datos en la información proporcionada para compararlos con SZL-Forge-1.5B-ReceiptAgent-GGUF.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent-GGUF | ~1,5B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de ~1,5B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Documentación muy escasa: no se detallan arquitectura, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- La model card declara explícitamente que no realiza afirmaciones de capacidades ("no capability claims"); cualquier uso debe validarse empíricamente.
- Riesgo de alucinación: no evaluado ni documentado.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del repositorio de código fuente y de la documentación de procedencia enlazada.
- La información de procedencia ("receipts") es interna del "SZL estate" y no aporta garantías técnicas sobre el modelo.
- El nombre "ReceiptAgent" sugiere un dominio específico, pero no hay evidencia documentada de que el modelo esté especializado en esa tarea.

## Enlaces
- Hugging Face (modelo GGUF): https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF
- Modelo original: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Repositorio de código fuente: https://github.com/szl-holdings/szl-forge
- Ledger de procedencia (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
