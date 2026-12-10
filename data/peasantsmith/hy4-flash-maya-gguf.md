# peasantsmith/Hy4-Flash-Maya-GGUF

## Resumen

Hy4-Flash-Maya-GGUF es una familia de cuantizaciones GGUF del modelo multimodal tencent/Hy4-flash, publicada por el usuario peasantsmith dentro de Project Maya. El modelo original es un transformer de mezcla de expertos (MoE) de 218.938.353.741 parámetros totales, compuesto por un backbone lingüístico de 155.500 millones de parámetros con 512 expertos por capa, tablas n-gram "Engram" de 63.500 millones de parámetros, un codificador de visión y un drafter DFly2, con una ventana de contexto de 1.048.576 tokens.

El problema que resuelve esta publicación es el de hacer viable en hardware de consumo un modelo de ese tamaño: ofrece cuatro niveles de cuantización (Maya-XS, S, M y L) que van de 2 a 5 bits por peso, manteniendo las tablas n-gram en FP8 sobre SSD en lugar de en memoria. Los ficheros cargan tanto en Project Maya como en llama.cpp mediante el pull request de Hy4-flash, y usan exclusivamente tipos de tensor estándar de ggml.

Es relevante ahora porque demuestra una estrategia de cuantización consciente de la sensibilidad por capa (bits asignados según la sensibilidad medida) y porque permite ejecutar un MoE multimodal de más de 200.000 millones de parámetros en equipos con 56-64 GB de memoria total (RAM más VRAM), algo impensable con los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (backbone lingüístico con 512 expertos por capa, tablas n-gram Engram, codificador de visión y drafter DFly2) |
| Parametros totales | 218.938.353.741 (155.500 M backbone lingüístico + 63.500 M tablas n-gram) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_XXS, IQ4_XS, Q5_K (combinaciones por capa según sensibilidad); tabla n-gram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF (múltiples shards), mmproj para visión, drafter .dfly2 |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de mezcla de expertos con 512 expertos por capa en su backbone lingüístico de 155.500 millones de parámetros. A ese backbone se le suman 63.500 millones de parámetros en tablas n-gram denominadas Engram, un codificador de visión (empaquetado en un fichero mmproj de 0,8 GB) y un drafter DFly2 de decodificación especulativa (0,7-0,9 GB según tamaño). La ventana de contexto alcanza 1.048.576 tokens. El pipeline declarado es image-text-to-text, con etiquetas de multimodal, instruct y conversational.

La cuantización de peasantsmith se realizó en cuatro pasos: calibración con texto en el formato de chat propio de Hy4-flash (incluyendo modo thinking) y una mezcla neutra de conversaciones, en gran parte respuestas del propio modelo original; redondeo de cada experto con realimentación de error contra sus propias estadísticas de entrada, capa a capa, viendo cada capa las ya redondeadas; ajuste de los parámetros de redondeo sobre este modelo y asignación de bits por capa según la sensibilidad medida; y uso exclusivo de tipos de tensor estándar de ggml para mantener la compatibilidad con llama.cpp. Las tablas n-gram se conservan en FP8, valor por valor, tal como las publica Tencent, y se leen desde SSD página a página sin necesidad de caber en memoria.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking explícito: dos modos, `reasoning_effort` en `high` (por defecto) y `no_think` para respuestas directas. No admite otros niveles.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión incluido en el fichero mmproj.
- Decodificación especulativa mediante el drafter DFly2, orientada a reducir latencia en Project Maya.
- Uso de tablas n-gram Engram para mejorar la predicción de siguiente token con memoria externa en SSD.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada; el modo thinking permite cadenas de razonamiento largas.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos dentro de su ventana de 1.048.576 tokens, adecuado para análisis de contratos, expedientes o bases de conocimiento completas en una sola sesión.
- Análisis de documentos con imágenes: gracias al codificador de visión y al pipeline image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto para extracción de información estructurada.
- Despliegue en estación de trabajo con 64 GB: Maya-XS (44,8 GB de modelo más 0,8 GB de visión) cabe en un equipo con 64 GB de RAM y una GPU, permitiendo inferencia local de un MoE de 220.000 millones de parámetros sin infraestructura de centro de datos.
- Razonamiento asistido con modo thinking: para tareas de análisis que requieren cadenas de razonamiento largas (revisión de código, diagnóstico de errores, planificación), el modo `reasoning_effort` alto está pensado para producir trazas de razonamiento extendidas.
- Servicio de inferencia con llama.cpp: los ficheros cargan en llama.cpp con el pull request de Hy4-flash, lo que permite montar un endpoint compatible con la API de OpenAI para prototipos y herramientas internas.
- Experimentación en investigación: la disponibilidad de cuatro niveles de cuantización con métricas de divergencia KL publicadas permite estudiar el compromiso entre tamaño, calidad y latencia en modelos MoE multimodales.
- Procesamiento por lotes en SSD: al mantener la tabla n-gram de 63,4 GB en NVMe y leerla página a página, es viable ejecutar tareas de generación por lotes en máquinas con memoria limitada a costa de velocidad de disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente al modelo original de precisión completa, medidas sobre conversaciones retenidas no usadas en calibración (110.230 tokens de respuesta, con la distribución de siguiente token del original como referencia):

| Variante | Mismo token superior que el original | Divergencia KL (media) |
|---|---:|---:|
| Maya-XS | 88,5% | 0,16 |
| Maya-S | 91,8% | 0,072 |
| Maya-M | 93,6% | 0,046 |
| Maya-L | 96,6% | 0,012 |

## Requisitos de hardware

- Memoria total (RAM + VRAM, sin contar la tabla n-gram): Maya-XS 56-64 GB; Maya-S 68-80 GB; Maya-M 80-96 GB; Maya-L 104-128 GB.
- Regla práctica: RAM + VRAM ≈ fichero del modelo + fichero de visión + 4-8 GB para contexto. Con menos memoria sigue funcionando, pero más lento, porque parte del modelo se lee de disco.
- Maya-XS está pensado para un PC con 64 GB de RAM y una GPU de cualquier tamaño (a más VRAM, más expertos en la tarjeta) o para una máquina con 64 GB de memoria unificada.
- La tabla n-gram (63,4 GB) debe residir en SSD o NVMe, nunca en disco duro. Espacio total en disco para Maya-XS: unos 110 GB.
- Con Project Maya, Maya-S, Maya-M y Maya-L requieren una GPU de unos 12 GB o más (unos 9-10 GB del modelo siempre residen en la tarjeta). Maya-XS funciona con tarjetas desde 8 GB.
- Para GPU por debajo de unos 10 GB, Project Maya selecciona automáticamente una variante Maya-XS-8GB (mismos expertos, pesos de atención a 4 bits, calidad ligeramente inferior) disponible en `Maya-XS-8GB/Hy4-Flash-Maya-XS-8GB-00001-of-00002.gguf_file`, que usa la tabla n-gram de Maya-XS.
- Opciones de despliegue: Project Maya (recomendado, aplica los ajustes de muestreo de Tencent) y llama.cpp con el pull request de Hy4-flash.
- Latencia y throughput: no disponibles en la información proporcionada.
- Las imágenes requieren el fichero de visión; el uso solo de texto puede prescindir de él.

## Comparativa con modelos similares

La información disponible no incluye modelos comparables de la misma categoría (MoE multimodal de más de 200.000 millones de parámetros con cuantización GGUF). La model card menciona los ficheros GGUF propios de Tencent como referencia gráfica de divergencia KL frente al tamaño de fichero, pero no aporta sus cifras en texto. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-Maya (este) | 218.938.353.741 | 1.048.576 | tencent-hy-license | GGUF, 4 tamaños |
| GGUF oficiales de tencent/Hy4-flash | mismos que el base | 1.048.576 | tencent-hy-license | GGUF (referencia en gráficas, sin cifras en texto) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado por Tencent, cabe esperar los sesgos habituales de los corpus web, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la model card; las métricas publicadas miden fidelidad respecto al modelo original, no veracidad.
- Decodificación greedy: con `temperature` 0 una fase de razonamiento larga puede empezar a repetirse, igual que en el modelo original. Deben mantenerse los ajustes recomendados (temperature 0,9, top_p 1,0, top_k desactivado).
- Modos de razonamiento limitados: solo existen `high` y `no_think`; no hay niveles intermedios.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe ni calidad por idioma.
- Licencia: tencent-hy-license, marcada como "other". Es imprescindible revisar el enlace de licencia antes de cualquier uso comercial; la información disponible no detalla las restricciones.
- Dependencia de SSD: la tabla n-gram de 63,4 GB debe estar en NVMe o SSD; en disco duro el rendimiento se degrada de forma severa.
- Compatibilidad: fuera de Project Maya, requiere el pull request de Hy4-flash en llama.cpp; no se garantiza funcionamiento en otras herramientas GGUF.
- Calidad de cuantización: Maya-XS conserva el token superior del original solo el 88,5% de las veces (KL 0,16), lo que puede ser insuficiente para tareas de alta precisión; Maya-L es la opción más fiel (96,6%, KL 0,012).
- La variante Maya-XS-8GB tiene calidad ligeramente inferior a la Maya-XS estándar por sus pesos de atención a 4 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Project Maya: https://github.com/mw00/project-maya
- Gráfica de divergencia KL por tamaño: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF/resolve/main/images/hy4-kld.png
- Gráfica de coincidencia de token superior: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF/resolve/main/images/hy4-top.png
