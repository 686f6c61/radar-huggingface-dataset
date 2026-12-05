# rasheq/mini-gpt-30m

## Resumen

mini-gpt-30m es un modelo de lenguaje causal de 29,9 millones de parámetros desarrollado por Mohamed Rasheq dentro del proyecto educativo mini-gpt, en el que el tokenizador, la arquitectura, el pipeline de datos y el bucle de entrenamiento se escriben desde cero en PyTorch. No es un modelo derivado de una familia existente ni un checkpoint ajustado: se entrena desde pesos aleatorios sobre 2.000 millones de tokens de inglés, con un diseño de transformer decoder-only de 8 capas, anchura 512 y 8 cabezas de atención.

El modelo resuelve un problema muy concreto: proporcionar una base reproducible y de bajo coste para estudiar cómo se construye, entrena y evalúa un modelo de lenguaje pequeño, sin depender de frameworks de alto nivel. Su contexto es de solo 512 tokens, su tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado también desde cero, y los pesos se distribuyen en float32 junto con una copia ONNX pensada para ejecutarse en el navegador mediante onnxruntime-web.

Es relevante ahora por dos motivos. Primero, porque sirve como referencia didáctica verificable: publica curvas de pérdida, hiperparámetros completos y resultados zero-shot en seis benchmarks estándar. Segundo, porque su tamaño (0,3 GB de repositorio, 137 MB en ONNX) permite ejecutarlo en hardware muy modesto e incluso en el navegador, lo que lo convierte en una pieza útil para docencia, prototipado de tokenizadores y experimentos de mezcla de datos. Es importante subrayar que es un modelo base: continúa texto, no sigue instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM), entrenado desde cero |
| Parámetros totales | 29.893.120 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | float32 (safetensors y ONNX); el autor descarta int8 por degradación de perplejidad (≈14 a ≈16) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), ONNX (float32, 137 MB) |
| Capas / anchura / cabezas | 8 / 512 / 8 |
| Tokenizador | BPE a nivel de byte, 8.192 tokens, entrenado desde cero; id 8191 = `<|endoftext|>` |
| Diseño adicional | RoPE, SwiGLU, RMSNorm, embeddings de entrada/salida atados, sin biases |
| Datos de entrenamiento | 2,0B tokens (1,8B FineWeb-Edu sample-10BT + 0,2B TinyStories V2) |
| Precisión de entrenamiento | bf16 con pesos maestros en fp32 |
| Hardware de entrenamiento | una GPU |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clásico con varias decisiones de diseño propias de los modelos modernos: codificación posicional rotatoria (RoPE), feed-forward con activación SwiGLU, normalización RMSNorm y embeddings de entrada y salida atados, todo ello sin términos de sesgo. El modelo tiene 8 capas, dimensión de modelo 512 y 8 cabezas de atención, lo que da 29.893.120 parámetros. El tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado específicamente para este proyecto, con un token de fin de documento reservado.

El entrenamiento cubre 2.000 millones de tokens: 1.800 millones procedentes de FineWeb-Edu (subconjunto sample-10BT, ficheros 000-002) y 200 millones de TinyStories V2, este último inyectado en aproximadamente el 10 % de cada lote para mantener un inglés narrativo simple y fluido. Cada documento se codifica con el tokenizador de 8K y termina con el token de fin de documento; las secuencias de entrenamiento son ventanas de 512 tokens tomadas en posiciones aleatorias. Se realizaron 7.630 pasos con 262.144 tokens por paso (64 secuencias × 512 tokens × 8 pasos de acumulación), optimizador AdamW (β1 0,9, β2 0,95, weight decay 0,1 solo en pesos 2D), tasa de aprendizaje 1,5e-3 con 300 pasos de calentamiento y decaimiento coseno hasta 1,5e-4, recorte de gradiente 1,0 y precisión mixta bf16. La pérdida de validación final fue de 3,004 por token en FineWeb-Edu y 1,382 en TinyStories, sin signos de sobreajuste. No se aplicó RLHF, DPO ni ningún otro ajuste por preferencias.

## Capacidades

- Generación de texto en inglés: continuación de texto libre, párrafos descriptivos y prosa narrativa sencilla.
- Coherencia local: mantiene fluidez gramatical y de estilo dentro de ventanas cortas, especialmente en registros narrativos próximos a TinyStories.
- Razonamiento lingüístico básico: obtiene 76,05 de accuracy en BLiMP, lo que indica cierto dominio de restricciones gramaticales del inglés.
- Conocimiento factual muy limitado: el propio autor advierte que el inglés es fluido pero los hechos no son fiables.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No es multilingüe: solo inglés.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene visión, audio ni ninguna otra modalidad.
- No está ajustado a instrucciones ni a seguridad: no sigue comandos.

## Casos de uso

- Docencia sobre construcción de modelos de lenguaje: el repositorio incluye tokenizador, modelo, pipeline de datos, bucle de entrenamiento y tests, de modo que un curso puede recorrer el ciclo completo con un modelo que cabe en 0,3 GB y se entrena en una sola GPU.
- Experimentación con tokenizadores: al ser un BPE de 8.192 tokens entrenado desde cero, sirve para comparar decisiones de vocabulario (tamaño, nivel de byte, token de fin de documento) contra el mismo corpus y la misma arquitectura.
- Estudios de mezcla de datos: la combinación 90/10 de FineWeb-Edu y TinyStories es reproducible, lo que permite medir el efecto de variar esa proporción sobre la pérdida de validación en ambos dominios.
- Baseline de investigación en evaluación: sus resultados zero-shot en BLiMP, ARC-Easy, PIQA, HellaSwag, LAMBADA y WinoGrande sirven como referencia inferior para comparar modelos pequeños en las mismas condiciones.
- Punto de partida para fine-tuning: al ser un modelo base pequeño y con licencia MIT, es adecuado para experimentos de ajuste supervisado en dominios acotados (por ejemplo, texto narrativo simple o descripciones técnicas) sin coste de infraestructura.
- Demostración en navegador: la copia ONNX de 137 MB y los scripts JavaScript del tokenizador y del bucle de generación permiten ejecutar el modelo en el cliente con onnxruntime-web, útil para demos interactivas y materiales docentes sin backend.
- Generación de texto sintético de bajo coste: para aumentar datos de entrenamiento en registros narrativos simples, siempre que no se requiera corrección factual.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo, todos zero-shot y no verificados de forma independiente.

| Benchmark | Métrica | Valor |
|---|---|---|
| BLiMP | accuracy | 76,05 |
| ARC-Easy (test) | acc_norm | 39,90 |
| PIQA (validation) | acc_norm | 58,22 |
| HellaSwag (validation) | acc_norm | 27,91 |
| LAMBADA (OpenAI, test) | accuracy | 22,10 |
| WinoGrande (winogrande_xl, validation) | accuracy | 50,67 |

Además, el autor reporta una pérdida de validación de 3,004 por token en FineWeb-Edu y 1,382 por token en TinyStories. No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 para los pesos (≈120 MB) más el estado de activaciones y caché KV para 512 tokens; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs de gama baja. Una RTX 4090 o A100 están muy por encima de lo necesario.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de memoria libre, incluidas GPUs integradas.
- Despliegue: PyTorch con los scripts `model.py`, `tokenizer.py` y `generate.py` incluidos en el repositorio (no es compatible con `transformers`); ONNX con onnxruntime u onnxruntime-web para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no seguir el formato de `transformers` no es directamente convertible sin trabajo adicional.
- Latencia y throughput: no disponibles de forma medida; por el tamaño del modelo (30M parámetros, contexto 512) se espera una latencia muy baja en CPU y prácticamente instantánea en GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mini-gpt-30m | 29,9M | 512 | inglés | MIT | Hugging Face + ONNX + demo en navegador |
| GPT-2 small | 124M | 1.024 | inglés | MIT | Hugging Face, `transformers` |
| TinyLlama-1.1B | 1,1B | 2.048 | inglés (principalmente) | Apache 2.0 | Hugging Face, `transformers` |
| Pythia-70M | 70M | 2.048 | inglés | Apache 2.0 | Hugging Face, `transformers` |

La comparación directa con estos modelos no es homogénea: mini-gpt-30m es entre 2 y 37 veces más pequeño que las alternativas citadas y su contexto es la mitad o menos, por lo que se espera un rendimiento inferior en tareas de conocimiento y razonamiento. Su ventaja relativa es la trazabilidad completa del pipeline y la posibilidad de ejecución en navegador. No se dispone de resultados de benchmarks de los modelos comparados en la información proporcionada para establecer una comparación numérica verificable.

## Limitaciones y advertencias

- Es un modelo base sin ajuste a instrucciones: no sigue comandos, no mantiene diálogos y no tiene alineación de seguridad.
- Riesgo alto de alucinación factual: el autor lo ejemplifica con texto fluido pero factualmente poco fiable sobre el ciclo del agua.
- Contexto muy corto (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo inglés; no hay soporte multilingüe.
- Sin datos publicados sobre sesgos; al entrenarse sobre FineWeb-Edu y TinyStories es esperable que herede sesgos de esas fuentes, pero no se han medido.
- El autor declara explícitamente fuera de alcance cualquier uso donde la corrección de los hechos importe, así como los sistemas en producción.
- La cuantización a 8 bits degrada la calidad (perplejidad de ≈14 a ≈16 según el autor), por lo que la distribución en float32 es la recomendada.
- No es compatible con `transformers`: requiere los scripts propios del repositorio, lo que limita su integración en pipelines estándar.
- Licencia MIT: permite uso comercial, pero la ausencia de ajuste y de garantías hace desaconsejable su uso en producto sin un fine-tuning y una evaluación previos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasheq/mini-gpt-30m
- Repositorio del proyecto (código de entrenamiento, datos y evaluación): https://github.com/Mohamedrasheq/mini-gpt
- Demo en el navegador: https://huggingface.co/spaces/rasheq/mini-gpt
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- onnxruntime-web: https://onnxruntime.ai/
