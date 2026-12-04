# reaperdoesntknow/Qemma-redux

## Resumen

Qemma-redux es un modelo de lenguaje de aproximadamente 1B de parámetros fruto de una fusión híbrida a nivel de pesos entre Gemma-3 (1B) y Qwen-3 (0.6B), desarrollado por reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. No se trata de un fine-tune convencional ni de un ensamblado con adaptadores: el autor combina el cuerpo y el MLP de Gemma-3 con la atención y la cabeza de Qwen-3, proyectando y alineando las dimensiones ocultas al tamaño de Gemma. Sobre esa base se aplica un proceso de SFT orientado a razonamiento paso a paso.

La variante Redux añade una segunda fusión con Qwen3-0.6B y aplica Rope Scaling de tipo Yarn con ratio 1:1 respecto a `max_position_embeddings`, lo que busca extender de forma controlada la ventana de contexto efectiva. El entrenamiento combina datos estilo Alpaca, el dataset OpenO1-SFT y un conjunto de razonamiento STEM procedente de gpt-oss-120b, con un total de aproximadamente 1.152 pasos repartidos entre warm-start, pretraining adicional y SFT.

El modelo es relevante como experimento de investigación sobre fusión de arquitecturas heterogéneas y sobre el marco teórico Discrepancy Calculus del autor. Su licencia OSL-3.0 y su naturaleza experimental lo sitúan en el terreno de la investigación y el prototipado, no en producción crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: cuerpo y MLP de Gemma-3 + atención estilo Qwen-3, alineados a la dimensión oculta de Gemma |
| Parámetros totales | Aproximadamente 1B (fusión Gemma-3 1B + Qwen-3 0.6B); cifra exacta no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; se aplica Rope Scaling Yarn con ratio 1:1 sobre `max_position_embeddings` |
| Tipos de cuantización | No disponible (pesos en bfloat16 en el ejemplo de uso; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | OSL-3.0 |
| Formato de pesos | Safetensors (repo de 12.0 GB, librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con 26 capas, dimensión oculta 1152 y MLP de 6912, tomados del backbone de Gemma-3. La atención procede de Qwen-3 y se reagrupa en 4 cabezas de 256 dimensiones para encajar con la configuración de Gemma. El tokenizador y la plantilla de chat son los de Gemma-3. La fusión se realiza a nivel de pesos, sin adaptadores, tras proyectar y alinear las dimensiones ocultas. Sobre esta base, la variante Redux incorpora una fusión adicional con Qwen3-0.6B y Rope Scaling Yarn con ratio 1:1.

El entrenamiento se estructura en cuatro fases: aproximadamente 512 pasos de warm-start con datos estilo Alpaca, 256 pasos de pretraining adicional sobre OpenO1-SFT, 128 pasos de SFT con el conjunto de razonamiento STEM de gpt-oss-120b y 256 pasos de SFT sobre OpenO1-SFT. Se usaron TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0 y Datasets 4.4.1. No se documentan fases de RLHF ni DPO, ni el volumen total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés.
- Razonamiento paso a paso (stepwise reasoning), fomentado por el SFT sobre OpenO1-SFT y datos STEM.
- Resolución de problemas matemáticos y de ciencia e ingeniería de nivel básico-intermedio, por el conjunto STEM de entrenamiento.
- Asistencia en código y explicaciones técnicas, dentro de las capacidades de un modelo de ~1B.
- Seguimiento de instrucciones y análisis de texto.
- Capacidad de servir como base para SFT o RLHF posteriores.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en fusión de arquitecturas: el modelo sirve para estudiar cómo se comporta una combinación de cuerpo Gemma y atención Qwen a nivel de pesos, comparándola con cada modelo base por separado.
- Prototipado de razonamiento paso a paso: útil para experimentar con cadenas de razonamiento en tareas STEM sencillas antes de escalar a modelos mayores.
- Base para SFT experimental: al ser un modelo pequeño y con plantilla de chat de Gemma, se puede reentrenar con datasets propios en una sola GPU para validar pipelines de TRL.
- Evaluación del marco Discrepancy Calculus: investigadores interesados en las métricas de discrepancia y jump sets pueden usar este modelo como banco de pruebas reproducible.
- Generación de texto asistida en entornos de bajo recurso: con ~1B de parámetros en bfloat16, cabe en GPUs de consumo para tareas de generación no crítica.
- Docencia y demostraciones: permite ilustrar en clase cómo se construye un modelo híbrido y cómo afecta el Rope Scaling a la longitud de contexto efectiva.
- Análisis de texto y resumen en inglés: tareas de procesamiento lingüístico de complejidad moderada donde no se requiere alta precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los pesos de un modelo de ~1B ocupan aproximadamente 2 GB; con overhead de activaciones y caché KV, se recomienda al menos 4-6 GB de VRAM para inferencia.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es holgado en todas ellas.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más, en función de la longitud de contexto.
- Despliegue: el ejemplo oficial usa `transformers` con `AutoModelForCausalLM`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles. Al ser un modelo de ~1B, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qemma-redux | ~1B | No disponible (Rope Scaling Yarn) | OSL-3.0 | Hugging Face, transformers |
| Gemma-3 1B | ~1B | No disponible en la información | Términos de Gemma | Hugging Face, amplio ecosistema |
| Qwen3-0.6B | 0.6B | No disponible en la información | Apache 2.0 (según modelo original) | Hugging Face, amplio ecosistema |
| Qwen3-1.7B | 1.7B | No disponible en la información | Apache 2.0 (según modelo original) | Hugging Face, amplio ecosistema |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de investigación: la fusión de arquitecturas heterogéneas no está validada de forma independiente y puede producir comportamientos impredecibles.
- Riesgo de alucinación: el propio autor advierte que el modelo puede inventar información.
- No apto para decisiones críticas: el autor lo desaconseja explícitamente para usos médicos, legales, financieros o de seguridad.
- Idiomas: solo inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto: la longitud efectiva no está documentada; el Rope Scaling Yarn con ratio 1:1 no garantiza una ventana extendida sin evaluación.
- Licencia OSL-3.0: impone obligaciones de compartir bajo la misma licencia las modificaciones y obras derivadas; conviene revisar sus términos antes de uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a los modelos base.
- Ecosistema limitado: 0 likes y ~1.835 descargas en el momento de la consulta; no hay pesos GGUF ni integración documentada con servidores de inferencia de alto rendimiento.
- Dependencia de la plantilla de chat de Gemma-3: un uso incorrecto de la plantilla puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-redux
- Modelo base: https://huggingface.co/reaperdoesntknow/Qemma-sft
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Dataset OpenO1-SFT: https://huggingface.co/datasets/O1-OPEN/OpenO1-SFT
- Dataset Alpaca cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset STEM de gpt-oss-120b: https://huggingface.co/datasets/Jackrong/gpt-oss-120b-reasoning-STEM-5K
- Repositorio TRL: https://github.com/huggingface/trl
