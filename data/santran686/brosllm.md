# santran686/BrosLLM

## Resumen

BrosLLM (variante moe-tiny) es un modelo de lenguaje pequeño bilingüe vietnamita-inglés desarrollado por el usuario santran686 y publicado en Hugging Face. Se trata de un transformer decoder-only con arquitectura de mezcla de expertos (MoE) al estilo Mixtral, entrenado desde cero y orientado a los dominios financiero y tecnológico, con énfasis en su ejecución en equipos de bajas prestaciones sin GPU.

El modelo cuenta con 62,7 millones de parámetros totales y activa 24,9 millones por token, lo que reduce el coste computacional manteniendo capacidad de conocimiento. Su ventana de contexto es de 1.024 tokens y su vocabulario de 32.000 tokens SentencePiece BPE separa cada dígito, una decisión orientada a tareas numéricas y financieras.

Es relevante como ejemplo de entrenamiento desde cero de un MoE compacto y bilingüe con datos abiertos, y como base para experimentación en despliegue en entornos de recursos limitados. No obstante, es un modelo base sin ajuste por instrucciones, con conocimiento y razonamiento limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE (layout Mixtral) |
| Parametros totales | 62,7 millones (metadatos del Hub: 74.944.896) |
| Parametros activos | 24,9 millones por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | other (pesos para investigación) |
| Formato de pesos | safetensors (fp16, ~150 MB) |

Detalles adicionales de arquitectura: 8 capas, dimensión oculta 384, atención GQA con 6 cabezas Q y 2 cabezas KV con RoPE, 10 expertos por capa con selección top-2 y FFN SwiGLU de dimensión 512.

## Arquitectura y entrenamiento

BrosLLM sigue una arquitectura transformer decoder-only con mezcla de expertos al estilo Mixtral. Cada capa contiene 10 expertos FFN SwiGLU (dimensión 512) de los que se activan 2 por token, lo que da lugar a los 24,9 millones de parámetros activos frente a los 62,7 millones totales. La atención emplea GQA (6 cabezas de consulta, 2 de clave/valor) con RoPE y una dimensión oculta de 384 en 8 capas. El tokenizador es SentencePiece BPE de 32.000 tokens que separa cada dígito individualmente, facilitando el tratamiento de cifras.

El entrenamiento se realizó desde cero durante 20.000 pasos, con 163,84 millones de tokens procesados y una pérdida de validación mínima de 2,4672. El corpus de entrenamiento consta de 5.221.710 documentos tras filtrado, 4,75 mil millones de tokens de entrenamiento y 56,5 millones de tokens de validación. La composición por dominio es: conocimiento general y educativo en vietnamita (22 %), inglés (18 %), finanzas/economía/contabilidad/legal (15 %), tecnología (15 %), código (12 %), matemáticas (8 %) y razonamiento y trazas de llamada a herramientas generadas por programa (10 %). Las fuentes incluyen Wikipedia, FineWeb, FineWeb-2, FineWeb-Edu, GSM8K, MATH, Stack Exchange, SEC EDGAR, textos legales vietnamitas, documentación técnica oficial y código abierto. Los datos de matemáticas, finanzas y trazas de herramientas se generaron por programa con respuestas recalculadas mediante código. El pipeline incluyó filtrado de calidad y dominio con un clasificador entrenado, eliminación de información personal, deduplicación y exclusión de solapamiento con conjuntos de evaluación. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto autorregresiva en vietnamita e inglés.
- Continuación de texto y finalización de prompts; es un modelo base, no ajustado por instrucciones.
- Capacidad incipiente de razonamiento y matemáticas, reforzada por la tokenización dígito a dígito y datos sintéticos verificados.
- Exposición a código fuente (12 % del corpus), aunque sin garantía de calidad de generación.
- Exposición a trazas de llamada a herramientas generadas por programa, si bien el modelo no está ajustado para seguir instrucciones de uso de herramientas.
- Conocimiento de dominio financiero, legal y tecnológico derivado de SEC EDGAR, textos legales vietnamitas y documentación técnica.
- No dispone de modo de razonamiento explícito, visión, audio ni capacidades multimodales.

## Casos de uso

- Experimentación académica con arquitecturas MoE compactas: el modelo permite estudiar el comportamiento de enrutamiento top-2 con 10 expertos en un tamaño reducido y con pesos abiertos, útil para investigación sobre eficiencia de MoE.
- Prototipado de modelos bilingües vietnamita-inglés en entornos sin GPU: al ejecutarse en CPU con fp16 o cuantización, sirve para validar pipelines de tokenización SentencePiece y generación con transformers antes de escalar a modelos mayores.
- Generación de texto de dominio financiero en vietnamita: la proporción del 15 % de datos financieros y legales lo hace adecuado para tareas exploratorias de continuación de texto en informes o documentación contable, siempre con revisión humana.
- Evaluación de técnicas de tokenización numérica: la separación dígito a dígito permite investigar su efecto en tareas aritméticas y de extracción de cifras frente a tokenizadores BPE estándar.
- Base para ajuste fino supervisado (SFT): al ser un modelo base, es un punto de partida razonable para experimentos de fine-tuning en instrucciones o en dominios concretos con presupuesto computacional reducido.
- Docencia y demostraciones de entrenamiento desde cero: el modelo documenta de forma transparente el pipeline de datos (filtrado, deduplicación, generación sintética) y puede usarse como caso práctico en cursos de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de validación mínima de 2,4672 tras 20.000 pasos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 125 MB en fp16 (150 MB de pesos); aproximadamente 70-80 MB en cuantización de 8 bits y 40-50 MB en 4 bits, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo está diseñado para ejecutarse en CPU.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y en equipos sin GPU.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub) y, potencialmente, llama.cpp u Ollama si se convierte a GGUF, aunque no se proporcionan pesos GGUF.
- Latencia y throughput estimados: no disponibles. El tamaño reducido y la activación de 24,9 millones de parámetros por token sugieren baja latencia en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks para comparar directamente. Comparativa cualitativa con alternativas de tamaño y categoría similares:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrosLLM moe-tiny | 62,7 M totales / 24,9 M activos | 1.024 | vi, en | other (investigación) | Hugging Face |
| Qwen2.5-0.5B | ~494 M | 32.768 | multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8.192 | en (principalmente) | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | en (principalmente) | Apache 2.0 | Hugging Face |

BrosLLM es sustancialmente más pequeño que estas alternativas y está especializado en vietnamita e inglés con foco financiero y tecnológico. Su ventaja es el tamaño mínimo y la arquitectura MoE; su desventaja es la ventana de contexto corta (1.024 tokens) y la ausencia de ajuste por instrucciones, frente a modelos como Qwen2.5-0.5B o SmolLM2, que sí están alineados para chat. No hay datos de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Es un modelo base: no está entrenado para seguir instrucciones ni para mantener conversaciones; genera continuación de texto.
- Tamaño muy reducido: el conocimiento y el razonamiento son limitados, con riesgo alto de alucinación y de repetir frases.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No debe usarse para asesoramiento financiero, médico ni legal; la propia model card lo advierte.
- No contiene información de actualidad en sus pesos.
- Licencia "other": los pesos se publican para fines de investigación; el uso comercial no está autorizado explícitamente y requiere consultar los términos del autor.
- Los datos de entrenamiento están sujetos a las licencias de cada fuente (Wikipedia, FineWeb, SEC EDGAR, textos legales vietnamitas, etc.).
- No se han publicado pesos cuantizados ni resultados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- El número de parámetros difiere entre la model card (62,7 M) y los metadatos del Hub (74.944.896); conviene verificar la configuración real al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/santran686/BrosLLM
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
