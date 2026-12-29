# soumitrapy/owt_tokenizer

## Resumen

`owt_tokenizer` es un tokenizador BPE (byte pair encoding) entrenado sobre el corpus `stanford-cs336/owt-sample`, una muestra de OpenWebText utilizada en el curso CS336 de Stanford. Lo publica el usuario soumitrapy como artefacto derivado de la asignatura 1 del curso, y no es un modelo de lenguaje: no contiene pesos de red neuronal, sino únicamente el vocabulario (`vocab.json`) y las reglas de fusión (`merges.txt`) necesarios para segmentar texto antes de alimentar un transformer.

Su relevancia es acotada pero concreta: sirve como implementación de referencia de un entrenamiento BPE completo (pretokenización, división en chunks paralelos y fase de merges) con un vocabulario de 32 000 tokens y el token especial `<|endoftext|>`. Es útil para reproducir el pipeline de tokenización de CS336, para experimentar con entrenamientos BPE propios y para comparar decisiones de pre-tokenización, pero no es un componente listo para producción ni sustituye a tokenizadores ampliamente validados como los de los modelos establecidos.

El patrón de pre-tokenización empleado es el de GPT-2/GPT-4, con número de chunks configurable (100 en el entrenamiento anunciado, 64 en el comando de ejemplo, lo que indica una ligera inconsistencia en la documentación del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (byte pair encoding); no es un modelo neuronal |
| Parametros totales | No aplica (0 parametros; vocabulario de 32 000 tokens y reglas de fusion) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no tiene ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles (entrenado sobre OpenWebText, mayoritariamente ingles) |
| Licencia | MIT |
| Formato de pesos | `vocab.json` y `merges.txt` (estilo GPT-2, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El pipeline sigue el BPE estándar: primero una pre-tokenización con la expresión regular `'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+`, idéntica a la usada en la familia GPT-2, que separa contracciones, palabras, números y espacios. Después se aplica BPE sobre el texto pre-tokenizado, con el token especial `<|endoftext|>` como separador de documentos (`split_token`). El entrenamiento se paralelizó en 100 chunks con 4 workers y requirió aproximadamente 31 minutos en total, desglosados en unos 21 minutos de pre-tokenización y unos 10 minutos de merges. El vocabulario objetivo es de 32 000 tokens.

Datos de entrenamiento: `stanford-cs336/owt-sample` (`owt_train.txt` y `owt_valid.txt`). No se documenta el número exacto de tokens ni la composición lingüística del corpus; solo la referencia al dataset. El código está en el repositorio `soumitrapy/cs336_assignment1-basics`, rama `dev`, bajo el módulo `cs336_basics.bpe`. Se documenta una caché de tamaño 2 048 en el tokenizador `BPETokenizer.from_file`. No hay información sobre reglas de normalización Unicode, manejo de bytes de respaldo (`byte fallback`) ni decodificación de tokens especiales más allá de `<|endoftext|>`.

## Capacidades

- Segmentación de texto a tokens y decodificación inversa a texto mediante `BPETokenizer` (clase incluida en el repositorio `cs336_basics`).
- Vocabulario fijo de 32 000 tokens con un único token especial `<|endoftext|>`.
- Pre-tokenización compatible con la convención de GPT-2 (contracciones, palabras, números y espacios).
- Uso de caché de tokenización configurable (2 048 entradas en el ejemplo).
- No dispone de búsqueda por atención, generación, razonamiento, código, matemáticas, visión, audio ni tool calling: es un componente de preprocesado, no un modelo de lenguaje.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento es OpenWebText, con un sesgo fuerte hacia inglés.
- No hay soporte de agentes ni de multi-step reasoning, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción del pipeline de CS336: sirve para entrenar y validar un tokenizador BPE desde cero con el mismo corpus del curso y comparar resultados con los de otros estudiantes o con el tokenizador de referencia.
- Preprocesado de datasets propios: se carga `vocab.json` y `merges.txt`, se instancia `BPETokenizer.from_file(...)` y se tokeniza un corpus en lotes para entrenar modelos de lenguaje pequeños.
- Experimentación con expresiones regulares de pre-tokenización: permite modificar el patrón (`pretokenization_pattern`) y medir su impacto en la longitud media de la secuencia y en el número de merges.
- Comparación de vocabularios: al ser un BPE de 32 000 tokens compatible con la convención de GPT-2, se puede contrastar frente a tokenizadores de modelos de 7B para evaluar decisiones de diseño.
- Integración en pipelines de investigación: se puede usar como `AutoTokenizer` no estándar dentro de scripts propios, siempre que se repliche el código del repositorio o se exporte a un formato compatible (por ejemplo, convertir a `tokenizer.json`).
- Docencia y formación: es un artefacto autocontenido y de licencia MIT que se puede usar en talleres para ilustrar cómo funciona BPE, la paralelización por chunks y la fusión de pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no se requiere GPU para inferencia del tokenizador. La carga de `vocab.json` (32 000 entradas) y `merges.txt` ocupa pocos MB en memoria RAM.
- CPU: entrenamiento completo en unos 31 minutos con 4 workers según la model card; no se especifica el hardware exacto utilizado.
- GPU recomendadas: no aplica. Si se desea reproducir el entrenamiento, un equipo de CPU multinúcleo es suficiente según los tiempos publicados.
- Consumer GPU: no necesario; el tokenizador funciona íntegramente en CPU.
- Opciones de despliegue: no hay soporte nativo documentado para vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante el módulo `cs336_basics.bpe.tokenizer` del repositorio del autor.
- Latencia y throughput: no disponibles; con caché de 2 048 entradas se espera un coste bajo en tokenización repetida, pero no se publican cifras.

## Comparativa con modelos similares

| Tokenizador | Fuente | Vocabulario | Pre-tokenización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| owt_tokenizer | soumitrapy | 32 000 | Patrón GPT-2 (`\p{L}`, `\p{N}`) | MIT | HF, JSON + TXT |
| Tokenizador GPT-2 | OpenAI | 50 257 | Patrón GPT-2 | MIT (código), pesos sujetos a licencia del modelo | `transformers` |
| Tokenizador Llama 3 | Meta | 128 256 | Patrón tipo GPT-4 | Licencia Llama 3 | `transformers` |
| Tokenizador SentencePiece | Google | Configurable | Unigram o BPE | Apache 2.0 | librería SentencePiece |

No se dispone de datos de rendimiento comparativo publicados para `owt_tokenizer`; la comparación se limita a vocabulario, licencia y formato.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas de razonamiento; es exclusivamente un tokenizador.
- Sesgo de idioma: entrenado sobre OpenWebText, mayoritariamente inglés; el comportamiento sobre español u otros idiomas no está evaluado ni documentado.
- No se documenta manejo de normalización Unicode, `byte fallback` ni decodificación de tokens especiales más allá de `<|endoftext|>`, lo que puede provocar diferencias frente a tokenizadores de producción.
- Inconsistencia en la documentación: la sección de "Training Settings" indica `num_chunks: 100`, mientras que el comando de ejemplo usa `--num_chunks=64`. El vocabulario resultante puede no corresponderse exactamente con el entrenamiento reproducido con el comando publicado.
- Dependencia de código externo: el uso está ligado al repositorio `cs336_assignment1-basics` (rama `dev`); no hay integración documentada con `transformers` ni con otras librerías estándar.
- Licencia MIT permite uso comercial y modificación, pero al ser un artefacto sin garantías de calidad ni evaluaciones publicadas, no es recomendable sustituir tokenizadores ampliamente validados en sistemas en producción.
- Riesgo de alucinación: no aplica al ser un tokenizador; la advertencia relevante es la falta de pruebas sobre corpus distintos de OpenWebText.
- El ID del repositorio no incluye metadatos de pipeline (`pipeline: no disponible`), lo que indica que no está destinado a tareas de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/soumitrapy/owt_tokenizer
- Dataset: https://huggingface.co/datasets/stanford-cs336/owt-sample
- Código fuente: https://github.com/soumitrapy/cs336_assignment1-basics/tree/dev
- Ficheros de uso: `vocab.json` y `merges.txt` en el repositorio de Hugging Face.
