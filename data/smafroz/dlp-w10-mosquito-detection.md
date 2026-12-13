# smafroz/dlp-w10-mosquito-detection

## Resumen

El modelo `dlp-w10-mosquito-detection`, publicado por el usuario smafroz, es un sistema de dos etapas para la deteccion y clasificacion de especies de mosquitos en fotografias de baja luminosidad. Se desarrollo en el contexto de la competicion de Kaggle planteada en la semana 10 del curso *Deep Learning Practice* del IIT Madras. El repositorio contiene un detector de objetos y dos clasificadores de imagen independientes, junto con un fichero de configuracion que define el pipeline de inferencia.

La primera etapa es un detector Ultralytics YOLO11-L agnostico de clase, entrenado para localizar un unico mosquito por imagen con entrada de 640 pixeles. La segunda etapa recorta la region detectada y la pasa a uno de dos clasificadores basados en `timm` (una ConvNeXt-Base y una EVA-02-Base) que asignan la imagen a una de las seis especies objetivo: *Aedes aegypti*, *Aedes albopictus*, *Anopheles*, *Culex*, *Culiseta* y *Japonicus/Koreicus*.

El interes del modelo es fundamentalmente practico y educativo: demuestra un patron clasico de deteccion seguida de clasificacion (detect-then-classify) aplicado a un problema de entomologia sanitaria, con un repositorio ligero (0,7 GB) y licencia MIT que permite reutilizacion sin restricciones. No es un modelo de lenguaje ni un modelo fundacional; es un conjunto de pesos especializados para una tarea concreta de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLO11-L (Ultralytics) + clasificadores ConvNeXt-Base y EVA-02-Base (timm) |
| Parametros totales | no disponible (no se especifica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos `.pt` en precision original) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, compatible con Ultralytics y `timm.load_state_dict`) |

## Arquitectura y entrenamiento

El sistema se compone de un detector y dos clasificadores. El detector `detector.pt` es un YOLO11-L de Ultralytics configurado como detector agnostico de clase (una sola clase, "mosquito") con resolucion de entrada de 640 pixeles. Su funcion es localizar y recortar el mosquito presente en cada fotografia, asumiendo que hay exactamente un especimen por imagen, tal como especifica la competicion.

La segunda etapa usa dos clasificadores de `timm` cuyos nombres exactos se declaran en `config.json`: un ConvNeXt-Base (`cls-cnxb.pt`) y un EVA-02-Base (`cls-eva02b.pt`). Ambos se cargan con `timm.create_model(name, pretrained=False, num_classes=6)` y se inicializan con `load_state_dict`. El fichero `config.json` define los tamanos de recorte y de entrada, los pesos de cada clasificador y la regla que convierte las probabilidades en una unica clase por imagen (probablemente un ensamblado o una seleccion por umbral). No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento o ajuste fino especificas; estos datos no estan disponibles.

## Capacidades

- Deteccion de objetos: localiza un mosquito en fotografias de baja luminosidad mediante YOLO11-L.
- Clasificacion de especies: asigna la imagen a una de seis clases (aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus).
- Pipeline de dos etapas: combina deteccion y clasificacion con recorte intermedio segun `config.json`.
- Ensamblado de clasificadores: integra dos modelos (ConvNeXt-Base y EVA-02-Base) con pesos configurables.
- Inferencia reproducible: incluye `inference.ipynb` que descarga el repositorio con `huggingface_hub.snapshot_download`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Vigilancia entomologica en salud publica: el pipeline permite procesar trampas de luz con fotografias nocturnas y clasificar automaticamente las especies capturadas, lo que facilita el seguimiento de vectores como *Aedes aegypti* o *Anopheles* sin revision manual de cada imagen.
- Monitorizacion de mosquitos en programas de control: al detectar y clasificar en una sola pasada, se puede integrar en estaciones de captura que envian imagenes a un servidor y generan alertas por especie, gracias a la licencia MIT y al reducido tamano del repositorio (0,7 GB).
- Investigacion en ecologia de vectores: los investigadores pueden reutilizar `detector.pt` como extractor de regiones de interes y los clasificadores como linea base para comparar con modelos propios, dado que el codigo de inferencia esta incluido.
- Educacion y docencia en vision por computador: el repositorio sirve como ejemplo completo de un pipeline detect-then-classify con YOLO y `timm`, util para cursos de deep learning aplicado.
- Clasificacion de imagenes de campo en dispositivos con GPU consumer: al ser modelos de vision de tamano medio, se pueden desplegar en estaciones locales con una GPU de gama alta, reduciendo la dependencia de la nube en zonas rurales.
- Generacion de datasets etiquetados: el detector puede usarse para pre-anotar nuevas imagenes de mosquitos y acelerar la creacion de conjuntos de entrenamiento para modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,7 GB, por lo que la inferencia en precision original requiere espacio para YOLO11-L y los dos clasificadores (ConvNeXt-Base y EVA-02-Base), lo que en la practica supone varios GB de VRAM.
- GPU recomendadas: no disponibles en la model card; por el tamano de los modelos, se puede esperar que funcionen en GPUs de gama alta como RTX 3090, RTX 4090, A100 o H100.
- GPU consumer: probablemente cabe en GPUs consumer de gama alta con suficiente VRAM, aunque no se especifica el minimo exacto.
- Opciones de despliegue: Ultralytics para el detector y PyTorch/`timm` para los clasificadores; el notebook de inferencia usa `huggingface_hub.snapshot_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- El modelo esta disenado para imagenes con un unico mosquito por fotografia; no se ha validado para escenas con multiples especimenes.
- Entrenado para fotografias de baja luminosidad de la competicion; su rendimiento en condiciones de iluminacion distintas no esta documentado.
- Solo cubre seis especies; cualquier especie fuera de esa lista se asignara erroneamente a una de las seis clases.
- No se documentan sesgos, tasas de alucinacion ni metricas de error en la model card.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se especifican los requisitos minimos de hardware ni el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/smafroz/dlp-w10-mosquito-detection
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
