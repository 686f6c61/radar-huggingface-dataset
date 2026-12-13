# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario independiente reaperdoesntknow y publicado en Hugging Face bajo licencia CC. Su particularidad no es el tamaño, sino la arquitectura: abandona la atención por producto escalar estándar (Q·Kᵀ) en favor de una "Mixture-of-Attentions" (MoA) basada en distancia de Mahalanobis aprendida, con regularización explícita de la desigualdad triangular durante el entrenamiento. La propuesta es experimental: explorar si una geometría métrica estricta en el espacio de atención aporta ventajas de estabilidad y enrutamiento.

El modelo se entrenó mediante SFT (TRL) sobre una mezcla de tres datasets: razonamiento multi-paso (Opus-4.6-Reasoning-3000x-filtered), matemáticas (UltraData-Math) e instrucciones generales (alpaca-cleaned). La escala de entrenamiento es muy reducida: 262.144 tokens vistos, 512 pasos, 8 épocas y longitud de secuencia máxima de 1.024 tokens, en fp32 sobre una H100. Es, por tanto, un prototipo de investigación más que un modelo de producción.

Su relevancia actual es conceptual: documenta una alternativa arquitectónica completa (atención métrica, RoPE con perturbaciones de fase aprendidas, FFN de tres ramas enrutadas y cabeza LM con mezcla propia) en un paquete pequeño y reproducible. No compite en capacidad con modelos de su misma escala entrenados de forma convencional, pero sí ofrece un caso de estudio verificable sobre atención geométrica y enrutamiento disperso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): atención métrica de Mahalanobis, 4 rutas enrutadas top-2, BlackHoleRoPE, HyperFFN de 3 ramas |
| Parametros totales | 69.130.608 (69,1M) |
| Parametros activos | no disponible (el enrutamiento top-2 es por token y por bloque, no un MoE de expertos con recuento publicado) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | cc |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El bloque MoA combina cuatro rutas paralelas por token: convolución depthwise local, atención métrica multi-cabeza completa (64 cabezas, espacio de cabeza de 8 dimensiones con escala diagonal propia, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con compuertas y atención métrica multi-query (64 queries). Un router aprendido selecciona las 2 rutas mejores por posición de token, y compuertas de características escalan cada salida antes de la mezcla. La puntuación de atención es la distancia de Mahalanobis negativa al cuadrado, y la desigualdad triangular se impone mediante un regularizador sobre tripletas aleatorias (λ=0,01, 64 muestras por lote). BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones Q/K unitarias y una compuerta de energía acotada en [0,5, 2,0] sobre las amplitudes de V. HyperFFN es de tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella de bajo rango con compuertas), también con selección top-2. La cabeza LM ejecuta su propia mezcla (32 cabezas, head_dim=16) antes de proyectar a 48.000 logits con pesos atados al embedding.

El presupuesto de parámetros se reparte así: embedding de tokens atado 24,6M (35,5%), 4 bloques MoA 28,9M (41,8%), HyperFFN compartida 4,2M (6,1%), cabeza LM MoA 10,8M (15,6%) y RoPE más normalizaciones 0,6M (0,9%). El entrenamiento usó AdamW con tasa 3e-4 decaída en coseno, batch de 4, 512 pasos, 8 épocas, fp32 y 262.144 tokens vistos. No se documenta RLHF ni DPO; el pipeline es SFT con TRL. La pérdida media bajó de 2,887 a 1,014 entre la época 1 y la 8, con precisión de token del 59,2% al 80,8% y desviación típica reducida de 0,291 a 0,142, lo que el autor interpreta como estabilización del enrutamiento.

## Capacidades

- Generación de texto causal en inglés con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso y resolución de problemas matemáticos, por el dataset de entrenamiento (Opus-4.6-Reasoning y UltraData-Math).
- Seguimiento de instrucciones generales, por alpaca-cleaned.
- Enrutamiento disperso por token en atención y FFN (top-2 de 4 rutas), con poda por bola en la atención métrica.
- Capacidad multilingüe: no disponible; solo se declara inglés.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Modo de razonamiento explícito (thinking mode): no disponible en la información.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigación sobre atención geométrica: reproducir y analizar el efecto de la regularización de la desigualdad triangular comparando curvas de pérdida y estabilidad del enrutamiento frente a un transformer de tamaño equivalente.
- Estudio de enrutamiento disperso: instrumentar el router top-2 para medir qué rutas dominan por tipo de token (código, matemáticas, texto libre) y validar si la especialización emerge con solo 262.144 tokens.
- Prototipado de arquitecturas en hardware modesto: con 69M de parámetros y 0,6 GB de pesos en fp32, cabe en cualquier GPU consumer para experimentos de ablación sin coste de infraestructura.
- Generación de texto corto de dominio acotado: plantillas, continuaciones y respuestas breves en inglés donde la ventana de 1.024 tokens sea suficiente.
- Base para fine-tuning de tareas específicas: al ser pequeño y con licencia CC, sirve como punto de partida para SFT sobre datasets propios y comparar la convergencia del esquema MoA frente a un transformer estándar.
- Docencia y divulgación: ejemplo ejecutable de atención métrica, RoPE con fase aprendida y FFN multi-rama en un solo repositorio, útil para cursos de arquitecturas de modelos de lenguaje.
- Pruebas de estrés de la cabeza LM con mezcla: evaluar si la proyección con atención propia aporta ganancias medibles en perplejidad frente a una proyección lineal con pesos atados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Solo se documentan métricas de entrenamiento:

| Epoca | Perdida media | Perdida minima | Desviacion tipica | Precision de token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2% |
| 2 | 2,324 | 1,651 | 0,259 | 63,4% |
| 3 | 1,931 | 1,232 | 0,211 | 68,4% |
| 4 | 1,616 | 1,012 | 0,201 | 74,4% |
| 5 | 1,432 | 0,954 | 0,169 | 77,0% |
| 6 | 1,211 | 0,677 | 0,180 | 79,0% |
| 7 | 1,075 | 0,599 | 0,151 | 80,1% |
| 8 | 1,014 | 0,718 | 0,142 | 80,8% |

Mejor paso individual: paso 393, con pérdida 0,599 y precisión de token 88,4%. Estas cifras son de ajuste sobre el propio conjunto de entrenamiento y no equivalen a rendimiento en evaluación externa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (69,1M de parámetros × 4 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una NVIDIA H100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1M | 1.024 | MoA con atención métrica | CC | Hugging Face |
| GPT-2 small | 124M | 1.024 | Transformer estándar | MIT | Hugging Face |
| Pythia-70M | 70M | 2.048 | Transformer estándar | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Transformer estándar | Apache 2.0 | Hugging Face |

La comparación es estructural, no de rendimiento: no existen resultados de benchmarks de DiscoverLM-70M frente a estos modelos en la información disponible. La diferencia relevante es arquitectónica (atención métrica, enrutamiento top-2, RoPE con fase aprendida) y de escala de entrenamiento, muy inferior en DiscoverLM (262.144 tokens frente a los cientos de miles de millones de los modelos citados).

## Limitaciones y advertencias

- Entrenamiento mínimo: 262.144 tokens y 512 pasos implican un conocimiento del mundo muy limitado y alta propensión a la alucinación fuera de los dominios de entrenamiento.
- Ventana de contexto de 1.024 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o bases de código.
- Solo inglés declarado; el tokenizador es personalizado y no se documenta cobertura multilingüe.
- Métricas publicadas únicamente de entrenamiento: no hay evaluación en conjuntos held-out, por lo que el rendimiento real en tareas externas es desconocido.
- Licencia "cc" sin versión especificada en la información disponible: conviene verificar los términos exactos antes de uso comercial, ya que la ambigüedad entre CC BY, CC BY-SA y CC BY-NC cambia radicalmente las obligaciones.
- Arquitectura no estándar: la atención métrica, el enrutamiento top-2 y la cabeza LM con mezcla requieren código personalizado; la integración con herramientas de inferencia optimizadas (vLLM, TGI) no está garantizada y puede no funcionar sin adaptaciones.
- Sin pesos cuantizados publicados: el despliegue en CPU o en GPUs muy limitadas exige convertir los safetensors fp32.
- Sesgos: no documentados por el autor; al derivarse de alpaca-cleaned y datasets sintéticos de razonamiento, es probable que herede sesgos de esas fuentes, pero no hay análisis publicado.
- Riesgo de sobreajuste: 8 épocas sobre 262.144 tokens con pérdida de entrenamiento de 1,014 sugieren memorización parcial del conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matemáticas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
