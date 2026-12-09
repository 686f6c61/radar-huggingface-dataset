# ThalisAI/solstice-prism-60m-t5gemma2b

## Resumen

Solstice Prism 60M es un codificador de texto compacto desarrollado por ThalisAI como parte de la familia Solstice, orientada a la generación de pixel art. Su función es convertir un prompt de sprite en la condicionamiento `[64, 2304]` que consume el modelo de imagen Solstice 80M, aproximando el comportamiento del codificador T5Gemma-2b con el que se entrenó originalmente dicho modelo de imagen. Con 57,6 millones de parámetros reales (frente a los 2.600 millones del profesor), reduce el coste computacional a aproximadamente el 2 % del original.

El modelo parte de `google/t5gemma-s-s-prefixlm` y se ha afinado mediante destilación para reproducir las salidas del codificador de `google/t5gemma-2b-2b-ul2`. Mantiene el mismo tokenizador, las mismas entradas y la misma forma de salida que el profesor, por lo que actúa como reemplazo directo en el pipeline de Solstice sin necesidad de modificar el modelo de imagen. Esto lo hace adecuado para entornos con recursos limitados: navegador, CPU o GPU de gama baja.

Su relevancia radica en que permite ejecutar la fase de codificación de texto de un pipeline de difusión de pixel art en WebGPU mediante ONNX Runtime Web y transformers.js, sin descargas con control de acceso y con un tamaño de repositorio de 0,6 GB. Es, por tanto, una pieza de infraestructura para despliegues ligeros más que un modelo generativo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de T5Gemma, base `google/t5gemma-s-s-prefixlm`) |
| Parametros totales | 57.605.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud fija de entrada/salida del condicionamiento) |
| Tipos de cuantizacion | fp16 (ONNX); pesos safetensors en precisión original; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (el tokenizador es el de Gemma; la model card no detalla cobertura lingüística) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors, ONNX (fp16) |

## Arquitectura y entrenamiento

Solstice Prism es un encoder transformer de la familia T5Gemma, inicializado desde `google/t5gemma-s-s-prefixlm` y afinado por destilación para imitar al encoder de `google/t5gemma-2b-2b-ul2`. La salida tiene dos componentes: una secuencia de tokens de forma `[64, 2304]` y un vector agrupado (pooled) de forma `[2304]`. El prompt vacío produce ceros, lo que permite usar la ausencia de condicionamiento de forma explícita. Aproximadamente la mitad de los parámetros corresponden a la tabla de vocabulario del tokenizador Gemma.

El entrenamiento se realizó sobre prompts de sprites y captions, midiendo la fidelidad frente al profesor en bf16 sobre conjuntos no vistos durante el entrenamiento. La model card reporta coseno por token entre 0,922 y 0,979 y coseno agrupado entre 0,969 y 0,996 según el conjunto de evaluación (prompts libres, captions de showcase, prompts cortos, galería, objetos cotidianos, captions con erratas, en mayúsculas, reordenados y palabras de diccionario). No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO; al tratarse de un encoder de condicionamiento, no se aplica un ajuste por preferencias al uso.

## Capacidades

- Codificación de texto a condicionamiento `[64, 2304]` más vector pooled `[2304]` para el modelo de imagen Solstice 80M.
- Reemplazo directo del encoder T5Gemma-2b: mismo tokenizador, mismas entradas (`input_ids`, `attention_mask`) y misma forma de salida.
- Ejecución en navegador mediante transformers.js y ONNX Runtime Web con backend WebGPU.
- Ejecución en CPU y en GPU de gama baja gracias a su tamaño reducido (117 MB en fp16 ONNX).
- Soporte de lotes (batch) en la API `encode`.
- Manejo de prompts vacíos devolviendo ceros como condicionamiento.
- No es un modelo generativo: no produce texto, código ni razonamiento; su única función es la extracción de características (feature extraction).

## Casos de uso

- Generación de pixel art en el navegador: integrado con Solstice 80M y ONNX Runtime Web, permite que un usuario escriba un prompt de sprite y obtenga la imagen sin instalar nada, ya que Prism codifica el texto en WebGPU y alimenta al modelo de imagen.
- Despliegue en CPU: en servidores sin GPU, Prism sustituye al encoder T5Gemma-2b reduciendo el coste de codificación a una fracción, adecuado para servicios de generación de sprites de bajo volumen.
- Compartir GPU con el modelo de imagen: al ocupar poco espacio (117 MB en fp16), puede residir junto a Solstice 80M en una GPU pequeña sin desplazar al generador.
- Prototipado rápido de pipelines de difusión: permite iterar sobre prompts y condicionamientos en local antes de escalar al encoder completo de T5Gemma-2b.
- Aplicaciones educativas y demos interactivas: el Space asociado muestra la codificación de prompts libres en el navegador, útil para talleres sobre difusión y encoders de texto.
- Entornos con restricciones de descarga: al no requerir descarga con control de acceso (a diferencia de los modelos Gemma originales), simplifica la distribución en contenedores y entornos CI.
- Evaluación comparativa de encoders: sirve como referencia ligera para medir la degradación de calidad frente al profesor en tareas de condicionamiento visual.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), sino métricas de fidelidad frente al encoder profesor T5Gemma-2b en bf16 sobre prompts no vistos.

| Conjunto de prompts | Prompts | Coseno por token | Coseno agrupado |
|---|---:|---:|---:|
| Prompts libres para este test | 115 | 0,953 | 0,988 |
| Captions de showcase | 36 | 0,958 | 0,996 |
| Prompts cortos de showcase | 36 | 0,979 | 0,994 |
| Prompts de galería | 144 | 0,966 | 0,996 |
| Objetos cotidianos | 36 | 0,962 | 0,996 |
| Captions con erratas | 96 | 0,944 | 0,989 |
| Captions en mayúsculas | 50 | 0,930 | 0,990 |
| Captions acortados o reordenados | 74 | 0,967 | 0,993 |
| Palabras de diccionario | 260 | 0,922 | 0,969 |

Además, la model card indica que transformers.js 3.x produce los mismos token ids que el tokenizador de Python en 6.873 de 6.873 prompts de test. También reporta una comparación de solapamiento de siluetas de sprites generados con ambos encoders, pero el dato numérico queda truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 117 MB en fp16 ONNX para los pesos; el consumo real en inferencia es marginal frente al modelo de imagen.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el navegador; en servidor, GPU de gama baja o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con WebGPU.
- Opciones de despliegue: transformers (Python), ONNX Runtime (Python), transformers.js + ONNX Runtime Web (navegador).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Solstice Prism 60M | 57,6 M | 64 tokens | Encoder de condicionamiento para Solstice 80M | Gemma Terms of Use | Hugging Face, sin gated |
| T5Gemma-2b (profesor) | 2.600 M (aprox.) | No disponible | Encoder de condicionamiento | Gemma Terms of Use | Hugging Face, gated |
| google/t5gemma-s-s-prefixlm | No disponible | No disponible | Modelo base T5Gemma pequeño | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a tamaño, función y licencia.

## Limitaciones y advertencias

- Es una aproximación: los sprites generados suelen coincidir en sujeto y composición con los de T5Gemma, pero a menudo difieren en detalles y paleta.
- No es un modelo generativo: no produce texto, código ni respuestas; solo extrae condicionamiento.
- Longitud de contexto fija de 64 tokens, insuficiente para prompts largos o conversaciones multi-turno.
- El prompt vacío devuelve ceros, lo que puede producir condicionamientos degenerados si se usa por error.
- Cobertura lingüística no documentada; el tokenizador es el de Gemma, pero no se especifican idiomas soportados.
- Licencia Gemma Terms of Use: existen restricciones para uso comercial que deben revisarse antes de producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de desviación semántica frente al profesor en prompts fuera de distribución.
- No se documentan sesgos específicos ni el volumen de datos de entrenamiento, lo que dificulta evaluar su robustez.
- El dato de solapamiento de siluetas está truncado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Modelo de imagen Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Space de demostración WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-80m-webgpu
- Modelo profesor: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Modelo base: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Licencia Gemma: https://ai.google.dev/gemma/terms
