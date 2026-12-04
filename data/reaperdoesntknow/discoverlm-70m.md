# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su particularidad es que no emplea la atención estándar por producto escalar (Q·Kᵀ), sino una arquitectura denominada Mixture-of-Attentions (MoA) en la que cada cabeza opera en un espacio métrico propio: la puntuación de atención es la distancia de Mahalanobis negativa al cuadrado, y se impone la desigualdad triangular mediante un regularizador sobre tripletas aleatorias durante el entrenamiento. El modelo está entrenado en inglés y se distribuye con licencia cc.

Se trata de un modelo experimental de investigación más que de un sistema listo para producción: con 69M de parámetros, 1.024 tokens de contexto máximo y tan solo 262.144 tokens vistos durante el ajuste supervisado, su rendimiento lingüístico es necesariamente limitado. Su interés radica en la propuesta arquitectónica (atención métrica, enrutado top-2 sobre cuatro rutas de atención, BlackHoleRoPE y una cabeza de lenguaje que también es una mezcla de atenciones) y en servir como banco de pruebas reproducible para estudiar alternativas geométricas a la atención bilineal.

La relevancia actual del modelo es, por tanto, metodológica: demuestra que es viable entrenar con atención basada en distancias que respete la desigualdad triangular por construcción y no solo por aproximación, e incluye curvas de pérdida y precisión por token que permiten evaluar la estabilidad del enrutado. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): atención métrica de Mahalanobis, enrutado top-2 sobre 4 rutas, HyperFFN de 3 ramas, BlackHoleRoPE y cabeza LM con mezcla de atenciones |
| Parámetros totales | 69.130.608 (69,1M) |
| Parámetros activos | No aplica (no es un MoE de expertos en el FFN; el enrutado top-2 es por ruta de atención y por rama del FFN, no por experto denso) |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | No disponible (el repo publica safetensors en fp32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc |
| Formato de pesos | safetensors (librería transformers); repo de 0,6 GB |

## Arquitectura y entrenamiento

El bloque MoA combina cuatro rutas paralelas por token: convolución depthwise local, atención métrica multi-cabeza completa (64 cabezas, espacio de cabeza de 8 dimensiones con escala diagonal propia, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con compuertas y atención métrica multi-query (64 consultas). Un router aprendido selecciona las top-2 rutas por posición, y compuertas de características escalan la salida de cada ruta antes de la mezcla, con residual y DropPath. Cada cabeza puntúa pares consulta-clave mediante distancia de Mahalanobis diagonal negativa al cuadrado y enmascara los pares fuera de la bola antes del softmax; la desigualdad triangular se refuerza con un regularizador sobre tripletas aleatorias (λ=0,01, 64 muestras por lote). BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, manteniendo rotaciones Q/K unitarias y una compuerta de energía acotada en [0,5; 2,0] sobre las amplitudes de V. El HyperFFN tiene tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella de bajo rango con compuertas), también enrutadas top-2. La cabeza LM ejecuta su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar a logits mediante una transformación SwiGLU, con pesos atados al embedding de entrada.

El presupuesto de parámetros se reparte así: embedding de tokens atado 24,6M (35,5%), 4 bloques MoA 28,9M (41,8%), HyperFFN compartido 4,2M (6,1%), cabeza LM MoA 10,8M (15,6%) y RoPE más normalizaciones 0,6M (0,9%). El vocabulario es de 48.000 tokens con tokenizador propio. El entrenamiento consistió en un ajuste supervisado (SFT con TRL) sobre tres conjuntos de datos: nohurry/Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), openbmb/UltraData-Math (matemáticas) y yahma/alpaca-cleaned (seguimiento de instrucciones general). Se usó AdamW con tasa de aprendizaje 3e-4 con decaimiento coseno, tamaño de lote 4, longitud máxima 1.024, 512 pasos, 8 épocas, 262.144 tokens vistos y precisión fp32 sobre una NVIDIA H100. La pérdida media bajó de 2,887 en la época 1 a 1,014 en la época 8, con la desviación típica reduciéndose de 0,291 a 0,142 y la precisión por token subiendo del 59,2% al 80,8%; el mejor paso individual (393) alcanzó pérdida 0,599 y precisión 88,4%. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés con un vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso básico, inducido por el conjunto de datos de razonamiento empleado en el SFT.
- Resolución de problemas matemáticos elementales, por el entrenamiento sobre UltraData-Math.
- Seguimiento de instrucciones generales, gracias a alpaca-cleaned.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible como capacidad documentada.
- Capacidades multilingües: limitadas al inglés; no se declaran otros idiomas.
- Capacidades especiales: atención métrica con desigualdad triangular regularizada, enrutado disperso top-2 por token y poda por bola; no se documenta modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación en arquitecturas de atención: el modelo sirve como referencia reproducible para estudiar atención basada en distancias métricas frente a la atención por producto escalar, con curvas de pérdida y precisión por época ya publicadas.
- Experimentos académicos de geometría en modelos de lenguaje: permite medir empíricamente si la regularización de la desigualdad triangular mejora la estabilidad del enrutado, comparando la desviación típica de la pérdida entre épocas.
- Prototipado rápido en entornos con recursos muy limitados: con 69M de parámetros y pesos en fp32 de unos 0,6 GB, cabe en cualquier GPU de consumo e incluso en CPU para pruebas de humo.
- Pruebas de seguimiento de instrucciones sencillas en inglés: útil para validar pipelines de SFT con TRL antes de escalar a modelos mayores.
- Evaluación de tokenizadores personalizados: su vocabulario de 48.000 tokens permite comparar eficiencia de tokenización frente a tokenizadores estándar en corpus matemáticos y de razonamiento.
- Docencia y divulgación: un modelo pequeño con una arquitectura novedosa bien documentada es adecuado para explicar conceptos de atención, enrutado disperso y codificación posicional en cursos y talleres.
- Banco de pruebas de despliegue: sirve para validar integraciones con transformers y endpoints compatibles antes de migrar a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son las métricas de entrenamiento:

| Época | Pérdida media | Pérdida mínima | σ | Precisión por token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2% |
| 2 | 2,324 | 1,651 | 0,259 | 63,4% |
| 3 | 1,931 | 1,232 | 0,211 | 68,4% |
| 4 | 1,616 | 1,012 | 0,201 | 74,4% |
| 5 | 1,432 | 0,954 | 0,169 | 77,0% |
| 6 | 1,211 | 0,677 | 0,180 | 79,0% |
| 7 | 1,075 | 0,599 | 0,151 | 80,1% |
| 8 | 1,014 | 0,718 | 0,142 | 80,8% |

Mejor paso individual: paso 393, pérdida 0,599 y precisión por token 88,4%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (69,1M de parámetros × 4 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB.
- GPU recomendadas: cualquier GPU moderna sirve; una NVIDIA H100 o A100 es sobredimensionada para este modelo. Una RTX 4090, RTX 3090 o incluso una GTX 1660 son suficientes.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo con al menos 2 GB de VRAM; también es viable en CPU para pruebas.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del repo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no hay ruta directa a llama.cpp u Ollama sin conversión previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1M | 1.024 | MoA con atención métrica | cc | Hugging Face (transformers) |
| GPT-2 small | 124M | 1.024 | Transformer estándar | MIT | Hugging Face |
| Pythia-70M | 70M | 2.048 | Transformer estándar | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 | Transformer estándar | Apache 2.0 | Hugging Face |

La comparación es aproximada: los tres alternativos son transformers convencionales con atención por producto escalar, mientras que DiscoverLM-70M introduce atención métrica y enrutado disperso. No se dispone de benchmarks comparativos publicados para este modelo, por lo que la comparación de rendimiento no puede establecerse con datos.

## Limitaciones y advertencias

- Modelo experimental de investigación: con 69M de parámetros y solo 262.144 tokens vistos en SFT, su competencia lingüística y de razonamiento es muy limitada frente a modelos de tamaño similar entrenados con billones de tokens.
- Riesgo elevado de alucinación y de respuestas incoherentes, especialmente fuera de los dominios de entrenamiento (razonamiento, matemáticas e instrucciones generales).
- Contexto máximo de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte documentado de otros idiomas.
- Licencia cc: conviene revisar los términos exactos antes de cualquier uso comercial, ya que la ficha no especifica la variante concreta de Creative Commons.
- El ajuste se realizó en fp32 con lote 4 y 512 pasos, un régimen muy corto; las métricas de entrenamiento no garantizan generalización.
- No se han publicado evaluaciones en benchmarks estándar ni análisis de sesgos; se desconoce el comportamiento del modelo en dominios sensibles.
- La arquitectura MoA no es estándar: puede requerir código personalizado para cargar el modelo y no es compatible con optimizaciones de inferencia habituales (vLLM, llama.cpp) sin trabajo adicional.
- El tokenizador es propio (48.000 tokens), lo que complica la reutilización de herramientas y pipelines calibrados para tokenizadores convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matemáticas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
