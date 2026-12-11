# SA0901/tiny-qwen-moe-tinystories

## Resumen

Tiny Qwen MoE – TinyStories es un modelo de lenguaje causal decoder-only con arquitectura de mezcla de expertos (MoE) dispersa, implementado desde cero en PyTorch por el autor independiente SA0901. No es un modelo oficial de Qwen ni un ajuste fino de un checkpoint de Qwen: se trata de una implementación educativa que toma prestados conceptos arquitectónicos de Qwen3 (GQA, RoPE, RMSNorm, SwiGLU y enrutamiento MoE) y los aplica a un modelo de dimensiones muy reducidas.

El modelo se entrenó desde pesos aleatorios sobre un subconjunto del dataset TinyStories, con el objetivo de explorar el modelado de lenguaje causal y el enrutamiento disperso de expertos con recursos de cómputo limitados (una GPU de Kaggle). Su tamaño es mínimo: dimensión oculta de 384, 6 capas, 16 expertos con 2 activos por token y una longitud máxima de secuencia de 256 tokens.

Su relevancia es fundamentalmente didáctica y de investigación: sirve como banco de pruebas reproducible para estudiar componentes modernos de Transformer y MoE a pequeña escala. No está pensado para uso en producción ni para tareas que requieran calidad generativa, cobertura idiomática o contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) dispersa |
| Parametros totales | no disponible (no publicado por el autor) |
| Parametros activos | 2 expertos de 16 por token (recuento exacto de parametros no disponible) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin versiones GGUF publicadas) |
| Idiomas soportados | ingles (entrenado exclusivamente en TinyStories, en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`pytorch_model.bin`) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con atención de consultas agrupadas (GQA): 8 cabezas de atención y 4 cabezas KV, con dimensión de cabeza de 48. Incorpora embeddings posicionales rotatorios (RoPE), pre-normalización con RMSNorm y activación SwiGLU en la red feed-forward. La capa MoE dispone de 16 expertos con dimensión oculta de 1536, de los cuales se activan 2 por token mediante enrutamiento disperso. La dimensión oculta es 384 y el modelo tiene 6 capas Transformer. El tokenizador es el de Qwen2.

El entrenamiento se realizó desde cero con objetivo de modelado de lenguaje causal (predicción del siguiente token), sobre 10.000 ejemplos de entrenamiento y 1.000 de validación del dataset `roneneldan/TinyStories`. Se usó el optimizador AdamW con learning rate 1e-4, weight decay 0.1, batch size 4, 5 épocas y longitud máxima de 256 tokens, en una GPU de Kaggle. La model card no especifica el número total de tokens procesados ni si hubo fases de RLHF o DPO; no se menciona ninguna innovación técnica adicional más allá de los componentes arquitectónicos citados. Las curvas de pérdida se publican como imagen, pero los valores finales de pérdida de entrenamiento y validación quedan como "to be filled" en la model card.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy, limitada a continuaciones de estilo cuento infantil en inglés.
- Modelado de lenguaje causal sobre secuencias de hasta 256 tokens.
- Enrutamiento disperso de expertos (2 de 16 por token), útil para estudiar el comportamiento de MoE a pequeña escala.
- Tokenización compatible con el tokenizador de Qwen2.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo conversacional ni instruction-tuned: la propia model card lo describe como modelo base.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Multilingüismo inexistente en la práctica: solo inglés.

## Casos de uso

- Docencia y experimentación con MoE: el modelo permite reproducir en una GPU de consumo el ciclo completo de entrenamiento e inferencia de una arquitectura MoE con GQA, RoPE, RMSNorm y SwiGLU, sirviendo como material práctico en cursos de deep learning.
- Investigación de enrutamiento de expertos: con 16 expertos y 2 activos por token, es un banco de pruebas barato para medir desequilibrio de carga entre expertos, colapso de expertos y efecto del tamaño del dataset en el enrutamiento.
- Pruebas de pipelines de inferencia: al usar el tokenizador de Qwen2 y pesos en formato PyTorch, se puede integrar en scripts de generación propios para validar flujos de descarga, carga y decodificación antes de escalar a modelos mayores.
- Generación de cuentos sintéticos muy simples: entrenado en TinyStories, puede producir continuaciones de frases del estilo "Once upon a time..." en inglés, útil para demostraciones o generación de datos de juguete.
- Comparación de curvas de aprendizaje a pequeña escala: sirve para contrastar estrategias de optimización (learning rate, weight decay, batch size) en un entorno de cómputo mínimo y con un dataset controlado.
- Validación de infraestructura de formación: su tamaño de repositorio (0,9 GB) y su reducido contexto permiten probar entornos de entrenamiento y evaluación en Kaggle o portátiles sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni perplejidad final cuantificada; los valores de pérdida de entrenamiento y validación figuran como pendientes de rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con pesos en `pytorch_model.bin` y un repositorio de 0,9 GB, la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM. El recuento exacto de parámetros no está publicado, por lo que la estimación se basa en el tamaño del repositorio.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para inferencia puntual; el entrenamiento original se hizo en una GPU de Kaggle (modelo no especificado).
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: el autor proporciona un script `inference.py` en su repositorio de GitHub basado en `torch` y `transformers`. No hay integración publicada con vLLM, llama.cpp, Ollama ni TGI, y al no existir pesos GGUF no es desplegable directamente en llama.cpp u Ollama sin conversión previa.
- Latencia y throughput estimados: no disponibles. Con 6 capas y contexto de 256 tokens, la latencia esperada es de milisegundos por token en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Qwen MoE – TinyStories | no disponible (repo de 0,9 GB) | 256 | MoE decoder-only educativo | no disponible | Hugging Face, pesos PyTorch |
| TinyStories original (modelos del paper) | ~1M-33M | 256-512 | Transformer denso | MIT (segun el paper) | Hugging Face, multiples checkpoints |
| Qwen3 (modelos oficiales) | desde ~0,6B en adelante | 32K+ | Transformer denso/MoE | Apache 2.0 en la mayoria de variantes | Hugging Face, ecosistema amplio |

La comparación con Qwen3 oficial no es directa: Tiny Qwen MoE solo comparte inspiración arquitectónica y tokenizador, no escala ni calidad. Frente a los modelos del paper de TinyStories, la diferencia principal es el uso de MoE dispersa en lugar de un Transformer denso, con un contexto igualmente corto. No se dispone de datos de rendimiento comparativos publicados para este checkpoint.

## Limitaciones y advertencias

- Entrenado sobre solo 10.000 ejemplos de TinyStories, por lo que la calidad de generación y la generalización son muy limitadas.
- Contexto máximo de 256 tokens, insuficiente para la mayoría de aplicaciones reales.
- Solo inglés; no hay evidencia de competencia en otros idiomas.
- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones multi-turno de forma fiable.
- Riesgo elevado de alucinación y de generar texto incoherente fuera del dominio de cuentos infantiles.
- Licencia no especificada: no se puede asumir permiso para uso comercial sin consultar al autor.
- No hay benchmarks publicados ni pérdidas finales cuantificadas, lo que impide evaluar su rendimiento de forma objetiva.
- El autor advierte que no está afiliado ni respaldado por Alibaba Cloud ni por el equipo de Qwen; no debe citarse como un modelo Qwen.
- Para producción se recomienda usar modelos oficiales de escala adecuada; este checkpoint es únicamente educativo.

## Enlaces

- Hugging Face: https://huggingface.co/SA0901/tiny-qwen-moe-tinystories
- Repositorio GitHub con `inference.py`: https://github.com/SitanshuA091/tiny-qwen/blob/master/inference.py
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Organización Qwen en Hugging Face (inspiración arquitectónica y tokenizador): https://huggingface.co/Qwen
