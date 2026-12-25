# sansarmeena/OROS-3D

## Resumen

OROS-3D (también denominado OROS-JEPA) es un modelo fundacional de representación 3D para nubes de puntos LiDAR aéreas dispersas en terreno de montaña pronunciada. Lo desarrolla un equipo liderado por Sansar Raj Meena (OGS, Universidad de Padua y Boston University) junto con investigadores de OGS y de la SKLGP de la Universidad Tecnológica de Chengdu. Se trata de un encoder LitePT-S de 12,4 millones de parámetros que parte de los pesos de ForPT y se adapta mediante un esquema de aprendizaje autosupervisado tipo 3D-JEPA con un profesor congelado que observa nubes de puntos densas.

El modelo aborda un problema concreto de teledetección: la separación de suelo desnudo y vegetación en LiDAR aéreo cuando la densidad de puntos es baja y la pendiente es alta, escenario habitual en levantamientos de montaña donde los filtros clásicos y los modelos entrenados con nubes densas pierden precisión. La propuesta es un encoder que aprende representaciones robustas a la densidad y que después se ajusta fino para tareas de segmentación.

Es relevante porque publica resultados medidos de error de terreno desnudo en pendientes superiores a 30° bajo densidades nativas, 8 ppm y 4 ppm, con comparación directa frente a ForPT y frente a etiquetas de suelo perfectas, además de métricas de velocidad y memoria en GPU. El repositorio ocupa 0,4 GB e incluye tanto el backbone (50 MB) como el estado completo de entrenamiento (365 MB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder LitePT-S con objetivo 3D-JEPA (aprendizaje autosupervisado con profesor congelado) |
| Parámetros totales | 12,4 M (encoder) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo sobre nubes de puntos, no textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (pesos derivados de ForPT, MIT) |
| Formato de pesos | PyTorch `.pth` (`torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo es un encoder LitePT-S de 12,4 M de parámetros orientado a nubes de puntos LiDAR aéreas dispersas. Se inicializa desde los pesos de ForPT y se adapta con un esquema 3D-JEPA en el que un profesor congelado procesa nubes densas y el estudiante aprende a partir de versiones dispersas. El checkpoint completo incluye estudiante, profesor ForPT congelado, prototipo, cabezas JEPA y de geometría, y estado del optimizador; el backbone distribuido por separado contiene solo el encoder, con tensores bajo `state_dict` con nombres `module.student.backbone.*`. El encoder no incluye cabeza de tarea: debe ajustarse fino antes de usarse para separar suelo de vegetación.

El corpus de preentrenamiento comprende 3.203 km² de LiDAR aéreo abierto: 320.327 bloques y 70,1 mil millones de puntos, procedentes de Suiza (1.049 km²), Eslovenia (1.120 km²) y Francia (1.034 km², repartidos en Bretaña septentrional 658 km², suroeste y Pirineos occidentales 370 km² y Alpes 6 km²). La lista completa de teselas está en el repositorio de código, bajo `manifests/`. No se documenta en la información disponible el uso de RLHF, DPO ni datos etiquetados durante el preentrenamiento.

## Capacidades

- Extracción de representaciones 3D a partir de nubes de puntos LiDAR aéreas, con énfasis en escenarios de baja densidad de puntos.
- Robustez a densidad: el modelo se evalúa con densidades nativas, 8 ppm y 4 ppm obtenidas por adelgazamiento uniforme de levantamientos reales.
- Separación de suelo desnudo y vegetación tras ajuste fino (tarea de filtrado de suelo).
- Segmentación de instancias de árboles tras ajuste fino (evaluada en FOR-instanceV2 a 15 ppm).
- Aprendizaje con pocas etiquetas: se reportan resultados con el 10 % de las etiquetas en FOR-instanceV2.
- Procesamiento de terreno de montaña con pendientes superiores a 30°.
- No dispone de cabeza de tarea preentrenada; no es un modelo de lenguaje ni soporta tool calling, agentes o capacidades multilingües.

## Casos de uso

- Generación de modelos digitales del terreno en zonas de montaña: tras ajuste fino, el encoder permite filtrar puntos de vegetación y obtener superficies de suelo desnudo con errores de 11,67 cm en densidad nativa y 32,43 cm a 4 ppm en pendientes superiores a 30°, lo que resulta adecuado para cartografía de relieve en levantamientos LiDAR de baja densidad.
- Inventario forestal a partir de LiDAR aéreo disperso: el modelo alcanza un 77,74 % en FOR-instanceV2 a 15 ppm tras ajuste fino, por encima de ForPT (75,25 %), lo que lo hace útil para delimitar copas individuales en inventarios de masa forestal.
- Procesado de levantamientos históricos o de bajo presupuesto: al mantener el rendimiento con densidades simuladas de 8 y 4 ppm, puede aplicarse a campañas LiDAR con menos pulsos por metro cuadrado, reduciendo coste de vuelo y almacenamiento.
- Detección de cambio y seguimiento de deslizamientos en laderas: la capacidad de reconstruir suelo desnudo en pendientes fuertes permite comparar superficies entre campañas para identificar movimientos de masa en terreno escarpado.
- Preentrenamiento y ajuste fino para tareas derivadas de teledetección 3D: el backbone de 50 MB puede servir como inicialización para clasificación de puntos, segmentación semántica o estimación de altura de vegetación en nuevos conjuntos de datos.
- Procesamiento a gran escala con requisitos moderados: con 868k puntos/s en el pipeline de inferencia y 644k puntos/s de extremo a extremo con 1,15 GB de memoria GPU máxima en una RTX PRO 6000, es viable procesar teselas de varios kilómetros cuadrados en una sola GPU de gama profesional.
- Flujos de trabajo con anotación escasa: los resultados con el 10 % de etiquetas (76,38 % frente a 72,55 % de ForPT) permiten plantear proyectos donde la anotación manual de suelo y vegetación es limitada.

## Benchmarks y rendimiento

Error de terreno desnudo en pendientes superiores a 30° (rejilla de 1 m, 12 sitios de test, media de 3 semillas):

| Densidad | OROS-JEPA | ForPT | Etiquetas de suelo perfectas |
|---|---:|---:|---:|
| Nativa | 11,67 ± 0,59 cm | 12,50 ± 0,93 cm | 0 cm |
| 8 ppm | 21,16 ± 0,22 cm | 26,55 ± 0,81 cm | 15,14 cm |
| 4 ppm | 32,43 ± 0,62 cm | 36,51 ± 0,38 cm | 25,53 cm |

FOR-instanceV2 a 15 ppm (una semilla):

| Configuración | OROS-JEPA | ForPT |
|---|---:|---:|
| Con todas las etiquetas | 77,74 % | 75,25 % |
| Con el 10 % de las etiquetas | 76,38 % | 72,55 % |

Rendimiento en una RTX PRO 6000: 868k puntos/s en el pipeline de inferencia, 644k puntos/s de extremo a extremo y 1,15 GB de memoria GPU máxima.

## Requisitos de hardware

- Memoria GPU: 1,15 GB de pico en inferencia según la medición del autor en una RTX PRO 6000.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM; el autor reporta mediciones en RTX PRO 6000, pero no se publican cifras para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, dado el tamaño del encoder (12,4 M de parámetros, 50 MB en disco) y el pico de memoria de 1,15 GB.
- Opciones de despliegue: carga directa con PyTorch mediante `torch.load(path, weights_only=True)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de nubes de puntos.
- Latencia y throughput: 868k puntos/s en el pipeline de inferencia y 644k puntos/s de extremo a extremo en una RTX PRO 6000; no se reporta latencia por bloque ni por tesela.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (4 ppm, error de suelo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OROS-3D (OROS-JEPA) | 12,4 M | Nubes de puntos LiDAR aéreo | 32,43 ± 0,62 cm | Apache 2.0 (derivado de ForPT, MIT) | Hugging Face, pesos `.pth` |
| ForPT | no disponible | Nubes de puntos LiDAR aéreo | 36,51 ± 0,38 cm | MIT | Hugging Face (prs-eth/ForPT) |
| PMF (filtro clásico) | no aplica | Nubes de puntos | Mejor que OROS-JEPA en los dos sitios alemanes a 4 ppm | no disponible | Algoritmo clásico, no es un modelo neuronal |
| MALiBU3D | no disponible | Nubes de puntos | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Significación estadística limitada: frente a ForPT ajustado a 4 ppm, OROS-JEPA tiene menor error en 11 de 12 sitios de test (p = 0,012 sin corregir, 0,037 tras corrección sobre las 4 pruebas primarias y 0,073 sobre las 15 pruebas totales). El sitio de los Pirineos franceses aporta por sí solo el 53 % de la ganancia media.
- El filtro clásico PMF supera a OROS-JEPA en los dos sitios alemanes a 4 ppm.
- No se ha aislado la causa de la mejora: objetivo, corpus y duración de entrenamiento cambiaron simultáneamente respecto a ForPT.
- Semillas únicas: hay una sola ejecución de preentrenamiento y todos los resultados de ajuste fino en FOR-instanceV2 usan una semilla, incluido el resultado de disperso a denso (79,43 % frente a 53,20 %). En esa prueba un modelo sin entrenar obtiene 60,49 %, de modo que ForPT queda por debajo del entrenamiento desde cero.
- Sin ganancia con el encoder congelado: una sonda lineal en FOR-instanceV2 queda por debajo de ForPT en densidad nativa (79,56 % frente a 81,56 %) y ligeramente por debajo con adelgazamiento uniforme a 15 ppm (66,79 % frente a 67,18 %, 3 semillas).
- El corpus no es íntegramente de montaña pronunciada: aproximadamente una quinta parte del área está en Bretaña septentrional, en su mayoría terreno suave.
- Las densidades de 8 y 4 ppm son simuladas mediante adelgazamiento de levantamientos reales, no levantamientos dispersos nativos.
- Solapamiento: las teselas de preentrenamiento no se solapan con las de test, pero no se puede verificar lo mismo para los datos subyacentes a los pesos heredados de ForPT ni para MALiBU3D.
- El encoder no incluye cabeza de tarea: es obligatorio ajustarlo fino antes de usarlo para separar suelo de vegetación.
- Licencia: Apache 2.0 para el modelo, con pesos derivados de ForPT bajo MIT; deben conservarse `NOTICE` y `ForPT_LICENSE.txt` en la redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sansarmeena/OROS-3D
- Pesos base ForPT: https://huggingface.co/prs-eth/ForPT
- Paper: *OROS-3D: Toward a Density-Robust 3D-JEPA Foundation Model for Steep-Mountain Airborne LiDAR*, enviado a arXiv, número pendiente (no disponible)
- Repositorio de código con `manifests/`: no disponible en la información proporcionada
