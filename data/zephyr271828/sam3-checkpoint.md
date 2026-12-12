# Zephyr271828/sam3-checkpoint

## Resumen

SAM 3 (Segment Anything Model 3) es un modelo de segmentación de imágenes desarrollado por Meta, distribuido originalmente en el repositorio `facebook/sam3`. Este repositorio concreto, `Zephyr271828/sam3-checkpoint`, es un espejo no modificado del checkpoint `sam3.pt` (3.450.062.241 bytes, aproximadamente 3,5 GB), publicado por un tercero para alimentar trabajos de rollout de RoboDojo en el proyecto loop-rua, dentro de herramientas de percepción HexaShell. No se trata de un modelo nuevo ni de un fine-tune: es una copia byte a byte del original.

El modelo resuelve el problema de la segmentación de imágenes promptable: dado un prompt (puntos, cajas o máscaras), devuelve máscaras de alta calidad para los objetos indicados. SAM 3 amplía la familia SAM con capacidades de segmentación guiada por texto y detección abierta de conceptos, lo que lo sitúa en la intersección entre segmentación interactiva y modelos visión-lenguaje.

La relevancia de este repositorio es operativa más que técnica: al ser un espejo sin modificaciones, sirve como fuente estable para pipelines que no quieren depender del repo original de Meta. Para evaluación técnica debe consultarse siempre la model card oficial de `facebook/sam3`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada (familia SAM, segmentación promptable) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en `sam3.pt`) |
| Idiomas soportados | no disponible |
| Licencia | SAM License (`sam-license`, "other"), definida en https://huggingface.co/facebook/sam3 |
| Formato de pesos | PyTorch (`sam3.pt`), 3.450.062.241 bytes |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento en los datos proporcionados. La model card del espejo únicamente indica que se trata del archivo `sam3.pt` original de `facebook/sam3`, sin modificaciones, y remite a la licencia SAM de Meta. Cualquier dato sobre composición del dataset, número de tokens o fases de alineación debe obtenerse del repositorio oficial.

El tamaño del checkpoint (3,5 GB) es coherente con pesos en precisión completa o media para un modelo de la escala de la familia SAM, pero no permite inferir el recuento de parámetros sin conocer el tipo de dato exacto de cada tensor.

## Capacidades

- Segmentación de imágenes promptable: genera máscaras a partir de puntos, cajas delimitadoras o máscaras previas.
- Segmentación guiada por texto y detección abierta de conceptos, según las capacidades atribuidas a SAM 3 en el repositorio oficial.
- Integración en pipelines de percepción robótica, tal como se usa en los trabajos de rollout de RoboDojo (herramientas HexaShell).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible; el modelo es específicamente de segmentación.

## Casos de uso

- Percepción en robótica de manipulación: el checkpoint se emplea en los rollout jobs de RoboDojo para segmentar objetos en la escena antes de planificar agarres; su formato PyTorch directo permite cargarlo en los pipelines existentes sin conversión.
- Anotación semiautomática de datasets: usar prompts de punto o caja para generar máscaras iniciales que un humano revisa, reduciendo el coste de etiquetado en proyectos de visión.
- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic sobre un objeto y el modelo devuelve la máscara, habilitando recortes y reemplazos de fondo precisos.
- Análisis médico o científico asistido: segmentación de regiones de interés en imágenes para conteo y medición, siempre con supervisión experta dada la ausencia de datos de validación en dominio.
- Automatización de control de calidad industrial: detección y aislamiento de piezas o defectos en imágenes de línea de producción mediante prompts de caja.
- Investigación en segmentación abierta: punto de partida reproducible para comparativas, al ser un espejo fijo e inmutable del checkpoint oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio espejo no incluye métricas y la model card solo remite al repositorio original de Meta para cualquier evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el checkpoint ocupa 3,5 GB en disco y requiere al menos esa cantidad de memoria para cargar los pesos, más el espacio de activaciones durante la inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del checkpoint, se espera que quepa en GPUs de consumo con 8-16 GB de VRAM, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más, sin dato verificado.
- Opciones de despliegue: carga directa en PyTorch; no consta soporte documentado de vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| SAM 3 (este espejo) | Segmentación promptable | SAM License | Hugging Face (espejo de terceros) | Copia no modificada del checkpoint de Meta |
| SAM 2 (facebook/sam2) | Segmentación promptable con vídeo | Apache 2.0 / SAM License según variante | Hugging Face | Predecesor de la familia; datos de rendimiento no verificados aquí |
| SAM original (facebook/sam) | Segmentación promptable | Apache 2.0 | Hugging Face | Primera generación; sin capacidades de texto |

Los datos de parámetros y contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo de terceros: la integridad del archivo no está verificada criptográficamente en la información disponible; para producción conviene descargar desde `facebook/sam3`.
- La licencia SAM de Meta puede imponer restricciones al uso comercial; debe revisarse el texto completo en el enlace de licencia antes de desplegar.
- No hay información sobre sesgos, dominios de entrenamiento ni tasas de error; el riesgo de fallo en dominios fuera de distribución es desconocido.
- El repositorio no incluye tarjeta de modelo propia, métricas ni documentación de uso; la evaluación técnica debe basarse en el repositorio oficial.
- Al ser un checkpoint de segmentación, no ofrece generación de texto ni razonamiento; no debe evaluarse con benchmarks de lenguaje.
- Sin garantías de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y podría desaparecer.

## Enlaces

- Repositorio espejo: https://huggingface.co/Zephyr271828/sam3-checkpoint
- Repositorio original: https://huggingface.co/facebook/sam3
- Licencia SAM: https://huggingface.co/facebook/sam3 (referenciada como `license_link`)
