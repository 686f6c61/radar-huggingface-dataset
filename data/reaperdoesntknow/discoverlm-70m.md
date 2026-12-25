# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo licencia cc. Su principal singularidad es la arquitectura Mixture-of-Attentions (MoA), que sustituye la puntuación de atención clásica por producto escalar (Q·Kᵀ) por una distancia negativa de Mahalanobis aprendida, con regularización explícita de la desigualdad triangular durante el entrenamiento. El modelo está entrenado en inglés y se distribuye en formato safetensors compatible con `transformers`.

El modelo integra cuatro bloques MoA con cuatro rutas paralelas por token (convolución local, atención métrica global, mezcla de canales con gates y atención métrica multi-query), enrutadas mediante top-2 por posición. La cabeza de lenguaje repite el esquema Mixture-of-Attentions y comparte pesos con el embedding de entrada. El contexto máximo de entrenamiento es de 1.024 tokens y el vocabulario es de 48.000 tokens con un tokenizador propio.

Su relevancia es fundamentalmente experimental: propone una alternativa geométricamente motivada a la atención estándar y documenta el proceso de ajuste supervisado (SFT) con TRL sobre tres datasets públicos de razonamiento, matemáticas e instrucciones generales. Con 1.817 descargas y 1 like en el Hub, es un modelo de investigación más que un candidato para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA) métrica, 4 bloques, HyperFFN y BlackHoleRoPE |
| Parametros totales | 69.130.608 (69,1 M) |
| Parametros activos | Top-2 de 4 rutas por token en bloques MoA y HyperFFN (valor exacto no disponible) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se publican pesos fp32) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada bloque MoA combina cuatro caminos paralelos: una convolución local depthwise, atención métrica global multi-cabeza (64 cabezas con espacio de cabeza de 8 dimensiones), mezcla de canales con gates y atención métrica multi-query (64 queries). Un enrutador aprendido selecciona las dos rutas más relevantes por posición de token y unas compuertas de características escalan la salida de cada ruta antes de mezclarlas, con conexión residual y DropPath. La atención métrica usa distancia de Mahalanobis diagonal aprendida, con origen de bola aprendible y radio adaptativo para poda espacial; los pares fuera de la bola se enmascaran antes del softmax. La regularización de la desigualdad triangular (λ=0,01, 64 muestras por lote) se aplica sobre ternas aleatorias.

El bloque HyperFFN es una mezcla de tres ramas (SwiGLU, convolución causal separable en profundidad y cuello de botella de bajo rango con gating) con selección dispersa top-2. BlackHoleRoPE añade perturbaciones de fase aprendidas a partir de una base de Fourier compacta, manteniendo rotaciones unitarias en Q/K y una compuerta de energía acotada en [0,5; 2,0] para las amplitudes de V. La cabeza de lenguaje ejecuta su propia mezcla de atenciones (32 cabezas, `head_dim`=16) antes de proyectar a logits mediante SwiGLU, con pesos atados al embedding de entrada. El reparto de parámetros es: embedding de tokens 24,6 M (35,5 %), bloques MoA 28,9 M (41,8 %), HyperFFN compartido 4,2 M (6,1 %), cabeza MoA 10,8 M (15,6 %) y RoPE más normalizaciones 0,6 M (0,9 %).

El entrenamiento se realizó mediante SFT con TRL (sin RLHF ni DPO documentados), sobre los datasets nohurry/Opus-4.6-Reasoning-3000x-filtered, openbmb/UltraData-Math y yahma/alpaca-cleaned. Hiperparámetros: optimizador AdamW, tasa de aprendizaje 3e-4 con decaimiento coseno hasta 0, tamaño de lote 4, longitud máxima 1.024, 512 pasos, 8 épocas, 262.144 tokens vistos, precisión fp32 y una NVIDIA H100 en Colab.

## Capacidades

- Generación de texto causal en inglés con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso: el dataset Opus-4.6-Reasoning-3000x-filtered aporta trazas de razonamiento filtradas.
- Resolución de problemas matemáticos: el dataset UltraData-Math cubre problemas de matemáticas.
- Seguimiento de instrucciones generales: el dataset alpaca-cleaned aporta pares instrucción-respuesta.
- Atención dispersa con poda por bola y enrutado top-k por token.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación sobre atención métrica: validar empíricamente el efecto de la distancia de Mahalanobis y de la regularización de la desigualdad triangular en tareas de modelado de lenguaje con presupuesto de 70 M parámetros.
- Enseñanza y prototipado de arquitecturas: servir de referencia ejecutable de un bloque MoA con enrutado top-2 y HyperFFN, con 0,6 GB de repositorio y ejecución en GPU consumer.
- Experimentos de ablación: comparar BlackHoleRoPE frente a RoPE estándar en un mismo tamaño de modelo.
- Generación de texto corto en inglés con presupuesto de cómputo muy bajo (contexto de 1.024 tokens) para pruebas de integración en pipelines de `transformers`.
- Estudio de estabilidad de enrutado: analizar la convergencia de pérdida y precisión de token documentada por época (de 59,2 % a 80,8 %).
- Benchmark interno de SFT con TRL: reproducir el entrenamiento sobre los tres datasets indicados para validar recetas de ajuste supervisado.

## Benchmarks y rendimiento

Las cifras publicadas por el autor corresponden únicamente a pérdida y precisión de token durante el SFT, no a benchmarks estándar (MMLU, HumanEval, GSM8K u otros):

| Epoch | Avg loss | Min loss | σ | Precisión de token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2 % |
| 2 | 2,324 | 1,651 | 0,259 | 63,4 % |
| 3 | 1,931 | 1,232 | 0,211 | 68,4 % |
| 4 | 1,616 | 1,012 | 0,201 | 74,4 % |
| 5 | 1,432 | 0,954 | 0,169 | 77,0 % |
| 6 | 1,211 | 0,677 | 0,180 | 79,0 % |
| 7 | 1,075 | 0,599 | 0,151 | 80,1 % |
| 8 | 1,014 | 0,718 | 0,142 | 80,8 % |

Mejor paso individual: paso 393, pérdida 0,599 y precisión de token 88,4 %. No se han publicado resultados de benchmarks estandarizados en la información disponible, ni comparaciones numéricas con modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 0,3-0,6 GB para los 69,1 M de parámetros, más overhead de activaciones para secuencias de hasta 1.024 tokens. Caben sin problema en cualquier GPU consumer de 4 GB o más.
- En hipotética cuantización de 8 o 4 bits (no publicada por el autor) cabría en CPU o en tarjetas integradas, pero habría que generar los pesos cuantizados desde los safetensors fp32 originales.
- GPU recomendadas: NVIDIA H100 (usada por el autor en el entrenamiento), A100, RTX 4090, RTX 3090, L4 o cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp32.
- Opciones de despliegue: `transformers` (librería declarada), y por tamaño también viable en `llama.cpp` u Ollama si se convierte el checkpoint, aunque la arquitectura MoA no está soportada en la actualidad por dichas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DiscoverLM-70M | 69,1 M | 1.024 | cc | Hugging Face, safetensors |
| Modelos de ~70-130 M tipo GPT-2 small / distilgpt2 | 82-117 M | 1.024 | MIT / Apache-2.0 según variante | Hugging Face, ampliamente soportados |
| Pythia-70m | 70 M | 2.048 | Apache-2.0 | Hugging Face, EleutherAI |

Los modelos comparables tienen tamaños de parámetros y contextos similares, pero no se dispone de resultados de benchmarks comunes con DiscoverLM-70M en la información proporcionada, por lo que no se puede establecer comparación de rendimiento. Las diferencias documentadas son arquitectónicas: MoA métrica, HyperFFN de tres ramas, BlackHoleRoPE, enrutado top-2 y cabeza de lenguaje con mezcla propia, frente a las arquitecturas transformer estándar de los modelos de referencia.

## Limitaciones y advertencias

- Solo entrenado en inglés; no se documenta cobertura multilingüe.
- Contexto limitado a 1.024 tokens: su uso en conversaciones o documentos largos no es viable sin truncado.
- Entrenamiento muy corto (512 pasos, 262.144 tokens vistos): el modelo no está ajustado para uso en producción ni se han publicado evaluaciones de calidad semántica fuera de la pérdida de entrenamiento.
- Riesgo de alucinación alto por escala y volumen de datos: un modelo de 69 M parámetros con 262 K tokens vistos no tiene cobertura factual general.
- La licencia "cc" no especifica con qué variante de Creative Commons opera; conviene verificar la página del modelo antes de uso comercial.
- La arquitectura MoA no está soportada por runtimes de inferencia habituales (vLLM, llama.cpp, TGI, Ollama) ni necesariamente por versiones de `transformers` sin cargador específico del autor.
- El enrutado top-2 introduce dependencias dinámicas por token que complican la exportación a formatos optimizados.
- No hay información sobre sesgos documentados más allá del sesgo implícito de los datasets de instrucciones (alpaca-cleaned) y de razonamiento/matemáticas (datasets sintéticos).
- El repositorio ocupa 0,6 GB frente a los ~276 MB esperables para 69 M de parámetros en fp32; el desglose de ese tamaño adicional no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matemáticas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
