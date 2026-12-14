# Xingqiao-2002/ScaffoldAR

## Resumen

ScaffoldAR es un conjunto de checkpoints para la generación de conformaciones de polímeros basado en difusión de coordenadas. Lo publica el usuario Xingqiao-2002 y se apoya en Uni-Mol2, un modelo de representación molecular de 1.100 millones de parámetros, cuyas características se emplean como entrada de una red de difusión de 12 capas que predice la geometría 3D de las cadenas poliméricas.

El modelo resuelve un problema concreto de la química computacional: dada la estructura química de una repetición de polímero, generar una conformación tridimensional plausible. Para ello descompone la tarea en dos etapas: `path_best.pt` modela la trayectoria del centroide de las unidades repetidas y `local_best.pt` modela los ángulos de torsión y la orientación SO(3) de cada unidad. Esta separación entre geometría global y orientación local es la innovación principal del trabajo.

Es relevante ahora porque la generación de conformaciones de polímeros sigue siendo un cuello de botella frente a las proteínas, donde los modelos de difusión están mucho más maduros. ScaffoldAR ofrece checkpoints abiertos (GPL-3.0) y un pipeline de muestreo reproducible, aunque con un alcance muy específico y sin documentación de uso general más allá del script de generación incluido en el repositorio de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de coordenadas de 12 capas sobre características de Uni-Mol2 (1.1B) |
| Parametros totales | No disponible (el extractor Uni-Mol2 tiene 1.1B; la red de difusión no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo molecular, no lingüístico) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`path_best.pt`, `local_best.pt`) |

## Arquitectura y entrenamiento

ScaffoldAR es un modelo de difusión de coordenadas aplicado a conformaciones de polímeros. La red principal tiene 12 capas y opera sobre características extraídas por Uni-Mol2 en su variante de 1.1B parámetros. El diseño separa dos subproblemas: la predicción de la trayectoria del centroide de las unidades repetidas (checkpoint `path_best.pt`) y la predicción de torsiones y orientación SO(3) de cada unidad (checkpoint `local_best.pt`). El muestreo combina ambos mediante pasos de difusión con guiado (`--guide`, `--jguide`), escalado de ruido y control del número de pasos de coordenadas.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de refinamiento tipo RLHF o DPO (no aplicables en este dominio). El conjunto de evaluación es PolyConf, y los ficheros de test que consume el muestreador, así como las características `unimol2_1.1B/test_unimol2.npz`, están publicados en el dataset `Xingqiao-2002/ScaffoldAR-training-data`. El repositorio de código se encuentra en la rama `scaffoldar` de `liugangcode/pfm_dev`, carpeta `scaffoldar/`.

## Capacidades

- Generación de conformaciones 3D de polímeros a partir de la estructura de las unidades repetidas.
- Modelado de la geometría global de la cadena mediante la trayectoria del centroide de las unidades.
- Modelado de la geometría local mediante ángulos de torsión y orientaciones SO(3) por unidad repetida.
- Muestreo con difusión guiada, con parámetros ajustables de guiado, escala de ruido y número de pasos.
- Evaluación integrada sobre el conjunto de test PolyConf.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingües, visión ni audio.

## Casos de uso

- Cribado conformacional de polímeros: generar un conjunto de conformaciones plausibles para una unidad repetida antes de simulaciones de dinámica molecular más costosas, reduciendo el espacio de búsqueda inicial.
- Estudio de propiedades dependientes de la forma de la cadena: usar las conformaciones generadas para estimar magnitudes geométricas (radio de giro, distancias entre centros de unidad) y correlacionarlas con propiedades macroscópicas.
- Generación de estructuras de partida para refinamiento con mecánica molecular: las conformaciones de ScaffoldAR pueden servir como punto de partida para minimización de energía con campos de fuerza clásicos.
- Comparación de familias de polímeros: ejecutar el muestreador sobre distintas unidades repetidas y comparar la distribución de conformaciones generadas para identificar diferencias estructurales.
- Reproducción de resultados de investigación: el pipeline y los checkpoints permiten reproducir las métricas S-MAT-R 19.14 y S-MAT-P 42.88 sobre PolyConf con semilla fija (`--seed 0`).
- Integración en flujos de diseño de materiales: incorporar la generación de conformaciones como etapa previa en pipelines de descubrimiento de polímeros con propiedades objetivo, siempre con validación experimental posterior.
- Docencia y prototipado en quimioinformática: el par de checkpoints y el script `scaffoldAR.generate_v131_test` permiten montar un ejemplo funcional de difusión aplicada a moléculas sin entrenar desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test PolyConf:

| Metrica | Valor |
|---|---|
| S-MAT-R | 19.14 |
| S-MAT-P | 42.88 |

No se han publicado en la información disponible resultados comparativos con otros modelos de generación de conformaciones de polímeros (MMLU, HumanEval, GSM8K y similares no aplican a este dominio).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1.1 GB y el extractor de características Uni-Mol2 de 1.1B parámetros requiere memoria adicional en GPU.
- El comando de ejemplo usa `--device cuda:0` y `--batch 16`, lo que sugiere ejecución en GPU dedicada.
- GPU recomendadas: no disponibles; por el tamaño del extractor, una GPU con al menos 16-24 GB de VRAM es un punto de partida razonable, aunque no está confirmado por el autor.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en RTX 4090 si el extractor cabe en 24 GB, pero no hay datos publicados.
- Opciones de despliegue: script propio `scaffoldAR.generate_v131_test` del repositorio de código; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión molecular).
- Latencia y throughput: no disponibles; el ejemplo usa 200 pasos de coordenadas y 50 pasos de muestreo con batch 16.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de generación de conformaciones de polímeros (parámetros, contexto, rendimiento, licencia y disponibilidad). Los benchmarks publicados solo cubren las métricas S-MAT-R y S-MAT-P sobre PolyConf, sin referencias a líneas base.

## Limitaciones y advertencias

- Alcance restringido al dominio de polímeros: no es un modelo de propósito general ni un modelo de lenguaje.
- Documentación mínima: la model card solo describe los dos checkpoints y un comando de ejemplo; no hay guía de instalación completa ni API estable.
- Dependencia de Uni-Mol2: requiere las características precalculadas `unimol2_1.1B` para las entradas, lo que condiciona el pipeline.
- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial requiere revisar la compatibilidad con la licencia del producto que lo integre.
- Riesgo de conformaciones no físicamente válidas: como todo modelo generativo, puede producir geometrías con choques estéricos o tensiones no realistas; se recomienda validación con mecánica molecular.
- Sin datos publicados sobre sesgos, cobertura de tipos de polímeros ni robustez fuera de la distribución de PolyConf.
- Métricas S-MAT-R y S-MAT-P sin contexto comparativo: no permiten situar el modelo frente al estado del arte sin líneas base publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xingqiao-2002/ScaffoldAR
- Dataset de entrenamiento y test: https://huggingface.co/datasets/Xingqiao-2002/ScaffoldAR-training-data
- Código (rama `scaffoldar`, carpeta `scaffoldar/`): https://github.com/liugangcode/pfm_dev/tree/scaffoldar
