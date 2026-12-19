# the-ones-ai/shelfsense

## Resumen

ShelfSense es una familia de modelos ligeros de deteccion de objetos basados en la arquitectura YOLO (YOLO11 y YOLO26 de Ultralytics), desarrollada por the-ones-ai para la monitorizacion de estanterias en comercio minorista. El modelo resuelve un problema concreto de vision por computador en retail: detectar productos individuales densamente empaquetados en lineales, asi como huecos vacios o parcialmente despoblados que indican rotura de stock o reposicion pendiente.

La familia comparte un esquema unificado de tres clases: `Empty-Space` (hueco vacio), `Reduced` (lineal parcialmente agotado) y `object` (producto individual). Se distribuye en varios checkpoints experimentales y uno de produccion, con variantes de deteccion de huecos (YOLO11n, YOLO26n) y de deteccion de productos entrenada sobre SKU-110K. Su relevancia actual radica en la combinacion de modelos de deteccion muy ligeros con pseudo-etiquetado cruzado entre datasets, lo que permite desplegar inferencia en CPU o GPU de gama baja dentro de flujos de gestion de inventario automatizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics YOLO11 y YOLO26, variantes nano `n`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt` de Ultralytics; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

ShelfSense emplea detectores YOLO de Ultralytics en variantes nano (`n`), pensadas para inferencia de baja latencia. La familia incluye checkpoints derivados de YOLO11n y de YOLO26n, este ultimo orientado a ejecucion en CPU. El modelo de produccion (`production/best.pt`) convive con checkpoints de experimentos versionados: `E04_roboflow_only` (detector de huecos YOLO11n), `E06_pseudo_labels` (modelo unificado de tres clases entrenado con pseudo-etiquetas cruzadas entre datasets), `E07_sku_only` (detector de productos entrenado sobre SKU-110K) y `E09_yolo26n` (candidato de deteccion de huecos para CPU).

El entrenamiento se apoya en dos fuentes principales: SKU-110K para la deteccion densa de productos y datos de Roboflow para los huecos y lineales reducidos. La innovacion destacable es el uso de pseudo-etiquetado cruzado entre datasets para unificar las tres clases en un unico modelo (`E06_pseudo_labels`), lo que permite que un solo checkpoint detecte tanto productos como estados de reposicion. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de ajuste fino con datos adicionales.

## Capacidades

- Deteccion de objetos densos: identifica productos individuales (`object`) en lineales con alta densidad de instancias.
- Deteccion de huecos y lineales reducidos: clasifica `Empty-Space` y `Reduced` para senalar roturas de stock.
- Esquema unificado de tres clases compartido por todos los checkpoints del repositorio.
- Inferencia orientada a CPU en la variante YOLO26n (`E09_yolo26n`).
- Detector de productos especializado en SKU-110K (`E07_sku_only`).
- No dispone de capacidades de lenguaje, tool calling, agentes, vision generativa ni audio: es exclusivamente un modelo de deteccion.

## Casos de uso

- Monitorizacion de lineales en tienda: el modelo detecta productos y huecos en imagenes de estanterias capturadas por camaras fijas o moviles, permitiendo generar alertas de reposicion cuando aparecen clases `Empty-Space` o `Reduced`.
- Auditoria de planogramas: comparando las detecciones `object` con el planograma esperado, se verifica si la disposicion de productos coincide con la definida por la marca.
- Inventario por vision en tienda: la variante `E07_sku_only` entrenada sobre SKU-110K permite contar productos densamente empaquetados sin necesidad de lectores de codigo de barras.
- Reposicion automatica en flujos de trabajo: las detecciones de huecos alimentan sistemas de ticketing o tareas de reposicion para el personal, con inferencia en CPU en dispositivos de borde dentro de la propia tienda.
- Analitica de disponibilidad por franja horaria: procesando capturas periodicas, se mide la tasa de huecos a lo largo del dia para detectar patrones de rotura de stock.
- Despliegue en dispositivos de borde: la variante YOLO26n orientada a CPU permite ejecutar inferencia en mini-PC o camaras inteligentes sin GPU dedicada.
- Control de calidad de imagen en pipelines de vision: el detector de productos sirve como etapa previa para recortar instancias antes de clasificacion fina de SKU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas `precision` y `recall` como metricas del pipeline, pero no se proporcionan valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de variantes YOLO nano (`n`), el consumo esperado es bajo, pero no se documenta cifra concreta.
- GPU recomendadas: no disponible; la variante `E09_yolo26n` esta explicitamente orientada a CPU.
- Cabe en GPU de consumo: previsiblemente si, al ser variantes nano, pero no se confirma con datos en la informacion disponible.
- Opciones de despliegue: libreria Ultralytics (PyTorch `.pt`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| ShelfSense (the-ones-ai) | YOLO11n / YOLO26n | 3 (producto, hueco, reducido) | AGPL-3.0 | Hugging Face |
| YOLO11 (Ultralytics) | Detector generico | 80 (COCO) | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO26 (Ultralytics) | Detector generico | no disponible | AGPL-3.0 | Ultralytics |
| SKU-110K baselines | Deteccion densa de productos | 1 (producto) | variable segun implementacion | Repositorios academicos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datasets de retail (SKU-110K, Roboflow), el rendimiento puede degradarse fuera de ese dominio.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en detecciones densas, especialmente con productos muy solapados.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin componente linguistico.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte; el uso comercial en productos propietarios requiere revisar las obligaciones de liberacion de codigo derivado.
- Caveats para produccion: el repositorio contiene checkpoints experimentales y de produccion sin metricas numericas publicadas; se recomienda validar `production/best.pt` sobre datos propios antes de desplegar. El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el dato no es fiable.

## Enlaces

- Hugging Face: https://huggingface.co/the-ones-ai/shelfsense
- Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Dataset SKU-110K: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
