# RhizomeResearch/libreyolo26-s-obb

## Resumen

`RhizomeResearch/libreyolo26-s-obb` es una conversion a JAX/Equinox de los pesos de deteccion orientada (OBB, *oriented bounding boxes*) del modelo LibreYOLO26s, publicado por el autor LibreYOLO y reconvertido por RhizomeResearch para su uso en Meristax, una libreria de modelos multimodales escrita en JAX. El modelo resuelve la tarea de deteccion de objetos con cajas delimitadoras rotadas, habitual en imagenes aereas y de satelite, donde las cajas alineadas con los ejes no representan bien objetos como barcos, aviones o edificios.

Tecnicamente es una red de vision de tipo YOLO con backbone HGNetv2, cuello CSP-PAFPN y cabeza especifica de tarea con NMS por clase, entrenada originalmente sobre el conjunto DOTA. Cuenta con 9.552.858 parametros y un checkpoint de 38,3 MB en safetensors. Su relevancia ahora es fundamentalmente practica: permite ejecutar un detector YOLO orientado dentro del ecosistema JAX/Equinox sin depender de PyTorch en tiempo de inferencia, con estadisticas de lote sin fusionar y ramas auxiliares entrenables preservadas.

Es importante senalar que no es un modelo de lenguaje ni un modelo multimodal generativo: es exclusivamente un detector de objetos de vision por computador. La ficha refleja esa naturaleza y no atribuye capacidades de texto, razonamiento o agentes que el modelo no tiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (LibreYOLO26) con backbone HGNetv2, cuello CSP-PAFPN y cabeza OBB especifica de tarea |
| Parametros totales | 9.552.858 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 3 x 1024 x 1024) |
| Tipos de cuantizacion | no disponible (pesos en float32; la carga admite `dtype=` para otra precision) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox) |
| Libreria | meristax |
| Pipeline | object-detection |
| Tamano del checkpoint | 38,3 MB |
| Entrada | tensor 3 x 1024 x 1024, float32, RGB letterboxed en [0, 1] |
| Modelo base | LibreYOLO/LibreYOLO26s-obb |

## Arquitectura y entrenamiento

LibreYOLO26 combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza especifica de tarea. Para las tareas densas, el modelo emplea NMS por clase. La familia LibreYOLO26 cubre deteccion COCO, segmentacion de instancias y pose, deteccion orientada DOTA, clasificacion ImageNet y preentrenamiento con Objects365. La variante `s-obb` corresponde a la tarea de deteccion orientada sobre DOTA.

La conversion a Meristax reorganiza los pesos al layout de parametros de JAX/Equinox y los almacena en safetensors. El proceso preserva las estadisticas de lote sin fusionar y las ramas auxiliares entrenables. La validacion frente a la implementacion original de PyTorch reporta un error absoluto maximo de 0,00487 y un error absoluto medio de 4,89e-05; el registro de validacion en `config.json` incluye la reproduccion en doble precision de la cabeza cruda y las diferencias en float32 junto con la deriva de fusion propia de PyTorch.

No se dispone de informacion sobre el numero de tokens (no aplica), la composicion detallada del dataset de entrenamiento ni sobre el uso de tecnicas de ajuste como RLHF o DPO, que no son relevantes para un detector de objetos. La fuente original es el checkpoint `LibreYOLO26s-obb.pt` de LibreYOLO en la revision `db219bd4e37f9724a369771056051555de4c5a12`.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) sobre imagenes de 1024 x 1024.
- Deteccion en imagenes aereas y de satelite, escenario para el que esta pensada la variante DOTA.
- Salida con NMS por clase para las tareas densas.
- Ejecucion en JAX/Equinox, con soporte de `jax.vmap` para procesar lotes.
- Carga directa a otra precision o a acelerador mediante los argumentos `dtype=` y `device=`.
- Verificacion de integridad de los archivos descargados mediante SHA-256.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de barcos y aeronaves en imagenes de satelite: las cajas orientadas permiten ajustar la rotacion real de los objetos, algo que una caja alineada con los ejes no captura; el modelo esta entrenado sobre DOTA, que incluye este tipo de escenas.
- Analisis de imagenes aereas de alta resolucion: la entrada fija de 1024 x 1024 encaja con recortes de ortomosaicos y permite procesar tiles de forma sistematica.
- Integracion en pipelines JAX existentes: al estar convertido a JAX/Equinox, puede combinarse con otros modelos de Meristax sin introducir una dependencia de PyTorch en inferencia.
- Procesamiento por lotes en acelerador: el uso de `jax.vmap` y la carga con `device=` facilita el despliegue en GPU o TPU para lotes de imagenes.
- Prototipado de deteccion orientada en investigacion: el checkpoint de 38,3 MB y la licencia Apache 2.0 permiten experimentar y ajustar sin restricciones comerciales.
- Validacion de conversiones de modelos: el registro de validacion en `config.json` con errores frente a PyTorch sirve como referencia para verificar reproducibilidad numerica en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la fidelidad de la conversion frente a la implementacion original de PyTorch: error absoluto maximo de 0,00487 y error absoluto medio de 4,89e-05.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,55 millones de parametros en float32 el peso del modelo ocupa aproximadamente 38,3 MB, por lo que el consumo dominante sera el de las activaciones de la entrada de 1024 x 1024.
- GPU recomendadas: no disponible; al ejecutarse en JAX, es compatible con aceleradores soportados por JAX (GPU NVIDIA, TPU), aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido tamano del checkpoint, aunque no se aportan mediciones que lo confirmen.
- Opciones de despliegue: libreria Meristax sobre JAX/Equinox, con carga mediante `meristax.from_pretrained` o la funcion `libreyolo26_s_obb(pretrained=True)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-s-obb | 9.552.858 | Deteccion orientada (OBB) | Imagen 3 x 1024 x 1024 | Apache 2.0 | Hugging Face (Meristax) |
| LibreYOLO/LibreYOLO26s-obb | no disponible | Deteccion orientada (OBB) | Imagen (implementacion PyTorch) | Apache 2.0 | Hugging Face |
| Otras variantes LibreYOLO26 (COCO, segmentacion, pose) | no disponible | Deteccion, segmentacion, pose | Imagen | Apache 2.0 | Repositorio LibreYOLO |

La comparativa se limita a la familia LibreYOLO26, ya que la informacion disponible no incluye datos de modelos alternativos de deteccion orientada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de vision: no procesa texto ni mantiene conversaciones.
- La entrada esta fijada a 3 x 1024 x 1024 con letterboxing en [0, 1]; las imagenes de otras proporciones requieren preprocesado.
- No se han publicado benchmarks de precision (mAP u similares) en la informacion disponible, por lo que el rendimiento en deteccion no puede verificarse con datos.
- La licencia Apache 2.0 proviene de LibreYOLO26, no de Meristax (que usa MIT y Apache-2.0); los terminos pueden cambiar aguas arriba y conviene consultar la version enlazada antes de su uso.
- Es una conversion independiente, no un lanzamiento oficial de los autores originales, y no implica respaldo por su parte.
- El modelo toma un ejemplo sin lote; para procesar lotes es necesario usar `jax.vmap`.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un detector) ni limitaciones de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-s-obb
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26s-obb
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
