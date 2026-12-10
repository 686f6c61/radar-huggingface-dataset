# paul-xu/robosuite-gdrnpp-models

## Resumen

`paul-xu/robosuite-gdrnpp-models` es un paquete de pesos de percepción entrenados para el benchmark de robótica [robosuite](https://robosuite.ai). No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de dos componentes de visión por computador orientados a la estimación de pose 6D de objetos manipulables. El primero es un detector YOLOX-M entrenado para las 28 clases de objetos de robosuite; el segundo es una red GDRN (con backbone ConvNeXt-B) independiente por objeto, entrenada para los 12 objetos que aparecen en las tareas del benchmark.

El modelo resuelve un problema concreto: dotar a robosuite de una opción de percepción `--perception` basada en RGB-D que sustituya a la información de estado privilegiada (ground-truth) por estimaciones reales de pose. Con profundidad, el estimador refina cada pose mediante alineamiento de profundidad e ICP. Se entrenó exclusivamente con renders sintéticos de los objetos de robosuite (50.000 imágenes, 4-8 objetos por escena, cámaras aleatorias sobre una mesa).

Es relevante ahora porque permite evaluar políticas de manipulación en robosuite con una tubería de percepción realista y reproducible, sin depender de la pose perfecta. El paquete tiene 5,0 GB, licencia Apache-2.0 y se distribuye con un manifiesto de descarga y verificación de checksums. No está pensado para cargarse de forma autónoma: requiere el código y la configuración de GDRNPP, así como las mallas de los objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-M (detección) + GDRN con backbone ConvNeXt-B (estimación de pose 6D por objeto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch sin cuantizar) |
| Idiomas soportados | no aplica (modelo de visión; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (checkpoints `.pth`); mallas de objetos en OBJ; datos de entrenamiento en formato BOP |

## Arquitectura y entrenamiento

La tubería combina dos etapas. Primero, un detector YOLOX-M (Ge et al., 2021) entrenado para las 28 clases de objetos de robosuite localiza las instancias en la imagen RGB. Después, para cada objeto de las 12 clases con estimador dedicado, una red GDRN (GDRNPP, Liu et al.) con backbone ConvNeXt-B predice la pose 6D. La estimación se refina usando el mapa de profundidad: alineamiento de profundidad e ICP (Iterative Closest Point) contra la malla del objeto. Cada red GDRN se entrenó con un tamaño de objeto fijo y verifica ese tamaño en tiempo de inferencia, rechazando uno distinto y avisando si la malla cambia (checksum).

El entrenamiento usó únicamente renders sintéticos de los objetos de robosuite: 50.000 imágenes con 4-8 objetos por escena y cámaras aleatorias sobre una mesa. No se reporta el uso de datos reales, RLHF ni ajuste fino con imágenes del mundo real. La innovación técnica práctica es la integración de la geometría del objeto (malla y tamaño conocidos) con la predicción neuronal y el refinamiento geométrico por profundidad, lo que reduce el error de pose en escenas claramente visibles.

## Capacidades

- Detección de objetos: YOLOX-M para las 28 clases del catálogo de robosuite.
- Estimación de pose 6D por objeto para 12 objetos: `cube_red`, `cube_green`, `bread`, `can`, `cereal`, `milk`, `door_handle`, `door_panel`, `hook_frame`, `ratcheting_wrench`, `tool_stand`, `hammer`.
- Refinamiento de pose con profundidad (RGB-D): alineamiento de profundidad e ICP contra la malla.
- Verificación de integridad: comprobación del tamaño de objeto entrenado y del checksum de la malla.
- Integración como opción `--perception` del benchmark robosuite.
- Descarga selectiva por tarea mediante `fetch_models.py` con verificación sha256.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de texto, audio o vídeo.

## Casos de uso

- Evaluación de políticas de manipulación en robosuite con percepción realista: sustituir la pose ground-truth por las estimaciones del paquete permite medir la robustez de una política ante errores de percepción de 0,5-2,5 mm y 1-3 grados en objetos claramente visibles.
- Benchmarking de estimadores de pose 6D: usar las escenas sintéticas con ruido de profundidad tipo D435 como referencia reproducible para comparar GDRNPP con otros estimadores.
- Desarrollo de tuberías RGB-D para robótica de manipulación: el par detector + estimador por objeto sirve como plantilla para integrar detección y pose en un bucle de control.
- Docencia e investigación en percepción robótica: el repositorio del curso `aicon-project` y su submódulo `perception/` permiten montar prácticas con descarga selectiva por tarea (0,5-1,8 GB).
- Pruebas de robustez ante oclusión: las tareas Door y ToolHang exponen casos donde la pinza cubre el objeto, útiles para estudiar degradación de la estimación.
- Generación de datos sintéticos de entrenamiento: los datos en formato BOP y las mallas OBJ incluidos permiten reentrenar o aumentar el estimador con nuevas condiciones de cámara.
- Validación de integración de percepción en simuladores: comprobar que una tubería de control tolera errores de orientación de hasta 180 grados en el martillo o de 4-11 grados en la llave de carraca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta únicamente errores de pose en las escenas del benchmark (RGB-D con ruido de profundidad tipo D435 y cajas ground-truth):

| Objeto / condición | Error de traslación | Error de rotación |
|---|---|---|
| Mayoría de objetos claramente visibles | 0,5-2,5 mm | 1-3 grados |
| `door_handle` con pinza cubriéndolo | decenas de mm | no disponible |
| `ratcheting_wrench` | no disponible | 4-11 grados |
| `cereal` (simetría frontal-trasera) | no disponible | salida invertida |
| `hammer` | no disponible | ~180 grados de desviación frecuente |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete completo ocupa 5,0 GB en disco y se compone de un detector y varias redes ConvNeXt-B, por lo que se requiere una GPU con memoria suficiente para cargar el detector y el estimador del objeto en uso.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño de los backbones ConvNeXt-B, se espera que quepan en GPU de consumo con suficiente VRAM, aunque no se confirma.
- ¿Cabe en GPU de consumo? No confirmado en la información proporcionada.
- Opciones de despliegue: código de GDRNPP con configuración propia; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). La descarga se hace con `perception/setup/fetch_models.py` desde el repositorio del benchmark.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Objetos | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `paul-xu/robosuite-gdrnpp-models` | YOLOX-M + GDRN (ConvNeXt-B) | 28 clases detectadas, 12 con pose 6D | RGB-D | Apache-2.0 | Hugging Face, 5,0 GB, con manifiesto sha256 |
| GDRNPP original (BOP2022) | GDRN | Objetos del dataset BOP | RGB(-D) | Apache-2.0 | GitHub `shanice-l/gdrnpp_bop2022` |
| YOLOX original | Detector | Clases COCO | RGB | Apache-2.0 | GitHub Megvii |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con renders sintéticos; no se ha probado con imágenes reales.
- Solo conoce los tamaños de objeto con los que se entrenó (por ejemplo, el cubo de Lift de 40 mm y el mango del martillo de 20 cm); el benchmark fija los tamaños aleatorios de robosuite a esos valores.
- Errores elevados en condiciones de oclusión: el `door_handle` puede desviarse decenas de milímetros cuando la pinza lo cubre.
- Ambigüedad de simetría: la caja de cereales puede salir invertida porque su parte frontal y trasera son idénticas.
- Desviación frecuente de ~180 grados en la orientación del martillo y de 4-11 grados en la llave de carraca.
- Los archivos no están pensados para cargarse de forma autónoma: requieren el código, la configuración y las mallas de GDRNPP.
- La licencia Apache-2.0 cubre los pesos; las mallas exportadas de robosuite son MIT y el código de GDRNPP y YOLOX es Apache-2.0, por lo que conviene revisar la atribución en uso comercial.
- Sin información sobre sesgos, alucinación o rendimiento multilingüe por no ser un modelo de lenguaje.

## Enlaces

- [Hugging Face: paul-xu/robosuite-gdrnpp-models](https://huggingface.co/paul-xu/robosuite-gdrnpp-models)
- [Manifiesto de descarga v1](https://huggingface.co/paul-xu/robosuite-gdrnpp-models/resolve/v1)
- [GDRNPP (código)](https://github.com/shanice-l/gdrnpp_bop2022)
- [robosuite](https://robosuite.ai)
- [Repositorio del curso aicon-project (submódulo perception/)](https://github.com/)
