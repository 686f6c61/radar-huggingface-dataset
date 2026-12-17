# NextGen-Institute/hydroground-model

## Resumen

HydroGround es un conjunto de tres checkpoints publicados por NextGen-Institute para el proyecto HydroGround: interfaces sinteticas nativas para grounding de UI basado en LLM en aplicaciones de escritorio de hidroinformatica. El componente principal es `train17_5.pt`, un detector de objetos basado en YOLO11m (20.058.405 parametros) con siete clases orientadas a elementos de interfaz, entrenado en dos etapas sobre pantallas sinteticas. Le acompanan dos modelos ligeros de enlace (`hull_picker.pt` y `ranker.pt`) que resuelven la seleccion de contenedor y el ranking de etiquetas a campos de formulario.

El modelo es relevante porque aborda un problema especifico y poco cubierto: convertir capturas de aplicaciones de escritorio cientifico (concretamente de hidroinformatica) en representaciones estructuradas que un LLM pueda usar para grounding de acciones. A diferencia de detectores de UI genericos, emplea una taxonomia de siete clases adaptada a formularios y vistas de datos, y se distribuye como un artefacto reproducible con hashes SHA-256 publicados y trazabilidad completa del entrenamiento.

La licencia es un punto critico: el detector deriva de los pesos `icon_detect` de Microsoft OmniParser V2 (AGPL-3.0) y se distribuye bajo la misma licencia, mientras que los dos modelos auxiliares son MIT. El repositorio ocupa 0.0 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 20.058.405 (checkpoint `train17_5.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica a un detector de vision) |
| Licencia | AGPL-3.0 para `train17_5.pt`; MIT para `hull_picker.pt` y `ranker.pt` |
| Formato de pesos | PyTorch pickle (`.pt`), libreria Ultralytics |
| Clases detectadas | `button`, `text_input`, `selection`, `navigation`, `data_view`, `data_item`, `container` |
| Tamano de los ficheros | 39 MB (`train17_5.pt`), 29 KB (`hull_picker.pt`), 8 KB (`ranker.pt`) |
| SHA-256 del detector | `d8ccf53a647848a6f9ac59ea64edb039d542b6ed106bf56691f96f13de12ee98` |
| Libreria | Ultralytics (8.3.253 en la etapa 2; 8.3.70 en la etapa 1) |

## Arquitectura y entrenamiento

El detector sigue la arquitectura YOLO11m de Ultralytics, con una cabeza de deteccion reparametrizada de una clase (la original de OmniParser V2 `icon_detect`) a siete clases. El entrenamiento se estructuro en dos etapas. La etapa 1 parte de los pesos publicados de Microsoft OmniParser V2 `icon_detect` y actualiza todas las capas durante 30 epocas a una resolucion de imagen de 1280, con tasa de aprendizaje inicial 0.001, sobre 4.084 pantallas sinteticas. La seleccion de checkpoint en esta etapa combina 0.1 de mAP50 y 0.9 de mAP50-95 sobre el corpus de siete clases. El resultado intermedio (`train17`) no se redistribuye.

La etapa 2, que produce el fichero publicado `train17_5.pt`, continua desde el checkpoint intermedio durante 3 epocas a 1024 pixeles, con las primeras 10 capas congeladas, tasa de aprendizaje inicial 0.0001 (ratio final lineal 1.0), weight decay 0.0005, optimizador AdamW con momentum 0.937, paciencia 3 y semilla 404 determinista. Se usaron 512 imagenes de entrenamiento y 469 de validacion completamente anotadas; la seleccion de checkpoint se hizo por mAP50-95 sobre esas 469 imagenes, eligiendose la epoca 3. La model card advierte explicitamente de que esta continuacion corta no demuestra que tres epocas sea lo optimo ni que el detector haya convergido.

Los otros dos modelos son ligeros y se entrenaron desde cero con datos generados por el autor: `hull_picker.pt` (29 KB) actua como selector aprendido de contenedor y `ranker.pt` (8 KB) como ranker listwise de etiqueta a campo. El checkpoint contiene rutas absolutas embebidas en el campo `train_args` del pickle de PyTorch (incluida una carpeta personal del autor); se conservan deliberadamente porque eliminarlas cambiaria el SHA-256 y romperia la verificabilidad de los resultados publicados.

## Capacidades

- Deteccion de elementos de interfaz en capturas de pantalla de escritorio con siete clases: botones, campos de texto, selectores, navegacion, vistas de datos, items de datos y contenedores.
- Localizacion de contenedores y agrupacion de elementos dentro de ellos, lo que permite construir una jerarquia parcial de la UI.
- Seleccion de contenedor relevante mediante `hull_picker.pt` para acotar el espacio de busqueda.
- Ranking de etiquetas de texto a campos de formulario mediante `ranker.pt` (ranking listwise), util para emparejar la etiqueta visible con el control correspondiente.
- Integracion con pipelines de grounding de UI basados en LLM: el detector aporta las cajas y clases, y los modelos de enlace aportan la asociacion semantica.
- No ejecuta clics ni acciones sobre la interfaz; solo percibe y estructura.
- No recupera un arbol de UI completo: devuelve detecciones y asociaciones parciales.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Automatizacion de aplicaciones de escritorio de hidroinformatica: el detector localiza controles y vistas de datos en capturas de pantalla, y un LLM agente usa esas cajas como objetivos para grounding de acciones en flujos de trabajo repetitivos (carga de series, configuracion de modelos hidrologicos).
- Agentes de UI para software cientifico legacy: en aplicaciones sin API ni accesibilidad fiable, el pipeline detector + `hull_picker` + `ranker` permite a un LLM identificar el campo correcto a partir de su etiqueta y actuar sobre el.
- Generacion de datos sinteticos y evaluacion de agentes: las interfaces sinteticas nativas del proyecto sirven para entrenar y evaluar agentes de grounding sin depender de grabaciones reales, y el detector actua como oraculo de percepcion en esos entornos.
- Extraccion estructurada de formularios: a partir de una captura, el detector segmenta campos, etiquetas y contenedores, y el ranker asocia cada etiqueta con su campo, lo que permite volcar el estado de un formulario a JSON para auditoria o migracion.
- Indexacion y busqueda de capturas de software: clasificar y localizar elementos de UI en repositorios de capturas permite construir indices consultables (por ejemplo, "donde aparece el boton de exportar").
- Control de calidad de interfaces: comparar las detecciones entre versiones de una aplicacion para detectar controles desplazados, renombrados o ausentes en pruebas de regresion visual.
- Investigacion en grounding de UI: el artefacto publica hashes y matrices de resultados verificables, por lo que sirve como baseline reproducible en experimentos de percepcion de interfaz para LLM.

## Benchmarks y rendimiento

Resultados publicados sobre las 469 imagenes de validacion completamente anotadas (procedentes del log de entrenamiento en el conjunto de seleccion de checkpoint):

| Metrica | Valor |
|---|---|
| Precision | 0.9277 |
| Recall | 0.8768 |
| mAP50 | 0.9172 |
| mAP50-95 | 0.8630 |

No se han publicado resultados de benchmarks comparativos con otros detectores de UI en la informacion disponible. La model card indica que las metricas se midieron tambien sobre 23 pantallas reales reutilizadas, con sesgo de seleccion reconocido, pero no se incluyen cifras concretas para ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20,06 M de parametros en precision FP32 el peso ocupa unos 80 MB y el fichero publicado 39 MB, por lo que la huella de memoria es pequena y dominada por las activaciones a la resolucion de entrada (1024 o 1280 pixeles).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente para inferencia a 1024-1280 pixeles; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores; no hay cifras oficiales de latencia ni throughput.
- Opciones de despliegue: Ultralytics (libreria nativa del modelo); exportacion a otros formatos (ONNX, TensorRT) no documentada en la informacion disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HydroGround `train17_5.pt` | 20.058.405 | 7 clases de UI | Imagen 1024-1280 px | AGPL-3.0 | Hugging Face (NextGen-Institute) |
| Microsoft OmniParser V2 `icon_detect` | No disponible | 1 clase (icono) | Imagen (no especificada) | AGPL-3.0 | Hugging Face (microsoft/OmniParser-v2.0) |
| Detectores YOLO11m genericos | 20,06 M (aprox.) | 80 clases COCO | Imagen variable | AGPL-3.0 (Ultralytics) | Ultralytics |

OmniParser V2 `icon_detect` es el upstream directo: HydroGround reparametriza su cabeza de una a siete clases y lo reentrena sobre pantallas sinteticas de hidroinformatica. Los YOLO11m genericos comparten arquitectura y orden de magnitud de parametros, pero su taxonomia COCO no cubre elementos de interfaz. No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de seleccion en la evaluacion: las metricas sobre pantallas reales se midieron en 23 capturas reutilizadas, no en un conjunto independiente.
- Apariencia limitada a Windows: el modelo solo se ha evaluado con el aspecto y la disposicion de Windows; no hay evidencia de generalizacion a macOS, Linux ni interfaces web.
- No recupera un arbol de UI completo ni ejecuta clics: solo detecta elementos y contenedores; la asociacion etiqueta-campo depende de los modelos auxiliares y de la logica del pipeline.
- Convergencia no demostrada: la etapa 2 dura solo 3 epocas y la model card advierte de que no se ha establecido que sea optimo ni que el modelo haya convergido.
- Licencia AGPL-3.0 para el detector: cualquier uso, modificacion o distribucion de `train17_5.pt` queda sujeta a AGPL-3.0, incluida la obligacion de ofrecer el codigo fuente en determinados escenarios de uso en red. La licencia MIT del repositorio de codigo no cubre este fichero.
- Rutas absolutas embebidas en el checkpoint: el pickle de PyTorch contiene rutas del sistema del autor (incluida una carpeta personal). Se conservan a proposito para mantener el SHA-256, pero deben tratarse como procedencia inerte y no como recursos accesibles.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero el detector puede producir detecciones espurias o clasificaciones erroneas en interfaces con estilos no vistos.
- Idiomas: no disponible; el modelo no procesa texto de forma nativa, por lo que el emparejamiento de etiquetas depende del ranker y de la calidad de las etiquetas visibles.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NextGen-Institute/hydroground-model
- Upstream OmniParser V2: https://huggingface.co/microsoft/OmniParser-v2.0
- Licencia upstream (OmniParser V2 `icon_detect`): https://huggingface.co/microsoft/OmniParser-v2.0/raw/main/icon_detect/LICENSE
- Repositorio de codigo companion: no disponible (la model card menciona un repositorio GitHub companion con `CITATION.cff`, pero no se proporciona la URL)
- Paper o articulo: no disponible (la model card menciona "the article" sin enlace)
