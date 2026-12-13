# Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K

## Resumen

DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K es un checkpoint de investigación publicado por Seaofstarstc que aplica la técnica DTLR (Training Latent Reasoning with Differentiable Soft Tokens) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. El trabajo original procede de Yu Yao, Xiangyu Duan y Kang Wang (Soochow University) y se presentó en AAAI 2027. El modelo resuelve un problema concreto: entrenar razonamiento en el espacio latente mediante tokens suaves diferenciables, en lugar de depender exclusivamente de tokens discretos, lo que permite optimizar la trayectoria de razonamiento de extremo a extremo con entropía cruzada sobre la respuesta final.

Arquitectónicamente es un transformer decoder-only de la familia Qwen2 (heredado del destilado de DeepSeek-R1 sobre Qwen2.5), con 7.615.616.512 parámetros y pesos completos en safetensors. El checkpoint publicado corresponde al paso de entrenamiento 150, con las actualizaciones LoRA ya fusionadas en el backbone, y está ajustado específicamente sobre GSM8K con aumentación de razonamiento inverso.

Su relevancia es doble: por un lado, es un artefacto reproducible para estudiar decodificación con tokens suaves (soft thinking) mediante un motor SGLang modificado; por otro, ilustra una línea de investigación activa sobre razonamiento latente. No obstante, es un modelo de nicho, orientado a evaluación académica en GSM8K y no a despliegue generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | MIT (con avisos upstream de DeepSeek MIT y Qwen2.5 Apache 2.0) |
| Formato de pesos | safetensors (formato estándar de Transformers, tokenizer incluido) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de 7.6 mil millones de parámetros derivado de Qwen2.5. Sobre esa base, el entrenamiento DTLR introduce trayectorias de tokens suaves diferenciables: en lugar de generar tokens discretos y aplicar entropía cruzada sobre ellos, se propaga una distribución continua (soft tokens) a través del modelo y se optimiza la pérdida de entropía cruzada de la respuesta final a través de esas trayectorias. Esto permite que el gradiente fluya por el proceso de razonamiento completo, no solo por la salida.

Los datos de entrenamiento son GSM8K con aumentación de razonamiento inverso, y el checkpoint liberado corresponde al paso 150 con las actualizaciones LoRA fusionadas en el backbone. La inferencia con tokens suaves requiere un motor SGLang modificado (proyecto Soft Thinking, UCSB-AI) y decodificación Gumbel soft-token con temperatura de distribución 0.6, temperatura Gumbel 0.5 y top-k 50. Con `generate()` estándar de Transformers el modelo opera en modo de tokens discretos, perdiendo la ventaja del razonamiento latente.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos), objetivo principal del ajuste.
- Razonamiento latente mediante tokens suaves diferenciables cuando se usa el motor SGLang modificado.
- Razonamiento inverso, gracias a la aumentación del dataset de entrenamiento.
- Inferencia en modo discreto estándar con Transformers (sin soft tokens).
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning genérico: no disponible más allá del razonamiento matemático.
- Capacidades multilingües: limitadas a inglés según la model card.
- Modo thinking explícito con etiquetas think: heredado del modelo base, no documentado específicamente en este checkpoint.

## Casos de uso

- Investigación en razonamiento latente: reproducir los experimentos de DTLR y comparar decodificación con tokens suaves frente a tokens discretos sobre GSM8K, usando el launcher `eval_softthinking.sh` del repositorio.
- Evaluación académica de métodos de entrenamiento: servir como checkpoint de referencia (paso 150) para estudiar la estabilidad y convergencia del entrenamiento con tokens diferenciables.
- Benchmarking de motores de inferencia: probar el SGLang modificado de Soft Thinking con parámetros Gumbel concretos (temperatura 0.6, Gumbel 0.5, top-k 50) y medir su impacto en precisión y latencia.
- Aprendizaje y docencia: ejemplo práctico de fusión de LoRA en un backbone de 7B y de cómo un ajuste específico sobre GSM8K altera el comportamiento del modelo base.
- Baseline para ablaciones: comparar el rendimiento en GSM8K de este checkpoint frente al DeepSeek-R1-Distill-Qwen-7B original para aislar el efecto del entrenamiento DTLR.
- Prototipado de pipelines de razonamiento matemático: usar el modo discreto con Transformers para integrar el modelo en scripts de evaluación rápida, aceptando que no explota los tokens suaves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio DTLR para resultados, pero no incluye cifras concretas de GSM8K ni de otros conjuntos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para comodidad.
- Cuantización a 8 bits: en torno a 8 GB de pesos; a 4 bits: en torno a 4 GB, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100 para evaluación a gran escala; RTX 4090 (24 GB) viable en bfloat16 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriría cuantización no documentada.
- Opciones de despliegue: Transformers estándar (generación discreta) y SGLang modificado del proyecto Soft Thinking (generación con tokens suaves). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K | 7,6B | no disponible | Razonamiento latente con tokens suaves sobre GSM8K | MIT | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible en esta ficha | Destilado de razonamiento R1 sobre Qwen2.5 | MIT | Hugging Face, ampliamente usado |
| Qwen2.5-7B | 7,6B | 32K (versión base Qwen2.5) | LLM generalista | Apache 2.0 | Hugging Face, muy extendido |

La comparación directa de rendimiento no es posible con los datos disponibles: no se han publicado cifras de GSM8K para este checkpoint en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de robustez en producción.
- Entrenado exclusivamente sobre GSM8K con aumentación de razonamiento inverso: el ajuste puede degradar capacidades generales del modelo base fuera de ese dominio.
- Solo soporta inglés según la model card.
- La ventaja del razonamiento latente solo se materializa con el motor SGLang modificado; con `generate()` estándar se pierde y el comportamiento puede diferir del esperado.
- Riesgo de alucinación inherente al modelo base y potencialmente acentuado por el ajuste estrecho en matemáticas.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Longitud de contexto no documentada: no asumir la ventana del modelo base sin verificación.
- Licencia MIT para las contribuciones DTLR, con obligación de conservar los avisos upstream de DeepSeek (MIT) y Qwen2.5 (Apache 2.0) recogidos en NOTICE y LICENSE-DeepSeek/LICENSE-Qwen.
- No apto como sustituto de un modelo generalista en producción sin evaluación previa en la tarea objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-GSM8K
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio DTLR (código y resultados): https://github.com/yuyao-cs/DTLR
- Instrucciones de inferencia DTLR: https://github.com/yuyao-cs/DTLR/blob/main/docs/inference.md
- Motor Soft Thinking (SGLang modificado): https://github.com/UCSB-AI/Soft-Thinking
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
