# zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28

## Resumen

Qwen3.5-0.8B-WSP-Coding-v28 es una edicion experimental de pesos del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario zzzmahesh. No se trata de un fine-tuning convencional: el autor aplica una tecnica de "weight-space programming" (edicion directa en el espacio de pesos) que modifica un unico tensor, la proyeccion final del bloque MLP de la capa 23 (down_proj), sin reentrenar la red completa. El modelo conserva la arquitectura, el tokenizador y la licencia del base, y solo altera aproximadamente el 2,017 % de la matriz de ese tensor.

El problema que aborda es el bajo rendimiento del modelo base en una tarea concreta de programacion controlada: un flujo de dos archivos en Python y Java con seleccion de fichero, generacion de expresiones de retorno y eleccion de parches. Segun la model card, la edicion eleva el resultado de 2/16 a 8/16 proyectos resueltos en la configuracion principal, con reproduccion individual de los 6 veredictos modificados y un p-valor de 0,03125. Es, por tanto, un artefacto de investigacion sobre interpretabilidad y edicion de modelos, no un modelo general mejorado.

Su relevancia es metodologica: demuestra que una correccion supervisada y sin gradientes sobre un solo tensor puede cambiar de forma medible el comportamiento en una tarea estrecha, con trazabilidad exacta mediante hashes SHA-256. El repo pesa 1,8 GB y contiene un checkpoint completo en safetensors, ademas del tensor de reemplazo aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (familia Qwen3_5 de Transformers), edicion puntual de un tensor down_proj |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor usa BF16 en el study) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint inmutable de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) y mantiene intacta su arquitectura. La unica diferencia es la sustitucion del parametro `model.language_model.layers.23.mlp.down_proj.weight`, que el autor identifica como "una correccion supervisada sin gradientes en una proyeccion residual final". El ajuste se realiza sobre 18 operaciones en Python y Java, con ocho operaciones por lenguaje que seleccionan entre correcciones de margen vectoriales y escalares en los gaps 1 y 4. La configuracion elegida, `vector4`, pasa de 96 a 111 tokens correctos con teacher forcing sobre 136, con un cambio relativo de la matriz del 2,017 %.

El flujo experimental evalua la tarea con un controlador: el modelo elige un fichero entre tres, genera dos expresiones de retorno con un limite de 20 tokens por expresion y selecciona un parche entre tres opciones tras cada fallo visible. Existen ademas dos comprobaciones adicionales que el autor reporta sin exito: insercion de dos fallos en h11 0.16.0 y dos en FastCSV 2.2.2, con un modelo de stock, editado y publicado que no superan ninguna de las dos reparaciones; y tool calling nativo con thinking desactivado, donde el editado obtiene 2/4, el publicado 1/4 y el stock 3/4. La model card advierte explicitamente de que los resultados son exploratorios y sensibles al mix de tareas, al layout de batch y al orden de opciones.

## Capacidades

- Generacion de texto y conversacion en el pipeline `text-generation`.
- Tarea de codigo controlada: seleccion de archivo entre tres, generacion de expresiones de retorno y eleccion de parche entre tres opciones, evaluada en Python y Java.
- Soporte de tool calling nativo: evaluado con thinking desactivado y puntuacion por nombre, argumento y estado de stop (2/4 para la edicion, 1/4 para la version publicada, 3/4 para el stock).
- Capacidad de imagen-texto declarada por el tag `image-text-to-text`, pero no evaluada: el autor indica que "solo se evaluo la ruta de texto".
- Modo de razonamiento con etiquetas think, presente en la familia Qwen3.5 y desactivado en las pruebas de tool calling.
- Multi-step reasoning: no demostrado fuera del flujo con controlador y bucle de reintentos acotado.

## Casos de uso

- Estudio reproducible de edicion de pesos: el tensor aislado permite verificar dos hashes SHA-256 (base y editado) y aplicar solo el reemplazo sobre el modelo original con `AutoModelForCausalLM`, lo que permite auditar el efecto de una unica modificacion sin cargar un checkpoint completo.
- Investigacion en interpretabilidad y circuitos: al localizar el cambio en una unica proyeccion residual (`layers.23.mlp.down_proj`), el modelo sirve para estudiar como una correccion escalar o vectorial de bajo rango altera las probabilidades de salida en una tarea acotada.
- Reparacion de codigo con menu de parches: en entornos donde el sistema puede ofrecer tres candidatos y re-ejecutar tras cada fallo, el modelo selecciona el parche correcto con una tasa del 50 % en la tarea de 16 disenos, el doble que el base.
- Validacion de pipelines de test y reintentos: el bucle de test-retry acotado y la exigencia de coincidir con el conteo de tests limpios (78 en h11 y 173 en FastCSV) convierten al modelo en banco de pruebas para agentes de reparacion en CI.
- Prototipado docente de tecnicas de weight-space programming: el repositorio contiene `wsp.json` con hashes y trazas por brazo en `wsp/`, lo que permite reproducir y criticar el metodo en un curso de posgrado o un articulo.
- Experimentos de alineacion de evaluacion: la comprobacion de drift de next-token sobre prefijos no relacionados (control changes 1/8 en la edicion frente a 0/8 en stock y 5/8 en la publicada) mide el efecto colateral de una edicion puntual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la tarea de flujo controlado de dos archivos:

| Pesos | Python /8 | Java /8 | Total /16 | Sin reintentos /16 | Fichero provisto /16 | First modules /32 | Control changes /8 |
|---|---|---|---|---|---|---|---|
| Stock | 2 | 0 | 2 | 0 | 8 | 11 | 0 |
| Public v4 | 2 | 1 | 3 | 1 | 7 | 11 | 5 |
| WSP v28 | 4 | 4 | 8 | 2 | 14 | 16 | 1 |

Adicionalmente: con tres ordenes distintos de ficheros, el stock resuelve [2, 4, 2] y la edicion resuelve [8, 7, 8]. El p-valor sin ajuste del test de sign-flip emparejado sobre ocho grupos de diseno es 0,03125. En tool calling nativo con thinking desactivado: edit 2/4, published 1/4, stock 3/4. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 1,8 GB solo para pesos, mas cache KV; con cuantizacion de 8 bits se situaria en torno a 0,9 GB y en 4 bits en torno a 0,5 GB (estimaciones basadas en los 873 M de parametros, no cifras publicadas).
- Cuerpo superior: cabe ampliamente en cualquier GPU de consumo de gama de entrada (RTX 3060 6-8 GB, RTX 4060 8 GB), en iGPU con suficiente RAM y en CPU.
- GPU recomendadas por el autor: ninguna; el study se ejecuto en CPU con BF16 y Transformers 5.22.2, PyTorch 2.15.0.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(repo, dtype="auto")`; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints. No se reportan conversiones a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea objetivo (/16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (stock) | 873,4 M | no disponible | 2 | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-WSP-Naming-Python-Repair-v4 | 873,4 M | no disponible | 3 | apache-2.0 | Hugging Face (revision fijada) |
| Qwen3.5-0.8B-WSP-Coding-v28 | 873,4 M | no disponible | 8 | apache-2.0 | Hugging Face |

Otros modelos comparables de la misma categoria (0,5-1 B en safetensors orientados a codigo) no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que los resultados "no establecen una mejora general de codigo o de agente"; son ocho disenos en Python y Java con controlador y parches sugeridos.
- En reparacion de proyectos reales (FastCSV y h11) el modelo editado no supera ninguno de los dos casos, igual que stock y la version publicada.
- El modelo pierde capacidad en tool calling nativo: 2/4 frente a 3/4 del stock.
- La edicion introduce drift de next-token sobre prefijos no relacionados (1/8 control changes frente a 0/8 del stock), lo que indica efectos colaterales fuera de la tarea.
- Comparaciones exploratorias sensibles al mix de tareas, al layout de batch y al orden de opciones; el p-valor de 0,03125 es sin ajuste por multiplicidad.
- El rendimiento multimodal es desconocido: solo se evaluo la ruta de texto.
- Idiomas soportados, longitud de contexto y cuantizaciones no estan documentados en la ficha del repositorio.
- Licencia Apache 2.0 heredada, pero los creadores originales de Qwen3.5 no respaldan esta modificacion independiente; conviene reflejarlo en usos derivados.
- Repositorio con 0 descargas y 0 likes en la informacion disponible: no hay validacion externa de la comunidad.
- Riesgo de alucinacion no cuantificado; el autor no reporta evaluaciones de factibilidad ni de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Release anterior V4: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Python-Repair-v4/tree/8c03ff71ae458db9d18fbbe3b97f3cd0efa8a740
- Metadatos y hashes del experimento: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28/blob/main/wsp.json
- Trazas y casos por brazo: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28/tree/main/wsp
- Tensor de reemplazo aislado: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28/blob/main/wsp/replacement.safetensors
- Licencia: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Coding-v28/blob/main/LICENSE
