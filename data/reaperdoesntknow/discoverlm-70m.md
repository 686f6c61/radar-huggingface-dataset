# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario independiente reaperdoesntknow bajo el paraguas del proyecto ConvergentIntel. Su propuesta central es sustituir la atención por producto escalar (Q·Kᵀ) por una atención métrica basada en distancia de Mahalanobis diagonal negativa al cuadrado, con un regularizador que impone la desigualdad triangular sobre tripletas muestreadas durante el entrenamiento. La arquitectura, denominada Mixture-of-Attentions (MoA), combina cuatro rutas paralelas por bloque (convolución local, atención métrica global, mezcla de canales y atención métrica multi-query) con enrutamiento top-2 por token.

El modelo se ha entrenado mediante SFT con TRL sobre una mezcla de tres datasets (razonamiento multi-paso, matemáticas e instrucciones generales), con una ventana de contexto de 1.024 tokens y un vocabulario propio de 48.000 entradas. El presupuesto de tokens visto es muy reducido (262.144 tokens en 512 pasos), lo que lo sitúa como una prueba de concepto arquitectónica más que como un modelo de producción.

Su relevancia es fundamentalmente experimental: demuestra que es posible entrenar atención geométricamente consistente a escala pequeña y publica el diseño completo (BlackHoleRoPE, HyperFFN, MoA LM head) junto con los pesos en safetensors. No obstante, sus capacidades lingüísticas están severamente limitadas por el tamaño y el volumen de entrenamiento, y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): 4 bloques MoA, atención métrica Mahalanobis, BlackHoleRoPE, HyperFFN de 3 ramas, MoA LM head |
| Parámetros totales | 69.130.608 (69,1M) |
| Parámetros activos | No es MoE denso; el enrutamiento top-2 de rutas de atención y FFN no reduce el cómputo de forma equivalente a un MoE (no disponible el desglose de FLOPs activos) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | No disponible (solo se publican pesos en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC (Creative Commons, variante no especificada en la información disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada bloque MoA contiene cuatro rutas paralelas: una convolución depthwise local, atención métrica multi-cabeza completa (64 cabezas, espacio de cabeza de 8 dimensiones con escala diagonal propia, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con gating y atención métrica multi-query (64 queries). Un router aprendido selecciona las dos rutas principales por posición de token y unas compuertas de características escalan la salida de cada ruta antes de mezclarlas. La puntuación de atención usa distancia de Mahalanobis diagonal negativa al cuadrado, con enmascaramiento de pares fuera de la bola antes del softmax, y se regulariza la desigualdad triangular con λ=0,01 sobre 64 tripletas por lote.

BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones Q/K unitarias y aplicando una compuerta de energía acotada en [0,5; 2,0] sobre las amplitudes de V. HyperFFN combina SwiGLU, convolución causal depthwise separable y un cuello de botella de bajo rango con gating, también enrutado top-2 por token. La cabeza LM ejecuta su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar a logits con pesos atados al embedding de entrada.

El entrenamiento se realizó con SFT (TRL) sobre Opus-4.6-Reasoning-3000x-filtered, UltraData-Math y alpaca-cleaned: AdamW, learning rate 3e-4 con decaimiento coseno, batch size 4, 512 pasos, 8 épocas, 262.144 tokens vistos, precisión fp32 y una NVIDIA H100. No se documenta RLHF ni DPO. El desglose de parámetros es: embedding atado 24,6M (35,5%), bloques MoA 28,9M (41,8%), HyperFFN compartido 4,2M (6,1%), cabeza LM 10,8M (15,6%) y RoPE/normas 0,6M (0,9%).

## Capacidades

- Generación de texto causal en inglés con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso básico, orientado por el dataset Opus-4.6-Reasoning-3000x-filtered.
- Resolución de problemas matemáticos elementales, por el dataset UltraData-Math.
- Seguimiento de instrucciones generales, por alpaca-cleaned.
- Atención con poda geométrica por bola y enrutamiento disperso top-2 por token (característica arquitectónica, no una capacidad de usuario).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso autónomo más allá del entrenamiento SFT.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta visión, audio, modo thinking ni etiquetas think.

## Casos de uso

- Investigación sobre atención geométrica: reproducir y analizar el comportamiento de la atención métrica Mahalanobis y el regularizador de desigualdad triangular en un modelo pequeño y entrenable en una sola GPU; es el uso principal para el que el modelo está diseñado.
- Experimentos de ablación arquitectónica: comparar MoA frente a atención estándar en tareas controladas de modelado de lenguaje, dado que el código y los pesos están publicados y el entrenamiento es reproducible en pocas horas.
- Docencia y divulgación: ilustrar cómo se implementa una atención basada en distancias, enrutamiento top-2 y cabezas LM con mezcla de atenciones en un modelo de menos de 70M de parámetros.
- Generación de texto corto en inglés con fines de demostración: completar prompts simples o generar respuestas breves en prototipos, asumiendo baja calidad frente a modelos de mayor escala.
- Pruebas de infraestructura de inferencia: validar pipelines de transformers, despliegue en CPU/GPU pequeña y cuantización experimental gracias a su reducido tamaño (0,6 GB de repo).
- Filtrado o clasificación ligera de texto en inglés: usar la perplejidad o los logits del modelo como señal auxiliar en tareas de detección de anomalías textuales, siempre con validación empírica previa.
- Base para fine-tuning específico de dominio en inglés: al ser pequeño y con licencia CC, puede adaptarse a tareas acotadas con datasets modestos, aunque el contexto de 1.024 tokens limita los documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de entrenamiento:

| Época | Pérdida media | Pérdida mínima | Desviación típica | Precisión por token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2% |
| 2 | 2,324 | 1,651 | 0,259 | 63,4% |
| 3 | 1,931 | 1,232 | 0,211 | 68,4% |
| 4 | 1,616 | 1,012 | 0,201 | 74,4% |
| 5 | 1,432 | 0,954 | 0,169 | 77,0% |
| 6 | 1,211 | 0,677 | 0,180 | 79,0% |
| 7 | 1,075 | 0,599 | 0,151 | 80,1% |
| 8 | 1,014 | 0,718 | 0,142 | 80,8% |

Mejor paso individual: paso 393, pérdida 0,599 y precisión por token 88,4%. La desviación típica de la pérdida se redujo a la mitad (0,291 → 0,142), lo que el autor interpreta como estabilización del enrutamiento de la mezcla de atenciones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,28 GB solo para pesos (69,1M × 4 bytes), más activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16: unos 0,14 GB de pesos; la cuantización a 8 bits o 4 bits reduciría aún más el requisito, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU con suficiente memoria; una H100 es innecesaria para inferencia.
- Cabe en GPU consumer y en CPU: el modelo es ejecutable en llama.cpp/Ollama solo si se genera una conversión GGUF, que no está disponible en el repositorio; con transformers funciona directamente en CPU.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; vLLM y TGI no están documentados para esta arquitectura personalizada y probablemente requieran adaptación.
- Latencia y throughput: no disponibles. Con 69M de parámetros y contexto de 1.024 tokens, la latencia esperada es de milisegundos por generación en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1M | 1.024 | CC | Hugging Face (safetensors) | Arquitectura MoA experimental; solo inglés; entrenamiento muy limitado (262K tokens) |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face, ampliamente soportado | Transformer estándar; referencia habitual para modelos pequeños en inglés |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama | Mayor escala y ecosistema maduro; requiere más VRAM |
| Pythia-70M | 70M | 2.048 | Apache 2.0 | Hugging Face, suites de evaluación publicadas | Mismo orden de magnitud; benchmarks estándar disponibles |

No se dispone de comparaciones de rendimiento directas entre DiscoverLM-70M y estos modelos, ya que no se han publicado evaluaciones en benchmarks estándar.

## Limitaciones y advertencias

- Entrenamiento extremadamente limitado: 262.144 tokens vistos y 512 pasos; la calidad lingüística y la factualidad serán muy inferiores a las de modelos de tamaño similar con entrenamiento completo.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, derivado del escaso volumen de datos y de la ventana de 1.024 tokens.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto corto (1.024 tokens), insuficiente para documentos largos, conversaciones multi-turno extensas o bases de código.
- Licencia CC sin variante especificada en la información disponible: es imprescindible verificar en el repositorio si permite uso comercial antes de cualquier despliegue productivo.
- Arquitectura no estándar: la atención métrica, BlackHoleRoPE y el enrutamiento top-2 pueden no ser compatibles con kernels optimizados (FlashAttention, vLLM) sin trabajo de adaptación.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos, toxicidad o seguridad; los datasets de instrucciones (alpaca-cleaned) y de razonamiento pueden introducir sesgos propios.
- Sin benchmarks estándar: no es posible comparar su rendimiento con alternativas de forma rigurosa.
- Proyecto individual con 1 like y sin validación externa: tratar como experimento de investigación, no como modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
