# trainstation-project/granite-4.1-3b-base-maths_code_if-11.1B

## Resumen

`granite-4.1-3b-base-maths_code_if-11.1B` es un ajuste fino del modelo base `ibm-granite/granite-4.1-3b-base` de IBM, publicado por el proyecto `trainstation-project`. El modelo parte de los 3.402.836.480 parámetros del base (con embeddings atados) y ha sido entrenado mediante supervisión completa (SFT, sin RL) sobre 11,1 mil millones de tokens de trazas de razonamiento procedentes de tres dominios: matemáticas, código e instrucción general.

La relevancia de esta ficha radica en que documenta un experimento de mezcla multi-dominio en un único run de entrenamiento: cada dominio recibe el mismo presupuesto de tokens que habría tenido en un run monodominio (5,03B para matemáticas, 5,03B para código y 1,03B para instrucción), con un reparto por lote del 45,4 %, 45,4 % y 9,3 % respectivamente. El resultado es un modelo de 3,4B parámetros con ventana de contexto de 32.768 tokens durante el entrenamiento, pensado para razonamiento matemático y generación de código con modo de pensamiento explícito (etiquetas think).

El modelo se distribuye en formato estándar de Hugging Face (safetensors) bajo licencia Apache 2.0, es compatible con `transformers` y con vLLM, y su tokenizer es el del base Granite 4.1 con dos tokens especiales renombrados, lo que lo hace directamente desplegable en infraestructura existente de Granite 4.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Granite 4.x (modelo base `ibm-granite/granite-4.1-3b-base`), embeddings atados |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento; la model card recomienda servir con hasta 131.072 tokens (`--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bf16; al ser safetensors estandar, admite cuantizacion con herramientas habituales como llama.cpp o vLLM, aunque no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de Hugging Face); tamano del repo 6,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Granite 4.1 de 3,40B parámetros con embeddings atados, sin adaptadores: todos los pesos fueron entrenados. El ajuste fino se realizó en un único run supervisado (sin RL ni DPO) sobre 11,10B tokens efectivos, repartidos en tres conjuntos de trazas de razonamiento: matemáticas (143.756 ejemplos, 1,68B tokens en el conjunto, 5,03B tokens entrenados, 3,0 pasadas, 45,4 % de cada lote), código (212.118 ejemplos, 1,64B tokens, 5,03B entrenados, 3,1 pasadas, 45,4 %) e instrucción general (620.288 ejemplos, 0,515B tokens, 1,03B entrenados, 2,0 pasadas, 9,3 %). Los documentos se muestrean aleatoriamente de los tres dominios en cada lote (sin currículum) y se empaquetan en filas de 32.768 tokens; cada paso procesa 32 filas (1.048.576 tokens) repartidas en 8 GPU.

El renderizado usa la plantilla de chat de `ibm-granite/granite-4.2-3b` (turnos `<|im_start|>` / `<|im_end|>`, razonamiento dentro de etiquetas think antes de la respuesta, sin token BOS), y la pérdida se calcula solo sobre el último turno del asistente (razonamiento, respuesta y `<|im_end|>` de cierre). La optimización empleó AdamW (betas 0,9/0,95, eps 1e-8, weight decay 0,01), learning rate de 1e-5 con warmup lineal de 60 pasos y decaimiento coseno hasta 1e-6, clipping de norma global 1,0 y precisión bf16 con autocast sobre pesos fp32 (los pesos liberados son bf16). El entrenamiento constó de 10.582 pasos sobre 8x AMD Instinct MI355X durante aproximadamente 18 horas, usando TorchTitan con el modelo nativo de Granite. Como innovación destacable, el tokenizer es el del base Granite 4.1 con los tokens especiales 100256 (`<|pad|>`) y 100257 (`<|end_of_text|>`) renombrados a `<|im_start|>` y `<|im_end|>`, y solo se vieron cuatro tokens especiales en entrenamiento: `<|im_start|>`, `<|im_end|>` y las etiquetas think de apertura y cierre (ids 100274 y 100275).

## Capacidades

- Generación de texto con modo de razonamiento explícito: el modelo produce trazas de razonamiento antes de la respuesta final, delimitadas por etiquetas think.
- Razonamiento matemático: entrenado específicamente sobre 5,03B tokens de trazas matemáticas, con respuestas que pueden requerir decenas de miles de tokens.
- Generación y razonamiento sobre código: 5,03B tokens de trazas de código en el entrenamiento.
- Seguimiento de instrucciones: 1,03B tokens de trazas de instrucción general, con formato conversacional de un solo turno de asistente por ejemplo.
- Capacidad conversacional multirretorno: la plantilla de chat soporta turnos de sistema, usuario y asistente.
- Compatibilidad con tool calling: los tokens especiales de herramientas (`<|start_of_plugin|>`, `<|end_of_plugin|>`, `<tools>`, `</tools>`) existen en el vocabulario con sus nombres de Granite 4.1, aunque no se documenta entrenamiento específico en su uso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Resolución de problemas matemáticos paso a paso: el modelo genera trazas de razonamiento extensas antes de la respuesta, adecuado para tutores automáticos o pipelines de verificación de ejercicios donde se necesita la cadena de razonamiento y no solo el resultado.
- Generación de código con explicación del razonamiento: en asistentes de programación que muestran al desarrollador el porqué de una solución, aprovechando los 5,03B tokens de entrenamiento en código y el formato de razonamiento previo a la respuesta.
- Evaluación de modelos de razonamiento en investigación: al ser un run reproducible con código y checksums publicados (TorchTitan PR #42), sirve como referencia para estudiar el efecto de mezclas multi-dominio frente a runs monodominio.
- Despliegue en entornos con recursos limitados: con 3,40B parámetros en bf16 (repo de 6,8 GB), cabe en una única GPU de gama alta consumer o profesional y puede servirse con vLLM usando `--max-model-len 131072 --reasoning-parser deepseek_r1`.
- Base para ajustes finos posteriores: al conservar el formato y el tokenizer de Granite 4.1/4.2, se puede entrenar encima con la plantilla de chat documentada sin rehacer el pipeline de datos.
- Integración en pipelines de CI/CD para revisión de código: el modelo puede generar razonamiento sobre fragmentos de código y producir respuestas estructuradas, aunque la ausencia de benchmarks publicados obliga a validar su calidad en el dominio concreto antes de producción.
- Chat conversacional con contexto largo: la ventana de entrenamiento de 32.768 tokens y la recomendación de servir con 131.072 tokens permiten conversaciones multi-turno con documentos extensos, siempre que se gestione el coste de las trazas de razonamiento largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el README del repositorio TorchTitan incluye "the scores of the intermediate checkpoints", pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los pesos ocupan aproximadamente 6,8 GB, por lo que se necesitan del orden de 8-10 GB de VRAM incluyendo overhead de activaciones y KV cache para contextos moderados; con contexto de 131.072 tokens el KV cache crece de forma significativa y requiere más memoria.
- GPU recomendadas: el entrenamiento se realizó en 8x AMD Instinct MI355X; para inferencia, cualquier GPU con al menos 8-10 GB de VRAM en bf16 es suficiente para contextos cortos, y se recomiendan GPU de 24 GB o más (RTX 4090, A100, H100) para contextos largos.
- Cabe en GPU consumer: sí, en bf16 cabe en GPU consumer de 12 GB o más para contextos moderados; con cuantización (no documentada en la ficha) cabría en GPU de 8 GB.
- Opciones de despliegue: vLLM (documentado explícitamente con `--max-model-len 131072 --reasoning-parser deepseek_r1`), `transformers` (carga estándar como cualquier modelo Granite 4.x); llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `trainstation-project/granite-4.1-3b-base-maths_code_if-11.1B` | 3,40B | 32.768 en entrenamiento; servible con 131.072 | Apache 2.0 | SFT multi-dominio sobre 11,1B tokens de trazas de razonamiento |
| `ibm-granite/granite-4.1-3b-base` | 3,40B | No disponible en la informacion proporcionada | Apache 2.0 | Modelo base sin ajuste de razonamiento; mismo tokenizer con nombres originales |
| `ibm-granite/granite-4.2-3b` | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Su plantilla de chat y su parser de razonamiento son los usados por este modelo; tokenizer distinto |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Granite 4.1, hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el modo de razonamiento extenso puede producir cadenas plausibles pero incorrectas, por lo que conviene validar en producción.
- Limitaciones de contexto: el entrenamiento se realizó con ejemplos de hasta 32.768 tokens; servir con 131.072 tokens es una recomendación de la model card, pero el comportamiento más allá de la longitud de entrenamiento no está evaluado.
- Limitaciones de idioma: no se documentan idiomas soportados; el entrenamiento se describe en inglés sin confirmación explícita.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base.
- Caveat de tokenizer: el tokenizer no es el de Granite 4.2 aunque la plantilla de chat sí lo sea; los nombres de tokens especiales de los ids 100264 a 100284 difieren de Granite 4.2, lo que puede romper herramientas que asuman la nomenclatura de 4.2. La model card recomienda leer `TOKENIZER.md` antes de entrenar encima.
- Caveat de tool calling: los tokens de herramientas existen en el vocabulario, pero no se documenta entrenamiento específico en su uso, por lo que el soporte real de function calling no está garantizado.
- Caveat de reproducibilidad: el código de entrenamiento está en un fork (trainstation-project/torchtitan) con PRs específicos; la configuración exacta depende de esos repositorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trainstation-project/granite-4.1-3b-base-maths_code_if-11.1B
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Modelo de referencia para plantilla de chat y parser: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repositorio TorchTitan: https://github.com/trainstation-project/torchtitan
- PR de entrenamiento: https://github.com/trainstation-project/torchtitan/pull/42
- PR de runs monodominio: https://github.com/trainstation-project/torchtitan/pull/41
- README de la receta: https://github.com/trainstation-project/torchtitan/blob/0c783f3e35032f327daf7cfe167eb3f8b916241f/scripts/granite_sft_tt/README.md
- Script de reproducción: https://github.com/trainstation-project/torchtitan/blob/0c783f3e35032f327daf7cfe167eb3f8b916241f/scripts/granite_sft_tt/repro.sh
- Documentación del tokenizer: https://github.com/trainstation-project/torchtitan/blob/0c783f3e35032f327daf7cfe167eb3f8b916241f/scripts/granite_sft_tt/TOKENIZER.md
