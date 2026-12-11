# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

Granite-4.2-8b-Tenstorrent-Tensix es una cuantización del modelo ibm-granite/granite-4.2-8b de IBM, publicada por Xylolabs y optimizada para su ejecución en NPUs Tensix de Tenstorrent. El modelo base es un transformer decoder-only de 8.000 millones de parámetros, entrenado por IBM para generación de texto y tareas de razonamiento, con soporte para doce idiomas. Esta versión no modifica la arquitectura ni los datos de entrenamiento: se limita a aplicar cuantización de bloque en coma flotante (block floating point, BFP) sobre las capas de atención y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 8B en hardware no-GPU, concretamente en aceleradores Tensix mediante las pilas tt-metal, ttnn y tt-forge. El repositorio incluye dos formatos de cuantización (BFP4 y BFP8), cada uno en versión desempaquetada y empaquetada como tiles de Tensix, con métricas de divergencia KL frente a BF16 publicadas por el autor. El tamaño total del repositorio es de 47,3 GB, aunque cada carpeta individual ocupa entre 6,1 GB (BFP4) y 10,1 GB (BFP8).

El modelo conserva la licencia Apache 2.0 del modelo base y está etiquetado para text-generation. Su utilidad principal es la inferencia en producción sobre hardware Tenstorrent, y también sirve como referencia de cómo cuantizar un modelo de IBM para NPUs sin perder capacidades de generación en los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas desempaquetadas y empaquetadas como tiles de Tensix |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 8B parámetros desarrollado por IBM dentro de la familia Granite 4.2. Esta versión de Xylolabs no reentrena el modelo: parte de los pesos de ibm-granite/granite-4.2-8b y aplica cuantización de bloque en coma flotante sobre las matrices de atención y MLP, dejando el resto de capas en bf16. La cuantización se realiza con la herramienta tensix-bfp-gptq, publicada por el mismo autor, y se ofrecen dos variantes: BFP4 (bfloat4_b) y BFP8 (bfloat8_b).

La innovación técnica principal es el empaquetado de los pesos como tiles nativos de Tensix, que permite cargarlos directamente con tensix-runner y ejecutarlos en NPUs Tenstorrent mediante ttnn. El autor publica métricas de divergencia KL frente a BF16 calculadas sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. Los valores son 0,13995 para BFP4 y 0,00487 para BFP8, lo que indica que la variante BFP8 conserva mucha más fidelidad respecto al modelo original. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto en doce idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Razonamiento y respuesta a preguntas en formato conversacional, con soporte de plantilla de chat.
- Inferencia sobre hardware Tenstorrent Tensix mediante ttnn y tt-metal.
- Carga y ejecución alternativa en GPUs convencionales usando transformers con dtype bfloat16, ya que las carpetas desempaquetadas son compatibles con safetensors estándar.
- Soporte de cuantización BFP4 y BFP8 con métricas de fidelidad publicadas.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; estas dependen del modelo base y no se confirman en esta ficha.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el modelo está pensado para ejecutarse en aceleradores Tensix usando las carpetas empaquetadas y tensix-runner, lo que permite inferencia de un modelo de 8B sin GPU dedicada.
- Inferencia en entornos con restricciones de memoria: la variante BFP4 ocupa 6,1 GB empaquetada, adecuada para dispositivos con DRAM limitada en NPUs o GPUs de gama media.
- Generación de texto multilingüe: al cubrir doce idiomas, sirve para asistentes de escritura o resumen en entornos corporativos con usuarios en varias lenguas.
- Evaluación comparativa de cuantización: los valores de KL publicados permiten usar el modelo como referencia para medir el impacto de BFP4 frente a BFP8 en tareas de generación.
- Prototipado en transformers: la carpeta desempaquetada se carga con AutoModelForCausalLM en bfloat16, lo que facilita validar el comportamiento antes de pasar al hardware Tensix.
- Chat conversacional de propósito general: con la plantilla de chat del tokenizador, puede gestionar diálogos multi-turno en los idiomas soportados.
- Investigación en eficiencia de hardware: útil para estudiar el rendimiento de block floating point en NPUs y comparar con alternativas en GPU.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Divergencia KL media frente a BF16 | 0,13995 | 0,00487 |
| Tamano empaquetado (GB) | 6,127 | 10,112 |
| Posiciones evaluadas | 16.216 (WikiText-2 test y Wikipedia coreano) | 16.216 (WikiText-2 test y Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor remite a BENCHMARKS.md del repositorio para la comparación completa con rivales, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,1 GB para BFP4 empaquetado y 10,1 GB para BFP8 empaquetado, según los tamaños de carpeta publicados; en formato desempaquetado los valores son prácticamente idénticos.
- GPU recomendadas: no se especifican en la información disponible; el modelo está orientado a NPUs Tensix de Tenstorrent. Para ejecución en GPU, el modelo base de 8B en bf16 requeriría del orden de 16 GB de VRAM, aunque este dato no se confirma en la ficha del autor.
- Cabe en GPU de consumo: la variante BFP4 (6,1 GB) podría caber en GPUs con 8 GB o más si se carga en formato compatible con transformers, aunque no está verificado por el autor.
- Opciones de despliegue: tensix-runner (con las carpetas empaquetadas), ttnn/tt-metal para Tensix, y transformers con AutoModelForCausalLM para las carpetas desempaquetadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix | 8B | no disponible | Apache 2.0 | Hugging Face | Cuantizado para NPUs Tensix, BFP4/BFP8 |
| ibm-granite/granite-4.2-8b | 8B | no disponible | Apache 2.0 | Hugging Face | Modelo base en bf16, sin cuantizar |
| Otras cuantizaciones de Granite 4.2 8B | 8B | no disponible | Apache 2.0 | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre alternativas comparables en la misma categoría (cuantizaciones para NPUs) dentro de la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,13995 frente a BF16, considerablemente mayor que la de BFP8 (0,00487); para tareas sensibles a la fidelidad se recomienda BFP8.
- El modelo está diseñado específicamente para hardware Tensix; su ejecución fuera de ese entorno requiere usar las carpetas desempaquetadas y no aprovecha las optimizaciones de empaquetado.
- No se documentan en la información disponible los sesgos del modelo base ni su tasa de alucinación; deben evaluarse antes de un uso en producción.
- La longitud de contexto no está confirmada en la información proporcionada, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las condiciones del modelo base y del código auxiliar (pack_tensix.py, verify_grid.py), ambos bajo la misma licencia según el autor.
- El repositorio tiene 152 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.
- Las métricas de KL se limitan a inglés y coreano; no hay datos de fidelidad para el resto de idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (versión referenciada): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
