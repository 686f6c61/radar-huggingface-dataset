# whereslow-rywsl/machine-agent-org-computer-use-runtime

## Resumen

Machine Agent Org Computer Use Runtime (MCU Vision V6.2.1) es un conjunto de cuatro modelos de visión de 21.703.928 parámetros cada uno, publicados por el usuario whereslow-rywsl, orientados a la localización de controles de escritorio y a la descripción de su apariencia entre fotogramas. El problema que resuelve es el "GUI grounding": dada una captura de pantalla o un recorte RGB, el modelo devuelve cajas delimitadoras con puntuación y un vector de apariencia de 16 dimensiones utilizable como evidencia de similitud. Se distribuye en cuatro variantes (V1.1, V1.2, V1.3 y V1.4), cada una con un checkpoint FP32 y una exportación mixta INT8/FP32 para CPU en formato ONNX.

La relevancia de la ficha es acotada pero concreta: se trata de un runtime pequeño y ejecutable en CPU con ONNX Runtime, pensado para agentes de computer use que necesitan localizar elementos de interfaz en entornos de escritorio sin depender de un modelo multimodal grande. La variante V1.4 incorpora fusión de módulos y destilación con tres profesores, y la documentación recomienda empezar por V1.4 INT8 para desarrollo general y V1.1 INT8 cuando se busca la latencia mínima medida en CPU. El tamaño total del repositorio es de 1,2 GB.

No se dispone de información sobre idiomas soportados, y la model card etiqueta la inferencia como no habilitada en el Hub (`inference: false`), lo que obliga a descargar los archivos para ejecutarlos localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de visión (no se detalla la topología completa); inferencia en CPU mediante ONNX Runtime con grafos divisible (encode/condition) |
| Parametros totales | 21.703.928 por variante |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen uint8 RGB de 192x320x3 y estado recurrente de 24x40 en dos tensores (`previous`/`retention` y `memory`) |
| Tipos de cuantizacion | FP32 y exportación mixta INT8/FP32 con escalas UINT8 estáticas para activaciones y convoluciones seleccionadas con cuantización de enteros |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`vision_v6.onnx` y grafo dividido `vision_v6_encode.onnx` + `vision_v6_condition.onnx`) y checkpoint PyTorch (`weights/model.pt`) |

Otras especificaciones: tamaño del encoder cuantizado a INT8 por variante de 21,98 MiB (V1.1), 22,82 MiB (V1.2), 23,66 MiB (V1.3) y 30,19 MiB (V1.4); número de convoluciones cuantizadas a enteros de 25, 24, 22 y 18 respectivamente.

## Arquitectura y entrenamiento

La arquitectura es una red de visión por convoluciones, exportada a ONNX con dos rutas de ejecución: un único grafo (`candidate/vision_v6.onnx`) o un grafo dividido que ejecuta `vision_v6_encode.onnx` una vez por observación y reutiliza los tensores `raw`, `mid`, `instance`, `style` y `role` en `vision_v6_condition.onnx` para consultas posteriores. La salida es un tensor de cajas de forma `[1,160,9]`, con columnas 0-3 para izquierda, arriba, derecha y abajo en píxeles del modelo, columna 4 para la puntuación y el resto según el contrato descrito, además de un vector de apariencia de 16 dimensiones por caja. El estado recurrente permite encadenar observaciones de un mismo flujo mediante los tensores `previous`, `retention` y `memory`, con la entrada `topology` de forma `[1,6,24,40]` en rango 0-1 cuyos canales son positive, missing, style, veto, interaction y support.

El entrenamiento se apoya en el conjunto de datos ServiceNow/GroundCUA y se vincula al preprint arXiv:2511.07332. La variante V1.4 se describe como resultado de fusión de módulos y destilación con tres profesores. Cada carpeta FP32 incluye el checkpoint `weights/model.pt` junto con su recibo de entrenamiento, y las carpetas INT8 incluyen el registro de conversión, los tensores de recuperación de proyección y un script de reconstrucción. La carga del checkpoint se realiza con `torch.load(..., map_location="cpu", weights_only=True)` sobre `training.v621_context.ContextCandidate()` con carga estricta de estado. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO, dado que el dominio es de visión y no de generación de texto.

## Capacidades

- Localización de controles de escritorio: detección de cajas delimitadoras sobre capturas RGB de 192x320 con 160 cajas candidatas en orden de rejilla.
- Descripción de apariencia: cada caja no nula lleva asociado un vector de 16 dimensiones utilizable como evidencia de similitud entre fotogramas.
- Consulta condicionada: la entrada `topology` de 6 canales permite condicionar la detección con señales de positive, missing, style, veto, interaction y support; con ceros se obtiene detección no condicionada.
- Seguimiento entre fotogramas: estado recurrente (`previous`, `retention`, `memory`) que se propaga cuando `fresh` vale 0, con la bandera `quality` para evaluar la calidad del fotograma.
- Robusteza por variante: V1.1 orientada a enseñanza y recuperación de apariencia, V1.2 a controles pequeños y detalle fino, V1.3 a movimiento y cambios de escala, y V1.4 a fusión de módulos y destilación.
- Ejecución en CPU: exportación INT8 mixta con ONNX Runtime y activaciones UINT8 estáticas.
- No dispone de generación de texto, tool calling, capacidades de agente multi-paso, razonamiento matemático ni procesamiento de audio; la etiqueta `pipeline_tag` es `object-detection`.

## Casos de uso

- Agentes de automatización de escritorio: el modelo devuelve cajas de controles sobre una captura de 192x320 que el host reescala a las coordenadas de origen, de modo que un agente puede pulsar botones y campos de formulario sin un modelo multimodal general; la ventana de entrada reducida mantiene el coste por fotograma bajo en CPU.
- Seguimiento de controles entre fotogramas de una misma ventana: mediante el grafo dividido se ejecuta el encoder una sola vez por observación y se reutilizan las características en consultas sucesivas, reduciendo el coste de reconsultar el mismo fotograma y permitiendo llevar el estado `retention` y `memory` mientras la escena no cambie.
- Localización de controles pequeños en interfaces densas: la variante V1.2, orientada a controles pequeños y detalle fino y con 24 convoluciones enteras, es adecuada para paneles con iconos y botones de pocos píxeles.
- Detección con cambios de escala y movimiento: la variante V1.3, centrada en movimiento y cambios de escala, sirve para flujos donde la ventana se mueve o redimensiona entre capturas.
- Evaluación de regresión offline: cada carpeta FP32 y su recibo de entrenamiento permiten comparar la salida de referencia con la exportación INT8 y validar cambios de integración antes de desplegar en producción.
- Integración verificable en pipelines de CI: el repositorio publica `index.json` con `receiptSha256` y `modelSha256` y un `SHA256SUMS`, de modo que la descarga con `--revision <commit-sha>` y la verificación de huellas permiten fijar versiones reproducibles.
- Recuperación de apariencia entre escenas: los vectores de 16 dimensiones de cada caja permiten comparar la apariencia de un control detectado con la de un control conocido, útil para comprobar que un botón no ha cambiado de estilo tras una actualización de interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que la variante V1.1 INT8 presenta la latencia medida en CPU más baja entre las variantes publicadas, sin cifras concretas de latencia, throughput ni métricas de precisión como mAP o recall.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime: es el escenario principal documentado; el ejemplo oficial usa Python 3.11 o superior con NumPy, ONNX Runtime y la CLI de Hugging Face, y ejecuta con `threads=4`.
- Tamaño en disco por variante INT8: encoder de 21,98 MiB (V1.1), 22,82 MiB (V1.2), 23,66 MiB (V1.3) y 30,19 MiB (V1.4); el repositorio completo ocupa 1,2 GB al incluir los cuatro checkpoints FP32, las exportaciones INT8 y los materiales de conversión.
- VRAM estimada: no disponible; no se documenta despliegue en GPU, y los pesos estándar del repositorio son de CPU (ONNX Runtime y PyTorch con `map_location="cpu"`).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el diseño publicado es de ejecución en CPU.
- Opciones de despliegue: ONNX Runtime con el wrapper `vision_api.py` incluido; la carga del checkpoint PyTorch se hace mediante `training.v621_context.ContextCandidate()` en el repositorio de runtime. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, por tratarse de un modelo de visión y no de un modelo de lenguaje.
- Latencia y throughput: no disponible; solo la afirmación cualitativa de que V1.1 INT8 es la variante de menor latencia medida en CPU.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de detección de controles de interfaz con el mismo contrato de ejecución en CPU.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MCU Vision V6.2.1 (V1.1–V1.4) | 21.703.928 por variante | Imagen RGB 192x320 y estado recurrente 24x40 | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta | Exportación ONNX INT8 mixta y checkpoint FP32; etiqueta `inference: false` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se han encontrado en la información disponible |

## Limitaciones y advertencias

- Etiquetado de evaluación offline: cada recibo del host lleva `release: false`, por lo que los artefactos se presentan para evaluación offline y no como una versión de producción declarada.
- Gestión de estado obligatoria: es necesario mantener un flujo separado por ventana o recorte y limpiar el estado recurrente, las características en caché y los descriptores al cambiar de modelo, de proyecto o de escena; reutilizar estado de una escena anterior puede producir detecciones incorrectas.
- Postprocesado manual: las cajas deben recortarse, filtrarse y deduplicarse en el host; el modelo no aplica NMS ni umbrales por sí mismo.
- Resolución fija: la entrada es de 192x320 píxeles y las coordenadas deben remapearse a las de la captura original, lo que degrada la localización de controles muy pequeños.
- Idiomas: no disponible; no se documenta ningún soporte lingüístico, lo que impide asumir manejo de texto multilingüe en las interfaces.
- Sesgos y datos: el entrenamiento se basa en ServiceNow/GroundCUA, por lo que el sesgo hacia los tipos de interfaz presentes en ese conjunto (temas visuales, sistemas operativos y estilos concretos) no está cuantificado en la documentación.
- Riesgo de alucinación visual: el contrato advierte explícitamente de que cada vector de apariencia no nulo debe tratarse solo como evidencia de similitud, y no como una identificación fiable del control.
- Ausencia de benchmarks: no hay métricas publicadas de precisión, latencia ni throughput, lo que impide validar el rendimiento frente a alternativas sin una evaluación propia.
- Licencia: Apache 2.0 permite uso comercial, pero no se documenta si las obligaciones de atribución y los avisos se han aplicado a los materiales de destilación con tres profesores de la variante V1.4.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta y creación el 23 de diciembre de 2026, sin evidencia de despliegues externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whereslow-rywsl/machine-agent-org-computer-use-runtime
- Índice del modelo: https://huggingface.co/whereslow-rywsl/machine-agent-org-computer-use-runtime/blob/main/index.json
- Sumas de verificación SHA256: https://huggingface.co/whereslow-rywsl/machine-agent-org-computer-use-runtime/blob/main/SHA256SUMS
- Implementación del runtime en GitHub: https://github.com/rywsl/mao-computer-use-runtime/tree/8e44d0e50122659f62460e47d5b4ba73cb01547c
- Loader de checkpoint de entrenamiento (v621_context.py): https://github.com/rywsl/mao-computer-use-runtime/blob/8e44d0e50122659f62460e47d5b4ba73cb01547c/training/v621_context.py
- Preprint asociado: arXiv:2511.07332
- Conjunto de datos de entrenamiento: ServiceNow/GroundCUA
