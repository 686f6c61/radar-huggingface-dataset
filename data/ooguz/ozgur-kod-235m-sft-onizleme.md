# ooguz/ozgur-kod-235m-sft-onizleme

## Resumen

Özgür Kod 235M SFT (Önizleme) es un modelo de generación de código de 239.111.168 parámetros desarrollado por ooguz dentro del proyecto Özgür Yapay Zeka, una iniciativa de IA open source reproducible. Se trata de la versión con ajuste fino supervisado (SFT) del modelo base de código de 235M, entrenada para convertir descripciones en lenguaje natural en código o comandos de shell. Es un modelo pequeño por diseño, orientado a demostrar una cadena de entrenamiento completamente abierta y reproducible a nivel de bit, no a competir en rendimiento.

La arquitectura es idéntica a la que implementa llama.cpp bajo la etiqueta `qwen3`: transformer denso con RMSNorm, QK-norm, RoPE NEOX, SwiGLU y embeddings atados, con 16 capas, d_model de 1024, 16 cabezas, FFN de 2816 y contexto de 2048 tokens. Los pesos están en float32 (safetensors) y también en GGUF f16 listo para llama.cpp y Ollama sin conversión.

Su relevancia actual es metodológica más que de rendimiento: el autor publica pesos, datos, scripts, hashes SHA256 y demuestra que el entrenamiento SFT completo se puede repetir bit a bit. Los resultados en benchmarks son muy bajos (3 de 164 en HumanEval, 1 de 427 en MBPP), y el propio autor lo advierte: este modelo no es un asistente general ni un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso compatible con `qwen3` de llama.cpp (RMSNorm, QK-norm, RoPE NEOX, SwiGLU, embeddings atados) |
| Parametros totales | 239.111.168 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF f16 publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); codigo GPL-3.0-or-later |
| Formato de pesos | safetensors (float32) y GGUF (f16) |

Otros datos técnicos: vocabulario de 32.768 tokens con BPE a nivel de byte, 16 capas, d_model 1024, 16 cabezas de atención, FFN 2816. Tamaño del repositorio: 1,4 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del modelo base de 235M del mismo proyecto, que es un transformer denso con normalización RMSNorm, QK-norm, RoPE en variante NEOX, activación SwiGLU y embeddings atados entre entrada y salida. La configuración es idéntica a la que espera llama.cpp con la arquitectura `qwen3`, lo que permite ejecutar el GGUF directamente en llama.cpp y Ollama. El contexto máximo es de 2048 tokens y el tokenizador es un BPE a nivel de byte de 32.768 entradas, compartido con el modelo base.

El ajuste fino se realizó sobre el checkpoint del modelo base entrenado en una DGX Spark (GB10) con el dataset kod-v1 (38.150 pasos), que es una reproducción independiente del modelo base publicado originalmente entrenado en Colab con A100; las pérdidas de validación difieren como máximo un 0,08 %. El SFT usó 97.991 ejemplos y 22,68 millones de tokens, con pérdida calculada solo en la respuesta, durante 3.062 pasos (64 ejemplos por paso, 2 épocas), LR de 3e-5 a 3e-6 con 100 pasos de calentamiento, AdamW con weight decay 0,01, precisión bf16 y semilla 1234. La pérdida final de validación fue 1,5358. Los datos son íntegramente de escritura humana: 35.110 ejemplos de tldr-pages (2.204 en turco), 561 ejercicios de Exercism en 6 lenguajes multiplicados por 3, 58.728 archivos Python de Debian con licencias permisivas, y 2.470 ventanas de repetición del preentrenamiento (la mitad con FIM) para mitigar el olvido. No se usaron datasets generados por modelos (Magicoder, Evol-Instruct, Code Alpaca), traducción automática, GFDL ni licencias NC. El prompt utiliza el formato de documentos del preentrenamiento con el token `<|file_sep|>` y termina con `<|endoftext|>`; no hay tokens especiales nuevos.

## Capacidades

- Generación de código a partir de descripciones en lenguaje natural, con el lenguaje determinado por la extensión del archivo de destino.
- Generación de comandos de shell y scripts (por ejemplo, compresión de directorios con tar).
- Relleno de código (fill-in-the-middle, FIM): el modelo conserva la capacidad FIM del modelo base, reforzada con un 20 % de repetición de preentrenamiento con FIM.
- Continuación desde un prefijo: si se proporciona una firma de función y un docstring, el modelo continúa desde ahí.
- Generación de funciones a partir de docstrings (entrenado con archivos Python de Debian).
- Resolución de ejercicios de programación a partir del enunciado (Exercism en 6 lenguajes).
- Soporte de turco e inglés en las instrucciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Autocompletado de código en el editor: el modelo puede rellenar el cuerpo de una función a partir de su firma y docstring, gracias a su capacidad FIM y a su contexto de 2048 tokens, adecuado para fragmentos de archivo individuales.
- Generación de comandos de shell a partir de una descripción: por ejemplo, convertir "comprime una carpeta como tar.gz" en un script `linux/tar.sh`, un caso directamente representado en los datos de tldr-pages.
- Documentación a código en pipelines internos: dado un docstring, generar la función Python correspondiente, útil para prototipado rápido o para generar borradores que un humano revise.
- Enseñanza y demostración de cadenas de entrenamiento reproducibles: el modelo sirve como referencia para cursos y talleres sobre SFT, FIM y reproducibilidad bit a bit, ya que incluye scripts, hashes y datos.
- Pruebas de integración en llama.cpp y Ollama: al ser compatible con la arquitectura `qwen3`, es útil para validar despliegues locales y plantillas de prompt en entornos con recursos muy limitados.
- Generación de ejercicios resueltos: a partir de enunciados de programación (estilo Exercism), el modelo puede producir soluciones de referencia, siempre con revisión humana dada su baja precisión.
- Experimentos de investigación sobre modelos pequeños: permite estudiar el efecto del SFT y del FIM en modelos de menos de 250M de parámetros con un presupuesto de cómputo mínimo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 3 de 164 correctos (1,8 %) | Según la model card |
| MBPP | 1 de 427 correctos | Según la model card |
| FIM | no disponible | El autor indica que la medición de regresión FIM no se realizó en esta ejecución |
| Comandos en turco | no disponible | El autor indica que la medición no se realizó en esta ejecución |

No se han publicado resultados adicionales de benchmarks en la información disponible. El autor advierte explícitamente que el rendimiento en conjuntos de evaluación es muy bajo y que el objetivo del modelo es demostrar la cadena de SFT, no competir en calidad.

## Requisitos de hardware

- VRAM estimada: el modelo en float32 ocupa aproximadamente 0,96 GB (239M parámetros × 4 bytes); en GGUF f16, alrededor de 0,48 GB. Con overhead de inferencia, cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo se entrenó en una NVIDIA DGX Spark (GB10). Para inferencia basta con una GPU integrada o una RTX de gama baja; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--spm-infill` para FIM) y Ollama mediante Modelfile. El GGUF es compatible con la arquitectura `qwen3` sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada. Con 239M de parámetros y contexto de 2048, se espera una latencia muy baja en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Özgür Kod 235M SFT | 239M | 2048 | HumanEval 1,8 %; MBPP 1/427 | CC BY-SA 4.0 (pesos), GPL-3.0-or-later (código) | Hugging Face y GitHub |
| Modelo base Özgür Kod 235M | 239M | 2048 | no disponible en esta ficha | CC BY-SA 4.0 | Hugging Face (`ooguz/ozgur-kod-235m-onizleme`) |
| Alternativas de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento muy bajo en generación de código: 1,8 % en HumanEval y 1 de 427 en MBPP; no es apto para producción sin revisión humana intensiva.
- No es un asistente conversacional: el autor indica explícitamente que a este tamaño el modelo no conversa ni funciona como asistente general.
- Contexto limitado a 2048 tokens, insuficiente para archivos grandes o conversaciones multi-turno.
- Idiomas limitados a turco e inglés; no se documenta soporte de castellano.
- Riesgo de alucinación alto en código y comandos, especialmente fuera de los dominios representados en los datos (tldr-pages, Exercism, Python de Debian).
- La licencia CC BY-SA 4.0 de los pesos es copyleft: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser incompatible con uso comercial propietario. El código auxiliar es GPL-3.0-or-later.
- Advertencia del autor sobre los datos del modelo base: kod-v1 incluye 348 documentos de traducción de Bianet con licencia CC BY-SA en OPUS pero "Todos los derechos reservados" en el sitio de origen, y 15.686 documentos del Boletín Oficial y legislación turca (72,8 MB) con estatus discutido bajo el artículo 31 de la ley FSEK. Esto motiva la etiqueta de "preview" y la futura versión con el modelo base kod-v2.
- Medidas incompletas: la regresión FIM y la evaluación de comandos en turco no se realizaron en esta ejecución.
- Es una versión de vista previa experimental; el autor anuncia una versión limpia con el modelo base kod-v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-kod-235m-sft-onizleme
- Modelo base en Hugging Face: https://huggingface.co/ooguz/ozgur-kod-235m-onizleme
- Release con los pesos de partida del SFT en GitHub: https://github.com/ooguz/ozgur-yz/releases/tag/kod-235m-sft-onizleme
- Dataset de SFT: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
- Repositorio del proyecto en GitHub: https://github.com/ooguz/ozgur-yz
