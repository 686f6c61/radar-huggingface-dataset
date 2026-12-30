# RhizomeResearch/libreyolo26-xl-obj365

## Resumen
libreyolo26-xl-obj365 es un modelo de deteccion de objetos en imagenes (pipeline object-detection) que corresponde a una conversion a JAX/Equinox del checkpoint LibreYOLO26xl-obj365 de LibreYOLO, publicado por RhizomeResearch dentro de la biblioteca Meristax. El modelo original combina un backbone HGNetv2 con un cuello CSP-PAFPN y cabezas especificas por tarea con NMS por clase; esta version esta preentrenada sobre Objects365. La relevancia de esta publicacion es de infraestructura: permite ejecutar los pesos LibreYOLO26 en el ecosistema JAX/Equinox sin depender de PyTorch en inferencia, manteniendo estadisticas de lote sin fusionar y ramas auxiliares entrenables, y verificando la integridad de cada fichero con SHA-256.

El repositorio pesa 0,2 GB y los metadatos del Hub indican 55.711.139 parametros. La entrada esperada es un array RGB con letterbox a 640 x 640 en float32, con valores en [0, 1]. No se declaran idiomas, y el pipeline es puramente de vision.

Se trata de una publicacion reciente (creada y actualizada el 30 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse una conversion experimental mas que un artefacto consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo YOLO: backbone HGNetv2, cuello CSP-PAFPN y cabezas por tarea con NMS por clase (familia LibreYOLO26) |
| Parametros totales | 55.711.139 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija de 3 x 640 x 640 px) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 y la carga admite el argumento `dtype=` para otra precision |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (disposicion de parametros JAX/Equinox), 223,0 MB en el checkpoint raiz |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura LibreYOLO26, en la que un backbone HGNetv2 extrae caracteristicas y un cuello CSP-PAFPN las fusiona en varias escalas; sobre esa representacion se aplican cabezas especificas de tarea. En las tareas densas, como la deteccion, la salida se procesa con NMS por clase. Esta variante concreta es el checkpoint `xl` preentrenado en Objects365, que actua como modelo base para ajuste posterior.

No se dispone de datos sobre numero de tokens o imagenes de entrenamiento, composicion del dataset mas alla de la referencia a Objects365, ni sobre si hubo etapas de ajuste fino con perdidas adicionales. La informacion tecnica destacable corresponde a la conversion: los pesos se trasladaron de PyTorch a la disposicion de parametros JAX/Equinox, se conservaron las estadisticas de lote sin fusionar y las ramas auxiliares entrenables, y la validacion frente a la implementacion original reporta un error absoluto maximo de 0,0138 y un error absoluto medio de 0,000282, ademas de la deriva propia de la fusion en PyTorch registrada en `config.json`.

## Capacidades
- Deteccion de objetos densa sobre imagenes RGB de 640 x 640 px con salida por clase y NMS.
- Preentrenamiento en Objects365, pensado como base para ajuste en dominios y clases propios.
- Ejecucion en JAX/Equinox desde la biblioteca Meristax, con carga directa en otra precision o en acelerador mediante `dtype=` y `device=`.
- Integralidad verificada: cada fichero descargado se comprueba contra su digest SHA-256.
- Soporte de lotes mediante `jax.vmap` (la API recibe un unico ejemplo sin lote).
- No dispone de generacion de texto, razonamiento simbolico, tool calling, capacidad de agentes, vision-lenguaje, audio ni capacidad multilingue: es exclusivamente un detector de objetos.

## Casos de uso
- Deteccion de objetos generica en imagenes de proposito general: al estar preentrenado en Objects365, cubre un vocabulario amplio de clases y sirve como punto de partida para filtrar y anotar imagenes en pipelines de vision.
- Ajuste fino para dominios especificos: el checkpoint `xl` se puede reentrenar con clases propias (por ejemplo, deteccion de defectos en linea de produccion) aprovechando las ramas auxiliares conservadas durante la conversion.
- Preetiquetado de datasets: usar el modelo para generar cajas candidatas sobre un corpus de imagenes y revisar manualmente solo las detecciones de baja confianza, reduciendo el coste de anotacion.
- Integracion en stack JAX existente: equipos que ya entrenan o sirven modelos en JAX/Equinox pueden incorporar el detector sin introducir una dependencia de PyTorch en produccion.
- Analisis de imagenes aerea o de vigilancia como base: el modelo de 640 x 640 con NMS por clase es adecuado para conteo y localizacion de objetos en fotogramas individuales, con procesado por lotes mediante `jax.vmap`.
- Validacion de conversiones y reproducibilidad: el registro de errores frente a la implementacion PyTorch (max 0,0138, media 0,000282) permite usar el modelo como referencia para auditar conversiones propias de pesos.
- Prototipado en aceleradores no NVIDIA: al cargar pesos JAX/Equinox con `device=`, puede desplegarse en el hardware compatible con JAX disponible en el entorno, sin depender de CUDA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la comparacion numerica de la conversion: error absoluto maximo de 0,0138 y error absoluto medio de 0,000282 frente a la implementacion upstream en PyTorch.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 55,7 millones de parametros en float32 el peso de los parametros ronda los 223 MB, a lo que hay que sumar activaciones de una entrada de 3 x 640 x 640 px y el coste de compilacion de JAX.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un modelo JAX/Equinox, la recomendacion depende del backend instalado (GPU NVIDIA con CUDA, aceleradores compatibles con JAX o TPU).
- GPU de consumo: por tamano de parametros (223 MB) es plausible que quepa en GPU de consumo, pero no hay datos publicados de consumo de memoria real ni de GPUs verificadas.
- Opciones de despliegue: biblioteca Meristax (`meristax.vision.models.libreyolo26_xl_obj365` o `meristax.from_pretrained`), con ejecucion en JAX y soporte de `jax.vmap` para lotes. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-xl-obj365 (esta ficha) | 55.711.139 | 640 x 640 RGB | Apache 2.0 | Hub, solo JAX/Equinox via Meristax | Conversion independiente, no oficial |
| LibreYOLO/LibreYOLO26xl-obj365 (upstream) | No disponible en la informacion | 640 x 640 RGB | Apache 2.0 | Hub, implementacion PyTorch | Modelo base declarado de esta conversion |
| Otros tamanos de la familia LibreYOLO26 (COCO, segmentacion, pose, DOTA) | No disponible | No disponible | Apache 2.0 | Repositorio LibreYOLO | Misma arquitectura, tareas distintas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al estar preentrenado en Objects365 hereda las limitaciones de cobertura y desequilibrio de clases de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si existe riesgo de falsos positivos y detecciones espurias con confianza baja, habitual en detectores densos.
- Limitaciones de entrada: resolucion fija de 640 x 640 px con letterbox, formato RGB en float32 con valores en [0, 1]; objetos pequenos o imagenes de muy alta resolucion requeriran recortes o reescalado.
- Restricciones de licencia: Apache 2.0 heredada de LibreYOLO26, no las licencias MIT y Apache 2.0 de Meristax. Los terminos pueden cambiar aguas arriba, por lo que conviene revisar la version vigente antes de uso comercial.
- La conversion es independiente y no cuenta con el aval de los autores originales; no debe presentarse como version oficial.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo dia; no hay evidencia publica de uso en produccion.
- Entrada sin lote por defecto: la API de Meristax procesa un ejemplo cada vez, de modo que el batching exige `jax.vmap`.
- No hay informacion sobre cuantizaciones, latencias ni memoria pico; cualquier plan de despliegue debe medirlos en el entorno objetivo.

## Enlaces
- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-xl-obj365
- Modelo base upstream: https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Biblioteca Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
- Cita: Ceccon, Xuban. LibreYOLO26 (2026), DOI 10.5281/zenodo.25725781
