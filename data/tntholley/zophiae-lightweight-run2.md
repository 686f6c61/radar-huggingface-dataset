# tntholley/zophiae-lightweight-run2

## Resumen

ZophiaE Lightweight es un modelo de lenguaje de 132.549.504 parámetros desarrollado por Travis E. Holley (cuenta de Hugging Face `tntholley`) que opera directamente sobre bytes de concepto en lugar de tokens. Su vocabulario se reduce a los 256 valores posibles de un byte, sin tokenizador ni tabla de vocabulario aprendida, lo que elimina por completo la dependencia de un componente externo de tokenización. Es una release de investigación, el modelo de mayor tamaño del informe "Concept bytes vs. a tokenizer" publicado el 18 de noviembre de 2026.

Arquitectónicamente es un transformer decoder-only de 768 dimensiones, 21 capas y 12 cabezas de atención sobre 4 cabezas key/value (grouped-query attention), con feed-forward de 2.048, RoPE, QK-norm, SwiGLU, RMSNorm y cabeza de salida no atada. La ventana de contexto es de 2.048 bytes. El entrenamiento consistió en una única pasada sobre 74.957.612.936 bytes codificados (286.102 pasos en 8 GPUs), con una mezcla de texto web (67,9 %), matemáticas (29,1 %) y currículo de razonamiento (3,0 %).

Su relevancia actual es doble: por un lado, explora una alternativa radical al paradigma de tokenización, midiendo el rendimiento en bits por carácter sobre texto nunca visto (1,012 bits por carácter en 2.000 documentos de climbmix); por otro, se distribuye con un ejecutable de chat para Windows sin instalación ni GPU (`talkit.exe`), lo que lo convierte en una pieza didáctica para inspeccionar el funcionamiento interno de un modelo byte a byte. El autor es explícito: es un pretrain de 132,5M, no un asistente terminado, y falla en tareas de sentido común.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, QK-norm, grouped-query attention, SwiGLU, RMSNorm y cabeza de salida no atada |
| Parametros totales | 132.549.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 bytes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Holley Community License 1.0 (uso no comercial gratuito; uso comercial requiere licencia) |
| Formato de pesos | safetensors |
| Dimension del modelo | 768 |
| Numero de capas | 21 |
| Cabezas de atencion | 12 cabezas sobre 4 cabezas key/value |
| Dimension feed-forward | 2.048 |
| Vocabulario | 256 valores de byte (sin tokenizador) |
| Tamano del repositorio | 241,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 21 capas con una anchura de 768 y 12 cabezas de atención que comparten 4 cabezas key/value (GQA), lo que reduce el coste de memoria de la caché KV. Incorpora RoPE para la codificación posicional, QK-norm para estabilizar los productos escalares de atención, SwiGLU en la capa feed-forward de 2.048 dimensiones y RMSNorm. La cabeza de salida no está atada a la matriz de embeddings, un detalle poco habitual en modelos de este tamaño. La innovación central es la entrada y salida a nivel de byte: el vocabulario son los 256 valores de byte y el modelo predice el siguiente byte directamente, sin tokenizador ni tabla de vocabulario aprendida.

El entrenamiento consistió en una sola pasada sobre 74.957.612.936 bytes codificados, distribuidos en 286.102 pasos ejecutados en 8 GPUs. La mezcla de datos fue 67,9 % texto web, 29,1 % matemáticas y 3,0 % currículo de razonamiento. La model card no menciona fases de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base preentrenado, y así lo confirma el propio autor al describirlo como "un pretrain de 132,5M, no un asistente terminado". El repositorio incluye además el arnés de evaluación (`eval/`) que produjo todas las puntuaciones publicadas, incluyendo los diez benchmarks, la métrica CORE de nanochat y la prueba de bits por carácter, ejecutable contra `model.safetensors` o contra cualquier modelo causal de Hugging Face.

## Capacidades

- Generación de texto a nivel de byte en inglés, con un flujo de salida que el usuario puede inspeccionar byte a byte.
- Modo pregunta y modo continuación: el byte de pregunta se antepone a la entrada para que el modelo responda, o bien se le pide que continúe el texto desde donde se detiene.
- Trazabilidad interna: el panel de razonamiento de Talkit muestra, para cada byte generado, los candidatos con sus probabilidades y la atención por capa y cabeza.
- Codificación y decodificación de texto a forma anotada y a bytes sin ejecutar el modelo (`talkit encode`).
- Construcción de corpus de ajuste fino a partir de archivos `.txt` y `.md` en la tabla y el formato del modelo (`talkit corpus`).
- Servidor HTTP local (`talkit serve --port 8484`) con endpoint `POST /ask` que acepta `question` y `continue`.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; la model card no documenta ninguna de estas capacidades.
- Multilingüe: no. El modelo está etiquetado únicamente para inglés.

## Casos de uso

- Investigación sobre tokenización alternativa: comparar el rendimiento de un modelo byte a byte frente a modelos con tokenizador en bits por carácter y benchmarks estándar, usando el arnés `eval/` incluido en el repositorio para reproducir las puntuaciones.
- Docencia y divulgación sobre el funcionamiento interno de un transformer: el panel de razonamiento de Talkit expone candidatos, probabilidades y mapas de atención por capa y cabeza, lo que permite mostrar en clase cómo un modelo decide el siguiente símbolo sin caja negra de tokenización.
- Experimentos de ajuste fino a nivel de byte: la herramienta Build Corpus genera registros de entrenamiento en la tabla y el diseño del modelo a partir de texto plano, lo que sirve como base para fine-tuning de dominio con vocabulario abierto.
- Despliegue en entornos sin GPU: Talkit funciona en CPU a unos 60 bytes por segundo con aproximadamente 1,6 GB de memoria, suficiente para demostraciones interactivas en portátiles modestos o máquinas sin acelerador.
- Pruebas de robustez de codificación: al no depender de un tokenizador, el modelo permite estudiar cómo afectan caracteres poco frecuentes, errores tipográficos o texto no normalizado sin artefactos de segmentación.
- Integración en pipelines locales vía HTTP: el servidor `talkit serve` permite conectar el modelo a scripts o herramientas internas que necesiten generación de texto en inglés en un entorno controlado y sin dependencias de red.
- Evaluación comparativa de metodologías de evaluación: el arnés reproduce las puntuaciones publicadas de SmolLM2-135M, lo que permite auditar la propia metodología de medición antes de confiar en los resultados del modelo.

## Benchmarks y rendimiento

| Benchmark | ZophiaE Lightweight | SmolLM2-135M (publicado) |
|---|---|---|
| HellaSwag | 34,8 | 42,1 |
| PIQA | 60,4 | 68,4 |
| MMLU (cloze) | 27,9 | 31,5 |
| CommonsenseQA | 29,5 | 33,9 |
| TriviaQA | 0,95 | 4,1 |
| Winogrande | 50,3 | 51,3 |
| OpenBookQA | 29,2 | 34,6 |
| GSM8K | 0,3 | 1,4 |
| ARC | 40,9 | 43,9 |
| nanochat CORE | 0,1439 | 0,1139 (GPT-2 124M) |

Además, el modelo obtiene 1,012 bits por carácter sobre 2.000 documentos de climbmix nunca vistos. El autor señala que queda por debajo de SmolLM2-135M en todos los benchmarks y lo atribuye a que SmolLM2 se entrenó con mucho más texto.

## Requisitos de hardware

- Inferencia en CPU: Talkit funciona sin GPU, con un consumo de memoria de aproximadamente 1,6 GB y una velocidad de unos 60 bytes por segundo en el equipo de desarrollo del autor.
- VRAM estimada en GPU: no disponible en la información proporcionada; con 132,5M de parámetros en precisión de 16 bits los pesos ocuparían del orden de 265 MB, pero el repositorio completo pesa 241,3 GB, por lo que conviene descargar solo los archivos necesarios (`model.safetensors`, `config.json`, `table/`, `talkit.exe`).
- GPU recomendadas: no disponible; la model card no documenta requisitos de GPU para inferencia.
- Compatibilidad con GPU de consumo: no documentada; el modelo está etiquetado como "edge" y la vía de despliegue oficial es CPU.
- Opciones de despliegue: `talkit.exe` en Windows (sin instalación, sin Python, sin GPU), servidor HTTP local con `talkit serve`, y ejecución desde Python con la tabla de códigos y el codificador incluidos en el repositorio.
- Latencia y throughput: aproximadamente 60 bytes por segundo en CPU según la medición del autor; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| ZophiaE Lightweight | 132,5M | 2.048 bytes | Holley Community 1.0 (comercial con licencia) | Hugging Face, Talkit para Windows | CORE 0,1439; por debajo de SmolLM2 en los nueve benchmarks publicados |
| SmolLM2-135M | 135M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | HellaSwag 42,1; PIQA 68,4; MMLU 31,5; GSM8K 1,4 |
| GPT-2 124M | 124M | 1.024 tokens | MIT (habitual) | Hugging Face | CORE 0,1139 |

La comparación directa con SmolLM2-135M es la más informativa: mismo orden de magnitud de parámetros, pero ZophiaE pierde en todos los benchmarks y compensa parcialmente con la ausencia de tokenizador y la trazabilidad byte a byte. GPT-2 124M sirve como referencia de la métrica CORE de nanochat, donde ZophiaE obtiene 0,1439 frente a 0,1139.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un asistente ajustado por instrucciones; el propio autor advierte que falla y se repite en cuanto se alarga la generación.
- Calidad baja en sentido común y razonamiento: en el ejemplo publicado, ante "A cat is an animal. Is a cat an animal?" responde "No" y justifica de forma incoherente; en el ejemplo del condicional, la explicación no es sólida.
- El ejemplo de aritmética publicado contiene un error ("12 + 7 = 19"), lo que evidencia poca fiabilidad en matemáticas (GSM8K 0,3).
- Riesgo alto de alucinación y de repetición en generaciones largas, dado el escaso ajuste y el bajo rendimiento en TriviaQA (0,95).
- Ventana de contexto de solo 2.048 bytes, muy inferior a la de modelos comparables; insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no hay soporte multilingüe documentado.
- Licencia Holley Community 1.0: el uso no comercial es gratuito, pero el uso comercial requiere licencia explícita contactando con travis@tntholley.com; conviene revisar `LICENSE.md` antes de cualquier despliegue en producción.
- La función Verify no está disponible para este modelo porque sus preguntas de prueba están escritas en la tabla del otro modelo (ZophiaE).
- El repositorio pesa 241,3 GB; descargar el repositorio completo es inviable en muchos entornos y hay que seleccionar archivos.
- No hay información sobre sesgos demográficos, de género o culturales; al entrenarse mayoritariamente con texto web, es probable que los herede, pero no se han publicado evaluaciones al respecto.
- No se documentan cuantizaciones ni soporte para vLLM, llama.cpp, Ollama o TGI; la única vía oficial es Talkit o la ejecución desde Python con la tabla incluida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tntholley/zophiae-lightweight-run2
- Informe "Concept bytes vs. a tokenizer" (18 de noviembre de 2026): https://github.com/Laninthalesdran/Concept-as-Byte/tree/main/Reports/2026-11-18_ConceptAsByte_vs_Tokenizer
- Arnés de evaluación: `eval/README.md` y `eval/EVAL_HARNESS.md` dentro del repositorio
- Licencia: `LICENSE.md` dentro del repositorio
- Contacto para licencia comercial: travis@tntholley.com
