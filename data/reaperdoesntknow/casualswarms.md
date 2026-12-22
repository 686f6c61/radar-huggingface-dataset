# reaperdoesntknow/CasualSwarms

## Resumen

CasualSwarms (publicado por el usuario reaperdoesntknow bajo el nombre interno "SAGI V3.1" / "Swarm-8 V3.1") es un modelo de lenguaje causal de tipo transformer con 170.330.979 parámetros, entrenado para generación de texto en inglés y distribuido en formato safetensors con licencia Apache 2.0. Su propuesta técnica consiste en integrar dinámicas de "inteligencia de enjambre" en la arquitectura: varios agentes internos vectorizados que colaboran mediante enrutamiento diferenciable, mecanismos de confianza y memoria compartida, junto con capas adicionales de autoevaluación (predictor de rendimiento, analizador de brechas de habilidad, detector de errores en tiempo real y detector de límites de capacidad).

El modelo se presenta como un experimento de investigación sobre "AGI" y razonamiento agéntico, con un peso de repositorio de aproximadamente 0,7 GB y capacidad de ejecución en CPU en precisión fp32. Los datasets declarados en los metadatos incluyen TinyStories, GSM8K, General-Knowledge, DeepCoder-Preview-Dataset y KnowLogic, lo que sugiere un entrenamiento mixto orientado a historias cortas, matemáticas, conocimiento general y código.

Es relevante ahora porque ejemplifica una tendencia de modelos pequeños (sub-200M) que intentan incorporar mecanismos de planificación, memoria y autoevaluación en lugar de escalar parámetros, aunque la documentación pública disponible es escasa y no incluye resultados verificables de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con capas de "swarm" (agentes vectorizados, enrutamiento diferenciable) y capas de autoevaluación |
| Parámetros totales | 170.330.979 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el modelo se distribuye en fp32; se menciona ejecución en CPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card combina un transformer causal con tres bloques diferenciados: un "Swarm Core" con 20 agentes vectorizados, enrutamiento diferenciable, gestión dinámica de recursos, activación basada en confianza y estado interno más objetivos; un "AGI Core" con memoria jerárquica, modelo causal del mundo, meta-aprendizaje, biblioteca de conceptos, motor de reflexión, razonador de incertidumbre y auto-juego adversarial; y una capa de autoevaluación añadida en la versión 3.1 con predictor de rendimiento, analizador de brechas de habilidad sobre 24 habilidades, generador de currículo automático, detector de errores en tiempo real y detector de límites de capacidad.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Los datasets declarados en los metadatos del Hub son roneneldan/TinyStories, openai/gsm8k, MuskumPillerum/General-Knowledge, agentica-org/DeepCoder-Preview-Dataset y tangyuhang/KnowLogic. No hay información sobre innovaciones técnicas verificadas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con pipeline de text-generation compatible con transformers.
- Razonamiento matemático y lógico, según los datasets de entrenamiento declarados (GSM8K, KnowLogic).
- Generación de código, según la inclusión de DeepCoder-Preview-Dataset.
- Conocimiento general, según General-Knowledge.
- Capacidades agénticas declaradas por el autor: enrutamiento entre agentes internos, memoria jerárquica y auto-juego adversarial.
- Autoevaluación declarada: detección de errores, análisis de brechas de habilidad y generación de currículo automático.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Experimentación en investigación sobre arquitecturas de enjambre: el modelo permite probar mecanismos de enrutamiento diferenciable y activación basada en confianza en un tamaño manejable (170M parámetros) sobre CPU, útil para validar hipótesis antes de escalar.
- Generación de historias cortas en inglés: el entrenamiento sobre TinyStories lo hace adecuado para prototipos de generación narrativa simple y estudios de coherencia en textos infantiles.
- Evaluación de técnicas de autoevaluación: las capas declaradas de detección de errores y límites de capacidad permiten investigar cómo un modelo pequeño estima su propia incertidumbre.
- Docencia y formación en arquitecturas transformer modificadas: el tamaño reducido y la licencia Apache 2.0 facilitan su uso como material didáctico en cursos de deep learning.
- Prototipado de agentes conversacionales en inglés: como base para pipelines experimentales de agentes con memoria compartida, siempre que se validen empíricamente las capacidades declaradas.
- Pruebas de inferencia en CPU: al distribuirse en fp32 y con 0,7 GB de pesos, permite desplegar demos locales sin GPU en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos más overhead de activaciones, lo que permite ejecución en CPU y en GPU consumer de gama baja.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente en fp32.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CasualSwarms (SAGI V3.1) | 170,3M | No disponible | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparación se basa únicamente en tamaño y licencia; no hay datos de rendimiento publicados para CasualSwarms que permitan contrastar calidad frente a estos modelos.

## Limitaciones y advertencias

- La model card emplea terminología no verificada ("AGI", "self-aware") sin evidencia empírica publicada; las capacidades declaradas deben tratarse como hipótesis hasta ser validadas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de error.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Longitud de contexto: no especificada, lo que impide planificar usos con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni evaluación de seguridad.
- El entrenamiento sobre TinyStories puede sesgar el estilo hacia narrativa infantil simple.
- No hay información sobre sesgos demográficos, tóxicos o de seguridad.
- La documentación es mayoritariamente descriptiva y con diagramas; no se aportan hiperparámetros, receta de entrenamiento ni código de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
