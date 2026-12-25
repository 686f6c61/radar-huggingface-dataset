# zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Routing-Repair-v29

## Resumen

`zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Routing-Repair-v29` es un checkpoint de investigación publicado por el usuario zzzmahesh sobre el modelo base `deepseek-ai/deepseek-coder-1.3b-instruct`. No es un modelo nuevo ni un fine-tuning convencional: es una edición puntual de pesos mediante weight-space programming (WSP) en la que solo se modifica un tensor, `model.layers.23.mlp.down_proj.weight`, con el objetivo de mejorar la selección de ficheros (routing) en tareas de reparación de código. La arquitectura, el tokenizador y el resto de pesos son idénticos al modelo original de DeepSeek.

El modelo tiene 1.346.471.936 parámetros (aproximadamente 1,3 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 2,7 GB. Su relevancia es estrictamente de investigación: el autor documenta un efecto pequeño y controlado en un estudio de ocho proyectos, con un p-valor bilateral de 1,0 frente al modelo stock por proyecto, y advierte explícitamente de que el release no demuestra capacidad general de programación, uso nativo de herramientas ni ingeniería de software autónoma.

La licencia es la DeepSeek License Agreement (etiquetada como `other` en el Hub), que incluye el párrafo 5 y el Attachment A del acuerdo original, por lo que las condiciones de uso comercial heredan las restricciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia LLaMA, según el tag `llama` del Hub) |
| Parametros totales | 1.346.471.936 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (el checkpoint se publica en BF16; el ejemplo de la model card usa `dtype="auto"`) |
| Idiomas soportados | No disponibles (el Hub no declara idiomas; el modelo base está orientado a código) |
| Licencia | DeepSeek License Agreement (`other`, con `license_name: deepseek` y enlace a LICENSE) |
| Formato de pesos | safetensors (checkpoint completo de Hugging Face, compatible con `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `deepseek-coder-1.3b-instruct`: un transformer decoder-only de 1,3 mil millones de parámetros con tokenizador propio. La modificación WSP v29 no altera la arquitectura ni el tokenizador; únicamente sustituye el tensor `model.layers.23.mlp.down_proj.weight` de la capa 23. El autor indica que solo cambió un tensor y que el checkpoint se construye partiendo del modelo stock (revisión `e063262dac8366fc1f28a4da0ff3c50ea66259ca` de `deepseek-ai/deepseek-coder-1.3b-instruct`), no de la iteración previa v28.

El procedimiento de ajuste no usa entrenamiento por gradiente. Según la model card, el solver emplea 96 lookups sintéticos, las selecciones de fichero fallidas observadas, repetición de éxitos cercanos, un intervalo de guarda proyectado y un sistema lineal regularizado. Un conjunto de desarrollo retenido de 32 ejemplos seleccionó una edición protegida de un solo sitio. El panel de control independiente cambió 1 de 16 tokens siguientes. No se documentan datos de entrenamiento adicionales, número de tokens, composición del dataset ni fases de RLHF o DPO, porque el proceso no es un entrenamiento al uso.

## Capacidades

- Generación de texto y código conversacional, heredadas del modelo base `deepseek-coder-1.3b-instruct`.
- Selección de ficheros (file selection / routing) en tareas de reparación de código: elegir entre cuatro acciones candidatas (`read_file` sobre uno de cuatro ficheros) a partir de una firma corta y una descripción de ticket.
- Lectura y restauración de código en tareas de depuración con dos bugs inyectados por proyecto, cuando se le proporcionan los ficheros correctos.
- Diagnóstico de primer token en tareas de selección restringida a un menú de cuatro opciones (A, B, C, D).
- No se documenta soporte de tool calling nativo, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. El autor advierte explícitamente de que el release no establece uso nativo de herramientas ni ingeniería de software autónoma.
- Capacidades multilingües: no disponibles; el modelo base está orientado a código y el estudio cubre proyectos Python y Java.

## Casos de uso

- Investigación sobre weight-space programming: servir como checkpoint de referencia para reproducir ediciones de un solo tensor y comparar su efecto frente al modelo stock en tareas controladas de selección de ficheros.
- Enrutado de contexto en pipelines de reparación de código: usar el modelo para decidir qué fichero leer antes de invocar un modelo mayor o un escritor de parches, aprovechando la mejora documentada en el panel de recuperación (72/160 frente a 45/160 del stock).
- Evaluación de robustez de ediciones de pesos: comparar v29 con v28 y con stock en los paneles de desarrollo (20/32 frente a 10/32), lectura (31/64 frente a 19/64) y end-to-end (6/32 frente a 2/32).
- Estudio de retención de capacidades: medir si una edición puntual degrada tareas previas; en el ejercicio sintético de tres opciones de v28, cambiar el lector de v28 a v29 mantuvo 5 de 16 completaciones correctas.
- Reproducción de experimentos en CPU: el ejemplo de la model card se ejecuta con Transformers 5.22.2 y PyTorch 2.15.0 en CPU, lo que permite validar el comportamiento del primer token sin GPU.
- Banco de pruebas de selección restringida: usar el modelo para estudiar cómo se comportan los modelos pequeños cuando el espacio de salida se limita a un menú de cuatro etiquetas de un solo token.
- Docencia y análisis de técnicas WSP: ilustrar cómo un sistema lineal regularizado sobre puntuaciones de selección puede modificar el comportamiento de un LLM sin reentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (el autor los describe como un efecto de investigación pequeño y controlado):

| Pesos | Dev /32 | Reads /64 | Both fixes given files /8 | End-to-end /32 | Second batch layout /32 | Extension /8 | Retrieval /160 | JSON /8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| stock | 10 | 19 | 3 | 2 | 2 | 0 | 45 | 0 |
| v28 | 10 | 17 | 2 | 0 | 0 | 0 | 43 | 0 |
| v29 | 20 | 31 | 3 | 6 | 6 | 0 | 72 | 0 |

Datos adicionales del estudio:

- Ocho proyectos fuente con dos bugs de expresión de retorno inyectados cada uno; cuatro rotaciones por proyecto dan 32 observaciones pero solo ocho proyectos. El p-valor bilateral por proyecto frente a stock fue 1,0.
- Panel de recuperación separado: ocho definiciones reales por repositorio en diez proyectos Python y diez Java, sin generación de código. p-valores bilaterales con ajuste de Holm: 0,00073242 frente a stock y 0,00024414 frente a v28.
- Con todo el vocabulario compitiendo, el primer token libre coincidió con la letra en 47/160 para v29, 25/160 para stock y 25/160 para v28.
- Test JSON con petición de `read_file` sin enmascarado de menú: las tres variantes de DeepSeek empezaron con texto no conforme o no completaron un objeto válido (0/8).
- Uso de v29 solo para lectura y stock para escritura: 6/32 en el panel original y 0/8 en la extensión, con el escritor stock fijo.
- Retención en el ejercicio sintético de tres opciones de v28, con el camino de código de v28 fijo: 5/16 antes y 5/16 después de cambiar el lector a v29.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1,35 mil millones de parámetros, en BF16 el peso ocupa unos 2,7 GB, por lo que en cuantización de 16 bits se necesitan aproximadamente 3-4 GB de VRAM contando caché de contexto; en cuantizaciones de 8 o 4 bits el requisito baja a alrededor de 1,5-2,5 GB. Estas cifras son estimaciones basadas en el tamaño del checkpoint, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y también en A100, H100 o L4 para despliegue en servidor.
- Cabe en consumer GPU: sí, por tamaño de parámetros; el autor no publica pruebas de latencia en GPU.
- Opciones de despliegue: `transformers` (probado por el autor con Transformers 5.22.2 y PyTorch 2.15.0 en CPU), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI con resultados medidos.
- Latencia y throughput estimados: no disponibles. La model card advierte de que las puntuaciones pueden cambiar con la forma del batch o la precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-ai/deepseek-coder-1.3b-instruct (stock) | 1,35 B | No disponible | Dev 10/32, Reads 19/64, End-to-end 2/32, Retrieval 45/160 | DeepSeek License Agreement | Hugging Face, revisión fijada `e063262...` |
| zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Coding-v28 | 1,35 B | No disponible | Dev 10/32, Reads 17/64, End-to-end 0/32, Retrieval 43/160 | DeepSeek License Agreement | Hugging Face, revisión fijada `f05d7cc...` |
| zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Routing-Repair-v29 (este) | 1,35 B | No disponible | Dev 20/32, Reads 31/64, End-to-end 6/32, Retrieval 72/160 | DeepSeek License Agreement | Hugging Face |

Los tres comparten arquitectura, tokenizador y tamaño; la única diferencia es el tensor editado en la capa 23. No se dispone de comparación con otros modelos de 1,3 B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Efecto pequeño y de ámbito estrecho: la mejora se observa en selección de ficheros y recuperación en un estudio de ocho proyectos; el p-valor bilateral por proyecto frente a stock es 1,0 y el autor pide interpretar las diferencias pequeñas con cautela.
- No hay mejora en proyectos Python: la model card indica que no hubo aumento en completaciones de proyectos Python; la ganancia proviene de alcanzar los dos ficheros Gson en un repositorio Java.
- El release no establece capacidad general de programación, uso nativo de herramientas ni ingeniería de software autónoma.
- Fallo en el test JSON: las tres variantes de DeepSeek, incluida v29, empezaron con texto no conforme o no completaron un objeto JSON válido (0/8).
- Riesgo de sobreajuste al banco de pruebas: el ajuste usa 96 lookups sintéticos y las selecciones fallidas observadas; el panel de control independiente cambió 1 de 16 tokens siguientes.
- Dependencia de la forma del batch y la precisión: el autor advierte de que las puntuaciones pueden variar con la forma del batch o la precisión, y recomienda inspeccionar los logits guardados y las pruebas reales en la carpeta `wsp`.
- Restricciones de licencia: DeepSeek License Agreement con párrafo 5 y Attachment A; las condiciones de uso comercial heredan las del modelo base y deben revisarse antes de producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modelo base es un modelo de código de 1,3 B y el estudio no mide generación libre.
- Limitaciones de contexto e idioma: no disponibles; el Hub no declara idiomas y la longitud de contexto no se especifica.
- Advertencia de despliegue: para alternar fases, el autor indica cargar stock desde la revisión fijada, usar `wsp/phase.py` y el reemplazo nombrado en `wsp/replacement.safetensors` solo para la llamada de lectura, verificar antes el digest del padre y descartar las cachés de petición entre fases.
- El modelo no debe considerarse un sustituto del modelo base para tareas generales de código; el autor recomienda mantener la distinción entre lector y escritor antes de cambiar un modelo desplegado.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Routing-Repair-v29
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct
- Revisión fijada del modelo base: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct/tree/e063262dac8366fc1f28a4da0ff3c50ea66259ca
- Comparador WSP previo (v28): https://huggingface.co/zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Coding-v28
- Revisión fijada de v28: https://huggingface.co/zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Coding-v28/tree/f05d7ccc6019068785f4ea58124c661b2552d7c0
- Licencia (LICENSE en el repositorio del modelo): https://huggingface.co/zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Routing-Repair-v29/blob/main/LICENSE
