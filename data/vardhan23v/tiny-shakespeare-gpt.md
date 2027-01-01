# vardhan23v/tiny-shakespeare-gpt

## Resumen

TinyShakespeare GPT es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por vardhan23v sobre el corpus Tiny Shakespeare. Se trata de un modelo a nivel de carácter con un vocabulario de 65 símbolos, 4 capas, 4 cabezas de atención y una dimensión de embedding de 256, lo que arroja 3.241.728 parámetros totales (según los metadatos del Hub). Su contexto es de 256 caracteres.

El modelo resuelve un único problema muy acotado: generar texto plausible con la estilística y la ortografía de las obras de Shakespeare en inglés isabelino, a nivel de carácter. No es un modelo de propósito general: se trata de una demostración didáctica de arquitectura transformer y de pipeline de entrenamiento, sin instrucciones, sin tool calling y con un vocabulario limitado a los caracteres presentes en el corpus.

Su relevancia es, por tanto, educativa y experimental: sirve para ilustrar el ciclo completo de entrenamiento (tokenización a nivel de carácter, definición de la arquitectura, generación autoregresiva) con un coste computacional mínimo, ya que el peso del repositorio es aproximadamente 0.0 GB y puede ejecutarse en cualquier máquina doméstica. No está pensado para producción ni para tareas que requieran comprensión semántica o multilingüismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 3.241.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors; al ser un modelo de 3.2M parámetros, la cuantización es innecesaria) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otros datos de arquitectura declarados en la model card: 4 capas, 4 cabezas de atención, dimensión de embedding 256, vocabulario de 65 caracteres. El mapeo de caracteres se almacena en `meta.json`.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de tipo GPT-2 con 4 capas, 4 cabezas de atención y dimensión de embedding de 256, operando sobre un vocabulario de 65 caracteres. El contexto máximo es de 256 caracteres. El entrenamiento se realizó desde cero sobre el corpus Tiny Shakespeare (el fichero `input.txt` de Karpathy), sin datos adicionales.

La model card no documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se mencionan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento. El autor describe explícitamente el modelo como "toy model trained for a short demo" con salidas aproximadas.

## Capacidades

- Generación de texto a nivel de carácter en inglés con estilo shakespeariano.
- Continuación de prompts cortos (hasta 256 caracteres de contexto).
- Reproducción de patrones ortográficos y de puntuación propios del corpus Tiny Shakespeare.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No es multilingüe: únicamente inglés (y limitado al conjunto de caracteres del corpus).
- No tiene capacidades de visión, audio, modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de transformers: ilustrar desde cero cómo se entrena y se ejecuta un GPT-2 a nivel de carácter, con un coste de cómputo mínimo y un código de carga de una línea con `GPT2LMHeadModel.from_pretrained`.
- Pruebas de pipelines de inferencia: validar integraciones de `transformers`, ONNX o servidores ligeros con un modelo de 3.2M parámetros que se carga y ejecuta en CPU en milisegundos.
- Experimentos de tokenización a nivel de carácter: comparar el comportamiento de un vocabulario de 65 símbolos frente a tokenizadores BPE en tareas de generación estilizada.
- Generación de texto decorativo en prototipos: producir fragmentos con sabor isabelino para demos, maquetas o pruebas de interfaz donde no se requiere precisión semántica.
- Benchmarking de infraestructura: usar el modelo como carga sintética de bajo coste para medir latencia y throughput de frameworks de despliegue (llama.cpp, servidores ligeros, etc.).
- Estudio de sobreajuste y memorización: analizar cómo un modelo diminuto entrenado en un corpus pequeño reproduce fragmentos literales del texto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 50 MB en float32 (3.241.728 parámetros × 4 bytes ≈ 13 MB de pesos, más buffers de activación), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; funciona en CPU, en cualquier RTX o en aceleradores integrados.
- Cabe en GPU consumer: sí, en todas (RTX 4090, RTX 3060, GPUs integradas, Apple Silicon).
- Opciones de despliegue: `transformers` (carga directa con `GPT2LMHeadModel`), exportación a ONNX; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, aunque al ser safetensors podría convertirse a GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada, aunque por el tamaño (3.2M parámetros y contexto de 256 caracteres) la inferencia en CPU es del orden de milisegundos por secuencia.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia estructural (sin datos de rendimiento), los modelos de la familia GPT-2 de OpenAI son de mayor tamaño (124M, 355M, 774M y 1.5B parámetros) y contexto de 1024 tokens, mientras que este modelo tiene 3.2M parámetros y contexto de 256 caracteres. La comparación de rendimiento cuantitativo no está disponible.

## Limitaciones y advertencias

- Modelo de juguete: el propio autor lo describe como "toy model trained for a short demo" con salidas aproximadas; no debe usarse en producción.
- Sesgos: al entrenarse únicamente con obras de Shakespeare, el vocabulario, los nombres y los estereotipos reflejan ese corpus histórico; no hay evaluación de sesgos.
- Alucinación: alta probabilidad de texto incoherente o sin sentido, especialmente más allá de los primeros caracteres generados, dado el tamaño y el contexto de 256 caracteres.
- Idioma y cobertura: solo inglés y solo el conjunto de 65 caracteres del corpus; cualquier otro idioma o alfabeto no está soportado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; aun así, la calidad del modelo desaconseja su uso en aplicaciones reales.
- Caveat de producción: 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso ni de mantenimiento.
- Tokenización a nivel de carácter: requiere usar el mapeo de `meta.json`; no es compatible con el tokenizador BPE estándar de GPT-2.

## Enlaces

- Hugging Face: https://huggingface.co/vardhan23v/tiny-shakespeare-gpt
- Corpus Tiny Shakespeare: https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
- Repositorio char-rnn de Karpathy (origen del corpus): https://github.com/karpathy/char-rnn
