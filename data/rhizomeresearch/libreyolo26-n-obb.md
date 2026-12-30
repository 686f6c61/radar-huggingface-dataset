# RhizomeResearch/libreyolo26-n-obb

## Resumen

`RhizomeResearch/libreyolo26-n-obb` es una conversion a JAX/Equinox de los pesos de `LibreYOLO/LibreYOLO26n-obb`, un detector de objetos orientados (oriented object detection) de la familia LibreYOLO26. No es un modelo de lenguaje: es un modelo de vision por computador con pipeline `object-detection` que predice cajas delimitadoras rotadas, pensado para escenarios donde los objetos aparecen con orientacion arbitraria (imagenes aereas, satelitales, documentos rotados, etc.). El modelo base lo desarrolla LibreYOLO (autor citado: Xuban Ceccon) y esta conversion la publica RhizomeResearch para su libreria Meristax.

La arquitectura combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza especifica de tarea con NMS por clase, segun la model card. El checkpoint pesa aproximadamente 14,2 MB y los metadatos del Hub registran 3.539.658 parametros totales. La entrada esperada es una imagen RGB de 3 x 1024 x 1024 en float32, con letterbox en el rango [0, 1]. La licencia es Apache 2.0, heredada del proyecto upstream.

Su relevancia es acotada pero clara: permite ejecutar un detector YOLO orientado en el ecosistema JAX/Equinox sin depender de PyTorch en inferencia, con validacion numerica documentada frente a la implementacion original (error absoluto maximo de 0,00111 y error absoluto medio de 3,4e-05). Es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a desarrolladores que ya trabajan con Meristax o JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 + cuello CSP-PAFPN + cabeza especifica de tarea (deteccion orientada) con NMS por clase |
| Parametros totales | 3.539.658 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card menciona carga con `dtype=` para otra precision, sin cuantizaciones preempaquetadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26; no la licencia MIT/Apache-2.0 de Meristax) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox) |
| Entrada | Tensor `x` de forma 3 x 1024 x 1024, ejes (channels, height, width), dtype float32, RGB con letterbox en [0, 1] |
| Libreria | meristax |
| Tamano del checkpoint | 14,2 MB |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con una cabeza especifica de tarea. Las tareas densas utilizan un cuello CSP-PAFPN y NMS por clase. La familia cubre deteccion COCO, segmentacion de instancias y pose, deteccion orientada sobre DOTA, clasificacion ImageNet y preentrenamiento con Objects365. La variante `-obb` corresponde a deteccion orientada, es decir, cajas delimitadoras rotadas en lugar de cajas alineadas a los ejes.

La conversion a Meristax traslada los pesos al layout de parametros de JAX/Equinox y los almacena en safetensors, preservando las estadisticas de batch sin fusionar y las ramas auxiliares entrenables. El origen exacto es `LibreYOLO/LibreYOLO26n-obb` en la revision `894b89cb810a70ed39d82a6c2259d9a1d4427779`, checkpoint `LibreYOLO26n-obb.pt` con SHA-256 `3a56cbd9cd182da0df85a2aee85a7c678be324c5dce846c67abae04c90c96ab5`. El `config.json` incluye un registro de validacion con replay de la cabeza en doble precision, diferencias en float32 y la deriva de fusion de PyTorch. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos orientados (oriented bounding boxes) sobre imagenes RGB de 1024 x 1024.
- Prediccion de cajas rotadas con NMS por clase, adecuada para objetos con orientacion arbitraria.
- Inferencia en JAX/Equinox mediante la libreria Meristax, con carga de checkpoints desde configuracion guardada (`meristax.from_pretrained`).
- Procesamiento de una muestra no batcheada por llamada; el batching se realiza con `jax.vmap`.
- Carga de pesos directamente en otra precision o en acelerador mediante los argumentos `dtype=` y `device=`.
- Verificacion de integridad de cada archivo descargado frente a su digest SHA-256.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Deteccion en imagenes aereas y satelitales: el modelo predice cajas orientadas, lo que permite localizar barcos, aviones, vehiculos o edificios con orientacion arbitraria sin perder informacion por la alineacion a ejes. Es el caso de uso natural de la variante `-obb` entrenada sobre DOTA.
- Analisis de documentos rotados: detectar campos, sellos o elementos graficos en escaneos con inclinacion variable, donde las cajas alineadas a ejes generarian solapamientos y bounding boxes imprecisos.
- Inspeccion industrial: localizar componentes en imagenes de camara con orientacion no fija (piezas en cinta transportadora, placas de circuito, etc.) usando la salida rotada para estimar angulo y posicion.
- Integracion en pipelines JAX existentes: equipos que ya entrenan o despliegan modelos en JAX/Equinox pueden incorporar el detector sin introducir una dependencia de PyTorch en inferencia, gracias a la conversion a safetensors y al layout de parametros de Meristax.
- Prototipado rapido en investigacion: el checkpoint de 14,2 MB y 3,5 millones de parametros permite iterar en entornos con recursos limitados, cargando pesos en precision reducida con `dtype=` y ejecutando en acelerador con `device=`.
- Validacion de conversiones: el registro de validacion del `config.json` (replay en doble precision, diferencias en float32 y deriva de fusion de PyTorch) sirve como referencia para equipos que convierten modelos YOLO a otros frameworks y necesitan comprobar la fidelidad numerica.
- Deteccion en imagenes de dron o robotica movil: la resolucion de entrada de 1024 x 1024 y la salida orientada facilitan la localizacion de objetos en escenas vistas desde angulos no cenitales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la fidelidad de la conversion frente a la implementacion upstream: error absoluto maximo de 0,00111 y error absoluto medio de 3,4e-05 al comparar salidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 3.539.658 parametros en float32, los pesos ocupan aproximadamente 14,2 MB; el consumo real dependera del tamano de activaciones a 1024 x 1024 y del backend JAX.
- GPU recomendadas: no disponible. Al ser un modelo JAX/Equinox, puede ejecutarse en GPU NVIDIA con soporte CUDA o en TPU; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, por el tamano reducido del checkpoint (14,2 MB) y el numero de parametros (3,5 M), aunque no hay datos publicados de VRAM pico ni de latencia en GPUs concretas como RTX 4090.
- Opciones de despliegue: libreria Meristax (`meristax.from_pretrained` o `libreyolo26_n_obb(pretrained=True)`), con soporte de `jax.vmap` para batching y `dtype=`/`device=` para precision y acelerador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-n-obb | 3.539.658 | no aplica | Deteccion orientada (OBB) | Apache 2.0 | Hugging Face (0 descargas) |
| LibreYOLO/LibreYOLO26n-obb | no disponible | no aplica | Deteccion orientada (OBB) | Apache 2.0 | Hugging Face (modelo base upstream) |
| Otras variantes LibreYOLO26 (COCO, segmentacion, pose, clasificacion) | no disponible | no aplica | Deteccion, segmentacion, pose, clasificacion | Apache 2.0 | Repositorio LibreYOLO26 |

El modelo es una conversion del segundo; la diferencia principal es el formato (safetensors con layout JAX/Equinox frente al checkpoint PyTorch `.pt` upstream) y la libreria de ejecucion (Meristax frente a PyTorch). No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas como YOLOv8-OBB o YOLO11-OBB.

## Limitaciones y advertencias

- Es un modelo de vision, no de lenguaje: no soporta generacion de texto, razonamiento, codigo ni capacidades multilingues.
- Entrada fija de 3 x 1024 x 1024 en float32 con letterbox en [0, 1]; no se documenta soporte para otras resoluciones.
- Meristax procesa una muestra no batcheada por llamada; el batching requiere `jax.vmap` explicito.
- La licencia Apache 2.0 es la del proyecto upstream LibreYOLO26, no la de Meristax (MIT y Apache-2.0); los terminos pueden cambiar upstream y conviene verificar la version vigente antes de uso comercial.
- Es una conversion independiente, no una release oficial de los autores upstream; no implica endorsement por su parte.
- No se han publicado benchmarks de precision (mAP) ni de latencia en la informacion disponible, por lo que no se puede evaluar su rendimiento frente a otros detectores orientados.
- Riesgo de alucinacion no aplicable en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y negativos propio de cualquier detector; no hay datos publicados de umbrales de confianza recomendados.
- Sesgos conocidos: no disponibles; dependen del dataset de entrenamiento upstream (DOTA para la variante OBB), no documentado en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-n-obb
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26n-obb
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Libreria Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
