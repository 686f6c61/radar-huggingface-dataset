# sebast242/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3-S-STRATA

## Resumen

Muse-Glimmer 1.5 30B GSQ-RCO IQ3_S es un paquete de despliegue para Windows del modelo denso de 30.000 millones de parámetros Muse-Glimmer 1.5 30B, publicado por el usuario sebast242 sobre la cuantización GGUF GSQ-RCO desarrollada por ISTA-DASLab y ejecutable con el runtime Strata 0.2.42. El repositorio no contiene pesos: el kit descarga los GGUF originales desde ISTA-DASLab y aporta el instalador, la configuración del servidor local y la integración con ShaetherLm 1.8.0 expuesta en `http://127.0.0.1:8197/v1` con el identificador de modelo `glimmer-gsq-rco-iq3_s`.

La pieza relevante desde el punto de vista de eficiencia es la cuantización IQ3_S a 3,24 bits por peso, que deja los pesos del modelo en 13,44 GB y permite ejecutar un modelo denso de 30B en una GPU NVIDIA con 16 GB de VRAM, con 32 GB de RAM de sistema y 25 GB libres de SSD. El arranque parte de una ventana de contexto inicial de 32.768 tokens.

El autor declara mediciones de calidad publicadas por ISTA-DASLab en modo de razonamiento XHigh: 99,38 en AIME25, 88,72 en GPQA-Diamond y 90,29 en LiveCodeBench v6, con una media del 98,8% respecto al modelo en BF16. Son métricas del upstream, no una evaluación de velocidad local. El repositorio tiene 0 descargas y 1 like en el momento de la consulta y se publicó el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa de 30B (transformer; detalles internos no disponibles) |
| Parametros totales | 30B (según nombre del modelo; número exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens iniciales |
| Tipos de cuantizacion | GSQ-RCO con formato IQ3_S (3,24 bpw); otras cuantizaciones no disponibles en esta ficha |
| Idiomas soportados | No disponible |
| Licencia | No indicada en los metadatos del repositorio; el autor remite a Apache 2.0 del modelo original y de la cuantización, y MIT para Strata |
| Formato de pesos | GGUF (no incluidos en el repositorio; se descargan del upstream) |
| Tamano de los pesos | 13,44 GB en IQ3_S |
| Runtime | Strata 0.2.42, Control / Glimmer 0.1.94, CUDA 13 |
| Kit | v1.0, solo texto, DFlash-2 Auto |
| Endpoint local | `http://127.0.0.1:8197/v1` (compatible OpenAI), model ID `glimmer-gsq-rco-iq3_s` |

## Arquitectura y entrenamiento

La model card describe únicamente el modelo como "Dense 30B". No se detalla el tipo de transformer, el número de capas, las dimensiones de las cabezas de atención, el uso de atención lineal, GQA o mecanismos similares, ni si incorpora un modo de razonamiento con etiquetas think más allá de la referencia al modo "XHigh reasoning" empleado en las evaluaciones upstream. Tampoco se especifican los datos de entrenamiento: número de tokens, composición del corpus, filtrado, ni si hubo etapas de RLHF, DPO o razonamiento por refuerzo. Toda esa información queda como no disponible en este repositorio.

La aportación técnica verificable de esta página es la cadena de despliegue, no el entrenamiento: cuantización IQ3_S a 3,24 bpw publicada por ISTA-DASLab bajo el esquema GSQ-RCO, ejecución con el runtime Strata (licencia MIT) sobre CUDA 13, y un kit Windows con DFlash-2 Auto como componente de aceleración o gestión del kit (su funcionamiento interno no se describe). El kit se distribuye como ZIP que se extrae en un SSD, se instala con `INSTALL.cmd` y se arranca con `START.cmd`; el servidor resultante expone una API compatible con OpenAI en localhost.

## Capacidades

- Generación de texto en modo solo texto (el kit se declara explícitamente "Text-only"; no hay visión ni audio).
- Razonamiento de alta dificultad: las métricas upstream en AIME25 (99,38) y GPQA-Diamond (88,72) se obtuvieron con razonamiento extendido en modo XHigh.
- Generación y resolución de código: 90,29 en LiveCodeBench v6.
- Conversaciones largas: ventana inicial de 32.768 tokens.
- Servidor local con API compatible OpenAI en `http://127.0.0.1:8197/v1`, lo que habilita el uso desde clientes que hablan ese protocolo.
- Integración con el cliente ShaetherLm 1.8.0 y con el espacio de trabajo del autor en Hugging Face Spaces.
- Soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües y modo thinking: no disponibles (no se documentan en la información proporcionada).

## Casos de uso

- Asistente de programación local en Windows: el modelo puede ejecutarse íntegramente en una máquina con GPU de 16 GB y responder por la API en localhost, lo que permite integrarlo en editores y scripts sin enviar código a servicios externos.
- Razonamiento matemático y científico de apoyo: con 99,38 en AIME25 y 88,72 en GPQA-Diamond en modo XHigh, es adecuado para resolución de problemas de competición y preguntas de nivel posgrado en un entorno de escritorio.
- Revisión y generación de código en pipelines locales: los 90,29 en LiveCodeBench v6 lo sitúan como candidato para tareas de autocompletado, generación de tests y refactorización ejecutadas en el propio equipo.
- Análisis de documentos largos en local: la ventana de 32.768 tokens permite procesar informes, contratos o ficheros de código extensos en una sola pasada, siempre que se ajuste la memoria disponible.
- Servidor de inferencia personal compatible con OpenAI: el endpoint expuesto en el puerto 8197 permite conectar cualquier cliente que use el esquema OpenAI, útil para prototipos y pruebas de integración antes de mover cargas a un entorno gestionado.
- Evaluación comparativa de cuantizaciones: al declarar una media del 98,8% de la calidad del BF16, sirve para comprobar en local cuánto se degrada la salida al bajar a 3,24 bpw en tareas concretas de la organización.
- Entorno aislado para datos sensibles: al ser un kit offline con pesos descargados una sola vez, es viable en equipos sin acceso permanente a internet o con requisitos de confidencialidad.

## Benchmarks y rendimiento

Datos publicados por ISTA-DASLab para la cuantización GSQ-RCO con razonamiento XHigh, según recoge la model card:

| Benchmark | Resultado |
|---|---|
| AIME25 | 99,38 |
| GPQA-Diamond | 88,72 |
| LiveCodeBench v6 | 90,29 |
| Media relativa frente a BF16 | 98,8% |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, MT-Bench u otros) ni comparaciones numéricas con modelos alternativos. El autor advierte de que son mediciones upstream y no un benchmark de velocidad local.

## Requisitos de hardware

- VRAM: el kit recomienda 16 GB de VRAM NVIDIA para los 13,44 GB de pesos en IQ3_S, dejando margen para KV cache y overhead del runtime.
- Memoria del sistema: 32 GB de RAM recomendados; 25 GB libres en SSD para el kit y los pesos.
- GPU recomendadas: cualquier NVIDIA con 16 GB o más (objetivo declarado); se menciona CUDA 13 como requisito del runtime. No se nombran modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores; en GPUs de 8-12 GB haría falta descargar parcialmente a RAM o usar una cuantización menor, opción no documentada en esta ficha.
- Despliegue: kit propio para Windows con Strata 0.2.42 y servidor local compatible OpenAI en el puerto 8197. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI, aunque el formato GGUF es compatible con runtimes que lo consumen.
- Latencia y throughput: no disponibles; no se aportan cifras de tokens por segundo. Las métricas de la model card son de calidad, no de velocidad.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la información disponible. Como referencia estructural, esta ficha se limita al propio modelo y a su relación con el upstream:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B GSQ-RCO IQ3_S (este repositorio) | 30B densos | 32.768 tokens | GGUF/IQ3_S, 13,44 GB | No indicada en metadatos; upstream Apache 2.0 | Kit Windows en GitHub; pesos en ISTA-DASLab |
| Meta Muse-Glimmer 1.5 30B (original) | 30B densos | No disponible | Pesos originales (BF16 presumible) | Apache 2.0 según el autor | Hugging Face (meta-models) |
| ISTA-DASLab Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B densos | No disponible | GGUF | Apache 2.0 según el autor | Hugging Face (ISTA-DASLab) |

No hay información suficiente para comparar con modelos de otros proveedores del mismo tamaño o de la misma tarea.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin conexión al upstream de ISTA-DASLab durante la instalación, el kit no puede completarse.
- Metadatos incompletos: licencia e idiomas figuran como "no disponible" en la ficha de Hugging Face; el autor remite a las políticas y avisos upstream, por lo que el uso comercial debe verificarse antes de producción.
- Es una integración independiente para Windows, no un producto oficial de Meta ni de ISTA-DASLab, y no se documenta el mantenimiento del proyecto.
- Es un kit solo texto: no hay visión, audio ni multimodalidad.
- La ventana declarada es de 32.768 tokens iniciales; no se especifica si puede ampliarse ni con qué coste de memoria.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados se centran en matemáticas, ciencia y código, no en tareas de fidelidad factual.
- Sesgos conocidos y comportamiento multilingüe: no disponibles; no se documentan evaluaciones al respecto.
- Rendimiento en producción sin datos: no hay mediciones de latencia, throughput ni consumo de memoria con diferentes longitudes de prompt.
- La cifra del 98,8% de la media relativa a BF16 es una agregación de tres benchmarks en modo XHigh y no garantiza el mismo nivel de fidelidad en otras tareas.
- Requisito de hardware relevante: 16 GB de VRAM, 32 GB de RAM y 25 GB de SSD libre; por debajo de eso el kit recomendado no está soportado según la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sebast242/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3-S-STRATA
- Kit para Windows en GitHub: https://github.com/sebast242-creator/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-Strata-for-Windows
- Descarga de ShaetherLm 1.8.0: https://github.com/sebast242-creator/ShaetherLm/releases/tag/1.8.0
- Espacio de trabajo ShaetherLm: https://huggingface.co/spaces/sebast242/ShaetherLm
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización upstream GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Runtime Strata: https://github.com/Niko1221/Strata
