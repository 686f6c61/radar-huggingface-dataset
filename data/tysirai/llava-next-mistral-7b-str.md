# tysirai/LLaVA-NeXT-Mistral-7B-STR

## Resumen

LLaVA-NeXT-Mistral-7B-STR es un paquete de despliegue alojado publicado por TysirAI que expone el modelo vision-lenguaje LLaVA-NeXT (variante Mistral-7B) para la tarea de reconocimiento de texto en escena (scene text recognition, STR). No se trata de un modelo entrenado desde cero: el repositorio no contiene pesos propios (tamano del repo 0.0 GB) y la propia model card indica que carga los pesos originales de `llava-hf/llava-v1.6-mistral-7b-hf` en el commit `2424fdd47412` sin copiarlos. Es, por tanto, un envoltorio de inferencia con una interfaz fija de entrada y salida.

El modelo subyacente es LLaVA-NeXT sobre Mistral-7B, un transformer decoder-only de aproximadamente 7.000 millones de parametros con un adaptador visual que proyecta las caracteristicas de un codificador de vision al espacio de embeddings del LLM. La tarea empaquetada es el reconocimiento de texto en imagenes en modo zero-shot, con decodificacion greedy, un maximo de 16 tokens nuevos y pesos en bfloat16, siguiendo los ajustes del estudio DeepTextRecognition (DTR).

Su relevancia es acotada pero concreta: ofrece una via estandarizada para invocar reconocimiento de texto en imagenes sin gestionar manualmente el pipeline de LLaVA-NeXT, con una interfaz declarada (entrada `images`, salidas `text:labels` y `text:clean`) y una verificacion de fidelidad documentada. No hay descargas ni likes registrados, y la fecha de creacion indicada es 2026-12-04.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-NeXT (VLM): codificador visual + proyector + LLM Mistral-7B |
| Parametros totales | no disponible (el modelo base Mistral-7B tiene ~7.000 M; el total con vision no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la fidelidad se verifico en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | no se copian pesos en el repo; se cargan desde `llava-hf/llava-v1.6-mistral-7b-hf` (safetensors en el repo original) |

## Arquitectura y entrenamiento

El modelo subyacente sigue la arquitectura LLaVA-NeXT: un codificador de vision que extrae caracteristicas de la imagen, un proyector que las alinea con el espacio de embeddings de un LLM decoder-only (Mistral-7B) y el propio LLM que genera la respuesta textual condicionada por los tokens visuales. La model card no detalla la composicion del dataset de entrenamiento ("training data: undisclosed") ni el numero de tokens, ni si hubo RLHF o DPO.

No hay entrenamiento adicional en este repositorio: se trata de un uso zero-shot del checkpoint `llava-hf/llava-v1.6-mistral-7b-hf` (commit `2424fdd47412`) aplicado a reconocimiento de texto en escena. Los ajustes de inferencia documentados son decodificacion greedy, maximo de 16 tokens nuevos, pesos en bfloat16 y eliminacion de espacios en blanco y de los caracteres `'.,\!?` en ambos extremos de la respuesta. La fidelidad se valido en una GPU NVIDIA L4 en bfloat16, con tolerancias `atol=0` y `rtol=0` para la salida `text:labels`.

## Capacidades

- Reconocimiento de texto en escena (STR) sobre imagenes, devolviendo etiquetas de texto (`text:labels`).
- Salida booleana de limpieza por muestra (`text:clean`), indicando si el texto reconocido supera el proceso de normalizacion.
- Procesamiento por lotes: la interfaz declara dimension de batch `B` en entrada y salidas.
- Capacidades heredadas del VLM base: descripcion de imagenes, razonamiento visual y respuesta a preguntas sobre imagenes (no es el foco del paquete).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicionales: no disponible; la unica modalidad de entrada declarada es imagen.

## Casos de uso

- Digitalizacion de carteles y rotulos: el paquete recibe una imagen y devuelve el texto detectado en una sola llamada, adecuado para pipelines de inventario de senalizacion urbana o retail.
- Extraccion de texto de capturas de pantalla en herramientas internas: con decodificacion greedy y limite de 16 tokens, encaja en textos cortos de interfaz (etiquetas, botones, titulares).
- Preprocesado para OCR en lote: la salida `text:clean` permite filtrar respuestas que no pasan la normalizacion antes de enviarlas a un sistema posterior.
- Prototipado rapido de funciones de lectura de texto: la interfaz `tysirai.load(...)` con entrada `images` reduce el trabajo de integracion frente a montar el pipeline de LLaVA-NeXT manualmente.
- Verificacion de calidad de OCR clasico: usar el modelo como referencia zero-shot para contrastar con un motor OCR determinista en conjuntos de validacion.
- Investigacion en reconocimiento de texto en escena: el paquete reproduce los ajustes del estudio DTR (greedy, 16 tokens, bfloat16, limpieza de caracteres), lo que facilita comparaciones reproducibles.
- Anotacion asistida de datasets de imagen con texto: generar etiquetas preliminares que luego se revisan manualmente, aprovechando el procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la fidelidad de la salida `text:labels` frente al conjunto `fidelity`, con `atol=0` y `rtol=0`, verificada en una NVIDIA L4 en bfloat16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un VLM de ~7.000 M en bfloat16 se requiere del orden de 14-16 GB solo para pesos, mas memoria para activaciones y el codificador visual.
- GPU validadas: NVIDIA L4 (bfloat16) segun la model card.
- GPU recomendadas: no declaradas; por tamano, encajan A100, H100, L4 y, en consumer, RTX 4090 (24 GB) en bfloat16.
- Cabe en GPU consumer: previsiblemente en RTX 4090 y RTX 3090 (24 GB); en GPUs de 16 GB requeriria cuantizacion, no documentada para este paquete.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-STR@v1")`); para el modelo base, vLLM, TGI o llama.cpp no se mencionan en la informacion.
- Latencia y throughput: no disponibles. La model card advierte que un VLM puede responder de forma distinta en otro dispositivo o version de libreria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-NeXT-Mistral-7B-STR (este) | ~7.000 M (base) | no disponible | STR zero-shot empaquetado | Apache-2.0 | Repo TysirAI, 0 descargas |
| llava-hf/llava-v1.6-mistral-7b-hf | ~7.000 M | no disponible | VLM general | Apache-2.0 | Hugging Face, checkpoint original |
| Otros VLM de ~7B para OCR/STR | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de STR no esta disponible en la informacion proporcionada. La diferencia principal frente al checkpoint original es el empaquetado de tarea y la interfaz fija, no el modelo en si.

## Limitaciones y advertencias

- No es un modelo nuevo: reutiliza pesos de `llava-hf/llava-v1.6-mistral-7b-hf`; cualquier limitacion del VLM base se hereda.
- Datos de entrenamiento no divulgados ("undisclosed"), lo que impide evaluar sesgos de dominio o de idioma.
- Salida limitada a 16 tokens nuevos con decodificacion greedy: inadecuado para textos largos o parrafos.
- La limpieza elimina espacios en blanco y los caracteres `'.,\!?` en los extremos, lo que puede alterar etiquetas legitimas que empiecen o terminen con esos caracteres.
- Riesgo de alucinacion inherente a los VLM: el modelo puede generar texto plausible no presente en la imagen.
- Fidelidad verificada solo en NVIDIA L4 con bfloat16; resultados distintos en otro hardware o version de libreria.
- Sin descargas ni likes registrados y con fecha de creacion futura (2026-12-04): madurez y soporte no verificables.
- Licencia Apache-2.0 declarada para codigo y pesos, pero la procedencia de los datos de entrenamiento queda sin aclarar, lo que conviene revisar antes de un uso comercial regulado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-STR
- Pesos originales: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Commit de los pesos originales: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf/tree/2424fdd47412fccc66d91719126b420e9fbd7065
- Paper / blog de LLaVA-NeXT: https://llava-vl.github.io/blog/2024-01-30-llava-next/
