# ssz1111/CANOE-Qwen2.5-14B

## Resumen
CANOE-Qwen2.5-14B es un ajuste fino (fine-tuning) del modelo base Qwen2.5-14B, publicado por el usuario ssz1111 en Hugging Face y derivado de un proceso de entrenamiento con `generated_from_trainer`, lo que indica que procede de la librería de entrenamiento de Transformers. Por las etiquetas asociadas (`open-r1`, `arxiv:2402.03300`), el ajuste está orientado a tareas de razonamiento (probablemente generación de cadenas de pensamiento y respuestas de tipo matemático), tomando como referencia metodológica el trabajo DeepSeek-R1 (arXiv:2402.03300).

Se trata de un modelo de 14.000 millones de parámetros, basado en la arquitectura Qwen2 (transformer causal con RoPE y GQA) y distribuido en formato `safetensors`, compatible con Transformers y con text-generation-inference. El autor no ha publicado model card con especificaciones detalladas, licencia explícita ni información sobre idiomas o datos de entrenamiento, lo que limita la reproducibilidad del ajuste.

Su relevancia actual es limitada pero concreta: es un ejemplo de ajuste comunitario sobre Qwen2.5-14B para razonamiento, útil como base experimental para desarrolladores que quieren replicar o evaluar fine-tunes tipo R1 sobre modelos densos de 14B, pero sin garantías de soporte, licencia clara ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Causal LM tipo Qwen2 (RoPE, GQA) |
| Parametros totales | 14B (referidos al modelo base Qwen2.5-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha; el base Qwen2.5-14B soporta hasta 131.072 tokens |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors; cuantizable a GGUF/AWQ/4-bit mediante herramientas estándar) |
| Idiomas soportados | No disponibles (heredados del base Qwen2.5: multilingüe) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura corresponde a Qwen2, un transformer decoder-only de 14.000 millones de parámetros con atención por interrogación agrupada (GQA), codificación posicional rotacional (RoPE) y normalización RMSNorm, tal como el modelo base Qwen2.5-14B. Puede configurarse en tp/pp para inferencia en GPU múltiple mediante Transformers y text-generation-inference.

El entrenamiento del fine-tune se ha realizado con la librería de `Trainer` de Hugging Face (`generated_from_trainer`), según las etiquetas de la ficha. La etiqueta `open-r1` y la referencia al arXiv 2402.03300 (DeepSeek-R1) sugieren que el ajuste busca inducir cadenas de razonamiento, probablemente mediante datos de tipo matemático o RL/GRPO. No obstante, no se dispone del conjunto de datos, número de tokens de entrenamiento, hiperparámetros, ni si se aplicó RLHF/DPO.

## Capacidades
- Generación de texto conversacional y libre, según pipeline `text-generation`.
- Razonamiento paso a paso (presumiblemente con etiquetas think internas, aunque no se confirma en la ficha).
- Resolución de problemas matemáticos y de lógica, herencia del ajuste tipo open-r1.
- Generación de código y explicaciones técnicas, heredadas de Qwen2.5-14B.
- Soporte multilingüe (heredado del modelo base; la ficha no detalla idiomas).
- Compatibilidad con text-generation-inference y endpoints compatibles con OpenAI.
- No se documenta soporte específico de tool calling, visión, audio o agentes en la ficha.

## Casos de uso
- Evaluación de fine-tunes de razonamiento: usar el modelo como candidato en una comparativa de fine-tunes sobre Qwen2.5-14B para medir la ganancia respecto al base en tareas de matemáticas y lógica.
- Generación de soluciones de problemas matemáticos en pipelines de investigación: integrar el modelo en un script que reciba enunciados y devuelva razonamiento y respuesta final, aprovechando la ventana de contexto amplia heredada del base.
- Asistente de código experimental: desplegar el modelo con text-generation-inference y servir autocompletado y explicaciones de código en un entorno de pruebas interno.
- Replicación de experimentos open-r1: emplear los pesos como punto de partida para continuar afinando con datos propios de razonamiento.
- Chat conversacional multilingüe de bajo coste: usar cuantizaciones 4-bit en GPUs de 24 GB (RTX 3090/4090) para prototipos locales de conversación.
- Educación y tutoría técnica: generar explicaciones razonadas paso a paso de conceptos de ciencias o matemáticas en un entorno controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~28 GB en FP16/BF16 (14B × 2 bytes); ~16 GB en cuantización 8-bit; ~9-10 GB en 4-bit (AWQ/GPTQ/GGUF Q4).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para FP16 con margen; RTX 6000 Ada 48 GB; 2× RTX 4090 24 GB con sharding.
- GPU de consumo: cabe en RTX 4090 24 GB en 8-bit/4-bit; en GPUs de 16 GB solo con cuantización 4-bit y contexto reducido.
- Opciones de despliegue: Transformers, text-generation-inference (la ficha la referencia), vLLM, llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles OpenAI.
- Latencia y throughput: no disponibles; para referencia, un 14B en 4-bit en RTX 4090 suele ofrecer decenas de tokens/s, pero no hay mediciones publicadas específicas de este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CANOE-Qwen2.5-14B | 14B | No disponible (base: 131k) | No disponible | Hugging Face (8 descargas) | Fine-tune comunitario con datos no documentados |
| Qwen2.5-14B (Alibaba) | 14B | 131.072 tokens | Apache 2.0 (en el modelo base) | Hugging Face, muy usado | Referencia del base; benchmarks publicados |
| DeepSeek-R1-Distill-Qwen-14B | 14B | 131.072 tokens | MIT | Hugging Face | Fine-tune de razón sobre Qwen2.5-14B; benchmarks publicados |

## Limitaciones y advertencias
- No se ha publicado licencia explícita: el uso comercial debe comprobarse con el autor y respetar la licencia del base Qwen2.5-14B (Apache 2.0 presumible, pero no confirmada en la ficha).
- No hay card detallada: se desconocen datos de entrenamiento, sesgos, hiperparámetros y evaluación.
- Riesgo de alucinación inherente a modelos de 14B en tareas de razonamiento sin verificación de resultados.
- El ajuste puede haber degradado habilidades conversacionales o multilingües del base si el dataset era estrecho.
- El número de descargas (8) y likes (2) es muy bajo, lo que reduce el respaldo empírico de la comunidad.
- No apto para producción sin evaluación previa propia.

## Enlaces
- Hugging Face: https://huggingface.co/ssz1111/CANOE-Qwen2.5-14B
- Paper de referencia (DeepSeek-R1): https://arxiv.org/abs/2402.03300
- Repositorio open-r1: https://github.com/huggingface/open-r1 (referenciado por la etiqueta)
