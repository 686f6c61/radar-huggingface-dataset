# North-ML1/vortex-alpha

## Resumen

Vortex Alpha es un modelo de lenguaje compacto y experimental desarrollado por North-ML1, publicado como una versión de investigación orientada a experimentación local y ajuste fino posterior. Se trata de un transformer denso decoder-only de 174.942.720 parámetros, con 12 capas, tamaño oculto de 1.024 y una ventana de contexto de 4.096 tokens. Su nombre definitivo aún no está decidido y el autor lo presenta explícitamente como un modelo de trabajo, no como un asistente general terminado.

El modelo se distribuye con dos checkpoints: uno base para completado de texto y otro derivado mediante supervisión ligera con formato de instrucciones y herramientas. Incluye un tokenizador SentencePiece de 8.192 piezas, módulos de código remoto para `AutoModelForCausalLM` y un runner mínimo en PyTorch. Su relevancia actual reside en que ocupa el segmento de modelos pequeños entrenados con presupuesto de hardware reducido (GPU de consumo de 16 GB) y contexto limitado, lo que lo convierte en un banco de pruebas útil para estudiar arquitecturas GQA con QK-Norm y para experimentos de ajuste fino sin grandes infraestructuras.

La licencia es de tipo "other" y el modelo solo declara soporte para inglés. El checkpoint base registrado ha visto aproximadamente 8.480 millones de tokens de preentrenamiento, una cifra modesta que sitúa al modelo en la categoría de modelos pequeños con entrenamiento incompleto respecto a los estándares actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only con GQA, SwiGLU, RoPE y QK-Norm por cabeza |
| Parametros totales | 174.942.720 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (límite de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (tipo no especificado en la model card) |
| Formato de pesos | safetensors (`model.safetensors`, `base_model.safetensors`); layout PyTorch de referencia legible |

Otros datos técnicos: 12 capas, hidden size 1.024, 16 cabezas de consulta, 4 cabezas clave/valor, dimensión de cabeza 64, tamaño intermedio SwiGLU de 3.664, RMSNorm previo a capa, proyecciones sin sesgo, RoPE con base 100.000, vocabulario de 8.192 tokens, embeddings de entrada y salida atados.

## Arquitectura y entrenamiento

Vortex Alpha es un transformer denso decoder-only con atención de grupos de consulta (GQA): 16 cabezas de consulta y 4 cabezas clave/valor, con dimensión de cabeza 64. Emplea SwiGLU en las capas feed-forward (tamaño intermedio 3.664), RMSNorm antes de cada capa, normalización QK por cabeza, RoPE con base 100.000 y proyecciones sin sesgo. Los embeddings de entrada y la cabeza de salida están atados, lo que reduce el recuento de parámetros. Los pesos se publican en un layout PyTorch de referencia legible que no requiere Transformer Engine; la implementación de QK-Norm y GQA no forma parte de las clases nativas de Transformers, de ahí la necesidad de `trust_remote_code=True`.

El preentrenamiento usó una mezcla aproximada de FineWeb, DCLM, material educativo y matemático, y datos de código de The Stack v3, con unos 8.480 millones de tokens vistos en el checkpoint base registrado. El entrenamiento empleó computación en BF16, kernels NVIDIA compatibles con FP8 cuando estaban disponibles, un decaimiento de learning rate estilo WSD y lotes dimensionados para una GPU de consumo de 16 GB. El checkpoint de instrucciones es un derivado supervisado ligero del base; no se documentan detalles de RLHF, DPO ni del conjunto de datos de instrucciones. El autor indica que el estado del optimizador y los registros privados de entrenamiento no se incluyen en la publicación.

## Capacidades

- Generación de texto y completado de secuencia con el checkpoint base (`base_model.safetensors`).
- Conversación multi-turno con el checkpoint de instrucciones, mediante la plantilla de chat con marcadores `[SYSTEM]`, `[USER]` y `[ASSISTANT]`.
- Formato de herramientas: el checkpoint de instrucciones puede emitir una llamada `CALL {json}` para calculadora o búsqueda, aunque no se incluye servidor de herramientas en el repositorio.
- Razonamiento básico y respuesta a preguntas generales en inglés.
- Capacidad limitada de matemáticas y código, derivada de la mezcla de datos de entrenamiento (material educativo y The Stack v3).
- Multilingüe: no disponible; solo se declara inglés.
- Sin soporte documentado de visión, audio, modo de razonamiento extendido ni decodificación especulativa.

## Casos de uso

- Experimentación académica con arquitecturas GQA y QK-Norm: el código remoto y el runner mínimo permiten estudiar el comportamiento de la atención agrupada y la normalización por cabeza en un modelo pequeño, sin necesidad de infraestructura grande.
- Ajuste fino supervisado en dominio concreto: al ser un modelo de 175 M de parámetros, cabe en una GPU de consumo de 16 GB y sirve como base para adaptar tareas de clasificación o generación específicas con presupuestos reducidos.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat y el checkpoint de instrucciones permiten montar un prototipo de diálogo multi-turno dentro de la ventana de 4.096 tokens, adecuado para pruebas de concepto.
- Generación de texto en local y entornos con recursos limitados: el tamaño del repositorio (0,7 GB) y la posibilidad de ejecución en CPU o GPU modesta lo hacen útil para demos offline y entornos educativos.
- Pruebas de integración de tool calling: el formato `CALL {json}` permite validar pipelines de parseo de llamadas a herramientas, aunque el servidor de herramientas debe aportarlo el desarrollador.
- Investigación sobre currículos de preentrenamiento: la mezcla declarada (FineWeb, DCLM, educativo, Stack v3) y el presupuesto de 8.480 millones de tokens sirven como referencia para estudiar el efecto del subentrenamiento en modelos pequeños.
- Evaluación comparativa de tokenizadores compactos: el vocabulario de 8.192 piezas permite analizar el equilibrio entre compresión y cobertura en inglés.

## Benchmarks y rendimiento

La model card incluye una instantánea de evaluación exploratoria, no una submission oficial a leaderboards. Los resultados del base usaron decodificación greedy y sin herramientas. La información disponible está truncada: solo se muestra la fila "MMLU cloze sample" con el valor parcial "511/2", sin el total ni el resto de filas.

| Test | Resultado | Notas |
|---|---|---|
| MMLU cloze sample | 511/2 (dato truncado en la información disponible) | Decodificación greedy, sin herramientas |

No se han publicado en la información disponible resultados completos de MMLU, HumanEval, GSM8K ni otros benchmarks con cifras verificables. No se inventan números.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,35 GB solo para pesos (175 M de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 1 GB para contexto corto.
- VRAM estimada en FP32: aproximadamente 0,7 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento declarado se diseñó para una GPU de consumo de 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia lenta.
- Opciones de despliegue: el repositorio incluye un runner mínimo en PyTorch (`inference.py`) y módulos de código remoto para `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no se publican pesos en GGUF.
- Latencia y throughput: no disponibles. El runner de referencia recalcula el prefijo completo en cada token y no usa caché KV; el autor indica que un runner de producción debería añadir caché KV y atención fusionada.
- Nota: el runner de referencia depende de PyTorch, SentencePiece y `safetensors`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa rigurosa. A continuación se comparan únicamente parámetros, contexto y licencia con alternativas de tamaño similar ampliamente conocidas, sin afirmar rendimiento superior o inferior.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vortex Alpha | 174,9 M | 4.096 | other | Hugging Face (North-ML1/vortex-alpha) |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | Hugging Face |

Los datos de los modelos alternativos corresponden a especificaciones públicas habituales; el rendimiento comparado no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como un modelo de trabajo para investigación y ajuste fino, no como un asistente general terminado.
- Entrenamiento limitado: aproximadamente 8.480 millones de tokens, muy por debajo de los presupuestos habituales de modelos pequeños actuales, lo que se traduce en menor calidad y cobertura.
- Contexto corto: 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo inglés: no se declara ni se garantiza soporte multilingüe.
- Riesgo de alucinación: inherente a un modelo pequeño con preentrenamiento limitado; no se documentan mitigaciones como RLHF o DPO.
- Sesgos: no se documentan evaluaciones de sesgo; la mezcla de datos web (FineWeb, DCLM, The Stack v3) puede introducir sesgos de género, culturales y de dominio.
- Tool calling no funcional por sí solo: el formato `CALL {json}` requiere un servidor de herramientas externo; sin él, la salida debe tratarse como texto plano.
- Licencia "other": las condiciones exactas de uso comercial no están especificadas en la model card; es necesario contactar con el autor o revisar el repositorio antes de un uso en producción.
- Dependencia de código remoto: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar los módulos antes de usarlos en entornos sensibles.
- Sin caché KV en el runner de referencia: la inferencia es lenta y no apta para producción sin optimizaciones.
- Datos de evaluación truncados: la instantánea de benchmarks publicada está incompleta, lo que impide verificar el rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/North-ML1/vortex-alpha
- Notebook de inicio rápido en Colab: https://huggingface.co/North-ML1/vortex-alpha/resolve/main/Vortex_Alpha_Colab.ipynb
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
