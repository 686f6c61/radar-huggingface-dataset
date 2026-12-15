# YauhenBichel/tiny-python-llm-14m

## Resumen

tiny-python-llm-14m (run small-v3) es un modelo de lenguaje de 14 millones de parámetros, de arquitectura GPT decoder-only, entrenado desde cero por YauhenBichel para generar código Python. Incluye su propio tokenizador BPE a nivel de byte con vocabulario de 8.192 tokens, entrenado exclusivamente sobre el corpus de entrenamiento. El modelo se entrenó en un servidor doméstico con una única GPU AMD (ROCm) compartida mediante un sistema de arrendamiento con límite de 16 GiB de memoria.

Su relevancia es fundamentalmente educativa y de investigación: demuestra el ciclo completo de entrenamiento de un LLM de código pequeño (tokenizador propio, dataset filtrado por parseo, evaluación de pérdida y perplejidad) y sirve como referencia de escala mínima. El autor advierte explícitamente de que el modelo aprende la forma sintáctica de Python (indentación, `def`, `return`, nombres comunes) y no su semántica: no resuelve tareas de programación.

Con 512 tokens de contexto, licencia Apache-2.0 y un checkpoint de 168 MB que incluye estado del optimizador, está pensado para experimentación y docencia, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-style decoder-only, capa de salida con pesos atados (tied output layer) |
| Parametros totales | 13.980.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | code (Python; tokenizador BPE a nivel de byte, vocabulario 8.192) |
| Licencia | Apache-2.0 (pesos y código); los datos de entrenamiento conservan sus licencias propias |
| Formato de pesos | PyTorch checkpoint (`ckpt.pt`, 168 MB, con config, pesos y estado del optimizador) |

Detalles adicionales de arquitectura: 6 capas, 6 cabezas de atención y anchura de 384.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo GPT con 6 capas, 6 cabezas y dimensión de modelo 384, con la capa de salida atada a la matriz de embeddings. El tokenizador es un BPE a nivel de byte con vocabulario de 8.192 tokens, entrenado solo sobre el texto de entrenamiento (sin usar el conjunto de validación).

El entrenamiento consistió en 8.000 pasos con batch de 32 secuencias de 512 tokens, lo que suma aproximadamente 131 millones de tokens procesados (unas 4 pasadas sobre el corpus), con tasa de aprendizaje 6e-4 y 500 pasos de warmup. El dataset tiene 6.473 archivos Python y 31,5 millones de tokens; se descartan los archivos que no parsean y la partición train/validación se hace por archivo (343 archivos de validación). Las fuentes son la biblioteca estándar de CPython 3.12 (licencia PSF) y los paquetes del entorno virtual del proyecto (site-packages), entre ellos torch, sympy, networkx, numpy, pygments, setuptools, huggingface_hub, fsspec, pytest, click, anyio, jinja2 y tokenizers, con licencias permisivas (BSD, MIT, Apache-2.0, MPL-2.0 y PSF). No se documenta RLHF, DPO ni ninguna técnica de alineación posterior.

## Capacidades

- Generación de texto de código Python a nivel sintáctico: indentación, definiciones `def`, `return`, nombres de variables y estructuras comunes.
- Continuación de fragmentos de código a partir de un prompt (por ejemplo, `def add(a, b):`).
- Generación de cuerpos de función: según la evaluación del autor, el 45 % de las funciones generadas parsean correctamente.
- Tokenizador propio incluido (`tokenizer.json`), entrenado sobre el mismo dominio.
- No soporta tool calling ni function calling (no documentado).
- No soporta razonamiento multi-paso ni uso como agente (no documentado).
- No tiene modo de razonamiento ni etiquetas think.
- No es multimodal: solo texto/código.
- Multilingüe: no; el dominio es exclusivamente código Python.

## Casos de uso

- Docencia y formación en LLMs: el repositorio incluye pipeline completo de datos, tokenizador, entrenamiento y evaluación, por lo que sirve para que estudiantes reproduzcan el ciclo de vida de un modelo de lenguaje de código desde cero con recursos mínimos.
- Investigación sobre tokenización BPE a nivel de byte: el modelo y su `tokenizer.json` permiten estudiar cómo un vocabulario de 8.192 tokens afecta a la compresión y a la perplejidad en código Python.
- Experimentos de escalado: con 14M de parámetros y 131M de tokens de entrenamiento, es un punto de referencia útil para comparar curvas de pérdida y perplejidad frente a modelos mayores o con más pasadas sobre los datos.
- Estudio de memorización y reproducción de código fuente: el autor advierte de que el modelo puede reproducir fragmentos de los archivos de entrenamiento, lo que lo hace apto para analizar hasta qué punto un modelo pequeño memoriza código con licencias permisivas.
- Pruebas de infraestructura de entrenamiento en GPU AMD con ROCm: el caso documentado (una GPU con límite de 16 GiB compartida por arrendamiento) sirve como referencia para configurar entornos de entrenamiento restringidos.
- Evaluación de métricas de validez sintáctica: el script `tinypy eval` mide pérdida, perplejidad y porcentaje de funciones generadas que parsean, útil como banco de pruebas para métricas de calidad de código.
- Prototipado de herramientas de autocompletado didáctico: con 512 tokens de contexto puede generar esqueletos de funciones en entornos de enseñanza, siempre que no se espere corrección semántica.

## Benchmarks y rendimiento

| Run | Validation loss | Perplexity | Funciones generadas que parsean |
|---|---|---|---|
| small-v3 (este modelo) | 1,7977 | 6,04 | 45 % |
| small-v2 | 1,7996 | 6,05 | 43,5 % |

La evaluación se ejecuta sobre el conjunto de validación completo y sobre 200 cuerpos de función generados. El registro de entrenamiento muestra una mejor pérdida de validación de 1,7579, calculada sobre 20 lotes de evaluación; la cifra de 1,7977 corresponde al conjunto de validación completo, por lo que miden muestras distintas.

Como referencia de escala, el autor cita el modelo de 12M de parámetros del paper de Codex, entrenado sobre 159 GB de Python, que superó el 2 % de HumanEval. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 168 MB e incluye el estado del optimizador; los pesos del modelo (13,98M de parámetros) ocupan del orden de decenas de MB en fp32, por lo que la inferencia cabe en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: ninguna en concreto; el entrenamiento se realizó en una GPU AMD con ROCm y límite de 16 GiB. Para inferencia basta una GPU consumer antigua o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna y en muchas integradas; también en CPU.
- Opciones de despliegue: el autor proporciona la herramienta `tinypy` (repositorio GitHub, Apache-2.0) con los comandos `sample` y `eval`; el checkpoint se carga con `torch.load(..., weights_only=True)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-python-llm-14m (small-v3) | 13,98M | 512 tokens | Validation loss 1,7977; perplejidad 6,04; 45 % de funciones que parsean | Apache-2.0 | Hugging Face y GitHub |
| Modelo de 12M del paper de Codex | 12M | no disponible | 2 % en HumanEval (entrenado sobre 159 GB de Python) | no disponible | paper |
| small-v2 (mismo autor) | no disponible | no disponible | Validation loss 1,7996; perplejidad 6,05; 43,5 % de funciones que parsean | Apache-2.0 | no disponible en este repositorio |

No se dispone de datos suficientes para comparar con otros modelos pequeños de código de la misma categoría (por ejemplo, variantes de 10-50M de parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado: 512 tokens, insuficiente para archivos o funciones largas.
- Calidad sintáctica, no semántica: más de la mitad de las funciones generadas no parsean (55 % según la evaluación del autor), y las que parsean suelen ser incorrectas.
- No apto para generación de código en producción; el propio autor lo describe como modelo pequeño de investigación y enseñanza.
- Riesgo de reproducción literal: el modelo puede reproducir fragmentos de los archivos de entrenamiento; si se reutiliza texto generado literalmente, aplica la licencia del archivo original (PSF, BSD, MIT, Apache-2.0, MPL-2.0).
- Sesgos: no documentados, pero el corpus (biblioteca estándar de CPython 3.12 y paquetes del entorno virtual) sesga el estilo y los nombres hacia ese ecosistema concreto.
- La evaluación no es reproducible de forma exacta: una versión distinta de Python o de los paquetes genera una partición ligeramente distinta y los números no coinciden.
- El conjunto de validación (`val.txt`, `val.bin`) no está subido al repositorio; hay que reconstruirlo con `tinypy data` usando las mismas raíces de origen y codificarlo con el tokenizador del repositorio, no con `tinypy tokenizer` (que entrenaría uno nuevo).
- Restricciones de licencia: pesos y código bajo Apache-2.0, permisiva para uso comercial, pero los datos de entrenamiento conservan sus licencias propias.
- No hay soporte documentado de tool calling, agentes, multimodalidad ni cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/YauhenBichel/tiny-python-llm-14m
- Repositorio GitHub: https://github.com/YauhenBichel/tiny-python-llm
- Paper de Codex citado por el autor (referencia de escala): no disponible como enlace en la información proporcionada
