# Shiftedx/Qwen4-35B-A3B-MLX-Quality

## Resumen

Qwen4-35B-A3B MLX Quality es una cuantizacion comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Shiftedx y empaquetada especificamente para MLX, el framework de Apple para ejecutar modelos en silicio de la serie M. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto, disenado para tareas de generacion y razonamiento sobre contenido visual y textual. Esta version concreta aplica una receta de cuantizacion mixta bautizada como "Quality", que combina capas en 4 bits, 6 bits, 8 bits y BF16 segun la sensibilidad de cada modulo.

La relevancia de esta ficha radica en que permite ejecutar localmente en un Mac con Apple Silicon un modelo MoE de gran tamano con vision integrada, algo que hasta hace poco requeria hardware de datacenter. El repositorio pesa 33,3 GB y declara 55.964.637.075 parametros en los tensores safetensors, aunque la nomenclatura del modelo base ("35B-A3B") sugiere 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token; la discrepancia entre ambas cifras no queda aclarada en la informacion disponible.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para despliegue mediante MLX-VLM con un servidor compatible con la API de OpenAI. Es una opcion a considerar para desarrolladores que trabajan en ecosistema Apple y necesitan inferencia multimodal local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con torre de vision y proyecciones recurrentes |
| Parametros totales | 55.964.637.075 (safetensors); el nombre del modelo base indica 35B |
| Parametros activos | Aproximadamente 3B segun la nomenclatura "A3B" del modelo base (no confirmado en la model card) |
| Longitud de contexto | No disponible (el ejemplo de servidor usa --max-kv-size 65536) |
| Tipos de cuantizacion | 4-bit affine grupo 64 (pesos de lenguaje), 8-bit affine (routers elegibles), 6-bit (120 modulos de expertos compartidos), 8-bit (142 modulos reconstruidos), BF16 (60 proyecciones de entrada recurrentes y torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades de vision, tal como indica el pipeline image-text-to-text y la presencia de una torre de vision en el checkpoint. La model card menciona explicitamente "shared-expert modules", "routers" y "recurrent input projections", lo que confirma una arquitectura MoE con enrutamiento por token y componentes recurrentes en las proyecciones de entrada. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion principal de esta publicacion no esta en el entrenamiento sino en la receta de cuantizacion. El autor reconstruye 142 modulos a 8 bits, 120 modulos de expertos compartidos a 6 bits y 60 proyecciones de entrada recurrentes a BF16 directamente desde el checkpoint original, mientras que los pesos de lenguaje usan 4 bits con grupo 64 y las tablas n-gram PLE usan grupo 32. La torre de vision conserva la precision del modelo fuente. El autor indica que el modelo paso una carga estricta (strict load) y que los hashes de los 33 shards de origen coinciden con la release oficial de Qwen. Tambien se menciona que el checkpoint fuente incluye pesos MTP (multi-token prediction) nativos, aunque este paquete es autorregresivo y no los incorpora.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes y texto como entrada y genera respuestas textuales.
- Procesamiento de imagenes: incluye torre de vision a precision original, adecuada para descripcion, VQA y extraccion de informacion de documentos.
- Tool calling: el servidor OpenAI-compatible incluido habilita llamadas a herramientas mediante el formato XML de Qwen, segun la model card.
- Razonamiento multi-paso y uso como agente: la naturaleza MoE con expertos compartidos y el soporte de tool calling permiten flujos agenticos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no se menciona explicitamente en la model card; no disponible.
- Decodificacion con MTP: los pesos MTP existen en el checkpoint fuente pero no se incluyen en este paquete autorregresivo.

## Casos de uso

- Asistente local en Mac para analisis de documentos: el modelo puede recibir capturas o imagenes de documentos y responder preguntas sobre su contenido, aprovechando la torre de vision a precision completa y la ventana de contexto configurable (hasta 65.536 tokens en el ejemplo del servidor).
- Automatizacion de soporte tecnico con imagenes: un usuario envia una captura de pantalla de un error y el modelo identifica el problema y propone pasos de resolucion, con capacidad de multi-turno.
- Prototipado de agentes con tool calling: el servidor OpenAI-compatible permite conectar el modelo a funciones externas (busqueda, calculo, APIs) mediante el formato XML de Qwen, util para construir agentes de automatizacion en local.
- Generacion de codigo asistida por capturas: el modelo puede interpretar diagramas, esquemas de UI o fragmentos de codigo en imagen y generar codigo correspondiente, integrable en editores o pipelines de desarrollo.
- Investigacion en vision-lenguaje: al ser una cuantizacion de un MoE grande ejecutable en hardware consumer Apple, sirve para experimentar con tecnicas de cuantizacion mixta y evaluar su impacto en tareas multimodales.
- Despliegue de un endpoint privado sin nube: con MLX-VLM server se puede exponer una API compatible con OpenAI en 127.0.0.1, lo que permite integrar el modelo en aplicaciones internas sin enviar datos a terceros.
- Analisis de imagenes medicas o tecnicas de baja criticidad: para tareas de triaje o descripcion preliminar donde la revision humana sea obligatoria, siempre que se validen los sesgos y la precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 33,3 GB en safetensors 4-bit; se recomienda al menos 48 GB de memoria unificada para cargar el modelo con margen para KV cache (el ejemplo usa --max-kv-size 65536, lo que incrementa el consumo).
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). No es compatible de forma nativa con CUDA; MLX esta disenado para Apple Silicon.
- Cabe en consumer GPU: en el ecosistema Apple, si en configuraciones de 64 GB o superiores; en GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe en esta cuantizacion sin tecnicas adicionales de offload, y ademas requeriria otra ruta de ejecucion distinta de MLX.
- Opciones de despliegue: MLX-VLM (revision bb22412 con el parche qwen4-native-processor.patch incluido), servidor OpenAI-compatible de MLX-VLM. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX Quality (esta ficha) | 55,96B en safetensors (35B nominal) | No disponible (ejemplo 65.536) | Imagen-texto | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B (original) | 35B nominal, ~3B activos | No disponible | Imagen-texto | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-32B | 32B | 128K | Imagen-texto | Apache 2.0 | Hugging Face |
| Llama 3.2 90B Vision | 90B | 128K | Imagen-texto | Llama 3.2 Community | Hugging Face |

La comparativa con Qwen2.5-VL-32B y Llama 3.2 90B Vision se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una jerarquia objetiva.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al ser una cuantizacion de un modelo base de Qwen, hereda los sesgos del entrenamiento original, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo multimodal, puede producir descripciones erroneas de imagenes, especialmente en documentos densos o de baja calidad.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; los idiomas soportados no estan documentados. El ejemplo de servidor limita la KV cache a 65.536 tokens, lo que puede truncar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los componentes de vision por si hubiera terminos adicionales no reflejados en esta ficha.
- Caveats de produccion: el paquete depende de una revision concreta de MLX-VLM (bb22412) y de aplicar un parche manual para el procesador nativo y el tool calling; no es un despliegue plug-and-play. Ademas, la cuantizacion mixta puede degradar ligeramente la precision frente al BF16 original, y no se han publicado evaluaciones que lo cuantifiquen.
- Compatibilidad: solo MLX/Apple Silicon; no hay pesos GGUF ni rutas para CUDA en este repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-Quality
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mirror BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B/tree/9b467e7598180d34a90bd4af55f7720b514627ab
- Revision de Qwen usada como referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Commit de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
