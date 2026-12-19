# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su propuesta principal es sustituir la atención estándar por producto escalar (Q·Kᵀ) por una arquitectura denominada Mixture-of-Attentions (MoA), basada en atención métrica por distancia de Mahalanobis negativa al cuadrado, con regularización explícita de la desigualdad triangular durante el entrenamiento.

El modelo se presenta como una prueba de concepto de investigación más que como un modelo de producción: se ha entrenado durante 512 pasos y 8 épocas sobre unos 262.144 tokens en fp32, con una longitud máxima de secuencia de 1.024 tokens. Incorpora componentes propietarios como BlackHoleRoPE (RoPE con perturbaciones de fase aprendidas), HyperFFN de tres ramas enrutadas y una cabeza de lenguaje que también aplica mezcla de atenciones antes de proyectar a logits.

Es relevante ahora porque explora una línea alternativa a la atención bilineal estándar, con garantías geométricas explícitas y enrutado disperso por token, en un momento en que la comunidad investiga variantes de atención más eficientes y estructuradas. Su tamaño reducido y su licencia CC lo hacen útil como banco de pruebas reproducible, no como sustituto de modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): 4 bloques MoA, HyperFFN de 3 ramas enrutadas, BlackHoleRoPE y MoA LM head |
| Parametros totales | 69.130.608 (69,1M) |
| Parametros activos | No es MoE de FFN; el enrutado top-2 de 4 rutas es por token dentro de cada bloque MoA y del HyperFFN |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se documenta entrenamiento en fp32; pesos en safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque combina cuatro rutas paralelas: convolución local depthwise, atención métrica global multi-cabeza (64 cabezas, espacio de cabeza de 8 dimensiones con escalado diagonal aprendido, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con compuertas y atención métrica multi-query (64 consultas). Un router aprendido selecciona las dos rutas top-2 por posición de token, y unas compuertas de características escalan la salida de cada ruta antes de mezclarlas. La atención se calcula como distancia de Mahalanobis negativa al cuadrado en lugar de producto escalar, con un regularizador de desigualdad triangular (λ=0,01, 64 muestras por lote) aplicado sobre tripletas aleatorias.

El bloque HyperFFN tiene tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella low-rank con compuertas), también con selección top-2 por token. La cabeza de lenguaje aplica su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar a logits mediante una transformación SwiGLU, con pesos atados a la embedding de entrada. BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones unitarias en Q/K y una compuerta de energía acotada en [0,5; 2,0] sobre las amplitudes de V.

El entrenamiento usó SFT con TRL sobre tres datasets: Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), UltraData-Math (problemas matemáticos) y alpaca-cleaned (seguimiento de instrucciones general). Hiperparámetros: AdamW, learning rate 3e-4 con decaimiento coseno hasta 0, batch size 4, 512 pasos, 8 épocas, 262.144 tokens vistos, precisión fp32 y hardware NVIDIA H100 (Colab). El reparto de parámetros es: embedding atada 24,6M (35,5%), bloques MoA 28,9M (41,8%), HyperFFN 4,2M (6,1%), MoA LM head 10,8M (15,6%) y RoPE más normalizaciones 0,6M (0,9%).

## Capacidades

- Generación de texto causal en inglés con vocabulario de 48.000 tokens y tokenizador propio.
- Razonamiento multi-paso y resolución de problemas matemáticos, según los datasets de entrenamiento (Opus-4.6-Reasoning y UltraData-Math).
- Seguimiento de instrucciones generales (alpaca-cleaned).
- Enrutado disperso por token (top-2 de 4 rutas) en atención y en el FFN, que reduce el cómputo efectivo por posición.
- Atención métrica con poda por bola y garantía regularizada de desigualdad triangular.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible como capacidad documentada más allá del entrenamiento en datos de razonamiento.
- Capacidades multilingües: solo inglés.
- Modo de pensamiento (etiquetas think): no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Investigación en mecanismos de atención alternativos: el modelo sirve como banco de pruebas para comparar atención métrica con garantía de desigualdad triangular frente a atención por producto escalar en tareas controladas de corta longitud.
- Experimentos de enrutado disperso: permite estudiar el comportamiento del router top-2 de 4 rutas y de las compuertas de características con un modelo pequeño y entrenable en una sola GPU.
- Evaluación de codificación posicional: BlackHoleRoPE con perturbaciones de fase aprendidas y compuerta de energía acotada en V se puede analizar de forma aislada en tareas de modelado de lenguaje de hasta 1.024 tokens.
- Prototipado académico de SFT: con 512 pasos y 262.144 tokens, el pipeline completo (TRL, safetensors, transformers) es reproducible en un entorno tipo Colab con H100 para validar recetas de ajuste supervisado.
- Generación de texto breve en inglés en entornos con restricciones de memoria: 69,1M de parámetros y un repo de 0,6 GB permiten cargarlo en GPU de consumo para demos de inferencia.
- Estudio de estabilidad del entrenamiento: la varianza de la pérdida se reduce a la mitad (σ de 0,291 a 0,142) entre la época 1 y la 8, lo que lo hace útil para analizar la convergencia del enrutado.
- Análisis de la cabeza de lenguaje con mezcla de atenciones: la MoA LM head (32 cabezas, head_dim=16) con pesos atados es un componente aislable para estudiar proyecciones de vocabulario no lineales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las métricas de entrenamiento por época:

| Epoca | Avg Loss | Min Loss | σ | Token Accuracy |
|---|---|---|---|---|
| 1 | 2.887 | 2.285 | 0.291 | 59,2% |
| 2 | 2.324 | 1.651 | 0.259 | 63,4% |
| 3 | 1.931 | 1.232 | 0.211 | 68,4% |
| 4 | 1.616 | 1.012 | 0.201 | 74,4% |
| 5 | 1.432 | 0.954 | 0.169 | 77,0% |
| 6 | 1.211 | 0.677 | 0.180 | 79,0% |
| 7 | 1.075 | 0.599 | 0.151 | 80,1% |
| 8 | 1.014 | 0.718 | 0.142 | 80,8% |

Mejor paso individual: paso 393, pérdida 0,599 y precisión de token del 88,4%.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 69,1M de parámetros; en fp32 ocupa aproximadamente 0,28 GB de pesos, en fp16/bf16 unos 0,14 GB y en cuantización de 8 bits o 4 bits menos de 0,1 GB. Con caché KV y overhead de activaciones, cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entrenó en NVIDIA H100 (Colab), pero la inferencia es viable en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo actuales, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería declarada en la model card); vLLM, llama.cpp, Ollama y TGI no están documentados como soportados, y la arquitectura MoA personalizada probablemente requiera código de modelo propio antes de funcionar en esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1M | 1.024 tokens | MoA (atención métrica) + HyperFFN | cc | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | Transformer estándar | MIT | Hugging Face |
| SmolLM2-135M | 135M | 2.048 tokens | Transformer estándar | Apache 2.0 | Hugging Face |
| Pythia-70M | 70M | 2.048 tokens | Transformer estándar | Apache 2.0 | Hugging Face |

La comparativa de rendimiento con estos modelos no está disponible porque DiscoverLM-70M no publica resultados de benchmarks estandar. Frente a Pythia-70M, de tamaño casi idéntico, DiscoverLM-70M destaca por su arquitectura experimental y su contexto más corto (1.024 frente a 2.048 tokens).

## Limitaciones y advertencias

- Entrenamiento muy limitado: 262.144 tokens vistos y 512 pasos, lo que implica un riesgo alto de alucinación y una calidad de generación muy inferior a la de modelos con presupuestos de entrenamiento estándar.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto de 1.024 tokens: insuficiente para conversaciones largas, documentos extensos o razonamiento multi-paso profundo.
- Arquitectura no estándar: los componentes MoA, BlackHoleRoPE, HyperFFN y MoA LM head requieren código de modelo personalizado; no se garantiza compatibilidad con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Licencia CC sin especificar variante: la model card indica únicamente "cc", sin aclarar si es CC-BY, CC-BY-NC o similar; conviene verificar las restricciones de uso comercial antes de desplegarlo en producción.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en tareas estándar que permita compararlo con alternativas.
- Sesgos conocidos: no disponibles, pero los datasets de entrenamiento (razonamiento, matemáticas e instrucciones generales en inglés) condicionan el dominio y pueden introducir sesgos propios de esas fuentes.
- Modelo de investigación: no se recomienda su uso en producción sin una evaluación propia y sin confirmar la licencia y el soporte de la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
