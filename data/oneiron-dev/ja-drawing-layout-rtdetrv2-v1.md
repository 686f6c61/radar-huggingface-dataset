# oneiron-dev/ja-drawing-layout-rtdetrv2-v1

## Resumen

`ja-drawing-layout-rtdetrv2-v1` es un detector de layout para planos mecánicos en japonés e inglés, desarrollado por oneiron-dev y publicado bajo licencia Apache 2.0. Se trata de un fine-tuning de `docling-project/docling-layout-heron-101` sobre arquitectura RT-DETRv2, con 76,65 millones de parámetros y un tamaño de repositorio de 0,3 GB. El modelo localiza nueve tipos de región en una hoja de plano (bloque de título, lista de piezas, tabla de revisiones, notas, vistas de proyección y marcas pequeñas como cotas, marcos GD&T, símbolos de acabado superficial y globos de elemento) para que un pipeline posterior pueda recortarlas y leerlas mediante OCR.

Su relevancia radica en que resuelve el paso previo de segmentación en pipelines de digitalización de documentación técnica, un cuello de botella habitual en digitalización de archivos CAD y en la extracción estructurada de planos. El punto fuerte del modelo es el bloque de título (F1 de 0,981 en hojas CAD reales no vistas durante el entrenamiento), mientras que las vistas de proyección son su punto débil (F1 de 0,288). Con menos de 1 GB de VRAM y más de 50 páginas por segundo en una RTX 4090, es un componente ligero y desplegable en entornos de producción modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (transformer de detección de objetos end-to-end, sin NMS) |
| Parametros totales | 76.652.867 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen fijada a 1024x1024 durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | docling-project/docling-layout-heron-101 (fine-tuning) |
| Pipeline | object-detection |
| Clases detectadas | 9 tipos de región |
| Resolución de entrenamiento | 1024x1024 |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea RT-DETRv2, un detector de objetos basado en transformer que elimina la necesidad de supresión de no máximos (NMS) y produce predicciones end-to-end con cajas y puntuaciones calibradas. Se partió de `docling-project/docling-layout-heron-101` y se realizó un fine-tuning específico sobre planos mecánicos. La entrada se procesa a 1024x1024 píxeles, lo que condiciona la detección de anotaciones muy pequeñas en hojas de gran formato (A0, A1).

El entrenamiento se realizó exclusivamente con planos generados de forma procedural en estilos JIS y ASME, donde el modelo alcanza un F1 de 0,9973. La evaluación real se hizo sobre 240 hojas CAD de 13 familias de piezas no vistas durante el entrenamiento, con resultados de F1 a umbral 0,50 de 0,981 en bloques de título y 0,854 en anotaciones. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO (en un detector de objetos estos métodos no son aplicables de forma estándar). Tampoco se documenta una comparación directa con el modelo base Docling del que deriva.

## Capacidades

- Detección de nueve tipos de región en planos mecánicos: bloque de título, lista de piezas, tabla de revisiones, notas, vistas de proyección y marcas pequeñas (cotas, marcos GD&T, símbolos de acabado superficial, globos de elemento).
- Salida de cajas delimitadoras con puntuaciones de confianza calibradas, integrable directamente en pipelines de recorte y OCR posterior.
- Funciona sobre planos en estilo JIS y ASME, tanto en papel blanco como en copias azules (blueprints), en versiones limpias y escaneadas.
- Procesamiento por página a 1024x1024, con opción de dividir hojas grandes en mosaicos para recuperar anotaciones pequeñas.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling, y no tiene capacidades de agente.
- Soporte de etiquetas en japonés e inglés en la definición de clases.

## Casos de uso

- Digitalización de archivos CAD históricos: el modelo segmenta cada hoja para que un OCR posterior extraiga metadatos del bloque de título (número de plano, revisión, autor), donde el F1 de 0,981 lo hace fiable.
- Extracción estructurada de listas de piezas: al aislar la región de la lista de materiales, un pipeline downstream puede convertir la tabla en datos estructurados para ERP o PLM.
- Control de revisiones documentales: la detección de la tabla de revisiones permite automatizar la comparación entre versiones de un plano y detectar cambios de revisión.
- Preprocesado para OCR de anotaciones: con umbral 0,30 se capturan más cotas y marcos GD&T, útiles cuando interesa cobertura sobre precisión y el pipeline tolera cajas extra.
- Indexación y búsqueda de planos: al clasificar regiones por tipo se pueden generar índices que permitan búsquedas por vista, notas o bloque de título en repositorios documentales grandes.
- Procesamiento por lotes a gran escala: con más de 50 páginas por segundo en una RTX 4090 y menos de 1 GB de VRAM, es viable procesar miles de hojas en una sola GPU consumer o en un servidor modesto.
- Integración en pipelines de document AI: como etapa de layout previa a modelos de OCR y de comprensión de documentos, sustituyendo heurísticas manuales de recorte.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| F1 (umbral 0,50) en bloques de titulo | 0,981 | 240 hojas CAD reales no vistas, 13 familias de piezas |
| F1 (umbral 0,50) en anotaciones | 0,854 | 240 hojas CAD reales no vistas, 13 familias de piezas |
| F1 (umbral 0,50) en vistas de proyeccion | 0,288 | 240 hojas CAD reales no vistas, 13 familias de piezas |
| F1 global en planos generados | 0,9973 | Conjunto sintetico de entrenamiento/validacion |
| Rendimiento | 55,94 paginas/s | RTX 4090, una pagina a la vez |
| VRAM en inferencia | 0,714 GiB | RTX 4090, una pagina a la vez |

No se han publicado resultados de benchmarks estándar (COCO, MMLU, HumanEval, GSM8K) en la información disponible, dado que se trata de un detector de layout específico de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,714 GiB medidos en RTX 4090 procesando una página a la vez; menos de 1 GB en total.
- GPU recomendadas: RTX 4090 (medido a 55,94 páginas/s); cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso integradas con suficiente memoria).
- Opciones de despliegue: Hugging Face Transformers con `AutoImageProcessor` + `RTDetrV2ForObjectDetection` (ejemplo en `cookbook.py`); ejecución en CPU posible pero sin tiempos publicados; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 55,94 páginas/s en RTX 4090; latencia por página aproximada de 18 ms en esa GPU; tiempos en CPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| oneiron-dev/ja-drawing-layout-rtdetrv2-v1 | 76,65 M | RT-DETRv2 (deteccion de layout) | 1024x1024 | F1 0,981 titulo / 0,854 anotaciones en CAD real | Apache 2.0 | Hugging Face |
| docling-project/docling-layout-heron-101 | no disponible | Detector de layout (modelo base) | no disponible | no disponible (no comparado por el autor) | no disponible en la informacion | Hugging Face |
| Alternativas de layout para documentos genericos (p. ej. modelos tipo DocLayout-YOLO) | no disponible | Deteccion de layout | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la información proporcionada; el autor indica explícitamente que no ha comparado su modelo con el Docling base del que deriva.

## Limitaciones y advertencias

- El modelo se entrenó solo con planos generados proceduralmente; las métricas de producción deben tomarse de las 240 hojas CAD reales (F1 0,981 en título, 0,854 en anotaciones), no del 0,9973 sintético.
- Rendimiento bajo en vistas de proyección (F1 0,288): no debe usarse para decidir a qué vista pertenece una cota o dimensión.
- Resolución fija de 1024x1024: las anotaciones pequeñas en hojas A0 o A1 pueden perderse; se recomienda dividir la hoja en mosaicos antes de la inferencia.
- No se ha probado en planos de arquitectura, esquemas eléctricos ni diagramas P&ID; su uso fuera de planos mecánicos JIS/ASME no está validado.
- No se ha medido el rendimiento en CPU ni comparado con el modelo base Docling.
- Riesgo de cajas espurias con umbrales bajos: el autor recomienda empezar en 0,50 y bajar a 0,30 solo si se prioriza cobertura sobre precisión.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar los términos completos antes de integrarlo en productos.
- Al ser un modelo de detección, no genera texto ni razona: cualquier extracción semántica requiere un OCR o modelo de comprensión posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/ja-drawing-layout-rtdetrv2-v1
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/ja-drawing-layout-rtdetrv2-v1/resolve/main/oneiron-release.json
- Modelo base Docling: https://huggingface.co/docling-project/docling-layout-heron-101
- Ejemplo ejecutable: `cookbook.py` y `COOKBOOK.md` en el repositorio del modelo
