# nodoscope/deepforest-tree-onnx

## Resumen

`nodoscope/deepforest-tree-onnx` es una conversión a formato ONNX del modelo de detección de copas de árbol `weecology/deepforest-tree`, desarrollado originalmente por Ben Weinstein y el equipo de Weecology (Universidad de Florida) dentro del proyecto DeepForest. El modelo detecta árboles individuales vistos desde arriba en imágenes aéreas y de dron, devolviendo cajas delimitadoras y puntuaciones de confianza. La conversión la ha realizado Nodoscope, que no ha reentrenado ni cuantizado los pesos: únicamente los ha exportado para que puedan ejecutarse sin PyTorch mediante ONNX Runtime.

El interés de esta versión reside en su despliegue ligero: con un repositorio de 0,1 GB, el modelo procesa una imagen de 400 × 400 píxeles en 0,9 s en un portátil con CPU Ryzen 9 5900HS y 290 MB de memoria, sin necesidad de GPU. La fidelidad respecto al original está verificada: sobre 13 imágenes de prueba, ambos modelos detectaron los mismos 384 objetos con diferencias inferiores a 0,0001 píxeles en las cajas y 0,00001 en las puntuaciones.

La relevancia práctica es directa para teledetección forestal: permite integrar el conteo de árboles en pipelines de CPU, aplicaciones de escritorio o entornos sin acelerador gráfico, con una licencia MIT que autoriza uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de detección de objetos de una etapa (familia RetinaNet, según el proyecto DeepForest; no detallada en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de 400 × 400 píxeles a 10 cm/píxel |
| Tipos de cuantización | no disponible (la model card indica que no se ha reducido el modelo; el peso del repositorio es de 0,1 GB) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de texto) |
| Licencia | MIT (Copyright (c) 2019, Ben Weinstein), también para uso comercial |
| Formato de pesos | ONNX (`deepforest-tree.onnx`) con metadatos en `deepforest-tree.json` y `LICENSE` |

## Arquitectura y entrenamiento

El modelo base `weecology/deepforest-tree` pertenece al proyecto DeepForest, una librería de código abierto para detección de objetos en imágenes aéreas. La model card de esta conversión no detalla la arquitectura interna ni los datos de entrenamiento; únicamente indica que se trata del modelo de árboles de DeepForest y que el entrenamiento original corresponde a Weinstein y colaboradores (referencias Weinstein et al. 2020 y Weinstein et al. 2019). Según la documentación del proyecto, el modelo fue entrenado con bosques y arboledas de Norteamérica.

La innovación de esta versión concreta es exclusivamente de empaquetado: la exportación a ONNX elimina la dependencia de PyTorch y permite inferencia con ONNX Runtime en CPU. La model card reporta una equivalencia numérica casi exacta con DeepForest 2.1.0 (diferencias < 0,0001 píxeles en cajas y < 0,00001 en puntuaciones sobre 384 objetos en 13 imágenes), lo que confirma que la conversión no altera el comportamiento del modelo.

## Capacidades

- Detección de copas de árboles individuales en imágenes aéreas y de dron, con salida de cajas delimitadoras (izquierda, arriba, derecha, abajo) y puntuaciones de confianza.
- Inferencia en CPU sin GPU: 0,9 s por imagen de 400 × 400 píxeles en Ryzen 9 5900HS con 290 MB de memoria.
- Resolución de trabajo fija: la red espera 400 × 400 píxeles a 10 cm/píxel; las imágenes con píxeles más finos deben reescalarse.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un detector de objetos puro.
- Soporte de posprocesado NMS (supresión de no máximos) documentado en el ejemplo de uso con OpenCV, con umbrales recomendados de puntuación 0,2 y NMS 0,05.

## Casos de uso

- Inventario forestal con drones: dividir ortomosaicos en teselas de 400 × 400 píxeles a 10 cm/píxel y contar copas por hectárea. El modelo está calibrado para copas de 2 a 6 m de ancho, el rango típico de bosques templados.
- Procesamiento en campo sin GPU: al ejecutarse en CPU con ONNX Runtime (290 MB de memoria, 0,9 s por tesela), puede correr en portátiles de campo o dispositivos embebidos durante la propia campaña de vuelo.
- Monitorización multi-temporal de cobertura arbórea: comparar conteos entre vuelos sucesivos para estimar mortalidad o crecimiento, usando el umbral 0,2 que reduce el sesgo de conteo a un 9 % por debajo del total real.
- Integración en pipelines de teledetección existentes: sustituir la dependencia de PyTorch por ONNX Runtime en servicios de procesamiento de imágenes satelitales o aéreas, reduciendo el peso de las dependencias de producción.
- Estimación de biomasa y carbono a escala de rodal: combinando el conteo de copas con el área de cada caja delimitadora se obtiene una aproximación de densidad y estructura del bosque.
- Validación cruzada con conteo manual: la plantilla "Count trees in a forest" de Nodoscope compara el resultado automático con conteos hechos a mano, útil como control de calidad en zonas donde el modelo rinde peor (huertos, bosques fuera de Norteamérica).
- Investigación ecológica reproducible: los autores publican programas que repiten los benchmarks, lo que facilita citar y reproducir resultados en estudios de ecología forestal.

## Benchmarks y rendimiento

Evaluación sobre las 194 imágenes del benchmark NEON Tree Evaluation (6.633 árboles):

| Umbral de puntuación | Precisión | Recall | Nota |
|---|---|---|---|
| 0,1 (como DeepForest) | 0,62 | 0,77 | Configuración por defecto del original |
| 0,2 (como Nodoscope) | 0,71 | 0,73 | El total contado queda un 9 % por debajo |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; 290 MB de memoria RAM en CPU para una imagen de 400 × 400 píxeles.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU compatible con ONNX Runtime (CUDA o DirectML) puede usarse, pero no se documentan cifras.
- Cabe en cualquier equipo consumer: el ejemplo de referencia es un portátil con Ryzen 9 5900HS sin tarjeta gráfica dedicada.
- Opciones de despliegue: ONNX Runtime en Python (ejemplo oficial en la model card); también es integrable en Nodoscope mediante la plantilla "Count trees in a forest". No se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,9 s por imagen de 400 × 400 píxeles en Ryzen 9 5900HS; no se documentan más cifras.

## Comparativa con modelos similares

| Modelo | Formato | Ejecución | Precisión / Recall (NEON) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nodoscope/deepforest-tree-onnx | ONNX | CPU, sin PyTorch | 0,62/0,77 (umbral 0,1); 0,71/0,73 (umbral 0,2) | MIT | Hugging Face |
| weecology/deepforest-tree | PyTorch | Requiere PyTorch | Equivalente (diferencias < 0,0001 píxeles en cajas) | MIT | Hugging Face |
| Otros detectores de copas | no disponible | no disponible | no disponible | no disponible | no disponible |

La única diferencia material frente al modelo original es el formato y la eliminación de la dependencia de PyTorch; el rendimiento es numéricamente idéntico.

## Limitaciones y advertencias

- Rango de tamaño de copa: rinde mejor con copas de 2 a 6 m de ancho; pierde más de la mitad de las copas más pequeñas y sobrecuenta aproximadamente un 25 % cuando son más grandes.
- Resolución obligatoria: espera píxeles de 10 cm; las imágenes de mayor resolución deben remuestrearse antes de la inferencia.
- Sesgo geográfico: entrenado con bosques y arboledas de Norteamérica; en huertos y en otros bosques el rendimiento puede degradarse notablemente. La model card recomienda contar algunas zonas a mano como control.
- Umbral de puntuación: el umbral afecta al sesgo de conteo; con 0,2 el total queda un 9 % por debajo del real, con 0,1 el recall sube pero la precisión baja a 0,62.
- Riesgo de falsos positivos y dobles detecciones: el ejemplo oficial aplica NMS con umbral 0,05 para eliminar cajas solapadas, paso que no debe omitirse.
- Licencia: MIT permite uso comercial, pero para publicaciones científicas debe citarse a los autores originales (Weinstein et al. 2020 y Weinstein et al. 2019).
- Soporte: los autores de DeepForest no mantienen esta conversión; las incidencias deben dirigirse a Nodoscope.
- No es un modelo de propósito general: no procesa texto, no razona y no tiene capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/nodoscope/deepforest-tree-onnx
- Modelo base: https://huggingface.co/weecology/deepforest-tree
- Repositorio DeepForest: https://github.com/weecology/DeepForest
- Benchmark NEON Tree Evaluation: https://github.com/weecology/NeonTreeEvaluation
- Metodología de benchmarks de Nodoscope: https://nodoscope.github.io/docs/benchmarks/
- Plantilla "Count trees in a forest": https://nodoscope.github.io/docs/templates/count-crowns/
- Repositorio Nodoscope: https://github.com/nodoscope/nodoscope
- Incidencias de esta conversión: https://github.com/nodoscope/nodoscope/issues
- Artículo Weinstein et al. 2020: https://doi.org/10.1111/2041-210X.13472
- Artículo Weinstein et al. 2019: https://doi.org/10.3390/rs11111309
