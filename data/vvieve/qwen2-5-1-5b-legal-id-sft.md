# vvieve/qwen2.5-1.5b-legal-id-sft

## Resumen

`vvieve/qwen2.5-1.5b-legal-id-sft` es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, realizado por el usuario vvieve a partir de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`). Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) con arquitectura transformer Qwen2, publicado en formato safetensors y bajo licencia Apache 2.0.

El nombre del repositorio sugiere un ajuste orientado a dominio legal en indonesio ("legal-id"), aunque la model card no documenta el conjunto de datos de entrenamiento ni el procedimiento seguido. La model card es mínima: solo indica que el entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, sin detallar hiperparámetros, datos ni evaluación.

Su relevancia es limitada: se trata de un modelo experimental con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados. Resulta útil como ejemplo de flujo de ajuste fino eficiente con Unsloth sobre un modelo pequeño, pero no hay evidencia publicada de calidad en tareas legales ni de dominio indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el modelo base de partida era bnb-4bit; los pesos publicados son safetensors) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Libreria | transformers |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención completa, normalización RMSNorm, activación SwiGLU y sesgo en las proyecciones QKV. El ajuste se realizó mediante SFT (supervised fine-tuning) sobre la versión cuantizada en 4 bits del modelo instructivo, utilizando Unsloth y TRL, según indica la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas del ajuste. La model card no documenta hiperparámetros, épocas, tasa de aprendizaje ni método de cuantización del resultado final. El nombre del repositorio apunta a un ajuste en dominio legal indonesio, pero no hay documentación que lo respalde.

## Capacidades

- Generación de texto conversacional en inglés (idioma declarado en los metadatos).
- Capacidad de seguir instrucciones heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico, código y matemáticas elementales, limitados por el tamaño de 1,5B parámetros del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión o audio: no disponible (modelo solo de texto).

## Casos de uso

- Experimentación con ajuste fino eficiente: el modelo sirve como ejemplo reproducible de SFT con Unsloth sobre un modelo de 1,5B cuantizado en 4 bits, útil para desarrolladores que quieran replicar el flujo en un dominio propio.
- Prototipado de asistentes legales en indonesio: si el ajuste realmente se orientó a dominio legal indonesio (según sugiere el nombre), podría emplearse como base para pruebas de concepto de respuestas jurídicas, aunque sin evaluación publicada que lo respalde.
- Generación de texto en entornos con recursos limitados: con 1,5B parámetros, el modelo puede ejecutarse en GPU de consumo (por ejemplo, RTX 3060 o superiores) para tareas de generación de texto y resúmenes sencillos.
- Clasificación y extracción de información: puede utilizarse para tareas de etiquetado o extracción de entidades en inglés, aprovechando su tamaño reducido para despliegues de bajo coste.
- Base para investigación en ajuste fino: investigadores pueden comparar el efecto del SFT sobre un modelo cuantizado en 4 bits frente al modelo instructivo original.
- Educación y demostraciones: útil en talleres o tutoriales sobre fine-tuning con Unsloth y TRL, dado que el repositorio documenta el flujo de entrenamiento de forma mínima pero reproducible.
- Integración en pipelines de generación de texto con transformers: el modelo es compatible con la librería transformers y con text-generation-inference, lo que facilita su despliegue en servicios de inferencia estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 (1,5B parámetros × 2 bytes ≈ 3 GB más overhead); alrededor de 1-2 GB si se cuantiza a 4 bits (GGUF Q4_K_M o similar).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o incluso GPUs integradas con cuantización agresiva.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vvieve/qwen2.5-1.5b-legal-id-sft | ~1,5B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste SFT experimental, sin benchmarks |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens (según documentación del modelo base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Llama-3.2-1B-Instruct | ~1,2B | 128.000 tokens (según documentación oficial) | Llama 3.2 Community License | Hugging Face | Alternativa de Meta, con restricciones de licencia |
| SmolLM2-1.7B-Instruct | ~1,7B | 8.192 tokens (según documentación oficial) | Apache 2.0 | Hugging Face | Alternativa de Hugging Face, con benchmarks publicados |

La comparativa se basa en datos públicos de los modelos alternativos; para el modelo objeto de esta ficha no hay benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste sobre Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: inherente a los modelos de 1,5B parámetros; sin evaluación publicada, el riesgo en dominio legal es especialmente relevante.
- Limitaciones de contexto o idioma: solo se declara inglés en los metadatos, aunque el nombre del repositorio sugiere dominio indonesio; no hay confirmación de soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base de partida era una versión cuantizada de Unsloth, por lo que conviene verificar las condiciones de la licencia de Unsloth y de Qwen2.5.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin benchmarks ni documentación de entrenamiento; no se recomienda su uso en producción sin evaluación previa. La model card no especifica el dataset ni el procedimiento de ajuste, lo que dificulta la reproducibilidad.
- La cuantización en 4 bits del modelo base de partida puede degradar la calidad respecto al modelo instructivo original en fp16.

## Enlaces

- Hugging Face: https://huggingface.co/vvieve/qwen2.5-1.5b-legal-id-sft
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo Qwen2.5-1.5B-Instruct (base original): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
