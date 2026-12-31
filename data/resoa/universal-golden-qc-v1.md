# resoa/universal-golden-qc-v1

## Resumen

`resoa/universal-golden-qc-v1` es un modelo de inspección visual de calidad industrial publicado por el usuario `resoa` en Hugging Face. Su proposito es la deteccion de defectos en contexto de fabrica y, en particular, en prendas de vestir (apparel QC), mediante un enfoque siames de comparacion contra una unica fotografia de referencia ("Golden Sample"). El modelo se distribuye en formato ONNX con un tamano de 1,19 MB y 308.525 parametros, lo que lo hace apto para inferencia en CPU.

Tecnicamente es una red siamesa multi-escala con entrada de 128x128 píxeles que calcula la diferencia de caracteristicas entre dos imagenes (referencia y pieza a inspeccionar) para puntuar la presencia de defectos. El autor lo presenta como un modelo de "Day-1 zero-training": permite desplegar inspeccion sin entrenamiento adicional a partir de una sola imagen de muestra. Esta disenado para resistir perturbaciones tipicas de capturas con movil en mano (desplazamiento de ±4 px, rotacion de ±3°, escala de ±4 %, gradientes de iluminacion y sombra de ±18 %).

La relevancia actual radica en que propone una alternativa de bajo coste computacional frente a enfoques supervisados que requieren grandes volumenes de imagenes etiquetadas por categoria y tipo de defecto. El autor reporta resultados zero-shot sobre seis tipos de defecto y nueve categorias de material estrictamente no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal siamesa (Siamese Cross-Scale Feature-Diff), multi-escala, entrada 128x128 |
| Parametros totales | 308.525 (308,525) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (tamano del repo 0,0 GB segun la ficha; el README indica 1,19 MB) |

## Arquitectura y entrenamiento

El modelo es una red siamesa que procesa pares de imagenes y compara mapas de caracteristicas a multiples escalas ("Cross-Scale Feature-Diff"). La entrada es de 128x128 píxeles y el objetivo es producir una puntuacion de defecto mediante la diferencia entre la imagen de referencia (Golden Sample) y la pieza inspeccionada. El enfoque es zero-shot respecto a categorias de material: no necesita ejemplos de defectos etiquetados de la categoria concreta a inspeccionar.

Segun el README, el entrenamiento se realizo sobre 38 categorias de materiales del dataset DTD con defectos fisicos sinteticos, y la evaluacion se llevo a cabo de forma estrictamente zero-shot sobre 9 categorias de DTD no vistas. No se especifican en la informacion disponible el numero de pares de entrenamiento, el numero de epocas, la funcion de perdida ni detalles de optimizacion. El autor reporta una diferencia maxima absoluta entre la implementacion PyTorch y la exportacion ONNX de 1,91e-06, lo que documenta la fidelidad de la conversion a ONNX.

## Capacidades

- Deteccion de defectos visuales por comparacion contra una imagen de referencia unica (Golden Sample).
- Inspeccion zero-shot sobre categorias de material no vistas durante el entrenamiento.
- Seis familias de defecto universales evaluadas: `hole_tear_cut`, `stain_contamination`, `snag_scratch_crack`, `wrinkle_pucker_dent` y `color_lot_drift` (mas la agregacion macro de las seis).
- Robustez frente a jitter de captura con movil: ±4 px de desplazamiento, ±3° de rotacion, ±4 % de escala y ±18 % de gradiente de iluminacion/sombra.
- Inferencia en CPU con 1,55 ms por par segun el autor.
- Exportacion ONNX lista para despliegue.

## Casos de uso

- Inspeccion de linea de confeccion en el dia 1: el operario fotografia una muestra de referencia valida y el modelo puntua cada prenda nueva sin entrenamiento previo, gracias a la comparacion siamesa contra esa unica imagen.
- Control de calidad en recepcion de materiales: comparar un rollo, tejido o pieza contra una muestra patron para detectar manchas, roturas o deriva de color antes de entrar en produccion.
- Deteccion de deriva de lote de color (`color_lot_drift`): el modelo compara la pieza actual con la referencia cinematografica para alertar de diferencias de tonalidad entre lotes.
- Despliegue en dispositivos de borde o mini-PC de planta: con 308.525 parametros y 1,55 ms por par en CPU, es viable ejecutar la inferencia en hardware sin GPU junto a la camara del puesto de inspeccion.
- Integracion en pipeline de captura con movil: la robustez declarada frente a jitter de ±4 px, ±3° y ±18 % de iluminacion permite usar fotos de operarios con telefono en lugar de un montaje fotografico fijo.
- Prefiltrado en inspeccion final antes de revision humana: usar la puntuacion de defecto para priorizar que piezas se revisan manualmente, reduciendo el volumen de inspeccion visual dedicada.
- Trabajo de investigacion en defect detection zero-shot: por su licencia MIT y su pequeno tamano, sirve como baseline reproducible para comparar con enfoques supervisados o modelos de segmentacion de defectos.

## Benchmarks y rendimiento

Resultados zero-shot reportados por el autor sobre 9 categorias de material de DTD no vistas (1.200 pares):

| Defecto universal | AP | ROC-AUC | Pixel-Diff AP | Margen vs Pixel-Diff |
|---|---:|---:|---:|---:|
| `hole_tear_cut` | 0,9799 | 0,9938 | 0,1947 | +0,7852 |
| `stain_contamination` | 0,9515 | 0,9839 | 0,1621 | +0,7894 |
| `snag_scratch_crack` | 0,9110 | 0,9613 | 0,1708 | +0,7402 |
| `wrinkle_pucker_dent` | 0,9851 | 0,9965 | 0,1726 | +0,8125 |
| `color_lot_drift` | 0,9753 | 0,9893 | 0,2099 | +0,7654 |
| Media macro de 6 defectos | 0,9606 | 0,9850 | 0,1820 | +0,7785 |

No se han publicado en la informacion disponible comparativas con modelos de terceros (por ejemplo, detectores supervisados o segmentadores de defectos); las cifras anteriores solo se comparan contra un baseline de diferencia de píxeles (Pixel-Diff).

## Requisitos de hardware

- VRAM estimada: no requerida para inferencia en CPU; con 308.525 parametros y entrada 128x128 el modelo es extremadamente pequeno (1,19 MB en ONNX). No se dispone de cifras de consumo de VRAM en GPU.
- GPU recomendadas: no disponibles; el autor mide el rendimiento en CPU (1,55 ms por par). Cualquier GPU actual seria sobredimensionada.
- Cabe en GPU de consumo: si, aunque no es necesario; el caso de uso declarado es CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU o GPU; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo visual ONNX de este tipo).
- Latencia y throughput: 1,55 ms por par en CPU segun el autor; el throughput no se reporta explicitamente, pero inferir una tasa a partir de esa latencia implicaria suposiciones no documentadas.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de deteccion de defectos zero-shot o de inspeccion de prendas. El unico baseline incluido es el de diferencia de píxeles (Pixel-Diff) reportado en la propia tabla de benchmarks.

## Limitaciones y advertencias

- Fuerte deformacion de perspectiva (>10°), pliegues pronunciados de la prenda o encuadres completamente desalineados requieren una homografia o alineacion gruesa previa al recorte de parches; el modelo no lo resuelve por si solo.
- Los benchmarks son autoinformados por el autor y se basan en defectos sinteticos generados sobre categorias DTD; el rendimiento en imagenes reales de fabrica no esta validado en la informacion disponible.
- El margen reportado se compara unicamente contra un baseline de Pixel-Diff; no hay comparacion frente a detectores supervisados entrenados por categoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con tamano de repo reportado como 0,0 GB (el README declara 1,19 MB): el modelo carece de validacion independiente por parte de la comunidad.
- No hay informacion sobre sesgos, distribucion de datos de entrenamiento mas alla de DTD ni sobre comportamiento fuera del dominio de materiales textiles o similares.
- Formalmente la licencia MIT permite uso comercial, pero no hay evidencia publica de su uso en produccion ni de su comportamiento con categorias distintas de las evaluadas.
- No es un modelo de lenguaje: no soporta tool calling, agentes, idiomas ni generacion de texto, por lo que las filas correspondientes figuran como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/resoa/universal-golden-qc-v1
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
