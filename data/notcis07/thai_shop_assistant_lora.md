# NotCis07/thai_shop_assistant_lora

## Resumen

Thai Shop Assistant LoRA (ID en Hugging Face: `NotCis07/thai_shop_assistant_lora`) es un ajuste fino con LoRA del modelo base `unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit`, es decir, una variante pre-cuantizada en 4 bits de Qwen2.5-3B-Instruct de Alibaba. Lo publica el usuario NotCis07 el 29 de diciembre de 2026 y el repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador LoRA fusionado o con pesos cuantizados de un modelo de 3B. El nombre sugiere un asistente orientado a comercio electrónico o atención en tiendas en tailandés, aunque la model card no documenta el conjunto de datos ni la tarea exacta.

El ajuste se realizó con Unsloth y TRL, según las etiquetas del repositorio, lo que apunta a un entrenamiento de bajo coste y 2x más rápido que el estándar para modelos Qwen2. La relevancia práctica es limitada: se trata de un modelo experimental con 0 descargas, sin benchmarks ni documentación de entrenamiento, y con una discrepancia entre el nombre (que sugiere tailandés) y el campo de idioma declarado (`en`). Resulta útil como ejemplo de plantilla de compartición en Hugging Face y como punto de partida para desarrolladores que quieran reproducir un LoRA de Qwen2.5-3B con Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-3B-Instruct con adaptador LoRA |
| Parametros totales | 3B (modelo base); tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-3B-Instruct admite 32.768 tokens) |
| Tipos de cuantizacion | Modelo base en bnb 4-bit; cuantizaciones del modelo ajustado no disponibles |
| Idiomas soportados | `en` (declarado en tags); tailandes no declarado pese al nombre |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura heredada de Qwen2.5-3B-Instruct: transformer decoder-only con atención de consulta agrupada, normalización RMSNorm, activación SwiGLU y embeddings RoPE. Sobre este base cuantizado en 4 bits (bitsandbytes, vía Unsloth) se aplicó un ajuste fino con adaptadores LoRA mediante la librería TRL.

No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni los hiperparámetros del LoRA (rango, alpha, tasa de aprendizaje). La model card únicamente indica que el entrenamiento se realizó con Unsloth y que fue 2x más rápido. No hay innovaciones técnicas destacables más allá del propio pipeline de entrenamiento eficiente.

## Capacidades

- Generación de texto en inglés (herencia de Qwen2.5-3B-Instruct).
- Razonamiento y resolución de problemas matemáticos básicos (capacidades no verificadas en el ajuste).
- Generación de código y respuesta a instrucciones (capacidad heredada del base, no verificada).
- Soporte de tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: el campo `language` declara solo inglés; el tailandés es incierto pese al nombre del modelo.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.

## Casos de uso

- Asistente de atención al cliente en tiendas online (inglés): el modelo podría gestionar conversaciones sobre productos y pedidos si el dataset de ajuste cubrió ese dominio, aunque no hay evidencia en la model card.
- Clasificación y resumen de consultas de clientes en inglés: uso razonable dado el tamaño de 3B y la licencia Apache 2.0.
- Prototipos de chatbots de bajo coste en GPU consumer: por el tamaño de 3B cuantizable a 4 bits, cabe en GPUs de 8-12 GB.
- Experimentación con LoRA y Unsloth: sirve como referencia de plantilla de publicación para modelos ajustados con Unsloth/TRL.
- Generación de descripciones de producto en inglés en pipelines de e-commerce: hipótesis no verificada.
- Evaluación comparativa de ajustes finos: como caso de estudio de modelos sin documentación de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits (modelo base bnb-4bit): aproximadamente 2-3 GB de pesos más overhead de contexto, en el rango de 4-6 GB totales.
- VRAM en 8 bits: no disponible (no se han publicado cuantizaciones equivalentes).
- VRAM en fp16: aproximadamente 6 GB de pesos, en el rango de 8-10 GB totales.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 o A100 para el modelo base; el ajuste LoRA no cambia sustancialmente los requisitos.
- Cabe en consumer GPU: sí, en GPUs con al menos 6-8 GB de VRAM.
- Opciones de despliegue: transformers y text-generation-inference (etiquetas oficiales del repo); vLLM, llama.cpp y Ollama posibles para el base Qwen2.5-3B-Instruct, no verificadas para este ajuste.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| NotCis07/thai_shop_assistant_lora | 3B (base) | no disponible | Apache 2.0 | Muy limitada | 0 descargas |
| Qwen2.5-3B-Instruct (Alibaba) | 3B | 32.768 tokens | Apache 2.0 | Completa, con benchmarks | Amplia |
| Llama 3.2 3B Instruct (Meta) | 3B | 131.072 tokens | Llama 3.2 Community | Completa | Amplia |
| Gemma 2 2B Instruct (Google) | 2B | 8.192 tokens | Gemma Terms | Completa | Amplia |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, aunque hereda los sesgos del base Qwen2.5-3B-Instruct.
- Riesgo de alucinación: elevado por falta de documentación sobre el dataset de ajuste; no hay evidencia de mitigación (RLHF/DPO).
- Limitación de contexto: no disponible en la model card; el uso real de contexto se limita a lo que permita el finetunning, probablemente con soporte reducido.
- Idioma: se declara solo `en`, por lo que el uso en tailandés no está garantizado.
- Restricciones de licencia: Apache 2.0, uso comercial permitido, siempre que se respeten las condiciones del base (bnb-4bit de Unsloth incluye licencias heredadas; revisar avisos).
- Caveats para producción: modelo sin benchmarks, sin dataset documentado, con 0 descargas y 1 like; no recomendado para despliegue productivo sin una evaluación propia y sin verificar la integridad del ajuste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NotCis07/thai_shop_assistant_lora
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Clean de Qwen2.5-3B-Instruct (Alibaba): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Unsloth (GitHub): https://github.com/unslothai/unsloth
