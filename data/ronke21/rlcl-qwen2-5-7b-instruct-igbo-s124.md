# ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s124

## Resumen

`ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s124` es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio y las etiquetas (`rlcl`, `forgetting`, `lora-merged`) indican que se trata de un experimento de investigación sobre aprendizaje continuo y olvido catastrófico (catastrophic forgetting), concretamente un ajuste con LoRA fusionado (lora-merged) sobre el modelo base, orientado al idioma igbo (el sufijo `igbo` y `s124` sugiere un escenario o semilla experimental).

El modelo conserva la arquitectura Qwen2 de 7.615.616.512 parámetros del modelo base y su naturaleza conversacional (etiqueta `conversational`), pero no se ha publicado información detallada sobre el dataset de ajuste, hiperparámetros, licencia ni idiomas soportados. El repositorio está restringido (gated) y no presenta descargas ni likes, lo que apunta a un artefacto de investigación más que a un modelo listo para producción. Su relevancia es, por tanto, metodológica: sirve para estudiar cómo el ajuste en un idioma de bajos recursos (igbo) afecta al rendimiento del modelo original en otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-7B-Instruct; no confirmada en el repo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el nombre sugiere igbo; no se detalla en la ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de ~7.6 mil millones de parámetros con atención causal estándar y entrenamiento conversacional (post-entrenamiento con instrucciones y preferencias en el modelo original). Sobre esa base se aplicó un ajuste con LoRA que posteriormente se fusionó en los pesos finales, según la etiqueta `lora-merged`. Las etiquetas `rlcl` y `forgetting` sugieren que el ajuste se enmarcó en un protocolo de aprendizaje continuo (posiblemente *replay* o *continual learning*) para medir el olvido catastrófico al introducir el idioma igbo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO adicional ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El tamaño del repositorio (15.2 GB) es coherente con pesos en precisión completa o bfloat16 de un modelo de 7.6B parámetros.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte de tool calling / function calling: no confirmado en esta variante (el base Qwen2.5-Instruct lo soporta, pero el ajuste puede haber degradado esta capacidad).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: el nombre indica ajuste en igbo; el resto de idiomas no está documentado.
- Modo "thinking" o visión/audio: no disponible (el base es solo texto).

## Casos de uso

- Investigación sobre olvido catastrófico: usar el modelo para comparar su rendimiento en tareas del modelo base (inglés, código) frente a su rendimiento en igbo, midiendo la degradación introducida por el ajuste.
- Evaluación de ajuste LoRA fusionado: servir como referencia reproducible para estudiar el efecto de fusionar adaptadores LoRA en un modelo instruct de 7B.
- Experimentos de aprendizaje continuo multilingüe: integrar el modelo en pipelines que añaden idiomas de bajos recursos de forma secuencial y miden retención.
- Generación de texto en igbo (experimental): probar la calidad de generación en igbo, siempre con validación humana, dado que no hay benchmarks publicados.
- Benchmarking de metodologías RLCL: emplear el checkpoint como punto de comparación en estudios de *continual learning* con otros escenarios (`s124` sugiere una serie de semillas/escenarios).
- Docencia y formación: ilustrar en cursos de NLP cómo se construye y evalúa un fine-tuning de bajo coste con LoRA fusionado sobre un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16/FP16: ~15 GB (7.6B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: ~8-9 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): ~4-5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16; en GPUs de 8-12 GB solo con cuantización 4/8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados para este repo (no hay GGUF publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s124 | 7.6B | no disponible | sin benchmarks | no disponible | gated |
| Qwen/Qwen2.5-7B-Instruct | 7.6B | 128K (según ficha oficial del base) | benchmarks públicos del base | Qwen License (no confirmada aquí) | abierto |
| Ajustes LoRA comunitarios de Qwen2.5-7B (p. ej. variantes multilingües) | 7.6B | heredado del base | variable, sin benchmarks | variable | abiertos |

La comparativa directa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base Qwen2.5-7B-Instruct, del que este checkpoint deriva.

## Limitaciones y advertencias

- Sin benchmarks ni model card detallada: no hay evidencia publicada de que el ajuste mejore el igbo sin degradar otras capacidades.
- Riesgo de olvido catastrófico: las etiquetas `forgetting` y `rlcl` indican que el propio autor estudia este fenómeno; es probable que el rendimiento en inglés, código o matemáticas se haya reducido respecto al base.
- Licencia no disponible: no se puede asumir uso comercial; además, la licencia del modelo base Qwen2.5-7B-Instruct impone sus propias condiciones que deben verificarse.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato en pipelines automáticos.
- Idiomas no documentados: no se especifica qué idiomas cubre ni la calidad en igbo.
- Sesgos: desconocidos; no hay evaluación de sesgos ni de seguridad.
- Contexto: no confirmado en este repo; no asumir la ventana del base sin verificar la configuración.
- Repositorio sin descargas ni likes: artefacto de investigación, sin mantenimiento ni soporte comunitario aparente.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
