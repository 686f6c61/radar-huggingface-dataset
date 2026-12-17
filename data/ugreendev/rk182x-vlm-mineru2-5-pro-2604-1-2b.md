# UGREENDEV/RK182X-VLM-MinerU2.5-Pro-2604-1.2B

## Resumen

VLM-MinerU2.5-Pro-2604-1.2B-T20 es una conversión a RKNN del modelo multimodal OpenDataLab/MinerU2.5-Pro-2604-1.2B, un VLM de 1.200 millones de parámetros especializado en parsing de documentos (layout, texto, fórmulas y tablas). Lo publica UGREENDEV en Hugging Face y está pensado para ejecutarse en los NPU Rockchip RK1820 y RK1828, no en GPU convencionales.

El modelo resuelve una tarea muy concreta: recibir una imagen de página o documento y devolver su estructura en texto, incluyendo detección de bloques, fórmulas matemáticas y tablas. Al estar cuantizado en w4a16 y empaquetado con el runtime RKNN v1.1.0, permite desplegar OCR documental de alta calidad en hardware de borde con NPU, sin depender de servidores en la nube.

Su relevancia radica en que ofrece una alternativa ligera (1,2B parámetros, contexto de 8k tokens, cuantización de 4 bits) para pipelines de digitalización documental en dispositivos con RK182X, con licencia Apache 2.0 y pesos verificables mediante SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM (image-text-to-text) convertido a RKNN; arquitectura interna del modelo base no disponible |
| Parámetros totales | 1,2B (1.200 millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8192 tokens (8k), según configuración |
| Tipos de cuantización | w4a16 (visión y LLM); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0), con configuraciones por resolución |

Configuraciones disponibles:

| Configuración | Chips | Resolución visión | Cuantización | Cores NPU | Contexto | KVCache |
|---|---|---|---|---|---|---|
| MinerU2.5-Pro-2604-1.2B-1036x1036-w4a16-8-8192-normal | RK1828 | 1036x1036 | w4a16 (visión y LLM) | Visión: 8; LLM: 8 | 8192 | fp16 |
| MinerU2.5-Pro-2604-1.2B-448x448-w4a16-8-8192-normal | RK1820, RK1828 | 448x448 | w4a16 (visión y LLM) | Visión: 8; LLM: 8 | 8192 | fp16 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base: solo indica que es un VLM de tipo image-text-to-text de 1,2B parámetros, orientado a parsing documental. Se trata de una conversión del modelo OpenDataLab/MinerU2.5-Pro-2604-1.2B al formato RKNN, con runtime v1.1.0, para ejecución en NPU Rockchip RK1820 y RK1828.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La conversión aplica cuantización w4a16 tanto al codificador de visión como al LLM, con KVCache en fp16, y soporta dos resoluciones de entrada (1036x1036 para RK1828 y 448x448 para RK1820/RK1828). El repo incluye checksums SHA-256 y un fichero NOTICE con procedencia y detalles de la conversión.

## Capacidades

- Parsing de documentos: detección de layout, extracción de texto, fórmulas y tablas a partir de una imagen de página.
- Generación image-text-to-text: recibe imagen y produce texto estructurado.
- Reconocimiento de una sola imagen por inferencia; el pipeline completo de PDF (segmentación de páginas, orquestación) debe implementarlo la aplicación.
- Contexto de 8192 tokens para secuencias largas de salida.
- Ejecución en NPU Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- No se documentan capacidades de tool calling, agentes, visión general fuera de documentos ni audio.

## Casos de uso

- Digitalización de facturas y recibos en dispositivos de borde: el modelo extrae texto, tablas y campos estructurados de una imagen de documento en un RK1828, apto para terminales de punto de venta o escáneres conectados.
- Procesamiento de artículos científicos con fórmulas: la extracción de fórmulas matemáticas y tablas permite convertir PDFs académicos a Markdown o LaTeX en local, sin enviar documentos a la nube.
- Archivo y gestión documental: integración en un pipeline que pagina PDFs, llama al modelo por página y almacena el resultado estructurado, con contexto de 8k tokens para páginas densas.
- OCR de formularios y contratos: extracción de tablas y campos en entornos con requisitos de privacidad, al ejecutarse íntegramente en el dispositivo con NPU.
- Digitalización de libros y publicaciones técnicas: la resolución 1036x1036 en RK1828 mejora la lectura de tipografías pequeñas y tablas densas.
- Automatización de back-office en hardware embebido: sustitución de servicios OCR en la nube por inferencia local en equipos con RK1820/RK1828, reduciendo latencia y coste por página.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK1820 o RK1828 (no GPU convencional).
- RK1828: configuración 1036x1036, w4a16, 8 cores NPU para visión y 8 para LLM, contexto 8192, KVCache fp16.
- RK1820: configuración 448x448, w4a16, 8 cores NPU para visión y 8 para LLM, contexto 8192, KVCache fp16.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar versión en dispositivo con `rknn-smi -v`.
- Tamaño del repositorio: 1,5 GB (incluye ambas configuraciones y documentación).
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante RKNN Runtime en el chip Rockchip.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLM-MinerU2.5-Pro-2604-1.2B-T20 (este) | 1,2B | 8192 | RKNN (w4a16) | Apache 2.0 | Hugging Face, para NPU RK182X |
| OpenDataLab/MinerU2.5-Pro-2604-1.2B | 1,2B | no disponible | pesos originales | Apache 2.0 | Hugging Face / ModelScope |
| Otros VLM de parsing documental de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base OpenDataLab/MinerU2.5-Pro-2604-1.2B, del que esta versión es una conversión cuantizada para NPU. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Solo procesa una imagen por inferencia; el pipeline completo de PDF (paginación, agregación, postproceso) debe implementarlo la aplicación.
- Requiere RKNN Runtime v1.1.0 y driver compatible; no es ejecutable en GPU ni CPU convencionales.
- Las dos configuraciones tienen chips soportados distintos: la de 1036x1036 solo funciona en RK1828; la de 448x448 en RK1820 y RK1828.
- Deben usarse conjuntamente los ficheros de un mismo directorio de configuración y verificar los SHA-256 antes de desplegar.
- La cuantización w4a16 puede degradar la precisión en fórmulas complejas o tablas densas respecto al modelo original en precisión completa.
- No se documentan idiomas soportados; el modelo base está orientado a parsing documental y su cobertura lingüística no está especificada.
- Riesgo de alucinación en la transcripción de texto o fórmulas no documentado; conviene validar en producción.
- Licencia Apache 2.0 para el modelo fuente, pero se aplican además las licencias del RKNN Toolkit y RKNN Runtime.
- No hay información sobre sesgos conocidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-VLM-MinerU2.5-Pro-2604-1.2B
- Modelo base en Hugging Face: https://huggingface.co/opendatalab/MinerU2.5-Pro-2604-1.2B
- Modelo base en ModelScope: https://modelscope.cn/models/OpenDataLab/MinerU2.5-Pro-2604-1.2B
- Documentación de configuración (inglés): MinerU2.5-Pro-2604-1.2B-1036x1036-w4a16-8-8192-normal/README.md y MinerU2.5-Pro-2604-1.2B-448x448-w4a16-8-8192-normal/README.md dentro del repositorio
- Documentación de configuración (chino): README_CN.md en los mismos directorios
- Licencia: LICENSE en el repositorio
- Procedencia y atribución: NOTICE en el repositorio
