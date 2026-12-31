# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su principal singularidad es la arquitectura Mixture-of-Attentions (MoA), que sustituye la puntuación de atención clásica por producto escalar (Q·Kᵀ) por una distancia de Mahalanobis negativa, con un regularizador que impone la desigualdad triangular durante el entrenamiento. El objetivo declarado es que los pesos de atención reflejen proximidad geométrica real en un espacio métrico, algo que el producto escalar no garantiza.

El modelo combina cuatro rutas de atención en paralelo (convolución local, atención métrica global de 64 cabezas, mezcla de canales con compuertas y atención métrica multi-query) seleccionadas por un router top-2 por token, junto con un FFN de tres ramas (HyperFFN) y una cabeza de lenguaje que también aplica una mezcla de atenciones antes de proyectar al vocabulario. Se entrenó con SFT sobre tres datasets públicos (razonamiento, matemáticas e instrucciones generales) durante 512 pasos y 262.144 tokens vistos.

Es relevante como experimento de investigación sobre geometría en mecanismos de atención, con una implementación poco convencional (BlackHoleRoPE, poda por bola métrica, routing disperso) y un presupuesto de parámetros muy reducido. No obstante, su escala de entrenamiento es mínima y no hay benchmarks publicados que permitan evaluar su calidad frente a modelos de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA), 4 bloques MoA, HyperFFN de 3 ramas, BlackHoleRoPE |
| Parametros totales | 69.130.608 (69,1M) |
| Parametros activos | No es MoE; routing top-2 de rutas de atención y FFN por token, no de expertos |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc |
| Formato de pesos | safetensors (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque contiene cuatro rutas paralelas: convolución local depthwise, atención métrica global con 64 cabezas (cada una con espacio de 8 dimensiones, escalado diagonal aprendido, origen de bola aprendido y radio adaptativo para poda dispersa), mezcla de canales con compuertas y atención métrica multi-query con 64 consultas. Un router aprendido selecciona las dos rutas top por posición de token, y unas compuertas de características escalan la salida de cada ruta antes de mezclarlas. La atención métrica puntúa mediante distancia de Mahalanobis negativa y aplica un regularizador de desigualdad triangular (λ=0,01, 64 muestras por lote) sobre tripletas aleatorias; los pares fuera de la bola se enmascaran antes del softmax. BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones unitarias en Q/K y compuertas de energía acotadas en [0,5, 2,0] para V.

El FFN (HyperFFN) tiene tres ramas —SwiGLU, convolución causal depthwise separable y cuello de botella low-rank con compuertas— también con selección top-2 por token. La cabeza de lenguaje ejecuta su propia mezcla de atenciones (32 cabezas, head_dim=16) y una transformación SwiGLU antes de proyectar a los 48.000 tokens del vocabulario, con pesos atados al embedding de entrada. El reparto de parámetros es: embedding 24,6M (35,5%), bloques MoA 28,9M (41,8%), HyperFFN 4,2M (6,1%), cabeza LM 10,8M (15,6%) y RoPE más normas 0,6M (0,9%).

El entrenamiento fue SFT con AdamW, learning rate 3e-4 con decaimiento coseno hasta 0, batch size 4, longitud máxima 1.024, 512 pasos, 8 épocas, 262.144 tokens vistos, precisión fp32 y hardware NVIDIA H100 (Colab). Los datos provienen de nohurry/Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), openbmb/UltraData-Math (matemáticas) y yahma/alpaca-cleaned (seguimiento de instrucciones). La pérdida media bajó de 2,887 en la época 1 a 1,014 en la época 8, con precisión de token del 59,2% al 80,8%; el mejor paso individual (393) alcanzó pérdida 0,599 y precisión de token 88,4%. La desviación estándar de la pérdida se redujo de 0,291 a 0,142. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso y resolución de problemas matemáticos, según los datasets de SFT empleados.
- Seguimiento de instrucciones generales (alpaca-cleaned).
- Atención dispersa mediante poda por bola métrica y routing top-2 de rutas por token.
- Codificación posicional con fase aprendida (BlackHoleRoPE) y control de energía en V.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso autónomo más allá del entrenamiento SFT.
- No se documenta capacidad multimodal (visión, audio) ni modo de pensamiento explícito.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación sobre geometría en atención: el modelo sirve como banco de pruebas para estudiar si la distancia de Mahalanobis con regularización triangular produce representaciones más interpretables que el producto escalar, gracias a que cada cabeza expone origen de bola, radio y escalado diagonal.
- Experimentos de routing disperso: el router top-2 sobre cuatro rutas de atención y tres ramas de FFN permite analizar qué rutas se activan por tipo de token y cómo evolucionan durante el entrenamiento (la reducción de σ de la pérdida sugiere convergencia del routing).
- Prototipado educativo de arquitecturas alternativas: con 69M de parámetros y 0,6 GB de repo, es viable cargarlo en una GPU de consumo para demostrar mecanismos de atención no estándar en cursos o talleres.
- Generación de texto en inglés de dominio acotado: para tareas de continuación o respuesta breve en inglés donde se acepte la calidad limitada de un modelo entrenado con solo 262.144 tokens.
- Evaluación de codificación posicional: BlackHoleRoPE con perturbaciones de fase aprendidas y compuertas de energía en V permite comparar frente a RoPE estándar en tareas de longitud corta (hasta 1.024 tokens).
- Base para fine-tuning ligero: al ser un modelo pequeño con licencia cc y pesos safetensors compatibles con transformers, puede ajustarse en tareas específicas en inglés con recursos modestos, siempre que se asuma su baja capacidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento:

| Epoca | Perdida media | Perdida minima | Sigma | Precision de token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2% |
| 2 | 2,324 | 1,651 | 0,259 | 63,4% |
| 3 | 1,931 | 1,232 | 0,211 | 68,4% |
| 4 | 1,616 | 1,012 | 0,201 | 74,4% |
| 5 | 1,432 | 0,954 | 0,169 | 77,0% |
| 6 | 1,211 | 0,677 | 0,180 | 79,0% |
| 7 | 1,075 | 0,599 | 0,151 | 80,1% |
| 8 | 1,014 | 0,718 | 0,142 | 80,8% |

Mejor paso individual: paso 393, pérdida 0,599, precisión de token 88,4%. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,28 GB solo de pesos (69,1M × 4 bytes), más activaciones y caché KV para contexto de 1.024 tokens; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16: unos 0,14 GB de pesos; en cuantización de 8 bits, unos 0,07 GB (estimación teórica, no documentada por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es más que suficiente; el autor entrenó en NVIDIA H100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo y en CPU; el límite práctico es el contexto de 1.024 tokens, no la memoria.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la arquitectura MoA personalizada probablemente requiera código de modelado propio y no sea compatible con motores genéricos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1M | 1.024 | MoA + HyperFFN + BlackHoleRoPE | cc | No |
| GPT-2 small | 124M | 1.024 | Transformer estándar | MIT | Parciales (históricos) |
| GPT-2 70M (variante comunitaria) | ~70M | 1.024 | Transformer estándar | MIT | No |
| TinyLlama-1.1B | 1,1B | 2.048 | Transformer con RoPE | Apache 2.0 | Sí (MMLU, etc.) |

La comparación es aproximada: DiscoverLM-70M es un experimento de arquitectura sin evaluación de calidad publicada, mientras que GPT-2 small y TinyLlama cuentan con ecosistema y métricas conocidas. No hay datos de rendimiento de DiscoverLM-70M que permitan afirmar superioridad o inferioridad frente a estas alternativas.

## Limitaciones y advertencias

- Entrenamiento muy corto: 262.144 tokens vistos y 512 pasos, insuficiente para una competencia lingüística sólida; la precisión de token del 80,8% en entrenamiento no implica buen rendimiento en generación abierta.
- Riesgo alto de alucinación y de texto incoherente fuera de los dominios de los datasets de SFT.
- Solo inglés; no hay soporte multilingüe declarado.
- Contexto limitado a 1.024 tokens; no hay evidencia de extrapolación posicional.
- Licencia "cc" sin versión especificada en los metadatos: conviene verificar los términos exactos antes de uso comercial.
- Arquitectura personalizada (MoA, HyperFFN, BlackHoleRoPE) que probablemente no es compatible con motores de inferencia estándar como vLLM o llama.cpp; requiere el código de modelado del autor.
- Sin benchmarks públicos ni evaluación independiente; no se recomienda para producción.
- Sesgos desconocidos: no se documenta análisis de sesgos ni de seguridad.
- El regularizador de desigualdad triangular y el routing top-2 añaden hiperparámetros sensibles que no se han ablacionado públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matemáticas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
