# RhizomeResearch/libreyolo26-xl-obb

## Resumen

`RhizomeResearch/libreyolo26-xl-obb` es una conversion a JAX/Equinox de los pesos de deteccion orientada (`obb`, oriented bounding boxes) de LibreYOLO26 en su variante `xl`, publicados originalmente por LibreYOLO. El modelo resuelve deteccion de objetos con cajas delimitadoras rotadas, orientada a imagenes aereas y de satelite (el dominio habitual de los conjuntos tipo DOTA), y se distribuye como checkpoint safetensors consumible desde la libreria Meristax.

La arquitectura combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza especifica de tarea con NMS por clase. El checkpoint tiene 56.206.770 parametros y una entrada fija de 3 x 1024 x 1024 pixeles RGB normalizados en [0, 1]. La conversion preserva las estadisticas de lote sin fusionar y las ramas auxiliares entrenables, e incluye un registro de validacion con reproduccion de la cabeza en doble precision frente a la implementacion de referencia en PyTorch (error absoluto maximo de 0,00578).

Su relevancia es acotada pero clara: permite ejecutar pesos de LibreYOLO26 en un stack puro de JAX/Equinox, con verificacion de integridad SHA-256 en la carga y precision o dispositivo configurables, algo util para pipelines de investigacion en vision por computador sobre aceleradores TPU o GPU con JAX. El repositorio es de publicacion reciente, sin descargas ni valoraciones registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos YOLO (familia LibreYOLO26): backbone HGNetv2, cuello CSP-PAFPN, cabeza especifica de tarea con NMS por clase |
| Parametros totales | 56.206.770 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 3 x 1024 x 1024 pixeles) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se indica soporte de `dtype=` para cargar en otra precision, pero no se listan esquemas de cuantizacion) |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas documentadas) |
| Licencia | Apache 2.0 (licencia upstream de LibreYOLO26; no es la licencia de Meristax) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox); checkpoint upstream original en `.pt` (PyTorch) |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con una cabeza especifica de tarea. Las tareas densas emplean un cuello CSP-PAFPN y NMS por clase. La familia cubre deteccion COCO, segmentacion de instancias y pose, deteccion orientada sobre DOTA, clasificacion ImageNet y preentrenamiento con Objects365. Esta variante `xl-obb` corresponde a la tarea de deteccion orientada, es decir, prediccion de cajas rotadas en lugar de cajas alineadas a los ejes.

Los pesos aqui publicados son una conversion independiente de `LibreYOLO/LibreYOLO26xl-obb` (revision `43d429741e50f084861b1a44a11099035599444f`, fichero `LibreYOLO26xl-obb.pt`) al layout de parametros de Meristax en JAX/Equinox, almacenado en safetensors. La conversion conserva las estadisticas de lote sin fusionar y las ramas auxiliares entrenables. La validacion frente a la implementacion upstream reporta un error absoluto maximo de 0,00578 y un error absoluto medio de 4,05e-05; el `config.json` incluye ademas una reproduccion en doble precision de la cabeza cruda y las diferencias en float32 junto con la deriva de fusion de PyTorch. No se detallan en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (oriented bounding boxes), adecuada para objetos con rotacion arbitraria.
- Prediccion con NMS por clase sobre una unica imagen de entrada de 3 x 1024 x 1024 pixeles RGB normalizados en [0, 1].
- Ejecucion en JAX/Equinox con carga verificada por SHA-256 y seleccion de precision (`dtype=`) y dispositivo (`device=`).
- Procesamiento por lotes mediante `jax.vmap`, ya que el modelo espera un ejemplo sin batch.
- Pesos derivados de una familia que tambien cubre deteccion COCO, segmentacion, pose y clasificacion, aunque este checkpoint concreto solo implementa la cabeza OBB.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, multilingueismo, vision general (VQA) ni audio.

## Casos de uso

- Deteccion de vehiculos, barcos y aeronaves en imagenes de satelite: el modelo predice cajas rotadas, lo que permite estimar orientacion y dimensiones reales de objetos alargados donde las cajas alineadas a los ejes introducen mucho ruido.
- Analisis de imagen aerea con drones: la entrada fija de 1024 x 1024 encaja con recortes de teledeteccion y permite inventariar infraestructuras (naves industriales, puentes, paneles solares) con orientacion.
- Pipeline de investigacion en JAX: al estar en layout Equinox, se puede integrar en codigo JAX existente, diferenciar o acelerar en TPU/GPU sin salir del ecosistema.
- Evaluacion comparativa de conversiones: el registro de validacion (error maximo 0,00578 frente a PyTorch) sirve como referencia para auditar la fidelidad numerica de la conversion en entornos de investigacion reproducible.
- Prototipado de lectura documental rotada: deteccion de regiones de texto o sellos con orientacion arbitraria en escaneos, aprovechando la cabeza OBB.
- Anotacion asistida de datasets DOTA: generar preetiquetados orientados para revision humana antes de entrenar modelos propios.
- Control de calidad en inspeccion industrial: localizacion de componentes orientados en lineas de produccion fotografiadas desde angulos no canonicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la fidelidad de la conversion frente a la implementacion upstream: error absoluto maximo 0,00578 y error absoluto medio 4,05e-05.

## Requisitos de hardware

- El checkpoint pesa 225,0 MB (tamano del repositorio 0,2 GB), lo que corresponde a unos 56,2 millones de parametros en precision de 32 bits.
- VRAM estimada para inferencia en float32: aproximadamente 1-2 GB incluyendo pesos, activaciones de una entrada de 3 x 1024 x 1024 y buffers intermedios; en float16/bfloat16 se reduce a la mitad o menos.
- Cabe sin problemas en GPU de consumo: RTX 3060, RTX 4070, RTX 4090 y similares; tambien en TPU y en CPU para inferencia puntual.
- Opciones de despliegue: la via documentada es Meristax sobre JAX/Equinox (`meristax.from_pretrained(...)` o `libreyolo26_xl_obb(pretrained=True)`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-xl-obb | 56,2 M | Entrada fija 3 x 1024 x 1024 | Deteccion orientada (OBB) | Apache 2.0 | Hugging Face, libreria Meristax |
| LibreYOLO/LibreYOLO26xl-obb | No disponible | No disponible | Deteccion orientada (OBB) | Apache 2.0 | Hugging Face, pesos PyTorch `.pt` |
| Otras variantes de la familia LibreYOLO26 (COCO, segmentacion, pose, clasificacion) | No disponible | No disponible | Deteccion, segmentacion, pose, clasificacion | Apache 2.0 | Repositorio upstream LibreYOLO26 |
| Modelos OBB tipo YOLOv8-OBB / YOLO11-OBB | No disponible | No disponible | Deteccion orientada (OBB) | Depende del proyecto (ultralytics, licencia propia) | Repositorios publicos del ecosistema YOLO |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia aplicable es la upstream de LibreYOLO26 (Apache 2.0), no la de Meristax (MIT y Apache 2.0); el fichero `LICENSE` del repositorio es una instantanea que puede cambiar en upstream, por lo que conviene revisar la version vigente antes de uso comercial.
- Es una conversion independiente, no una publicacion oficial de los autores de LibreYOLO26, y no implica respaldo por su parte.
- La resolucion de entrada esta fijada en 3 x 1024 x 1024 pixeles con letterboxing, sin soporte documentado de resoluciones alternativas en esta version.
- El modelo no procesa texto y no dispone de capacidades linguisticas; no puede usarse para tareas de generacion, razonamiento simbolico ni agentes.
- El repositorio no registra descargas ni valoraciones, y no consta en la informacion disponible ningun benchmark de precision (mAP) sobre DOTA u otro conjunto, por lo que el rendimiento real en produccion no esta verificado publicamente.
- No se documenta robustez frente a dominios distintos del aereo (imagen natural, nocturna, termica), tipico de cabezas OBB entrenadas sobre datasets de teledeteccion.
- La carga requiere la libreria Meristax con soporte de LibreYOLO26; no hay integracion documentada con herramientas de inferencia habituales del ecosistema YOLO.
- Riesgo de sesgo y de falsos positivos inherente a un modelo de deteccion sin informes de evaluacion publicados; conviene validar con datos propios antes de desplegar.

## Enlaces

- [Hugging Face: RhizomeResearch/libreyolo26-xl-obb](https://huggingface.co/RhizomeResearch/libreyolo26-xl-obb)
- [Modelo upstream: LibreYOLO/LibreYOLO26xl-obb](https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb)
- [Repositorio LibreYOLO26](https://github.com/LibreYOLO/libreyolo26)
- [Articulo LibreYOLO26 (DOI)](https://doi.org/10.5281/zenodo.25725781)
- [Repositorio Meristax](https://github.com/RhizomeResearch/meristax)
- [Licencia Apache 2.0 de LibreYOLO26](https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE)
- Cita: Ceccon, Xuban. "LibreYOLO26", 2026, DOI 10.5281/zenodo.25725781.
