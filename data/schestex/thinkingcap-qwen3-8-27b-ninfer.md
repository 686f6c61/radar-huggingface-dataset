# Schestex/ThinkingCap-Qwen3.8-27B-NInfer

## Resumen

ThinkingCap-Qwen3.8-27B-NInfer es una conversión nativa para el runtime NInfer del modelo ThinkingCap Qwen3.8-27B de BottleCap AI, publicada por el desarrollador independiente Schestex. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada para inferencia eficiente: pesos en cuantización mixta, un vocabulario compacto de 122.919 tokens y una ranking de decodificación especulativa Indexed88 con 88.064 identificadores propuestos. El objetivo es reducir el coste de memoria y acelerar la generación en GPUs de consumo sin reentrenar el modelo base.

La ficha técnica se centra en el artefacto Compact119700 V2-R1, que sustituye a las releases anteriores de 135K Indexed88 y 147K V1. El modelo está orientado a flujos de trabajo de código y agentes en inglés y alemán, aunque el autor advierte explícitamente que "en-de" indica un foco de idioma objetivo y no una garantía de soporte exclusivo ni de paridad de precisión con el original.

La relevancia actual reside en su empaquetado: incluye un contenedor Docker CUDA 13.1.2 no root, plantilla de chat Qwen 3.8, checksums y manifiestos por release. Es un ejemplo de cómo se está distribuyendo inferencia optimizada llave en mano para modelos abiertos de 27B, con decodificación especulativa y compresión de escalas sin pérdida (168,66 MiB ahorrados en memoria de pesos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen 3.8), conversión NInfer con cuantización mixta |
| Parametros totales | 27B (según el nombre del modelo base; el artefacto distribuido ocupa ~14,61 GiB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el pool de contexto de dispositivo observado es de 8,03 GiB y la estimación de KV es de 386.275 tokens |
| Tipos de cuantizacion | Q8 G32 en embedding y cabeza de lenguaje (cuantización mixta, no todo Q8); compresión de escalas F512 sin pérdida |
| Idiomas soportados | Inglés (británico y americano) y alemán; foco declarado en-de, sin garantía de exclusividad |
| Licencia | Polyform Small Business Plus Personal Use Grant (licencia "other", enlazada al modelo base) |
| Formato de pesos | `.ninfer` (formato propietario del runtime NInfer) |
| Vocabulario público | 122.919 tokens (123.136 filas físicas con padding) |
| Ranking de decodificación especulativa | Indexed88 con 88.064 IDs seleccionados |
| Runtime | NInfer (repositorio Xtravaganz/ninfer, fijado por tag de release) |
| Contenedor | Docker CUDA 13.1.2, usuario 10001:10001, 2.826.025.184 bytes |
| Tamaño del repo | 240,7 GB |

## Arquitectura y entrenamiento

El modelo base ThinkingCap Qwen3.8-27B es un transformer denso de 27.000 millones de parámetros de la familia Qwen 3.8. Sobre él, esta release aplica una conversión a formato NInfer con cuantización mixta: Q8 con grupo de 32 en la capa de embedding y en la cabeza de lenguaje, y compresión de escalas F512 que ahorra 168,66 MiB de memoria de pesos en tiempo de ejecución de forma sin pérdida. No se ha reentrenado ni ajustado el modelo; el autor declara explícitamente que la release no reclama un fine-tune de código a nivel de modelo ni paridad de precisión garantizada.

La innovación técnica principal es la decodificación especulativa mediante la ranking Indexed88: de las 122.919 entradas del vocabulario público se seleccionan 88.064 IDs candidatos para propuestas, lo que reduce el espacio de búsqueda del decodificador especulativo. El artefacto V2-R1 es una limpieza de código posterior al baseline R18/R19, que reportó 28/28 puertas de estabilidad y una reducción de latencia extremo a extremo del 4,81% frente a su referencia RAW. V2-R1 no ha pasado una cualificación numérica y de rendimiento completa e independiente: solo se verificaron 64/64 matrices de pesos y el arranque local. La versión Slim del contenedor reduce la imagen de 23,4 GB a 2,83 GB y elimina los hallazgos críticos y altos de Trivy, aunque la paridad numérica de logits y throughput no está establecida.

## Capacidades

- Generación de texto conversacional en inglés y alemán, con plantilla de chat Qwen 3.8 incluida (`qwen3_8_sharp.jinja`).
- Enfoque declarado en flujos de código y agentes, aunque sin fine-tune de código específico confirmado.
- Decodificación especulativa con ranking Indexed88 para acelerar la generación.
- Soporte de modo de razonamiento mediante etiquetas think, heredado del modelo base Qwen 3.8.
- Integración con el runtime NInfer vía API HTTP con healthcheck y endpoint de chat completion.
- Capacidades multilingües limitadas a inglés y alemán según el foco declarado.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información proporcionada.

## Casos de uso

- Asistencia de código en entornos de desarrollo: el modelo puede integrarse en un servidor NInfer local y atender peticiones de autocompletado o explicación de código en inglés y alemán, aprovechando la decodificación especulativa para reducir latencia en sesiones interactivas.
- Agentes de refactorización multi-paso: con contexto de conversación gestionado por la plantilla Qwen 3.8, se puede encadenar análisis, propuesta de parche y verificación en un bucle de agente, siempre que el contexto quepa en el pool de 8,03 GiB observado.
- Despliegue en infraestructura propia con Docker: el contenedor Slim no root permite levantar el servicio en un host con GPU y CUDA 13.1.2 sin construir la imagen, útil para equipos que necesitan inferencia privada de un modelo de 27B.
- Evaluación comparativa de cuantización: investigadores pueden medir el impacto de la cuantización mixta Q8 G32 y de la compresión F512 frente al modelo base en tareas de código, usando los checksums y manifiestos publicados para reproducibilidad.
- Generación de documentación técnica bilingüe: el foco en-de permite redactar y traducir documentación de ingeniería entre inglés y alemán en un mismo pipeline, con la advertencia de que no hay garantía de paridad con el original.
- Prototipado de decodificación especulativa: la ranking Indexed88 sirve como banco de pruebas para estudiar el equilibrio entre tamaño de vocabulario propuesto y tasa de aceptación en el runtime NInfer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de estabilidad y latencia del runtime: 28/28 puertas de estabilidad y 4,81% de reducción de latencia extremo a extremo en el baseline R18/R19, y un arranque local de 5,9 s en la imagen Slim. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el artefacto de pesos ocupa ~14,61 GiB; el pool de contexto de dispositivo observado es de 8,03 GiB y el arranque deja 476,6 MiB de VRAM libre en la configuración de referencia.
- GPU recomendadas: no se especifican modelos concretos; el contenedor requiere CUDA 13.1.2, lo que apunta a GPUs NVIDIA relativamente recientes.
- GPU de consumo: no confirmado; los ~14,61 GiB de pesos más el pool de contexto sugieren que una GPU de 24 GB podría ser el mínimo práctico, pero no está verificado en la información disponible.
- Despliegue: exclusivamente mediante el runtime NInfer y la imagen Docker incluida (`docker load -i ninfer-thinkingcap-v2-r1.tar.gz`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se conoce la reducción del 4,81% en el baseline R18/R19; no hay cifras absolutas de tokens por segundo.
- El usuario del contenedor es 10001:10001, por lo que los ficheros montados de modelo, ranking y plantilla deben ser legibles por ese UID.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-NInfer (esta ficha) | 27B | No disponible | `.ninfer` | Polyform Small Business Plus Personal Use Grant | Conversión optimizada, vocabulario compacto, decodificación especulativa |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | 27B | No disponible | No disponible | Polyform Small Business Plus Personal Use Grant | Modelo original sin conversión NInfer |
| Qwen 3.8 27B (familia base) | 27B | No disponible | safetensors (habitual) | No disponible | Referencia arquitectónica del modelo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia Polyform Small Business Plus Personal Use Grant restringe el uso comercial a pequeñas empresas y uso personal; es necesario revisar el texto completo antes de desplegar en producción.
- El autor no garantiza paridad de precisión con el modelo base ni reclama un fine-tune de código; el foco en-de es una orientación, no una garantía de cobertura lingüística.
- V2-R1 no ha superado una cualificación numérica y de rendimiento completa; solo se verificaron 64/64 matrices y el arranque. La paridad de logits y throughput frente a releases anteriores no está establecida.
- Se observaron respuestas distintas entre dos instancias con distinta reutilización de caché, lo que indica variabilidad no controlada en la salida.
- El modelo puede alucinar como cualquier LLM de su tamaño; no hay evaluación de sesgos publicada.
- El formato `.ninfer` es propietario y solo funciona con el runtime NInfer, lo que limita la portabilidad frente a safetensors o GGUF.
- El contenedor debe ejecutarse en red de confianza o detrás de autenticación; la API no incluye controles de acceso documentados.
- El aviso PAIT-ARV-100 sobre rutas del archivo Docker no ha sido aclarado de forma independiente; solo deben cargarse imágenes verificadas.
- El tamaño del repo (240,7 GB) implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Schestex/ThinkingCap-Qwen3.8-27B-NInfer
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B/blob/main/LICENSE
- Runtime NInfer: https://github.com/Xtravaganz/ninfer
- Apoyo al proyecto: https://buymeacoffee.com/Schestex
