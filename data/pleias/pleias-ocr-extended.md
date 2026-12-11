# PleIAs/Pleias-OCR-Extended

## Resumen

Pleias-OCR-Extended es una extensión del motor OCR Pleias-OCR desarrollada por PleIAs, publicada bajo licencia MIT. Se trata de un sistema de reconocimiento óptico de caracteres de 51,11 millones de parámetros que mantiene intacto el motor central original de 28,34 millones y añade 22,8 millones de parámetros en lectores especialistas cargados de forma perezosa (lazy-loaded) para materiales fuera del OCR impreso estándar y de la escritura manuscrita latina. El modelo se distribuye en formato ONNX y se ejecuta mediante la librería `onnxruntime`, con soporte declarado para CPU y GPU.

La extensión cubre tres frentes: escritura manuscrita no latina (11,6 millones de parámetros, con lectores dedicados para escrituras de derecha a izquierda como árabe, persa, urdu y hebreo, y para escrituras del mundo como devanagari, bengalí, tamil, tailandés, georgiano, amárico e índicas), reconocimiento óptico de partituras musicales u OMR (6,12 millones de parámetros) y escrituras antiguas, históricas y lingüísticas (5,07 millones de parámetros, con un reconocedor único de 3.960 símbolos que cubre 22 sistemas de escritura, incluidos jeroglíficos egipcios, cuneiforme, lineal A y B, siríaco, griego politónico, brahmi, kharoshthi, fenicio, rúnico, ogham, itálico antiguo, copto, gótico, ugarítico, arameo imperial, persa antiguo, árabe meridional antiguo, hebreo antiguo, turco antiguo, IPA y voynich).

La relevancia del modelo radica en que demuestra que es posible ampliar un OCR compacto de 28 millones de parámetros con módulos especialistas que se activan solo bajo demanda mediante un enrutador de página, sin penalización de memoria ni latencia cuando están desactivados. La integración de los módulos adicionales es todavía experimental y puede presentar compromisos de enrutamiento respecto al Pleias-OCR original. Los pesos se publican como un bundle ONNX de 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR modular: motor central CTC/lineNet más enrutador de línea y detectores de región, con especialistas lazy-loaded (ONNX) |
| Parametros totales | 51,11 M (28,34 M del núcleo + 22,8 M de especialistas) |
| Parametros activos | 19,5 M / 8,3 M activos en páginas impresas estándar (los especialistas no se cargan) |
| Longitud de contexto | No disponible (modelo de imagen a texto por líneas y regiones) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP32 ONNX; verificación max_diff ≤ 2,77e-5 frente a PyTorch) |
| Idiomas soportados | No disponible como lista cerrada; cubre latín, escrituras RTL (árabe, persa, urdu, hebreo), escrituras del mundo (devanagari, bengalí, tamil, tailandés, georgiano, amárico, índicas) y 22 escrituras antiguas |
| Licencia | MIT |
| Formato de pesos | ONNX (bundle con `manifest.json`; 1,6 GB de repositorio) |

## Arquitectura y entrenamiento

El sistema se organiza como un pipeline modular. El motor central de 28,34 M de parámetros incluye los componentes `orient2`, `det`, `route_v2`, cuatro módulos CTC para impresión, `math1d_v2`, `rel2` y los módulos perezosos `rec_hw_latin` y `linenet_v4`, y cubre impresión, matemáticas y escritura manuscrita latina y multilingüe. Sobre él se añaden especialistas que se activan por dos vías: el detector de región `det_v14d_music` dispara el módulo OMR cuando detecta regiones de pentagrama, mientras que el enrutador de línea (`route_v2`) despacha las líneas manuscritas RTL y de escrituras del mundo a sus reconocedores correspondientes. El módulo de escrituras antiguas puede activarse también de forma explícita con `mode="ancient"`. Cada especialista se declara en `manifest.json` y se carga estrictamente bajo demanda, de modo que eliminar una entrada del manifiesto lo desactiva sin reentrenar ni afectar al resto.

El entrenamiento del núcleo impreso parte de documentos sintéticos generados por el pipeline PleIAs/synth-ocr. Los especialistas extendidos combinan páginas sintéticas renderizadas con el mismo motor HTML/Chromium (partituras grabadas y manuscritas, ediciones epigráficas y antiguas renderizadas con Noto con degradaciones de época, y escritura manuscrita por ranuras de tinta) con datos de escritura de dominio público. El módulo OMR se entrenó con datos puramente sintéticos más preentrenamiento auto-supervisado tipo MAE, sin destilación. No se especifica en la información disponible el número total de tokens ni la composición detallada del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- OCR de documentos impresos estándar, con resultados que igualan al Pleias-OCR original (74,2 en olmOCR-Bench, 70,9 en OmniDocBench v1.6 CDM, 73,5 en OmniParseBench, 0,0296 CER en BHL IMPACT).
- Reconocimiento de expresiones matemáticas (`math1d_v2`) y de relaciones de layout (`rel2`).
- Escritura manuscrita latina y multilingüe mediante los módulos `rec_hw_latin` y `linenet_v4`.
- Escritura manuscrita de derecha a izquierda: árabe, persa, urdu y hebreo (módulo de 5,61 M, experimental).
- Escritura manuscrita de escrituras del mundo: devanagari, bengalí, tamil, tailandés, georgiano, amárico e índicas (módulo de 5,97 M, experimental).
- Reconocimiento óptico de partituras musicales (OMR): detección de pentagramas y símbolos más lectura de notación con EvidenceNet, con salida en ABC 2.1 mediante `musicxml2abc.py` (Apache-2.0).
- Reconocimiento de 22 escrituras antiguas, históricas y lingüísticas con un único reconocedor de 3.960 símbolos, incluida la lista completa Gardiner de 1.071 jeroglíficos egipcios.
- Escritura manuscrita CJK (chino/Han cursivo): módulo en estado "staged", no incluido en el recuento activo.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento; el modelo es un pipeline de imagen a texto, no un LLM generativo conversacional.

## Casos de uso

- Digitalización de archivos históricos y epigráficos: el módulo `rec_ancient` permite transcribir inscripciones en cuneiforme, jeroglíficos, lineal B, rúnico o griego politónico con un único reconocedor de 3.960 símbolos, lo que simplifica la catalogación de colecciones arqueológicas frente a pipelines por escritura.
- Reconocimiento de partituras en bibliotecas musicales: el módulo OMR detecta pentagramas con `det_v14d_music` y produce ABC 2.1 válido al 100 % en la evaluación del autor, lo que permite convertir escaneos de IMSLP o MuseScore en formato legible por máquina para edición y análisis musicológico.
- Procesamiento de manuscritos árabes y hebreos: el especialista RTL de 5,61 M se activa automáticamente cuando el enrutador detecta una línea manuscrita de derecha a izquierda, útil para digitalizar fondos documentales de archivos nacionales y colecciones de manuscritos.
- Digitalización de manuscritos en escrituras índicas y del sudeste asiático: el especialista de escrituras del mundo cubre devanagari, bengalí, tamil, tailandés, georgiano y amárico, lo que permite procesar colecciones multilingües con un solo bundle en lugar de un modelo por idioma.
- Despliegue en CPU sin GPU: el bundle ONNX en FP32 procesa una página densa de partitura en 254 ms con 4 hilos de CPU (59 ms por extracto), lo que lo hace apto para servidores sin acelerador o para digitalización por lotes en infraestructura modesta.
- OCR documental general en producción: en páginas impresas estándar el sistema mantiene el rendimiento del núcleo (74,2 en olmOCR-Bench) con solo 8,3 M de parámetros activos, adecuado para pipelines de extracción de texto, tablas y matemáticas en facturas, artículos científicos o informes.
- Investigación en documentos singulares: la inclusión de la escritura voynich y de IPA permite experimentar con transcripción de manuscritos no descifrados o de material fonético, aunque con las cautelas propias de un módulo entrenado sobre datos sintéticos.
- Archivística con enrutamiento selectivo: al poder eliminar entradas de `manifest.json`, una institución puede desplegar solo los especialistas que necesita (por ejemplo, únicamente OMR) y mantener el resto desactivado sin coste de memoria ni latencia.

## Benchmarks y rendimiento

Evaluación OMR sobre 5 benchmarks públicos de OMR-NED (distancia normalizada de edición en %, menor es mejor; 0 de 744 páginas fallidas), frente a Copista-2M y Copista-28M:

| Sistema | Params (det + ev) | Latencia 4T CPU (extracto / página) | Quartets IMSLP (252) ↓ | Quartets MuseScore (252) ↓ | Lieder IMSLP (55) ↓ | Lieder MuseScore (64) ↓ | Polish Scans (112) ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `copista-2m` | 4,0 M | — | 11,1 | 9,5 | 16,8 | 15,9 | 34,6 |
| `copista-28m` | 30,8 M | — | 8,9 | 6,7 | 16,9 | 14,7 | **31,7** |
| `omr_music` (FP32 ONNX) | 6,12 M (24,6 MB) | 59 ms / 254 ms | **8,9** | **4,7** | **11,3** | 11,0 | 34,0 |

En 110 extractos degradados (`bank_eval_v0`), `omr_music` alcanza una tasa media de compases erróneos del 3,46 % (0,0 % en cuarteto, 2,27 % en solo, 2,70 % en SATB, 3,17 % en piano), 0,0 % de fallos de cero notas y 100,0 % de salida ABC 2.1 válida.

En documentos impresos estándar, los resultados igualan al Pleias-OCR: 74,2 en olmOCR-Bench, 70,9 en OmniDocBench v1.6 CDM, 73,5 en OmniParseBench y 0,0296 de CER en BHL IMPACT (segundo puesto global). No se han publicado resultados de benchmarks para los módulos de escritura manuscrita RTL, escrituras del mundo ni escrituras antiguas en la información disponible.

## Requisitos de hardware

- El bundle completo ocupa 1,6 GB en disco; el módulo OMR en FP32 ONNX pesa 24,6 MB.
- Inferencia en CPU viable: 59 ms por extracto y 254 ms por página densa de partitura con 4 hilos de CPU en FP32.
- En páginas impresas estándar solo se activan 8,3 M de parámetros (19,5 M en el pipeline completo), por lo que el consumo de memoria es reducido.
- Los especialistas se cargan bajo demanda vía `manifest.json`; desactivarlos no añade memoria ni latencia.
- No se especifica VRAM estimada para GPU en la información disponible, aunque el modelo declara soporte de GPU.
- Despliegue mediante `onnxruntime` con la API Python `pleias_ocr.PleiasOCR(ruta, threads=N)` y `predict_file("pagina.png")`.
- No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el modelo no es un LLM de texto y se sirve como pipeline ONNX.
- GPU recomendadas: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | Rendimiento OMR (Quartets MuseScore ↓) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Pleias-OCR-Extended | 51,11 M (8,3 M activos en impresión) | OCR impreso, matemáticas, manuscrito latino, RTL, escrituras del mundo, 22 escrituras antiguas, OMR | 4,7 | MIT | ONNX en Hugging Face |
| Pleias-OCR (base) | 28,34 M | OCR impreso, matemáticas, manuscrito latino y multilingüe | No aplica (sin OMR) | MIT | Disponible en Hugging Face |
| Copista-2M | 4,0 M | OMR especializado | 9,5 | No disponible en la información | Referencia de comparación del autor |
| Copista-28M | 30,8 M | OMR especializado | 6,7 | No disponible en la información | Referencia de comparación del autor |

Frente a Copista-28M, el módulo OMR de Pleias-OCR-Extended es 5 veces más pequeño (6,12 M frente a 30,8 M) y mejora en 4 de 5 benchmarks públicos, con una reducción de 5,6 puntos en Lieder IMSLP (11,3 frente a 16,9) y de 2,0 puntos en Quartets MuseScore (4,7 frente a 6,7). No se dispone de comparativas publicadas para los módulos de escrituras antiguas o manuscritas frente a alternativas especializadas.

## Limitaciones y advertencias

- La integración de los módulos especialistas es experimental y puede presentar compromisos de enrutamiento respecto al Pleias-OCR original, especialmente en páginas con mezcla de líneas impresas y manuscritas.
- Los módulos de escritura manuscrita RTL y de escrituras del mundo figuran como "Experimental"; el módulo CJK está "staged" y no forma parte del recuento activo.
- Los especialistas se entrenaron en buena parte con datos sintéticos (renderizados con Noto y degradaciones de época), lo que puede reducir la generalización a escaneos reales degradados, salvo en OMR, donde se evaluó sobre datos reales de IMSLP.
- El reconocedor de escrituras antiguas cubre 3.960 símbolos en 22 sistemas; la precisión por escritura no se detalla en la información disponible y la escritura voynich carece de ground truth verificable.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un pipeline CTC de reconocimiento y no un modelo generativo, el riesgo principal es de error de transcripción, no de invención de contenido.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero los datos de entrenamiento de dominio público y sintéticos deben verificarse para usos regulados.
- El rendimiento en idiomas o escrituras no listados no está garantizado; la lista cerrada de idiomas no se publica.
- El despliegue requiere `onnxruntime` y la API `pleias_ocr`; no hay soporte documentado para servidores de inferencia de LLM estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/Pleias-OCR-Extended
- Modelo base Pleias-OCR: https://huggingface.co/PleIAs/Pleias-OCR
- Dataset de entrenamiento: https://huggingface.co/datasets/PleIAs/synth-ocr
