# yangxiaoda/CCSR-rev-0

## Resumen

CCSR-rev-0 (también identificado como V7-same18) es el repositorio de Hugging Face complementario de un paquete de reproducción de investigación sobre recuperación de imágenes de estilo (style transfer retrieval). El repositorio, publicado por el usuario yangxiaoda, contiene los archivos de gran tamaño necesarios para replicar el trabajo: pesos de checkpoints entrenados, características congeladas de múltiples codificadores, listas de datos y conjuntos de evaluación. No es un modelo lingüístico ni de visión generativo en sentido convencional, sino un artefacto de investigación que agrupa los datos y pesos de un pipeline de recuperación de estilo.

El contenido del repositorio ocupa aproximadamente 0,7 GB e incluye 20 checkpoints (5 semillas × 4 variantes) bajo la ruta `CCSR-rev-0/runs/512_512_soft16block_raw_8_38/`, junto con bancos de características congeladas de ImageBind (1024 dimensiones), InternVL-C (768 dimensiones) y CLIP (512 dimensiones) para 30.240 imágenes de transferencia de estilo generadas a partir de 80 clases COCO y 27 estilos de WikiArt. El repositorio está pensado para superponerse sobre un repositorio de GitHub que contiene el código y los archivos de procedencia.

La relevancia de este artefacto es de ámbito académico: permite reproducir los resultados de las tablas de evaluación de un estudio sobre selección de referencias de estilo y ranking de expertos congelados, incluyendo conjuntos de consulta, particiones de entrenamiento y auditoría de hashes SHA256. La model card indica explícitamente que no se incluyen imágenes originales, solo características e identificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponibles (el repositorio agrupa checkpoints de 20 modelos de un sistema de recuperación de estilo; no se describe la arquitectura interna) |
| Parametros totales | no disponible (tamaño del repositorio: 0,7 GB; los checkpoints individuales pesan aprox. 177 MB en conjunto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los textos de instrucción están en T5; los datos de imagen proceden de COCO y WikiArt) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch); características en `.bank` y `.pt`; listas en `.jsonl` y `.json`; ranking de referencia en `.npz` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura de los modelos entrenados, solo el particionado de los checkpoints: 5 semillas × 4 variantes bajo el directorio `CCSR-rev-0/runs/512_512_soft16block_raw_8_38/`. Las características congeladas utilizadas provienen de tres codificadores preexistentes: ImageBind (1024 dimensiones), InternVL-C (768 dimensiones) y CLIP (512 dimensiones). También se almacenan características de texto T5 para instrucciones principales, 30 reescrituras y 240 instrucciones de entrenamiento.

El entrenamiento se apoya en un conjunto denominado StyleCoco, reconstruido a partir de 80 clases COCO, 27 estilos de WikiArt y 10 fotografías originales por clase, dando un total de 21.600 imágenes; la lista principal suma 30.240 filas (cada clase: 6 imágenes de entrenamiento, 3 de candidatos, 1 de consulta, 1 de dev, 2 compartidas con la tercera imagen de referencia y 1 aleatoria). La partición de entrenamiento contiene 12.960 imágenes; la librería de candidatos contiene 6.480 imágenes (3 por clase × 27 estilos). En cada clase, la quinta imagen (38 de las 480) se generó usando una tercera imagen de referencia. El conjunto de evaluación principal (Tabla 1/2/4) corresponde a `table4_v101/moderate/data`, con 2.160 consultas (80 fotografías nuevas × 27 estilos), mientras que el conjunto de retención independiente (`CCSR-rev-0/moderate/data`) contiene 80 fotografías nuevas × 27 estilos de referencia no vistos por el modelo de recuperación y no se incluye en las tablas principales.

El entorno de ejecución indicado es Python 3.12, PyTorch 2.14 (con ejecución en CPU posible para `report.py` y `replay.py`), NumPy y PyMuPDF. No se especifica si hubo RLHF, DPO u otros procedimientos de ajuste de alineación, ni la composición detallada del conjunto de datos más allá del recuento de imágenes.

## Capacidades

- Reproducción de un pipeline de recuperación de imágenes de estilo basado en características congeladas de ImageBind, InternVL-C y CLIP.
- Reentrenamiento y comparación de 20 configuraciones (5 semillas × 4 variantes) a partir de los checkpoints incluidos.
- Evaluación sobre un conjunto de consultas de 2.160 elementos (`table4_v101`) y sobre un conjunto de retención independiente de 2.160 consultas adicionales.
- Verificación de integridad de archivos mediante `CHECKSUMS.sha256`.
- Auditoría de líneas base de ranking de expertos congelados a partir de `balanced/test.npz`.
- Ejecución de scripts de informe y repetición (`report.py`, `replay.py`) incluso sin GPU.
- Almacenamiento de características T5 para instrucciones de texto en reescrituras y entrenamiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo conversacional.

## Casos de uso

- Reproducción de resultados académicos: cargar los checkpoints y las listas de datos de `table4_v101/moderate/data` para replicar las Tablas 1, 2 y 4 del estudio y verificar la coherencia mediante la aserción indicada en `results.py`.
- Comparativa de semillas y variantes: ejecutar los 5 entrenamientos por variante para medir la varianza entre semillas en las métricas de recuperación de estilo y comprobar la estabilidad del ranking de candidatos.
- Evaluación de generalización a estilos no vistos: utilizar el conjunto de retención de `CCSR-rev-0/moderate/data` (80 fotografías nuevas × 27 referencias nunca vistas) para medir la capacidad de transferencia fuera de la distribución de entrenamiento.
- Auditoría de líneas base: emplear `balanced/test.npz` como referencia fija en pruebas de regresión cuando se introduzcan modificaciones en el código de retrieval.
- Verificación de integridad de datos: comprobar la coherencia entre los archivos descargados y los hashes con `CHECKSUMS.sha256` antes de lanzar experimentos de reproducción.
- Preparación de conjuntos de entrenamiento para comparativas: reconstruir la partición de 12.960 imágenes de entrenamiento y la librería de 6.480 candidatos a partir de `fixed.jsonl` y las características congeladas, como base para comparar nuevos codificadores o métodos de ranking.
- Experimentación con instrucciones de texto: integrar las características T5 (`transfer1/features/text.pt`) para estudiar la influencia de las reescrituras de instrucción y de las 240 instrucciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card hace referencia a Tablas 1/2/4 del trabajo asociado, pero no incluye en el repositorio de Hugging Face los valores numéricos de dichas tablas ni los archivos de resultados.

## Requisitos de hardware

- Ejecución en CPU: la model card indica explícitamente que `report.py` y `replay.py` pueden ejecutarse en CPU; no se especifica la memoria RAM necesaria.
- GPU: no se indican GPUs recomendadas en la documentación disponible; los checkpoints suman unos 177 MB en `weights.tar` y las características unos cientos de MB adicionales, por lo que el almacenamiento no debería ser limitante en tarjetas de consumo actuales.
- VRAM estimada para inferencia: no disponible.
- Despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama); el flujo indicado es la ejecución directa con Python 3.12 y PyTorch 2.14.
- Latencia y throughput: no disponibles.
- Requisito de almacenamiento del repositorio completo: 0,7 GB, más el espacio adicional del repositorio de GitHub con código y archivos de procedencia (aproximadamente 1,3 MB de procedencia, según la model card).

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría ni resultados de referencia de otros sistemas.

## Limitaciones y advertencias

- El repositorio no incluye las imágenes originales; solo contiene características congeladas e identificadores (COCO, nombres de archivo de WikiArt y mapeos de renderizado a original). Sin el repositorio de GitHub con `provenance/`, no es posible reconstruir las imágenes.
- La licencia no está indicada en la información disponible, por lo que no puede confirmarse el régimen de uso comercial ni las obligaciones de atribución.
- No se documenta la arquitectura de los 20 checkpoints ni los hiperparámetros de entrenamiento más allá del directorio `runs/512_512_soft16block_raw_8_38/`; la reproducibilidad depende del código de GitHub.
- La partición de retención independiente no se incluye en las tablas principales, por lo que los resultados publicados y los obtenidos con el conjunto de retención no son directamente comparables.
- Los datos provienen de WikiArt y COCO; no se documentan sesgos culturales, de representación de estilos ni de clases.
- No hay datos publicados de rendimiento numérico en el repositorio, lo que impide una evaluación comparativa sin ejecutar el código.
- La lista de reescrituras de instrucción es de 30 elementos y el conjunto de entrenamiento de instrucciones es de 240 elementos; no se documenta su cobertura lingüística.
- La model card está redactada en chino y no incluye información sobre idiomas soportados ni sobre pruebas multilingües.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/yangxiaoda/CCSR-rev-0
- Repositorio de GitHub con código y procedencia: no disponible (la model card menciona un repositorio de GitHub asociado, pero no se proporciona la URL)
- Paper asociado: no disponible
- Demos: no disponibles
