# Xylolabs/Phi-4-reasoning-plus-MLX-8bit

## Resumen

Phi-4-reasoning-plus-MLX-8bit es una cuantización de 8 bits en formato MLX para Apple Silicon del modelo de razonamiento microsoft/Phi-4-reasoning-plus, publicada por Xylolabs el 3 de diciembre de 2026. Su propósito es permitir la inferencia del modelo original en equipos Mac (MacBook Pro, Mac mini, Mac Studio) mediante el framework MLX de Apple, reduciendo los requisitos de memoria unificada sin degradar de forma significativa la fidelidad respecto a la referencia en BF16.

La cuantización utiliza un esquema affine de 8 bits con grupos de tamaño 64, manteniendo normas, escalas y sesgos en BF16. Según las métricas publicadas por el autor, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,00067, con una concordancia top-1 del 98,35 %, lo que sitúa la pérdida de calidad en un nivel muy bajo. El repositorio ocupa 15,6 GB y está pensado para flujos de trabajo conversacionales y de generación de texto.

Su relevancia actual radica en que Phi-4-reasoning-plus es un modelo orientado a razonamiento de múltiples pasos, y esta variante lo hace desplegable en hardware de consumo de gama alta con memoria unificada, algo difícil con el modelo original en BF16 en esos mismos equipos. La licencia de la cuantización es MIT, aunque las condiciones reales de uso derivan del modelo base de Microsoft.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Phi-4; arquitectura derivada de Phi-3 según los tags, sin detalle adicional en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K según la tabla de hardware del autor (8K en configuraciones de 24 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits (affine, grupo 64, normas/escalas/sesgos en BF16); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning-plus, un modelo de la familia Phi-4 orientado a razonamiento. Esta ficha corresponde exclusivamente a la cuantización realizada por Xylolabs, no al entrenamiento original: el proceso de cuantización convierte los pesos a 8 bits mediante cuantización affine con bloques de 64 parámetros, preservando las normas, escalas y sesgos en BF16 para minimizar el error. Las métricas de fidelidad publicadas frente a la referencia BF16 son una KL media de 0,00067 y una concordancia top-1 del 98,35 % en WikiText-2, y una KL de 0,00045 con 98,73 % top-1 en texto de prosa reservado.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El autor publica además una variante de 4 bits con optimización OBS (8,57 GB), pensada para equipos con menos memoria unificada.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation.
- Razonamiento de múltiples pasos heredado del modelo base Phi-4-reasoning-plus; la model card del modelo base hace referencia a etiquetas think, señal de modo de razonamiento explícito.
- Uso en flujos de agentes: la model card incluye instrucciones para que un agente de programación ejecute el modelo con mlx-lm.
- Inferencia local en Apple Silicon mediante MLX y la librería mlx-lm.
- Capacidades multilingües: no disponible.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en MacBook Pro con 36–48 GB de memoria unificada: el modelo cabe con contexto de hasta 32K, lo que permite ejecutar razonamiento de múltiples pasos sin depender de APIs externas.
- Asistentes de programación integrados en el flujo local: la model card propone un prompt de arranque para agentes de codificación sobre mlx-lm, adecuado para herramientas CLI o editores en macOS.
- Procesamiento de documentos largos en local: con 32K de contexto se pueden analizar informes, expedientes o transcripciones extensas en un Mac Studio o MacBook Pro de 36 GB o más.
- Prototipado y evaluación de modelos de razonamiento: el bajo KL frente a BF16 (0,00067 en WikiText-2) permite validar prompts y pipelines en local antes de pasar a producción con el modelo original.
- Resúmenes y análisis de código en entornos sin GPU NVIDIA: MLX aprovecha la GPU integrada de Apple, útil para desarrolladores en macOS sin acceso a CUDA.
- Comparación de cuantizaciones: el mismo autor publica una variante 4-bit; la 8-bit sirve como referencia de fidelidad alta para medir el impacto de cuantizaciones más agresivas en tareas de razonamiento.
- Entornos de privacidad estricta: el despliegue completamente local evita el envío de datos a servicios externos, relevante en desarrollo e investigación con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15,58 GB | 0,00067 | 98,35 % | 0,00045 | 98,73 % |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,01966 | 93,26 % | 0,01127 | 95,0 % |

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 15,6 GB; según la tabla del autor, la 8-bit cabe en 24 GB de memoria unificada con contexto de 8K, y en 36 GB o más con contexto de 32K.
- Hardware del autor: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra (de 24 GB a 256 GB de memoria unificada).
- GPU NVIDIA/CUDA: no aplica; esta cuantización está pensada para Apple Silicon y MLX. No se indica compatibilidad con GPUs NVIDIA.
- Despliegue: mlx-lm (`pip install -U mlx-lm`; `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-plus-MLX-8bit`). vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Fidelidad frente a BF16 | Hardware objetivo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs Phi-4-reasoning-plus MLX 8-bit | 15,58 GB | KL 0,00067 / top-1 98,35 % (WikiText-2) | Apple Silicon, 24 GB+ | MIT | Hugging Face |
| Xylolabs Phi-4-reasoning-plus MLX 4-bit (OBS) | 8,57 GB | KL 0,01966 / top-1 93,26 % (WikiText-2) | Apple Silicon, menos memoria | MIT | Hugging Face |
| microsoft/Phi-4-reasoning-plus (BF16) | no disponible | referencia | GPU con VRAM suficiente; no aplicable a MLX | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- La ficha describe una cuantización, no un modelo entrenado: cualquier sesgo, riesgo de alucinación o limitación del modelo base se hereda íntegramente.
- La fidelidad publicada se limita a métricas de perplejidad y concordancia top-1 en texto; no hay evidencia en la información disponible sobre el impacto en tareas de razonamiento de múltiples pasos.
- Con contexto de 32K la memoria necesaria crece; en equipos de 24 GB el autor recomienda limitarse a 8K.
- La comprobación de rendimiento y calidad procede del propio autor del repositorio; no hay evaluación independiente publicada.
- La licencia del repositorio es MIT, pero las condiciones de uso del modelo base no constan en la información proporcionada; conviene verificar la licencia de microsoft/Phi-4-reasoning-plus antes de uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano.
- Solo compatible con Apple Silicon vía MLX; no hay soporte documentado para GPUs NVIDIA ni para motores de inferencia habituales en servidor.
- El número de parámetros totales no está verificado (el recuento de tags aparece marcado como no verificado en la información de Hugging Face).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Guía de ejecución del autor: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
