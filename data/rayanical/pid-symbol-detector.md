# rayanical/pid-symbol-detector

## Resumen

`rayanical/pid-symbol-detector` es un stack de visión por computador en dos etapas para detectar y clasificar símbolos en diagramas de tuberías e instrumentación (P&ID) de plantas industriales. Lo desarrolla el usuario rayanical y se publica bajo licencia Apache-2.0 en todos sus componentes, incluidas las dependencias, lo que lo hace apto para uso comercial sin restricciones copyleft. La primera etapa es un detector agnóstico de clase basado en RF-DETR Large con backbone DINOv2-Base a 896×896 píxeles; la segunda es un clasificador DINOv2-Small a 224×224 píxeles con 34 clases DEXPI y embeddings de 384 dimensiones.

El problema que resuelve es la digitalización de planos P&ID densos, donde los símbolos son pequeños, repetitivos y a menudo desconocidos para el modelo. La separación entre localización y clasificación permite mantener alta exhaustividad (recall) sobre símbolos no vistos y evitar que los símbolos desconocidos se descarten silenciosamente, etiquetándolos como `32_unknown_symbol` para su posterior resolución mediante coincidencia con leyendas o un VLM. El stack está optimizado para NVIDIA H100 con CUDA y BF16, con un consumo aproximado de 3,4 GB de VRAM y menos de un segundo por hoja completa.

Su relevancia actual radica en que ofrece una alternativa de código abierto y comercialmente segura a soluciones propietarias de extracción de P&ID, con resultados verificados en conjuntos de plantas reales no vistas (`test_zenodo_hard` y `OPEN100`) y soporte para coincidencia de leyendas sin entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector RF-DETR Large (DINOv2-Base) + clasificador DINOv2-Small |
| Parámetros totales | Etapa 1: 128M (DINOv2-Base); Etapa 2: 21,6M (DINOv2-Small) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada por imagen/tile) |
| Tipos de cuantización | BF16 (recomendado en H100); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (end-to-end, incluidas dependencias) |
| Formato de pesos | `.pth` (etapa 1, 541 MB) y `.pt` (etapa 2, 43,3 MB); repositorio de 0,6 GB |
| Librería | timm |
| Pipeline HF | object-detection |
| Resolución de entrada | Etapa 1: 896×896; Etapa 2: 224×224 |
| Clases | 34 clases DEXPI (31 conocidas + `32_unknown_symbol` + clase de rechazo de FP) |
| Embeddings | 384 dimensiones (DINOv2-Small) |

## Arquitectura y entrenamiento

El sistema separa localización y clasificación en dos etapas encadenadas. La etapa 1 es un RF-DETR Large con backbone DINOv2-Base que actúa como detector agnóstico de clase ("cualquier símbolo físico"). Procesa la hoja completa normalizada a unos 6.500 px de lado largo mediante tiling multiescala (646 px y 1526 px con 25 % de solapamiento), un filtro de costuras interiores, una pasada macro de página completa para no fragmentar equipos grandes (calderas, columnas), NMS por escala (0,50) y fusión de cajas ponderada entre escalas (0,50). La etapa 2 es un DINOv2-Small a 224 px con BF16 que recibe recortes con 1,45× de contexto y relleno cuadrado blanco que preserva el aspecto. Aplica un filtrado jerárquico DEXPI en tres niveles: puerta de falso positivo (`p(not_a_symbol) >= t_reject`), asignación de clase DEXPI (mejor de 31 clases si supera `t_known`) y respaldo open-set que conserva símbolos reales desconocidos como `32_unknown_symbol`. Además suprime fragmentos de equipos con IoA >= 0,75 y expone embeddings nativos de 384 dimensiones para coincidencia de leyendas sin entrenamiento.

No se documentan en la información disponible el número de tokens de entrenamiento ni la composición del dataset, al tratarse de un modelo de visión. El autor indica que los conjuntos de evaluación reales (`test_zenodo_hard` y `OPEN100`) se mantuvieron estrictamente fuera del entrenamiento, con eliminación de casi-duplicados mediante distancia de Hamming `dhash` <= 8. El paquete incluye scripts de fine-tuning para ambas etapas (`train_stage1_rfdetr.py` sobre COCO de clase única y `train_stage2_dinov2.py` con `ImageFolder` para añadir clases nuevas).

## Capacidades

- Detección de símbolos físicos en hojas P&ID densas, agnóstica de clase en la etapa 1.
- Clasificación en 34 clases DEXPI, incluyendo símbolos de instrumentación, válvulas, equipos y conexiones.
- Detección open-set: conserva símbolos desconocidos como `32_unknown_symbol` en lugar de descartarlos.
- Filtrado de falsos positivos y supresión de ruido (marcas de tubería demolida `--X--`, paneles saturados).
- Coincidencia de leyendas de planta sin entrenamiento (`LegendMatcher`) mediante similitud de embeddings de 384 dimensiones.
- Búsqueda 1-shot de copias de un símbolo en la hoja a partir de una caja de ejemplo (`find_1shot_copies`).
- Soporte de recortes con contexto ampliado (1,45×) y relleno que preserva el aspecto.
- Procesamiento de hojas de gran tamaño mediante tiling multiescala y fusión de cajas.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multimodalidad texto-imagen.

## Casos de uso

- Digitalización de planos P&ID heredados: el pipeline procesa hojas completas de hasta ~6.500 px de lado largo con tiling multiescala y devuelve cajas y clases en píxeles originales, lo que permite convertir planos en papel o PDF en inventarios estructurados de símbolos.
- Auditoría de instrumentación de control: con la configuración orientada a sistemas de control (`det_thr=0.30`, `t_reject=0.85`), el campo `is_control_system` filtra directamente instrumentos y válvulas de control para revisar lazos de control en plantas existentes.
- Gestión de símbolos propietarios de planta: `LegendMatcher` resuelve símbolos personalizados sin entrenamiento comparando embeddings de 384 dimensiones contra recortes de la leyenda de la planta, con umbral de similitud configurable (`min_sim=0.60`).
- Detección de símbolos desconocidos para revisión humana: los símbolos que no alcanzan `t_known` se etiquetan como `32_unknown_symbol` y pueden enviarse a un VLM o a un revisor, evitando pérdidas silenciosas de información.
- Extracción de inventario en plantas nucleares o de proceso: los resultados zero-shot en `OPEN100` (F1 0,8759 en 12 hojas nucleares no vistas) permiten inventariar instrumentación y válvulas sin entrenamiento específico del cliente.
- Integración en pipelines de ingeniería y gemelos digitales: el CLI (`inference.py plant_pid.png --out detections.json`) y la API Python permiten incorporar la extracción a flujos de conversión a DEXPI o a bases de datos de activos.
- Búsqueda de copias de un símbolo concreto: `find_1shot_copies` localiza todas las apariciones de un símbolo a partir de una sola caja de ejemplo, útil para cuantificar válvulas o instrumentos específicos en una hoja.

## Benchmarks y rendimiento

| Benchmark | Descripción | Resultado |
|---|---|---|
| `val_pid` (in-domain, 7168×4561) | Localización de símbolos físicos (2.489 símbolos) | 100,0 % recall (2.489/2.489), 97,1 % precision |
| Stage-1 Val (1.100 tiles / 9.304 cajas) | Localización agnóstica de clase | F1 0,9931 (P=99,24 %, R=99,39 %), mAP@50 = 0,9905 |
| Stage-2 Val (9.600 recortes / 34 clases) | 34 clases DEXPI, incl. off-page de 4 vías, flechas reales, paneles saturados | 97,40 % Top-1, 99,34 % Top-5 (100 % flechas/paneles/DCS, 95–98 % off-page de 4 vías) |
| `test_zenodo_hard` (12 plantas reales) | Zero-shot en P&ID industriales no vistos (1.320 GT, `rf35_rej85`) | F1 0,8508 (P=85,5 %, R=84,7 %) |
| `test_zenodo_hard` (hoja 105, outlier) | Tubería demolida `--X--` con marcas rojas (306 GT) | F1 0,8503 (P=82,9 %, R=87,3 %) |
| `OPEN100` (12 hojas nucleares no vistas) | F1 zero-shot en 4 categorías (892 GT, sin leyenda) | F1 0,8759 (instrument 0,984 con 99,4 % R; valve 0,924 con 97,3 % R; eq 0,659; fit 0,650) |
| `OPEN100` clasificación (hojas 1–11, n=799) | Sin leyenda → con leyenda | 91,5 % zero-shot → 93,6 % con `LegendMatcher` sin entrenamiento |

## Requisitos de hardware

- VRAM estimada: ~3,4 GB en total para ambas etapas en H100 con BF16 y TF32 activados.
- GPU recomendadas: NVIDIA H100 (configuración objetivo del autor, CUDA + BF16). Cabe en una partición MIG de 20 GB junto a servicios de OCR o VLM.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo (RTX 4090, etc.); el autor solo reporta resultados en H100.
- Opciones de despliegue: API Python (`PIDSymbolDetector.from_huggingface`), CLI (`inference.py`), con dependencias fijadas en `requirements.txt` (Apache-2.0 / MIT / BSD). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia: menos de 1 segundo por hoja completa con BF16 y TF32 en H100.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se documentan alternativas de detección de P&ID con las que contrastar parámetros, contexto, rendimiento o licencia). Los benchmarks del autor solo comparan contra conjuntos de evaluación propios y de referencia (`test_zenodo_hard`, `OPEN100`), sin modelos rivales.

## Limitaciones y advertencias

- El repositorio de pesos figura como privado en Hugging Face (`rayanical/pid-symbol-detector`), por lo que el acceso requiere un token de lectura (`HF_TOKEN`) y permisos; las descargas y likes registrados son 0.
- El rendimiento reportado se ha medido exclusivamente en NVIDIA H100 con BF16 y TF32; no hay datos de latencia ni precisión en otras GPUs.
- En `OPEN100`, las categorías de equipos (`eq 0,659`) y fittings (`fit 0,650`) tienen F1 notablemente inferior a instrumentación (0,984) y válvulas (0,924), lo que indica debilidad en esas clases.
- El clasificador cubre 34 clases DEXPI; los símbolos fuera de ese conjunto se etiquetan como `32_unknown_symbol` y requieren resolución posterior (leyenda o VLM).
- Los umbrales (`det_thr`, `t_reject`, `t_known`) son sensibles al dominio: el autor recomienda configuraciones distintas según se priorice recall o precisión, y activar `enhance_faint_colors` para exportaciones AutoCAD con colores tenues.
- Riesgo de falsos positivos en marcas de tubería demolida y paneles saturados, mitigado por la puerta de rechazo pero no eliminado (precision del 85,5 % en `test_zenodo_hard`).
- No se documentan sesgos demográficos ni lingüísticos por ser un modelo de visión; no se documentan limitaciones de idioma.
- Licencia Apache-2.0 sin restricciones copyleft, apta para uso comercial, según el autor.

## Enlaces

- Hugging Face: https://huggingface.co/rayanical/pid-symbol-detector#pragma
- Repositorio de pesos (privado según la model card): `rayanical/pid-symbol-detector`
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
