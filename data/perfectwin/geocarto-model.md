# PerfectWin/geocarto-model

## Resumen

GeoRas2Vec es un modelo de vision por computador especializado en la vectorizacion automatica de mapas geologicos escaneados o rasterizados. Lo desarrolla el autor independiente PerfectWin y su objetivo es convertir una imagen de mapa geologico en un GeoPackage listo para abrir en QGIS o ArcGIS, con tres capas: poligonos de unidades geologicas (con codigo, nombre, edad y litologia cuando son legibles), lineas de fallas y la tabla de leyenda con estilos QGIS por defecto. Los nombres de las unidades se extraen exclusivamente del texto impreso en el mapa y de su leyenda, nunca se infieren.

Tecnicamente es un pipeline de segmentacion de imagenes compuesto por una U-Net con backbone ResNet-34 que separa las capas de tinta del fondo (plate de color mas siete clases de tinta) y una U-Net++ con backbone EfficientNet-B4 que produce 10 mapas de afinidad de pixeles mas un mapa de fallas. A esto se suman varios modelos auxiliares en scikit-learn y redes pequenas para el reconocimiento de codigos, la comparacion de muestras de leyenda y la propagacion de nombres por color.

La version actual es v0.8, una research preview publicada en noviembre de 2026. Su relevancia radica en que aborda un problema real de digitalizacion cartografica: la mayoria de mapas geologicos historicos solo existen en papel o raster, y su conversion manual a SIG es lenta y costosa. La innovacion principal de v0.8 es la separacion previa de capas impresas, que permite manejar mapas detallados con fondo topografico (curvas de nivel, carreteras) donde la version anterior fallaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de segmentacion: U-Net (ResNet-34) para separacion de capas + U-Net++ (EfficientNet-B4) para segmentacion; modelos auxiliares scikit-learn y redes pequenas para nombres |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, procesa teselas de imagen) |
| Tipos de cuantizacion | fp16 (pesos `best_fp16.pt`); no se documentan otras |
| Idiomas soportados | no disponible (procesa texto impreso en mapas, principalmente codigos geologicos y leyendas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) y pickles de scikit-learn (`.pkl`) |

## Arquitectura y entrenamiento

El modelo se estructura en dos etapas. La primera es un separador de capas basado en U-Net con backbone ResNet-34 que predice, pixel a pixel, el plate de color (el mapa sin tinta) y siete clases de tinta distintas. La segunda etapa es una red de segmentacion U-Net++ con backbone EfficientNet-B4 que recibe la imagen RGB junto con las capas separadas y produce 10 mapas de afinidad de pixeles mas un mapa de fallas. La v0.8 parte de los pesos de la v0.7 y anade el entrenamiento del separador de capas.

El pipeline de nombres combina varios componentes: un lector de codigos geologicos (`code_reader.pt`) que maneja caracteres especiales como Є, Ʀ, superindices, versalitas y el asterisco de zonas offshore; un comparador aprendido de muestras de leyenda y poligonos (`swatch_enc.pt`) que compara color y patron; un ranker de candidatos (`legend_ranker.pkl`) que puntua codigos usando evidencia textual, lineas guia y muestras de leyenda; y un modelo de propagacion (`prop_model.pkl`) que decide cuando un codigo leido puede propagarse a poligonos del mismo color. Se entreno sobre el dataset `PerfectWin/georas2vec`, con teselas de mapas reales (USGS GMNA, BRGM) y mapas sinteticos de cuatro continentes. No se documentan en la informacion disponible el numero de tokens ni detalles de RLHF/DPO (no aplica a un modelo de vision).

## Capacidades

- Segmentacion de instancias de unidades geologicas en mapas escaneados o rasterizados.
- Deteccion y vectorizacion de fallas geologicas como capas de lineas.
- Separacion de capas de tinta impresa (plate de color frente a siete clases de tinta), lo que permite procesar mapas con fondo topografico.
- Lectura de codigos geologicos con caracteres especiales (Є, Ʀ, superindices, versalitas, asterisco offshore).
- Extraccion de nombres de unidades a partir del texto impreso en el mapa y de la leyenda.
- Comparacion de muestras de leyenda por color y patron para asignar codigos a poligonos.
- Propagacion controlada de codigos a poligonos del mismo color cuando la evidencia lo permite.
- Reconocimiento de regiones de agua y zonas fuera del mapa (`water_model.pkl`).
- Exportacion directa a GeoPackage con tabla de leyenda y estilos QGIS por defecto.
- No soporta tool calling, agentes ni razonamiento multi-step; es un modelo de vision especializado, no un LLM.

## Casos de uso

- Digitalizacion de cartografia geologica historica: convertir mapas en papel escaneados a 300 dpi en capas SIG editables, reduciendo el trabajo manual de trazado de poligonos y fallas. La v0.8 alcanza un 96.8 % de area en el poligono correcto en mapas con fondo topografico.
- Integracion en flujos de trabajo QGIS: el GeoPackage de salida se abre directamente con estilos por defecto, lo que permite a geologos revisar y corregir el resultado sin pasos intermedios de conversion.
- Actualizacion de bases de datos geologicas nacionales: procesar series completas de mapas 1:50 000 (por ejemplo, hojas BRGM) para poblar bases de datos con unidades, fallas y leyendas de forma semiautomatica.
- Analisis de riesgo geologico: extraer la traza de fallas de mapas regionales para alimentar modelos de peligrosidad sismica o estudios de tectonica.
- Investigacion en cartografia automatica: el pipeline documenta curvas de entrenamiento, experimentos fallidos y protocolos en `docs/EXPERIMENTS.md`, lo que sirve como base reproducible para experimentos de segmentacion cartografica.
- Control de calidad de leyendas: el ranker y el modelo de propagacion permiten detectar inconsistencias entre el texto impreso y los colores de leyenda, generando sugerencias cuando un codigo no es legible.
- Procesamiento por lotes de mapas sinteticos: con un F1 de fallas de 0.97 en mapas sinteticos de cuatro continentes, es util para generar datasets de entrenamiento o validar pipelines de vectorizacion.

## Benchmarks y rendimiento

Resultados sobre conjuntos no vistos durante el entrenamiento (IoU >= 0.5; small = menos de 1000 px; F1 de fallas a 2 px; escala de inferencia x1.25 en v0.7 y x1.5 en v0.8):

| Test | v0.7 (unidades grandes / pequenas / area correcta / F1 fallas) | v0.8 (unidades grandes / pequenas / area correcta / F1 fallas) |
|---|---|---|
| Escaneos reales USGS GMNA 300 dpi (78 teselas) | 94.5 / 77.0 / 98.5 / 0.78 | 93.4 / 78.7 / 98.2 / 0.78 |
| Mismos escaneos con fondo topografico | 85.5 / 73.0 / 73.7 / 0.44 | 90.6 / 75.6 / 96.8 / 0.79 |
| Hoja BRGM 1:50 000 Calvados (serie no vista) | 83.1 / 63.4 / 70.4 / 0.07 | 84.7 / 45.8 / 90.8 / 0.45 |
| Mapas sinteticos, 4 continentes (530 teselas) | 87.5 / 76.2 / 91.2 / 0.98 | 88.0 / 76.6 / 91.8 / 0.97 |

Rendimiento de nombres (region retenida de 6144 x 6144 px de la hoja norte GMNA, leyenda idealizada):

| Metodo | Area nombrada | Nombres correctos | Area correctamente nombrada |
|---|---|---|---|
| Solo texto | 65.9 % | 94.1 % | 62.0 % |
| Con propagacion por color | 74.7 % | 93.7 % | 69.9 % |

Configuracion realista con leyenda impresa leida automaticamente (v0.7, cuatro zonas retenidas de la hoja sur):

| Metodo | Texto + leyenda | Con propagacion por color | Nombres correctos |
|---|---|---|---|
| Leyenda real, solo firmas de color | 17.2 % | 23.6 % | 90.1 % |
| Leyenda real + comparador aprendido (v0.7) | 31.8 % | 37.5 % | 87.6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 0.2 GB y los pesos se distribuyen en fp16, lo que sugiere requisitos moderados, pero no se detallan.
- GPU recomendadas: no disponible. El pipeline usa PyTorch y procesa teselas de imagen de gran tamano (hasta 6144 x 6144 px en los tests), lo que probablemente requiere GPU con memoria suficiente para inferencia por teselas.
- Cabe en GPU de consumo: no disponible; no se documenta el consumo de memoria por tesela.
- Opciones de despliegue: la herramienta de linea de comandos del repositorio GitHub descarga los modelos automaticamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El autor no incluye comparativas con otras soluciones de vectorizacion cartografica ni con modelos genericos de segmentacion. Se indica "no disponible".

## Limitaciones y advertencias

- Una unidad cuyo codigo nunca aparece impreso o no es legible queda como "Unite non identifiee" con tres sugerencias; no se infiere el nombre.
- Las unidades hermanas con colores casi identicos (por ejemplo, `lK` frente a `K`) causan la mayoria de los errores de propagacion.
- El rendimiento en series de mapas nunca vistas en entrenamiento cae notablemente: en la hoja BRGM Calvados, las unidades pequenas bajan al 45.8 % y el F1 de fallas al 0.45 en v0.8.
- En la configuracion realista con leyenda impresa leida automaticamente, solo el 37.5 % del area queda nombrada (v0.7), lo que limita su uso sin revision humana.
- La v0.8 pierde 1.1 puntos en unidades grandes de escaneos limpios respecto a la v0.7; el autor recomienda usar `revision="v0.7"` si se trabaja solo con mapas de escala pequena sin fondo topografico.
- Los archivos `.pkl` son pickles de scikit-learn: solo deben cargarse desde el repositorio oficial, ya que los pickles pueden ejecutar codigo arbitrario.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir al autor.
- Es una research preview (v0.8) con cero descargas en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan sesgos conocidos ni riesgos de alucinacion en el sentido de LLM, pero el modelo puede producir segmentaciones incorrectas en mapas con estilos graficos muy distintos a los de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PerfectWin/geocarto-model
- Repositorio GitHub: https://github.com/PerfectWin7777/georas2vec
- Guia de inicio rapido: https://github.com/PerfectWin7777/georas2vec#quick-start
- Experimentos y protocolos: https://github.com/PerfectWin7777/georas2vec/blob/main/docs/EXPERIMENTS.md
- Dataset: https://huggingface.co/datasets/PerfectWin/georas2vec
- Figura de resultados en escaneos reales: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/results_real_scans.png
- Figura de separacion de capas en hoja BRGM: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/layers_brgm.png
- Figura de resultados en cuatro continentes: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/results_continents.png
- Figura de region de nombres: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/naming_region.png
- Figura de metodo de geometria: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/method_geometry.png
- Figura de metodo de nombres: https://huggingface.co/PerfectWin/georas2vec-model/resolve/main/figures/method_naming.png
