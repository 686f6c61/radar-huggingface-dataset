# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parámetros desarrollado por el usuario independiente reaperdoesntknow bajo el paraguas del proyecto "convergentintel". Se presenta como una implementación de la arquitectura Mixture-of-Attentions (MoA), que sustituye el producto escalar Q·Kᵀ del transformer estándar por una distancia de Mahalanobis negativa al cuadrado bajo una métrica diagonal aprendida, con un regularizador que impone la desigualdad triangular sobre tripletas aleatorias durante el entrenamiento.

El modelo resuelve, según su autor, la falta de significado geométrico de la atención por producto escalar: en lugar de una forma bilineal sin propiedades métricas, cada cabeza opera en un espacio métrico propiamente dicho. Combina cuatro rutas de atención paralelas (convolución local, atención métrica global, mezcla de canales y atención métrica multi-query) con un enrutador top-2 por token, además de una FFN de tres ramas y una cabeza de lenguaje que también ejecuta su propia mezcla de atenciones.

Con 70,6 millones de parámetros reales según safetensors y un repositorio de 0,3 GB, es un modelo de escala muy reducida, orientado a experimentación arquitectónica más que a producción. Su relevancia actual radica en explorar alternativas geométricas a la atención estándar en un momento en que la investigación sobre mecanismos de atención eficientes y con sesgos inductivos fuertes está muy activa. El contexto máximo no está especificado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Attentions (MoA) con atención métrica de Mahalanobis, BlackHoleRoPE y HyperFFN; transformer causal con 4 bloques MoA |
| Parámetros totales | 70.569.408 (69,1M según desglose del autor) |
| Parámetros activos | No es MoE denso; enrutamiento top-2 por token en atención y FFN, pero el desglose de parámetros activos no está disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc (Creative Commons, variante no especificada) |
| Formato de pesos | safetensors |
| Vocabulario | 48.000 tokens con tokenizer propio |
| Cabezas de atención | 64 cabezas, dimensión de cabeza 8 (atención métrica global); 64 queries en MQA métrica; 32 cabezas en la MoA LM head con head_dim 16 |
| Capas | 4 bloques MoA |
| Descargas | 1.470 |
| Fecha de creación | 2026-03-09 |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA idénticos. Cada bloque contiene cuatro rutas paralelas: una convolución depthwise local, atención métrica multi-cabeza completa (64 cabezas de dimensión 8, cada una con su propia escala diagonal, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con gating y atención métrica multi-query. Un enrutador aprendido selecciona las dos rutas principales por posición de token y unas puertas de características escalan la salida de cada ruta antes de mezclarlas. La atención se calcula como distancia de Mahalanobis negativa al cuadrado, con enmascaramiento de pares fuera de la bola antes del softmax, y se regulariza la desigualdad triangular sobre tripletas aleatorias muestreadas durante el entrenamiento.

La codificación posicional BlackHoleRoPE aplica perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo las rotaciones Q/K unitarias y aplicando un gating de energía acotado en [0,5, 2,0] a las amplitudes de V. La HyperFFN tiene tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella de bajo rango con gating) enrutadas por token con selección top-2. La cabeza de lenguaje ejecuta su propia mezcla de atenciones de 32 cabezas antes de proyectar a logits mediante una transformación SwiGLU, con pesos atados al embedding de entrada.

El entrenamiento se realizó mediante SFT (supervised fine-tuning) con la librería TRL sobre tres datasets: nohurry/Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), openbmb/UltraData-Math (resolución de problemas matemáticos) y yahma/alpaca-cleaned (seguimiento de instrucciones general). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El desglose de parámetros indica que el embedding atado concentra el 35,5% del total (24,6M), los bloques MoA el 41,8% (28,9M), la HyperFFN compartida el 6,1% (4,2M), la MoA LM head el 15,6% (10,8M) y RoPE más normalizaciones el 0,9% (0,6M).

## Capacidades

- Generación de texto causal en inglés con tokenizer propio de 48.000 tokens.
- Razonamiento multi-paso, entrenado explícitamente sobre el dataset Opus-4.6-Reasoning-3000x-filtered.
- Resolución de problemas matemáticos, con UltraData-Math como corpus de entrenamiento.
- Seguimiento de instrucciones generales gracias a alpaca-cleaned.
- Generación estructurada mediante tokens especiales de chat: delimitadores de sistema, usuario y asistente, además de etiquetas think y marcadores de cadena de razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible más allá de las etiquetas de razonamiento.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: atención con garantía métrica (desigualdad triangular regularizada), poda por bola y enrutamiento top-2 por token; sin visión ni audio.

## Casos de uso

- Investigación en mecanismos de atención: el modelo sirve como banco de pruebas reproducible para comparar atención métrica frente a producto escalar en tareas controladas, dado su tamaño reducido y su implementación autocontenida en el módulo MoA.
- Experimentos de ablación geométrica: al imponer la desigualdad triangular mediante regularizador, permite medir el efecto de la estructura métrica sobre la calidad de la atención en dominios donde la noción de proximidad semántica es crítica.
- Generación de cadenas de razonamiento breve: los tokens de etiquetas think y los marcadores de razonamiento permiten prompts estructurados para estudiar cómo un modelo de 70M organiza pasos intermedios en tareas de lógica sencilla.
- Fine-tuning educativo y demostraciones: su tamaño de 0,3 GB permite ejecutarlo y ajustarlo en una sola GPU de consumo, lo que lo hace adecuado para cursos y talleres sobre arquitecturas alternativas de atención.
- Prototipado de tokenizers y formatos de chat: el tokenizer propio con tokens especiales de sistema, usuario, asistente y razonamiento sirve para validar pipelines de generación estructurada antes de escalar a modelos mayores.
- Evaluación de poda y enrutamiento disperso: el radio adaptativo de bola y la selección top-2 por token permiten estudiar el compromiso entre dispersión y calidad en un entorno de bajo coste computacional.
- Pruebas de integración con Transformers y TRL: al cargarse con AutoTokenizer y una clase MoAMetricLM propia, es útil para validar flujos de carga, generación y fine-tuning SFT en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 70,6M de parámetros ocupan aproximadamente 0,28 GB; en fp16 o bf16, unos 0,14 GB; en cuantización de 8 bits, alrededor de 0,07 GB. El repositorio completo pesa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; una RTX 4090, A100 o H100 queda muy sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 en adelante) e incluso en CPU para generación de baja latencia moderada.
- Opciones de despliegue: la model card solo documenta carga mediante transformers con AutoTokenizer y la clase MoAMetricLM del módulo MoA; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF hace improbable el despliegue directo en llama.cpp u Ollama sin conversión.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base | 70,6M | No disponible | cc | safetensors | Hugging Face, 1.470 descargas |
| GPT-2 small | 124M | 1.024 tokens | MIT | safetensors, GGUF | Hugging Face, ampliamente adoptado |
| Pythia-70M | 70M | 2.048 tokens | Apache 2.0 | safetensors | Hugging Face, EleutherAI |
| TinyLlama-1.1B | 1.100M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ecosistema amplio |

La comparación directa con GPT-2 small y Pythia-70M es la más pertinente por escala. Frente a ellos, DiscoverLM-70M-Base introduce una arquitectura de atención no estándar y un tokenizer propio, pero carece de benchmarks publicados, de contexto documentado y de cuantizaciones listas para usar, lo que limita su adopción frente a alternativas consolidadas. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre alpaca-cleaned y datasets de razonamiento y matemáticas, es probable que herede sesgos de esos corpus, pero no hay evaluación publicada.
- Riesgo de alucinación: alto en términos relativos por el tamaño reducido (70M) y la ausencia de benchmarks; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: solo inglés y longitud de contexto no especificada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: la licencia "cc" no especifica la variante (BY, BY-SA, BY-NC, etc.), por lo que el uso comercial no está claro y debe verificarse antes de cualquier despliegue en producción.
- Dependencia de código personalizado: la carga requiere el módulo MoA con las clases MoAMetricLM y MoAMetricConfig, que no forman parte de transformers estándar; esto complica la integración, el mantenimiento y la portabilidad.
- Ausencia de cuantizaciones: no hay pesos GGUF ni versiones cuantizadas publicadas, lo que limita el despliegue en entornos con llama.cpp u Ollama.
- Madurez: cero likes y 1.470 descargas, creado en marzo de 2026 y actualizado en diciembre de 2026, sin benchmarks ni evaluaciones independientes; no recomendable para producción sin validación propia.
- Tokenizer propio: al no ser compatible con tokenizers estándar, puede complicar la reutilización de pipelines existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset nohurry/Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
