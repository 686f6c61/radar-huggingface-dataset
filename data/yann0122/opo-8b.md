# Yann0122/OPO-8B

## Resumen

OPO-8B es un modelo multimodal de tipo image-text-to-text desarrollado por Yann0122, presentado en el artículo "Learning Where to Look: Observation Policy Optimization for Thinking with Images" (NeurIPS 2026). Se construye como un ajuste fino del modelo Qwen3-VL-8B-Instruct de Alibaba, sobre el que se aplica un entrenamiento de refuerzo orientado a la percepción visual de alta resolución. El modelo aprende a decidir dónde mirar mediante un mecanismo de ramificación de observaciones guiado por incertidumbre y una atribución de ventaja localizada en la evidencia, empleando herramientas de zoom sobre la imagen para obtener detalles finos.

El problema que aborda es la pérdida de información en imágenes de alta resolución: los modelos de visión-lenguaje convencionales reducen la imagen a una resolución manejable y pierden detalles pequeños. OPO-8B mitiga esto aprendiendo una política de observación que invoca herramientas de recorte y ampliación de forma selectiva, lo que lo hace relevante para tareas de percepción fina como lectura de documentos densos, gráficos o escenas con objetos pequeños.

El modelo cuenta con 8.767.123.696 parámetros totales según los pesos en safetensors, con un repositorio de 35,1 GB. La licencia y los idiomas soportados no están indicados en la información disponible. El modelo base es Qwen3-VL-8B-Instruct, por lo que hereda su arquitectura transformer multimodal y su ventana de contexto, aunque estos detalles concretos no se detallan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-8B-Instruct, tag qwen3_vl) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

OPO-8B parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa entradas de imagen y texto. Sobre esta base, el autor aplica un entrenamiento de refuerzo específico para el razonamiento visual con herramientas ("thinking with images"). La innovación central es la Observation Policy Optimization, que combina dos componentes: una ramificación de observaciones guiada por incertidumbre, que decide cuándo y dónde solicitar un zoom sobre la imagen, y una atribución de ventaja localizada en la evidencia, que asigna la recompensa del refuerzo a las regiones visuales concretas que sustentan la respuesta correcta. El modelo utiliza herramientas de zoom-in sobre la imagen para adquirir evidencia visual de grano fino.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas adicionales como RLHF o DPO más allá del refuerzo descrito. Tampoco se especifican innovaciones de decodificación como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de pares imagen-texto.
- Razonamiento visual con uso de herramientas: aprende a invocar herramientas de zoom-in para inspeccionar regiones de la imagen y obtener evidencia fina.
- Percepción de alta resolución: diseñado específicamente para benchmarks de alta resolución como V*, HR-Bench 4K y HR-Bench 8K.
- Soporte de tool calling y uso de herramientas externas (tag tool-use).
- Razonamiento multi-paso orientado a la observación selectiva de la imagen.
- Capacidades conversacionales (tag conversational).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos densos y alta resolución: el modelo puede ampliar regiones concretas de un escaneo para leer texto pequeño, tablas o sellos que un modelo de visión convencional perdería al reescalar la imagen.
- Inspección de gráficos financieros y diagramas técnicos: mediante el zoom selectivo, localiza etiquetas de ejes, leyendas y valores numéricos pequeños en figuras complejas.
- Control de calidad visual en fabricación: permite ampliar zonas específicas de una imagen de producto o de una línea de montaje para detectar defectos de pequeño tamaño.
- Análisis de imágenes médicas o de microscopía: el mecanismo de observación guiada por incertidumbre resulta adecuado para localizar hallazgos pequeños en imágenes de alta resolución, siempre con supervisión humana.
- Verificación de capturas de pantalla y UI: puede ampliar elementos de interfaz para comprobar estados, textos o iconos en capturas de alta densidad de píxeles.
- Agentes de automatización con herramientas: al soportar tool calling, puede integrarse en pipelines donde el agente decide cuándo recortar y ampliar una imagen antes de responder.
- Lectura de matrículas, señalización o texto en escenas: el zoom sobre regiones pequeñas mejora la extracción de texto en imágenes de vigilancia o fotografía aérea.

## Benchmarks y rendimiento

Resultados de precisión (%) en benchmarks de percepción de alta resolución, según la model card. Se muestran las columnas disponibles; las celdas sin dato se indican con "no disponible".

| Modelo | Herramienta | Parámetros | V* Attr. | V* Spatial | V* Overall | HR-Bench 4K FSP | HR-Bench 4K FCP | HR-Bench 4K Overall | HR-Bench 8K FSP | HR-Bench 8K FCP | HR-Bench 8K Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GPT-5 mini | – | – | no disponible | no disponible | 78,6 | no disponible | no disponible | 78,6 | no disponible | no disponible | 74,4 |
| GPT-5.2 | – | – | no disponible | no disponible | 75,9 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Claude Opus 4.6 | – | – | no disponible | no disponible | 66,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados de OPO-8B y del resto de modelos comparados no están completos en la información proporcionada; la tabla de la model card aparece truncada, por lo que no se pueden presentar las cifras del propio modelo ni de las alternativas de código abierto.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.767 millones de parámetros, en precisión BF16 se requieren aproximadamente 17,5 GB solo para los pesos, más el espacio para el procesador visual y la caché KV; en cuantización de 8 bits rondaría los 9-10 GB y en 4 bits unos 5-6 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para despliegue en BF16 con lotes grandes; una RTX 4090 (24 GB) puede alojar los pesos en BF16 ajustadamente, y GPUs de 16 GB o menos requieren cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB en BF16 y en tarjetas de 8-16 GB con cuantización, siempre que se disponga de pesos GGUF o AWQ (no publicados en la información disponible).
- Opciones de despliegue: transformers (librería indicada), y por compatibilidad con Qwen3-VL potencialmente vLLM, TGI o llama.cpp si se generan los formatos adecuados; no se confirma soporte nativo en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-8B | 8,77 B | no disponible | Razonamiento visual con herramientas de zoom (RL) | no disponible | Hugging Face (Yann0122/OPO-8B) |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible en la información | Modelo base multimodal instruct | no disponible en la información | Hugging Face (Qwen) |
| GPT-5 mini | no disponible | no disponible | Modelo cerrado multimodal | propietaria | API |
| Claude Opus 4.6 | no disponible | no disponible | Modelo cerrado multimodal | propietaria | API |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento completos para establecer diferencias cuantitativas fiables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3-VL-8B-Instruct, podría heredar los sesgos de su modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el uso de evidencia visual ampliada puede reducir pero no eliminar respuestas no fundamentadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están publicados.
- Restricciones de licencia: la licencia no está indicada, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de desplegarlo en producción.
- Dependencia de herramientas: el rendimiento óptimo requiere un entorno que ejecute las herramientas de zoom-in; sin ellas, el modelo puede degradarse a un comportamiento de VLM estándar.
- Madurez: con 104 descargas y 1 like, es un modelo de investigación reciente (creado en noviembre de 2026) sin validación comunitaria amplia.
- Uso en dominios críticos: al tratarse de un ajuste fino de investigación, no se recomienda su uso directo en aplicaciones médicas, legales o de seguridad sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yann0122/OPO-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Artículo referenciado: arXiv:2611.04943 (Learning Where to Look: Observation Policy Optimization for Thinking with Images)
- Repositorio, demo o blog del autor: no disponibles en la información proporcionada.
