# RhizomeResearch/libreyolo26-s-obj365

## Resumen

`libreyolo26-s-obj365` es una conversion a JAX/Equinox (libreria Meristax) de los pesos LibreYOLO26s preentrenados en Objects365, un modelo de deteccion de objetos de la familia YOLO. Lo publica RhizomeResearch como parte de Meristax, una libreria de modelos multimodales en JAX/Equinox, y toma como base el checkpoint oficial `LibreYOLO/LibreYOLO26s-obj365`.

El modelo combina un backbone HGNetv2 con una cabeza especifica de tarea y un cuello CSP-PAFPN para tareas densas, con NMS por clase. Con 9.361.611 parametros y un checkpoint de 37,5 MB, esta pensado para deteccion de objetos en imagenes RGB de 640x640 y sirve como punto de partida (pretraining en Objects365) para ajuste fino en dominios concretos.

Su relevancia radica en que ofrece una implementacion pura en JAX/Equinox con pesos en safetensors, verificacion SHA-256 de cada archivo y preservacion de estadisticas de batch sin fusionar y ramas auxiliares entrenables, lo que facilita integrar deteccion YOLO en pipelines JAX sin depender de PyTorch en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 + cuello CSP-PAFPN + cabeza de deteccion con NMS por clase |
| Parametros totales | 9.361.611 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 3x640x640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con una cabeza especifica de tarea. Para tareas densas como la deteccion emplea un cuello CSP-PAFPN y NMS por clase. La familia incluye variantes de deteccion COCO, segmentacion de instancias, pose, deteccion orientada DOTA, clasificacion ImageNet y preentrenamiento en Objects365; este repositorio corresponde a la variante `s` preentrenada en Objects365.

La conversion a Meristax transforma los pesos al layout de parametros JAX/Equinox y los almacena en safetensors. Se preservan las estadisticas de batch sin fusionar y las ramas auxiliares entrenables. El `config.json` incluye un registro de validacion con replay en doble precision de la cabeza cruda y diferencias en float32 frente a la deriva de fusion de PyTorch. Los datos de entrenamiento (numero de tokens o imagenes, composicion del dataset Objects365, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640 (entrada HWC uint8, preprocesado con letterbox a [0, 1] float32).
- Prediccion con NMS por clase sobre salidas densas.
- Preentrenamiento en Objects365, adecuado como base para ajuste fino en dominios especificos.
- Ejecucion en JAX con `jax.vmap` para procesar lotes (el modelo toma un ejemplo sin batch).
- Carga con verificacion SHA-256 de cada archivo y seleccion de `dtype` y `device` al cargar.
- No dispone de tool calling, agentes, capacidades multilingues ni modos de razonamiento (es un modelo exclusivamente de vision).

## Casos de uso

- Deteccion de objetos generica en imagenes: el modelo acepta RGB 640x640 con letterbox y devuelve detecciones con NMS por clase, util como detector base en pipelines de vision.
- Ajuste fino en dominios concretos: al estar preentrenado en Objects365, sirve como inicializacion para entrenar detectores especializados (retail, industria, trafico) con menos datos etiquetados.
- Integracion en pipelines JAX: al estar en JAX/Equinox, se puede componer con otros modelos Meristax y usar `jax.vmap` para lotes sin salir del ecosistema JAX.
- Despliegue en entornos con requisitos de trazabilidad: la verificacion SHA-256 de pesos y el registro de validacion en `config.json` facilitan auditoria de modelos en produccion.
- Prototipado rapido en CPU/GPU consumer: con 9,36 M de parametros y 37,5 MB de pesos, cabe en hardware modesto para pruebas y demos.
- Preprocesado para tareas downstream: usar las detecciones como paso previo de recorte o filtrado antes de modelos de clasificacion, segmentacion o reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la conversion frente a la implementacion upstream: error absoluto maximo de 0,0057 y error absoluto medio de 0,000144.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,36 M de parametros en float32 el peso ocupa aproximadamente 37,5 MB, por lo que el consumo dominado por activaciones a 640x640 es bajo.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM (no se especifica el minimo exacto).
- Opciones de despliegue: Meristax (JAX/Equinox) con `libreyolo26_s_obj365(pretrained=True)` o `meristax.from_pretrained("RhizomeResearch/libreyolo26-s-obj365")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| libreyolo26-s-obj365 (este) | 9.361.611 | 3x640x640 | Apache 2.0 | Hugging Face (Meristax, JAX/Equinox) |
| LibreYOLO/LibreYOLO26s-obj365 (upstream) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face (PyTorch) |
| Otras variantes LibreYOLO26 (COCO, segmentacion, pose, DOTA, clasificacion) | no disponible | no disponible | Apache 2.0 | Repositorio LibreYOLO26 |

La comparativa con modelos externos de la misma categoria (por ejemplo, otras familias YOLO) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion independiente, no un lanzamiento oficial de los autores de LibreYOLO26; no implica respaldo por su parte.
- La licencia es Apache 2.0 heredada de LibreYOLO26, no la licencia propia de Meristax (MIT y Apache-2.0); los terminos pueden cambiar upstream y conviene revisar la version vigente antes de uso comercial.
- El modelo es exclusivamente de vision: no soporta texto, tool calling, agentes ni capacidades multilingues.
- No se han publicado benchmarks de precision (mAP u otros) en la informacion disponible; el rendimiento real en deteccion no esta cuantificado aqui.
- La entrada esta fijada a 3x640x640 RGB con letterbox en [0, 1]; no se documentan otras resoluciones.
- El modelo toma un ejemplo sin batch; para lotes hay que usar `jax.vmap`.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada (aplica el comportamiento habitual de detectores entrenados en Objects365).

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-s-obj365
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
