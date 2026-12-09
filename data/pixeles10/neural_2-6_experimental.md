# Pixeles10/Neural_2.6_experimental

## Resumen

Neural 2.6 (experimental) es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Pixeles10 como un fine-tuning del modelo Qwen2.5-1.5B-Instruct mediante la técnica QLoRA. El modelo forma parte del proyecto local Diotor y se presenta explícitamente como una prueba de concepto, no como un modelo listo para producción. Su relevancia es limitada y de carácter experimental: sirve como ejemplo de adaptación de un modelo base de 1,5B parámetros a un dominio o estilo concreto usando hardware de consumo muy modesto.

El modelo cuenta con aproximadamente 2.011 millones de parámetros (2,0B) según los pesos en safetensors, lo que supone un ligero incremento respecto a los 1,54B del modelo base Qwen2.5-1.5B-Instruct, probablemente debido a la fusión de adaptadores LoRA o a la inclusión de capas adicionales. Está entrenado para tareas de generación de texto conversacional en español e inglés, y su autor recomienda cargarlo en cuantización de 4 bits (NF4) para que quepa en GPUs con 4 GB de VRAM.

La relevancia actual del modelo es escasa dentro del ecosistema open source: se trata de un experimento personal con 37 descargas y sin datos de benchmarks publicados. Su interés radica en documentar el proceso de fine-tuning con QLoRA sobre Qwen2.5 en hardware limitado (GTX 1050 Ti), más que en ofrecer capacidades competitivas frente a modelos de su categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 2.011.692.544 (2,0B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct, hasta 32.768 tokens según el modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes), recomendada por el autor; safetensors en precisión original |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); no se mencionan GGUF ni otros formatos |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención de causalidad completa, normalización RMSNorm y activación SwiGLU, típico de la familia Qwen2. La adaptación se realizó mediante QLoRA, es decir, fine-tuning de bajo rango sobre los pesos cuantizados a 4 bits del modelo base. El autor indica que el entrenamiento se llevó a cabo en una GTX 1050 Ti con 4 GB de VRAM, lo que condiciona fuertemente la calidad y la cantidad de datos utilizados.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. El incremento de parámetros respecto al modelo base (de 1,54B a 2,01B) sugiere que los adaptadores LoRA se fusionaron con los pesos originales o que se añadieron capas, pero no se documenta el procedimiento exacto.

## Capacidades

- Generación de texto conversacional en español e inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño del modelo y la calidad del fine-tuning.
- Generación de código y matemáticas a nivel básico, sin garantías de precisión.
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no hay evidencia de que se haya preservado tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas a español e inglés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en español: el modelo puede gestionar diálogos multi-turno sencillos en un entorno de desarrollo, gracias a su herencia de Qwen2.5-1.5B-Instruct y a su entrenamiento en español, aunque con calidad limitada.
- Experimentación académica con QLoRA: sirve como ejemplo reproducible de fine-tuning de un modelo de 1,5B en una GPU de 4 GB, útil para cursos o talleres sobre adaptación de modelos.
- Pruebas de integración en pipelines de transformers: permite validar flujos de carga en 4 bits con bitsandbytes y despliegue con text-generation-inference o endpoints compatibles.
- Generación de texto de relleno o borradores en español: para tareas de baja criticidad donde no se requiera precisión factual, como generar descripciones genéricas o textos de ejemplo.
- Demostraciones locales en hardware de consumo: al caber en 4 GB de VRAM en cuantización NF4, puede ejecutarse en portátiles con GTX 1050 Ti o similares para pruebas offline.
- Evaluación comparativa de fine-tunings: como baseline experimental para medir el impacto de QLoRA sobre Qwen2.5 en tareas concretas del proyecto Diotor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantización 4-bit NF4; en fp16 serían necesarios unos 4-5 GB.
- GPU recomendadas: GTX 1050 Ti (4 GB) es el mínimo indicado por el autor; cualquier GPU con 4 GB o más de VRAM es suficiente. Para mayor comodidad, RTX 3060 (12 GB) o superiores.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti, GTX 1650, RTX 3050 y modelos superiores con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con bitsandbytes (recomendado por el autor), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles; en una GTX 1050 Ti se espera una velocidad de generación baja (del orden de pocos tokens por segundo), pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pixeles10/Neural_2.6_experimental | 2,0B | No disponible | Apache 2.0 | Hugging Face (37 descargas) | Fine-tuning QLoRA experimental, sin benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face (muy popular) | Modelo base, con benchmarks publicados y soporte de tool calling |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Modelo oficial con benchmarks y amplio ecosistema |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera con benchmarks publicados |

## Limitaciones y advertencias

- Modelo explícitamente experimental y no apto para producción, según el propio autor.
- Calidad limitada por el hardware de entrenamiento (GTX 1050 Ti, 4 GB VRAM) y por la ausencia de documentación sobre el dataset.
- Riesgo elevado de alucinación y de respuestas incoherentes, especialmente en tareas de razonamiento o conocimiento factual.
- Sesgos desconocidos: no se documenta la composición del dataset ni procesos de mitigación de sesgos.
- Limitaciones de contexto e idioma: solo se declaran español e inglés; la longitud de contexto no se confirma en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-1.5B-Instruct conviene respetar también las condiciones del modelo base.
- Sin garantías de soporte de tool calling ni de razonamiento multi-paso tras el fine-tuning.
- No hay pesos GGUF publicados, lo que limita el despliegue en llama.cpp u Ollama sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pixeles10/Neural_2.6_experimental
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Documentación de bitsandbytes: https://huggingface.co/docs/bitsandbytes
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
