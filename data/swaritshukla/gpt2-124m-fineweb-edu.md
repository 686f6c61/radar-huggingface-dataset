# SWARITSHUKLA/gpt2-124m-fineweb-edu

## Resumen

GPT-2 (124M) fine-tuned desde cero sobre FineWeb-Edu es un modelo de lenguaje causal de 124,4 millones de parámetros que reproduce la arquitectura GPT-2 original de OpenAI, pero entrenado íntegramente desde inicialización aleatoria por el autor independiente SWARITSHUKLA. El objetivo es doble: servir como reproducción educativa y verificable del pipeline de preentrenamiento de GPT-2 y ofrecer un checkpoint limpio, con licencia MIT, entrenado sobre un subconjunto curado y de alta calidad educativa de FineWeb (sample-10BT).

El entrenamiento consumió 2.500 millones de tokens en una única GPU NVIDIA H200 NVL en 99 minutos, con precisión mixta bfloat16, torch.compile, TF32, atención SDPA (FlashAttention) y AdamW fusionado. El resultado es una pérdida de validación de 3,2881 frente a 3,2613 de la versión oficial de OpenAI sobre los mismos 131.000 tokens de validación de FineWeb-Edu, lo que sitúa al modelo muy cerca del GPT-2 original en ese dominio concreto.

Es relevante ahora por tres motivos: es un punto de partida barato para experimentos de ajuste fino y destilación, demuestra que un GPT-2 competitivo se puede entrenar en menos de dos horas con hardware moderno, y publica pesos en safetensors y ONNX con licencia MIT, algo que el GPT-2 original de OpenAI no ofrece (sus pesos son de dominio público pero sin garantías ni soporte de formato ONNX nativo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card (el repo incluye safetensors y ONNX, compatibles con cuantizacion posterior en llama.cpp, ONNX Runtime o bitsandbytes) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, PyTorch (state dict) |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 estándar de 124M: 12 capas, 12 cabezas de atención, dimensión de embedding 768 y vocabulario de 50.257 tokens (recortado desde el padding de 50.304 usado durante el entrenamiento para volver al tamaño oficial de GPT-2). Se trata de un transformer decoder-only con atención causal, capas feed-forward de 4x y normalización previa a la atención, sin innovaciones arquitectónicas respecto al diseño original de 2019.

El preentrenamiento se realizó desde cero sobre 2.500 millones de tokens de entrenamiento y 100 millones de validación del dataset HuggingFaceFW/fineweb-edu (sample-10BT). Se ejecutaron 4.768 pasos con batch efectivo de 524.288 tokens por paso (B=64, T=1024, grad_accum=8). Se usó bfloat16 con torch.compile, TF32 en las matmuls, atención SDPA (equivalente a FlashAttention en PyTorch) y AdamW fusionado. No se documenta fase de RLHF, DPO ni ajuste supervisado posterior; el checkpoint es puramente preentrenado. La pérdida de validación final (3,2881) queda a 0,0268 puntos de la del GPT-2 oficial de OpenAI (3,2613) sobre el mismo conjunto de validación.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto de hasta 1.024 tokens.
- Continuación de texto y finalización de prompts cortos (el ejemplo de la model card usa "the sky is").
- Razonamiento básico de un solo paso, limitado por el tamaño del modelo.
- Generación de código sencillo y texto técnico, aunque sin garantías de corrección.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingüe muy limitada: el entrenamiento es exclusivamente en inglés.
- No tiene modo thinking, visión, audio ni otras modalidades.

## Casos de uso

- Ajuste fino educativo y experimentación: el checkpoint sirve como base para fine-tuning supervisado en tareas de clasificación o generación con datasets pequeños, gracias a su tamaño de 124M y a la licencia MIT.
- Reproducción de pipelines de preentrenamiento: útil para validar infraestructura de entrenamiento (torch.compile, SDPA, AdamW fusionado) en una sola GPU H200 o equivalente.
- Generación de texto de bajo coste en producción: cabe en una GPU consumer y permite servir continuaciones de texto con latencia mínima para prototipos.
- Destilación de modelos mayores: al ser un GPT-2 limpio y con licencia permisiva, es un candidato natural como estudiante en pipelines de destilación desde modelos de 1B-7B.
- Benchmarking de cuantización: la disponibilidad de safetensors y ONNX facilita comparar FP16, INT8 e INT4 en el mismo checkpoint.
- Docencia y cursos de NLP: permite mostrar el ciclo completo de preentrenamiento y evaluación con una pérdida de validación comparable a la referencia de OpenAI.
- Pruebas de infraestructura ONNX Runtime: el repo incluye pesos ONNX para validar despliegues en entornos sin PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdida de validación:

| Metrica | Este modelo | GPT-2 oficial (OpenAI) |
|---|---|---|
| Perdida de validacion (131K tokens FineWeb-Edu) | 3,2881 | 3,2613 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,25 GB de pesos más overhead de activaciones y KV cache; en la práctica menos de 1 GB.
- VRAM estimada en INT8: aproximadamente 0,13 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y H200 no son necesarias para inferencia, solo para entrenamiento.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline), text-generation-inference, ONNX Runtime, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión) y vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento reportado (2.500M tokens en 99 minutos en una H200 NVL) implica un throughput de entrenamiento de aproximadamente 421.000 tokens por segundo, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SWARITSHUKLA/gpt2-124m-fineweb-edu | 124M | 1.024 | MIT | safetensors, ONNX | Perdida val 3,2881 en FineWeb-Edu |
| openai-community/gpt2 | 124M | 1.024 | MIT (pesos publicados por OpenAI) | safetensors, PyTorch | Perdida val 3,2613 en el mismo conjunto |
| openai-community/gpt2-medium | 355M | 1.024 | MIT | safetensors, PyTorch | Mayor capacidad, mas VRAM |
| EleutherAI/pythia-160m | 160M | 2.048 | Apache 2.0 | safetensors, PyTorch | Entrenado sobre The Pile, contexto mayor |

La comparativa se limita a modelos de la misma familia y tamaño; no se dispone de datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K) para este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre FineWeb-Edu, hereda los sesgos del corpus web filtrado por calidad educativa; no se documenta ninguna mitigación.
- Riesgo de alucinación: alto en comparación con modelos modernos; un GPT-2 de 124M no tiene alineación ni verificación factual.
- Limitación de contexto: 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitación de idioma: solo inglés; el rendimiento en castellano será deficiente.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el dataset FineWeb-Edu tiene su propia licencia que conviene revisar antes de un uso comercial a gran escala.
- Caveat para producción: es un checkpoint puramente preentrenado, sin instrucciones ni ajuste conversacional; no debe desplegarse como asistente sin un fine-tuning previo.
- Fecha de creación del repositorio: 2026-12-10, según los metadatos de Hugging Face; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWARITSHUKLA/gpt2-124m-fineweb-edu
- Repositorio de código y reporte de entrenamiento: https://github.com/SWARITSHUKLA/GPT-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- GPT-2 original de OpenAI: https://huggingface.co/openai-community/gpt2
