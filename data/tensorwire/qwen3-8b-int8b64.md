# tensorwire/Qwen3-8B-int8b64

## Resumen

Qwen3-8B-int8b64 es una cuantización a 8 bits del modelo Qwen/Qwen3-8B realizada por Tensorwire. Se trata de una conversión de formato propietaria del motor Tensorwire: los pesos se reorganizan en un fichero safetensors por capa (36 capas más un fichero `skeleton.safetensors` para embeddings y cabecera de salida), con las matrices lineales y la cabecera de salida en formato int8b64 y los embeddings y las normas en FP16.

El modelo base, Qwen3-8B, es un transformer denso de 8 mil millones de parámetros desarrollado por Qwen (Alibaba Cloud), orientado a generación de texto, razonamiento, código y conversación multilingüe. La cuantización reduce el peso total del repositorio a 9,37 GB (7,80 GB en tensores int8b64 y 1,25 GB en F16), lo que facilita el despliegue en GPUs con menos memoria que los pesos BF16 originales.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes, y su utilidad práctica depende de disponer de una versión del motor Tensorwire posterior a la 1.0.3. No es un GGUF para llama.cpp ni un checkpoint cargable por transformers o vLLM en su disposición actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B); capas lineales y cabecera de salida en int8b64, embeddings y normas en FP16 |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos con un escalar FP16 por bloque) y FP16 para embeddings y normas |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, layout propietario de Tensorwire (un fichero por capa mas `skeleton.safetensors`, `chain-freeze.json`, `model.safetensors.index.json` y `MANIFEST.md5`) |

## Arquitectura y entrenamiento

El checkpoint es una conversión de `Qwen/Qwen3-8B` (revision `b968826d9c46dd6066d109eabc6255188de91218`). Los cambios aplicados por Tensorwire son tres: cuantización a int8b64 de las capas lineales y de la cabecera de salida, conversión de los tensores BF16 a FP16 (con pérdida de bits en valores muy pequeños) y reorganización de los tensores en un fichero por capa (36 ficheros `L00000.safetensors` a `L00035.safetensors`, más `skeleton.safetensors`).

El formato int8b64 almacena cada fila de una matriz de pesos dividida en bloques de 64 pesos: cada peso es un entero con signo de 8 bits y cada bloque tiene un escalar FP16. En cada fila se guardan primero todos los enteros y después los escalares. El repositorio contiene 253 tensores en int8b64 (7,80 GB) y 146 tensores en F16 (1,25 GB). No se detalla en la ficha el procedimiento de calibración ni el dataset de entrenamiento o alineamiento del modelo original, por lo que no se dispone de esa información.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline declarado: `text-generation`, con etiqueta `conversational`).
- Razonamiento y generación de código y matemáticas, heredados del modelo base Qwen3-8B; la ficha de Tensorwire no documenta capacidades específicas adicionales.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se detallan capacidades multilingües; el campo de idiomas figura como no disponible.
- No se documentan capacidades de visión, audio ni modos de razonamiento con etiquetas think.
- La único utilidad comprobable desde la ficha es la de servir como checkpoint cuantizado legible por el motor Tensorwire.

## Casos de uso

- Despliegue en entornos con motor Tensorwire: el modelo puede cargarse en máquinas con GPU de menor memoria que las necesarias para los pesos BF16, siempre que se use una versión del motor posterior a la 1.0.3.
- Verificación de integridad de artefactos de cuantización: el fichero `MANIFEST.md5` permite comprobar la integridad de la descarga con `md5sum -c`, un caso útil en pipelines de distribución de modelos.
- Investigación sobre formatos de cuantización: el layout int8b64, con bloques de 64 pesos y escalar FP16 por bloque, permite estudiar el compromiso entre tamaño (7,80 GB en int8b64 frente a los pesos completos) y fidelidad numérica.
- Prototipado de inferencia de Qwen3-8B en cuantización de 8 bits: permite evaluar diferencias de salida del modelo base en aplicaciones de generación de texto y conversación.
- Entorno de reproducción de benchmarks: dado que las puntuaciones del modelo original no aplican a esta forma cuantizada, sirve para medir la degradación numérica reproducible sobre el mismo modelo.
- Pruebas de compatibilidad de herramientas: el repositorio puede usarse para verificar qué lectores de safetensors abren el layout sin necesidad del motor propietario; la ficha advierte de que solo los `.safetensors` se abren en un lector genérico, pero no se pueden cargar como modelo en transformers ni vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha de Tensorwire indica expresamente que las puntuaciones de la model card original pertenecen al modelo original y no a esta conversión.

## Requisitos de hardware

- Tamaño del repositorio: 9,37 GB (7,80 GB en int8b64, 1,25 GB en F16). No se dispone de una estimación de VRAM específica para la inferencia con el motor Tensorwire.
- No se indican GPUs recomendadas en la información proporcionada.
- No se confirma si el modelo cabe en GPU de consumo; depende del requisito de memoria del motor Tensorwire, que no se detalla.
- Opciones de despliegue: solo el motor Tensorwire, en una versión posterior a la 1.0.3. No es compatible con llama.cpp, GGUF, Ollama, TGI, vLLM ni transformers como carga de modelo; para esos programas debe usarse el repositorio `Qwen/Qwen3-8B`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Motor de inferencia | Licencia |
|---|---|---|---|---|---|
| tensorwire/Qwen3-8B-int8b64 | No verificado | No disponible | safetensors (layout Tensorwire, int8b64 y FP16) | Tensorwire > 1.0.3 | Apache-2.0 |
| Qwen/Qwen3-8B | 8B (modelo base) | No disponible en la información proporcionada | safetensors BF16 original | transformers, vLLM y otros | Apache-2.0 |
| Alternativas GGUF de Qwen3-8B | 8B (modelo base) | No disponible | GGUF | llama.cpp, Ollama | Apache-2.0 |

No se dispone de datos de rendimiento que permitan comparar puntuaciones de benchmarks entre estas opciones.

## Limitaciones y advertencias

- Los pesos de 8 bits son cercanos a los originales, pero no idénticos; las respuestas pueden diferir respecto al modelo original.
- La conversión de los tensores BF16 a FP16 introduce pérdida de bits en valores muy pequeños.
- Las puntuaciones de la model card original corresponden al modelo original y no a esta cuantización.
- El layout requiere el motor Tensorwire. Las versiones 1.0.3 y anteriores no lo cargan; transformers y vLLM no pueden cargarlo como modelo.
- El modelo no es un GGUF y no sirve para llama.cpp ni Ollama.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos, y se remite a las limitaciones de la model card original de Qwen3-8B.
- Licencia Apache-2.0 con la línea de copyright de Alibaba Cloud en el fichero `LICENSE`; la modificación es obra de Tensorwire y Qwen no la ha revisado.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parámetros no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/Qwen3-8B-int8b64
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revision de origen citada: `b968826d9c46dd6066d109eabc6255188de91218`
