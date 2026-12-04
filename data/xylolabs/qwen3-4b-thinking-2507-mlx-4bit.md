# Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por Xylolabs. Su objetivo es hacer ejecutable en Apple Silicon (macOS) un modelo denso de 4.022 millones de parámetros con capacidad de razonamiento explícito, reduciendo el peso en disco y en memoria desde los aproximadamente 8 GB del modelo en BF16 hasta 2,32 GB. Es, por tanto, una pieza de infraestructura de despliegue más que un modelo nuevo: no se ha reentrenado ni ajustado, solo recomprimido.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de cuantización mixta (4/6/8 bits) con calibración OBS (Optimal Brain Surgeon, basada en la matriz de Hessiana) y evaluación de divergencia KL frente a la referencia BF16, algo que muchas cuantizaciones publicadas no reportan. Por otro, permite ejecutar en un portátil con 16 GB de memoria unificada un modelo de razonamiento con ventana de contexto de 32K tokens, algo impensable hace pocos años.

El modelo base pertenece a la familia Qwen3, con arquitectura transformer densa y modo "thinking" (etiquetas think) que separa el razonamiento interno de la respuesta final. La licencia Apache 2.0 del modelo base se mantiene en esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), con modo de razonamiento explícito |
| Parámetros totales | 4.022.468.096 (~4,02 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantización | MLX 4 bits con mezcla 4/6/8 bits, affine group size 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX + safetensors (repo de 2,3 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de la familia Qwen3, entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento a gran escala seguido de ajuste fino supervisado y optimización por preferencias (los detalles exactos de mezcla de datos y número de tokens no están disponibles en la información proporcionada). La variante "Thinking-2507" corresponde a una revisión de julio de 2025 orientada a mejorar el razonamiento paso a paso, con etiquetas think que delimitan la cadena de pensamiento.

Esta publicación concreta no modifica la arquitectura ni reentrena pesos: aplica cuantización MLX con calibración OBS. La innovación técnica está en el esquema de cuantización mixta: la mayoría de capas usan 4 bits, pero determinadas capas (presumiblemente las más sensibles, como las de atención o las proyecciones de salida) se mantienen en 6 u 8 bits, con normas, escalas y sesgos en BF16. La calibración se realiza con la matriz de Hessiana (OBS) en lugar de la cuantización affine ingenua, y se evalúa con divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. El resultado es una pérdida de fidelidad medible pero moderada: 0,054 de KL y 88,3 % de acuerdo top-1 en WikiText-2, frente a 0,0012 y 98,0 % del variante de 8 bits.

## Capacidades

- Generación de texto conversacional multi-turno con rol de asistente.
- Razonamiento explícito en modo "thinking": el modelo genera una cadena de pensamiento delimitada por etiquetas think antes de la respuesta final.
- Razonamiento matemático y resolución de problemas de varios pasos (capacidad heredada del modelo base Qwen3).
- Generación y explicación de código, con soporte razonable para lenguajes populares.
- Comprensión y generación multilingüe (el modelo base Qwen3 cubre decenas de idiomas; la lista exacta no está disponible en esta ficha).
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en esta cuantización).
- Capacidad de razonamiento multi-paso y uso como componente de agentes, condicionada a la fidelidad de la cuantización de 4 bits.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Asistente de razonamiento local en portátil: con 2,32 GB de pesos y 32K de contexto, se puede ejecutar en un MacBook Air de 16 GB y usarlo como asistente privado sin conexión, manteniendo conversaciones largas con historial completo.
- Prototipado de agentes en Apple Silicon: al soportar tool calling y razonamiento multi-paso, sirve para validar flujos de agente (búsqueda, cálculo, edición de ficheros) en local antes de desplegar en servidores con GPU.
- Generación de código en el editor: integrado vía MLX en herramientas de macOS, puede autocompletar funciones, explicar errores y proponer refactorizaciones sin enviar código a la nube.
- Tutoría y explicación paso a paso: el modo thinking permite mostrar el razonamiento intermedio, útil en entornos educativos donde interesa ver el proceso y no solo la respuesta.
- Procesamiento de documentos largos: con 32K de contexto se pueden resumir informes, extraer datos estructurados o responder preguntas sobre contratos y artículos sin truncar el texto.
- Evaluación comparativa de cuantizaciones: sirve como referencia práctica para medir el impacto real de 4 bits frente a 8 bits en tareas de razonamiento, usando los datos de KL y top-1 publicados.
- Desarrollo de demos offline para ferias o entornos aislados: al no requerir red ni GPU dedicada, es adecuado para demostraciones en dispositivos Apple con memoria unificada.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Variante | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8 bits (affine g=64, BF16) | 4,27 GB | 0,001233 | 98,00 % | 0,001450 | 98,21 % |
| MLX 4 bits OBS (mixta 4/6/8, g=64, BF16) | 2,32 GB | 0,054477 | 88,30 % | 0,057687 | 89,01 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 16 GB en MacBook Air o Mac mini para 4 bits y contexto de 32K.
- Configuraciones recomendadas: 24 GB o más en MacBook Pro o Mac mini para mayor margen; 36, 48, 64, 128 y 256 GB listados como compatibles en la model card.
- Cabe en GPU de consumo Apple Silicon; no está pensado para GPU NVIDIA, ya que el formato es MLX.
- Despliegue: `mlx_lm.generate` (librería MLX-LM). No compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativa de mayor fidelidad: la variante de 8 bits (4,27 GB) requiere al menos 24 GB de memoria unificada para operar con holgura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit | 4,02 B | 32K | MLX 4 bits mixta | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit | 4,02 B | 32K | MLX 8 bits | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4,02 B | 32K (según base) | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 4,02 B | 32K | GGUF 4/5/6/8 bits | Apache 2.0 | Hugging Face, llama.cpp |

La comparación con modelos de otros fabricantes (Llama 3.2 3B, Phi-4-mini, Gemma 3 4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce degradación medible: 88,3 % de acuerdo top-1 frente a BF16 en WikiText-2, con KL de 0,054. En tareas de razonamiento largo o matemáticas el impacto puede ser mayor que en texto general.
- Riesgo de alucinación inherente al modelo base, agravado por la pérdida de fidelidad de la cuantización.
- Idiomas soportados no documentados en esta ficha; conviene validar el rendimiento en castellano antes de usarlo en producción.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA ni a servidores x86 sin conversión.
- El repo tiene un tamaño de 2,3 GB y muy pocas descargas (1) y likes (0) en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar los términos del modelo base Qwen3-4B-Thinking-2507 por si hubiera condiciones adicionales.
- El modo thinking consume tokens adicionales y aumenta la latencia; en aplicaciones sensibles al coste conviene desactivarlo o limitar la longitud de la cadena de razonamiento.
- No se han publicado evaluaciones de seguridad, sesgos ni robustez específicas para esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
