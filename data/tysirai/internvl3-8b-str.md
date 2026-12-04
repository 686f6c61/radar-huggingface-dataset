# tysirai/InternVL3-8B-STR

## Resumen

InternVL3-8B-STR es un modelo alojado (hosted) publicado por el usuario tysirai en Hugging Face, especializado en reconocimiento de texto en escena (scene text recognition, STR). No se trata de un modelo entrenado desde cero, sino de un envoltorio de inferencia zero-shot sobre los pesos originales de OpenGVLab/InternVL3-8B-hf, el modelo multimodal abierto de 8 mil millones de parametros desarrollado por OpenGVLab (Shanghai AI Laboratory). El modelo recibe imagenes y devuelve dos salidas: las etiquetas de texto reconocidas y un indicador booleano de limpieza del texto.

El modelo se apoya en la arquitectura InternVL3, un transformer multimodal que combina un codificador visual con un modelo de lenguaje de la familia Qwen, descrito en el paper de Zhu et al. (arXiv:2504.10479, 2025). La propuesta de esta ficha concreta es empaquetar ese modelo bajo la interfaz del ecosistema TysirAI para la tarea str/recognition, con decodificacion greedy y un limite de 16 tokens nuevos por respuesta.

Es relevante ahora porque demuestra el patron de reutilizacion de pesos abiertos para tareas especificas mediante envoltorios ligeros, sin reentrenamiento. Sin embargo, el repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB, lo que indica que los pesos no se copian: se cargan desde el repositorio original en un commit fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + LLM Qwen), segun InternVL3 |
| Parametros totales | 8 mil millones (heredados de InternVL3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 en la configuracion de referencia; otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen license) para los pesos; Apache-2.0 para el codigo |
| Formato de pesos | safetensors (cargados desde OpenGVLab/InternVL3-8B-hf en el commit 259a3b64a146) |

## Arquitectura y entrenamiento

El modelo subyacente, InternVL3-8B, es un transformer multimodal que empareja un codificador visual con un modelo de lenguaje de la familia Qwen. El paper de referencia (Zhu et al., 2025) describe recetas avanzadas de entrenamiento y de test-time para modelos multimodales abiertos. Esta ficha concreta no aporta informacion adicional sobre la composicion del dataset de entrenamiento: la model card indica explicitamente que los datos de entrenamiento son "undisclosed" (no divulgados).

No hay innovaciones tecnicas propias de esta publicacion: se trata de un uso zero-shot de los pesos originales. La unica configuracion especifica documentada es la del estudio DeepTextRecognition (DTR): decodificacion greedy, un maximo de 16 tokens nuevos, pesos en bfloat16 y eliminacion de espacios en blanco y de los caracteres "'.,\!? en ambos extremos de la respuesta. La fidelidad de las salidas se valido en una GPU NVIDIA L4 en bfloat16, con tolerancias atol=0 y rtol=0 para la salida `text:labels`.

## Capacidades

- Reconocimiento de texto en escena (scene text recognition): recibe una imagen y devuelve las etiquetas de texto detectadas.
- Salida de limpieza de texto: devuelve un tensor booleano `text:clean` por muestra.
- Procesamiento multimodal de imagenes como entrada principal.
- Inferencia zero-shot sin ajuste fino sobre los pesos de InternVL3-8B.
- Decodificacion greedy con limite de 16 tokens nuevos por respuesta.
- Capacidades generales heredadas de InternVL3-8B (razonamiento visual, descripcion de imagenes, etc.), aunque no estan documentadas ni garantizadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede extraer etiquetas de texto de imagenes de documentos y devolver el texto limpio, adecuado para pipelines de OCR en digitalizacion masiva.
- Lectura de carteles y senalizacion en imagenes: util para sistemas de navegacion asistida o inventariado urbano que necesiten reconocer texto en fotografias.
- Extraccion de texto en capturas de pantalla: integrable en herramientas de accesibilidad o de automatizacion de flujos que procesen capturas y necesiten las etiquetas textuales.
- Preprocesado en pipelines de vision por computador: la salida booleana `text:clean` permite filtrar imagenes con texto legible antes de etapas posteriores de analisis.
- Procesamiento de imagenes de productos y etiquetas: reconocimiento de texto en envases o etiquetas para catalogacion automatica, con la ventaja de la inferencia zero-shot sin entrenamiento adicional.
- Prototipado rapido de tareas STR: al cargarse los pesos desde el repositorio original mediante `tysirai.load`, se puede evaluar rapidamente el comportamiento del modelo en un dominio concreto antes de invertir en un ajuste fino.
- Investigacion en reconocimiento de texto: util como linea base zero-shot para comparar con modelos especializados en STR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos en bfloat16 de 8 mil millones de parametros, se estima un minimo de aproximadamente 16 GB solo para los pesos, mas memoria para activaciones y el codificador visual.
- GPU recomendadas: la validacion de fidelidad se realizo en una NVIDIA L4. Por tamano, cabria esperar GPUs de 24 GB o mas (RTX 4090, A100, H100), aunque no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente en tarjetas con 24 GB o mas en bfloat16, pero no confirmado en la informacion disponible.
- Opciones de despliegue: el modelo se carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/InternVL3-8B-STR@v1")`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/InternVL3-8B-STR | 8B | no disponible | STR zero-shot | other (Qwen license) | Hugging Face (hosted, pesos externos) |
| OpenGVLab/InternVL3-8B-hf | 8B | no disponible | Multimodal general | other (Qwen license) | Hugging Face |
| Otros modelos STR especializados | no disponible | no disponible | STR | no disponible | no disponible |

La comparativa con alternativas especializadas en reconocimiento de texto en escena no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar los pesos de InternVL3-8B, podria presentar los sesgos del modelo base.
- Riesgo de alucinacion: un VLM puede generar texto inexistente en la imagen, especialmente con decodificacion greedy y respuestas limitadas a 16 tokens.
- Limitaciones de contexto o idioma: no disponibles; el limite de 16 tokens nuevos restringe la longitud de las respuestas.
- Restricciones de licencia: los pesos usan la Qwen license (other), lo que puede imponer condiciones para uso comercial; el codigo es Apache-2.0. Los datos de entrenamiento no se divulgan.
- Caveat de produccion: la fidelidad se valido en una NVIDIA L4 en bfloat16; un VLM puede responder de forma distinta en otro dispositivo o version de libreria.
- El repositorio no copia los pesos: depende de la disponibilidad del commit fijo 259a3b64a146 en OpenGVLab/InternVL3-8B-hf.
- El modelo tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica una madurez y validacion limitadas por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-STR
- Pesos originales: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Paper de referencia: https://arxiv.org/abs/2504.10479 (Zhu et al., InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models, 2025)
