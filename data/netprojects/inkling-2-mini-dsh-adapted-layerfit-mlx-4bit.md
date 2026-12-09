# netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Inkling 2 Mini, en su variante adaptada al DeepSeek Harness (dsh) y publicada por el usuario netprojects. El modelo base es harness-hub/Inkling-2-Mini-dsh-adapted, una adaptacion del Inkling 2 Mini de Thinking Machines Lab, que segun la model card es un modelo multimodal de tipo image-text-to-text orientado a tareas de agente y continuacion de herramientas.

La relevancia de esta publicacion es practica: empaqueta los 96 tensores de atencion adaptados del modelo base, los fusiona y los recuantiza al formato LayerFit estandar, de modo que no se necesita un adaptador separado. El resultado es un paquete autocontenido de 26.388.641.280 parametros (unos 26,4 mil millones) en safetensors, con un tamano de repositorio de 17,2 GB, pensado para ejecutarse con la libreria MLX en hardware Apple Silicon.

La model card indica que el paquete paso una prueba local de imagen con MLX-VLM y un test de continuacion de herramientas a dos turnos via API. No obstante, el cliente DeepSeek Harness y la decodificacion especulativa no fueron probados, y los smoke tests locales no constituyen una certificacion del cliente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; familia Inkling 2 Mini) |
| Parametros totales | 26.388.641.280 (26,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta variante); el autor publica tambien 3 bits, 2,5 bits con vision 4 bits y 2 bits text-only en MLX, y GGUF Q3_K_M / Q4_K_M / Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existen variantes GGUF del mismo autor |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que pertenece a la familia Inkling 2 Mini de Thinking Machines Lab y de que es un modelo multimodal image-text-to-text. No se especifica si emplea un transformer denso, MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO.

El trabajo tecnico documentado en esta publicacion es la adaptacion al DeepSeek Harness: se fusionaron 96 tensores de atencion adaptados y se recuantizaron al layout LayerFit estandar en 4 bits. Segun la model card, el paquete resultante supero un smoke test de imagen con MLX-VLM y una prueba de continuacion de herramientas a dos turnos via API. La decodificacion especulativa no fue probada.

## Capacidades

- Generacion de texto conversacional en formato multimodal (image-text-to-text).
- Procesamiento de imagenes junto con texto, segun el pipeline declarado.
- Continuacion de herramientas (tool continuation) a dos turnos, verificada en un test de API segun la model card.
- Uso como modelo de agente dentro del ecosistema DeepSeek Harness, aunque el cliente no fue certificado por el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito, vision adicional o audio: no disponibles.

## Casos de uso

- Prototipado local en Apple Silicon: el paquete MLX 4 bits permite ejecutar un modelo de 26,4 B en equipos con memoria unificada, usando `mlx_vlm.server` para levantar un endpoint local de pruebas.
- Asistentes conversacionales con imagen: al ser image-text-to-text, puede recibir una captura o diagrama y responder preguntas sobre ella en un flujo de chat.
- Agentes con llamada a herramientas: el test de continuacion a dos turnos sugiere uso en pipelines donde el modelo emite una llamada a herramienta y procesa su resultado en el siguiente turno.
- Evaluacion de adaptaciones DeepSeek Harness: util para investigadores que quieran comparar la variante adaptada frente al modelo base sin gestionar adaptadores separados.
- Despliegue de bajo consumo en portatiles: la variante 2,5 bits con vision 4 bits y la 2 bits text-only del mismo autor permiten ajustar el equilibrio entre calidad y memoria.
- Servicio local de inferencia multimodal: mediante `mlx_vlm.server` se puede exponer el modelo en `127.0.0.1:8000` para integrarlo en herramientas de desarrollo.
- Pruebas de regresion de cuantizacion: comparar esta version 4 bits con las variantes 3 y 2,5 bits del mismo autor para medir la degradacion en tareas de vision y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un smoke test de imagen y un test de continuacion de herramientas a dos turnos, sin metricas numericas.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 17,2 GB en 4 bits; se necesita memoria unificada suficiente para cargar los pesos mas el estado de inferencia (orientativamente 20-24 GB o mas).
- Hardware objetivo: Apple Silicon con MLX; la libreria mlx no esta pensada para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; en Mac, equipos con 24 GB o mas de memoria unificada son el objetivo razonable para esta variante de 4 bits.
- Despliegue: `mlx_vlm.server` segun la model card; tambien existen variantes GGUF del mismo autor para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit | 26,4 B | no disponible | MLX safetensors 4 bits | Apache 2.0 | Esta ficha; adaptado a DeepSeek Harness |
| Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit | 26,4 B (base) | no disponible | MLX 3 bits | Apache 2.0 | Misma familia, menor huella |
| Inkling-2-Mini-dsh-adapted-GGUF | 26,4 B (base) | no disponible | GGUF Q3_K_M / Q4_K_M / Q5_K_M | Apache 2.0 | Para llama.cpp y ecosistema GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El cliente DeepSeek Harness no fue probado; la model card advierte que los smoke tests locales no equivalen a certificacion del cliente.
- La decodificacion especulativa no fue probada.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- Solo se ha verificado un test de imagen y una continuacion de herramientas a dos turnos; la cobertura de pruebas es limitada.
- La cuantizacion a 4 bits puede degradar calidad respecto al modelo base en tareas sensibles; no se aportan metricas de esa degradacion.
- Dependencia del ecosistema MLX y de hardware Apple Silicon para esta variante concreta; para otros entornos hay que usar las variantes GGUF.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE del repositorio y las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
- Variante MLX 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit
- Variante MLX 2,5 bits con vision 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2.5bit
- Variante MLX 2 bits text-only: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2bit
- Variantes GGUF: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-GGUF
- Guia de ejecucion de Inkling: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md
