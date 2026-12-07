# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario independiente reaperdoesntknow, publicado en Hugging Face bajo licencia CC. Su particularidad es que sustituye la atención estándar por producto escalar (Q·Kᵀ) por una arquitectura denominada Mixture-of-Attentions (MoA), basada en atención métrica por distancia de Mahalanobis que respeta la desigualdad triangular mediante un regularizador aplicado durante el entrenamiento. El modelo se presenta como una exploración de investigación sobre geometría métrica en mecanismos de atención más que como un modelo de producción.

La arquitectura combina cuatro rutas de atención paralelas por token (convolución local, atención métrica completa, mezcla de canales y atención métrica multi-query) con un router aprendido que selecciona las dos mejores rutas por posición. Incorpora además codificación posicional BlackHoleRoPE, un FFN de tres ramas (HyperFFN) y una cabeza de lenguaje que aplica su propia mezcla de atenciones antes de proyectar al vocabulario. El contexto máximo de entrenamiento es de 1.024 tokens y el vocabulario es de 48.000 entradas con tokenizador propio.

El entrenamiento es muy limitado: 512 pasos, 8 épocas y solo 262.144 tokens vistos, sobre tres datasets de instrucciones y razonamiento. Esto lo sitúa como un prototipo experimental de validación arquitectónica, no como un modelo con capacidades de propósito general. Es relevante ahora como referencia para quienes investigan alternativas geométricas a la atención transformer convencional, especialmente en el contexto de modelos pequeños entrenables con recursos modestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Attentions (MoA), transformer causal con atención métrica por distancia de Mahalanobis |
| Parámetros totales | 69.130.608 (69,1M) |
| Parámetros activos | No aplica (no es MoE de FFN; el enrutado top-2 es por rutas de atención, no por expertos) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC (Creative Commons, variante no especificada en la información disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El núcleo del modelo son cuatro bloques MoA apilados. Cada bloque contiene cuatro rutas paralelas: una convolución local depthwise, atención métrica completa con 64 cabezas, mezcla de canales con gating y atención métrica multi-query con 64 consultas. Un router aprendido selecciona top-2 rutas por posición de token, y compuertas de características escalan la salida de cada ruta antes de mezclarlas, con conexión residual y DropPath. La atención métrica calcula la afinidad como distancia de Mahalanobis diagonal negativa al cuadrado, con origen de bola aprendible y radio adaptativo que enmascara pares fuera de la bola antes del softmax. La desigualdad triangular se impone con un regularizador sobre tripletas aleatorias (λ=0,01, 64 muestras por lote). BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones Q/K unitarias y un gating de energía en V acotado a [0,5, 2,0].

El presupuesto de parámetros se reparte en 24,6M para el embedding de tokens (atado con la cabeza de salida), 28,9M para los cuatro bloques MoA, 4,2M para el HyperFFN compartido, 10,8M para la cabeza MoA del modelo de lenguaje y 0,6M para RoPE y normalizaciones. El entrenamiento usó AdamW con tasa de aprendizaje 3e-4 con decaimiento coseno, batch de 4, 512 pasos, 8 épocas y precisión fp32 sobre una NVIDIA H100. Los datos provienen de tres fuentes: Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), UltraData-Math (matemáticas) y alpaca-cleaned (seguimiento de instrucciones general). No se menciona RLHF ni DPO; el pipeline indicado es SFT con TRL.

## Capacidades

- Generación de texto causal en inglés, con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso básico, derivado del dataset de razonamiento usado en el entrenamiento.
- Resolución de problemas matemáticos elementales, por el corpus UltraData-Math.
- Seguimiento de instrucciones generales, por alpaca-cleaned.
- Enrutado adaptativo por token entre rutas de atención (top-2 de 4) y entre ramas del FFN (top-2 de 3).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible como capacidad verificada.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre atención métrica: el modelo sirve como banco de pruebas para estudiar si la desigualdad triangular regularizada mejora la estabilidad del enrutado; el descenso de la desviación típica de la pérdida (de 0,291 a 0,142) es un dato observable para este análisis.
- Experimentos académicos de arquitecturas alternativas: útil para comparar MoA frente a atención estándar en tareas controladas de modelado de lenguaje con presupuesto de cómputo reducido.
- Generación de texto de dominio restringido en inglés: puede emplearse para completar o reformular instrucciones sencillas dentro de los dominios de alpaca-cleaned, siempre con revisión humana.
- Prototipado de pipelines de entrenamiento SFT: su configuración con TRL, datasets públicos y 512 pasos lo hace adecuado como ejemplo reproducible de fine-tuning de bajo coste.
- Docencia y divulgación: permite ilustrar conceptos de atención métrica, RoPE aprendido y enrutado disperso en cursos de arquitecturas de modelos de lenguaje.
- Pruebas de integración con transformers: al ser compatible con la librería y con endpoints, sirve para validar flujos de despliegue antes de migrar a modelos mayores.
- Evaluación de robustez geométrica: útil para medir alucinación y coherencia en modelos pequeños con estructuras de atención no convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las métricas de entrenamiento:

| Época | Pérdida media | Pérdida mínima | Desviación típica | Precisión de token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2% |
| 2 | 2,324 | 1,651 | 0,259 | 63,4% |
| 3 | 1,931 | 1,232 | 0,211 | 68,4% |
| 4 | 1,616 | 1,012 | 0,201 | 74,4% |
| 5 | 1,432 | 0,954 | 0,169 | 77,0% |
| 6 | 1,211 | 0,677 | 0,180 | 79,0% |
| 7 | 1,075 | 0,599 | 0,151 | 80,1% |
| 8 | 1,014 | 0,718 | 0,142 | 80,8% |

El mejor paso individual fue el 393, con pérdida 0,599 y precisión de token del 88,4%. Estas cifras corresponden al conjunto de entrenamiento y no equivalen a rendimiento en evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,28 GB solo para pesos (69,1M × 4 bytes), más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- En fp16/bf16: unos 0,14 GB de pesos; en cuantización de 8 bits, alrededor de 0,07 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también CPU para inferencia en lote pequeño.
- Cabe holgadamente en GPU consumer y en entornos Colab gratuitos.
- Opciones de despliegue: transformers (librería nativa), endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DiscoverLM-70M | 69,1M | 1.024 | CC | Atención métrica MoA, prototipo de investigación |
| GPT-2 small | 124M | 1.024 | MIT | Transformer estándar, referencia histórica |
| Pythia-70M | 70M | 2.048 | Apache 2.0 | Transformer estándar, entrenado con corpus público amplio |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | Transformer estándar, mayor escala y contexto |

La comparación con estos modelos es aproximada: DiscoverLM-70M se distingue por su arquitectura experimental y por un entrenamiento muy reducido (262.144 tokens frente a miles de millones en los modelos citados), por lo que su rendimiento en tareas reales no es directamente comparable. No se dispone de benchmarks comunes para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenamiento extremadamente limitado: 262.144 tokens y 512 pasos; el modelo no ha visto suficiente corpus para adquirir conocimiento factual fiable.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, especialmente fuera de los dominios de entrenamiento.
- Contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte multilingüe.
- Licencia CC sin variante especificada en la información disponible: conviene verificar las condiciones exactas antes de uso comercial.
- Sin datos de evaluación en benchmarks estándar; las métricas publicadas son de entrenamiento y no permiten estimar calidad real.
- Modelo de investigación con 1 like y autor independiente: no hay garantías de mantenimiento, soporte ni actualizaciones.
- La arquitectura MoA y BlackHoleRoPE no están validadas de forma independiente; su comportamiento fuera de las condiciones de entrenamiento es incierto.
- No se confirma soporte de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
