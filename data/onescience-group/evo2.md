# OneScience-Group/evo2

## Resumen

Evo2 es un modelo fundacional a gran escala para secuencias genómicas desarrollado por OneScience-Group. Está diseñado para generar, completar y predecir funciones sobre secuencias de ADN y ARN, así como para adaptarse rápidamente a tareas downstream como la predicción de elementos reguladores y la evaluación de efectos de variantes. Se presenta como una herramienta unificada de modelado de secuencias para investigación genómica.

El modelo se construye sobre una arquitectura híbrida que combina operadores Hyena con compuertas convolucionales, lo que le permite manejar ventanas de contexto a escala de millones de tokens. Se preentrena con datos genómicos multiespecie que comprenden billones de pares de bases, tomando secuencias de nucleótidos en bruto como entrada y soportando generación autorregresiva, clasificación de secuencias y extracción de embeddings.

La relevancia de Evo2 radica en su capacidad para unificar tareas de genómica computacional bajo un único modelo de secuencias, eliminando la necesidad de arquitecturas especializadas por tarea. El checkpoint publicado en el repositorio es de 7B parámetros (formato NeMo) y el modelo es compatible con entrenamiento distribuido multi-GPU, mezcla flexible de datos y flujos de trabajo en clúster mediante Slurm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: operadores Hyena con compuertas convolucionales |
| Parámetros totales | 7B (checkpoint NeMo `evo2_nemo_7b`); no se especifican otros tamaños |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Escala de millones de tokens (no se especifica cifra exacta) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés; el modelo opera sobre secuencias de nucleótidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint NeMo (directorio `checkpoints/evo2_nemo_7b/weights`) |

## Arquitectura y entrenamiento

Evo2 emplea una arquitectura híbrida que combina operadores Hyena con compuertas convolucionales, un diseño alternativo a la atención transformer clásica que permite extender la ventana de contexto hasta la escala de millones de tokens con un coste computacional subcuadrático. El modelo toma secuencias de nucleótidos en bruto como entrada y produce representaciones utilizables para generación autorregresiva, clasificación y extracción de embeddings.

El preentrenamiento se realizó sobre datos genómicos multiespecie que comprenden billones de pares de bases. La model card menciona compatibilidad con entrenamiento distribuido multi-GPU, mezcla flexible de datos y adaptación a clústeres mediante `scripts/train_slurm.py`. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El repositorio incluye un flujo de preprocesamiento de datos que genera ficheros `.bin/.idx` para el tokenizador a nivel de byte (Byte-Level tokenizer) a partir de FASTA o JSON.

## Capacidades

- Generación autorregresiva de secuencias de ADN y ARN a partir de una secuencia prompt.
- Predicción sobre entradas en formato FASTA.
- Clasificación de secuencias genómicas.
- Extracción de embeddings para tareas downstream.
- Predicción de elementos reguladores y evaluación de efectos de variantes (adaptación mediante fine-tuning).
- Preentrenamiento y fine-tuning sobre datos genómicos personalizados.
- Inferencia local offline con checkpoint local.
- Entrenamiento distribuido multi-GPU y en clúster mediante Slurm.
- Preprocesamiento de datos genómicos a formato binario para el tokenizador.
- Soporte de paralelismo tensorial (`--tensor-parallel-size`) en inferencia.

## Casos de uso

- Generación de fragmentos genómicos: dado un prompt de nucleótidos como `ATGCGT`, el modelo genera la continuación de la secuencia, útil para explorar regiones genómicas desconocidas o completar secuencias parciales en estudios de genómica comparada.
- Predicción sobre ficheros FASTA: el script `predict.py` lee entradas FASTA y produce predicciones de secuencia, lo que permite integrar el modelo en pipelines bioinformáticos existentes que ya operan con este formato estándar.
- Predicción de elementos reguladores: mediante fine-tuning sobre datos etiquetados, el modelo puede identificar regiones reguladoras en el genoma, aprovechando su contexto de millones de tokens para capturar dependencias de largo alcance.
- Evaluación de efectos de variantes: el modelo puede adaptarse para estimar el impacto funcional de variantes genéticas, un caso de uso relevante en genómica clínica y estudios de asociación.
- Extracción de embeddings para análisis downstream: los vectores generados por el modelo pueden alimentar clasificadores o análisis de similitud de secuencias en proyectos de investigación que requieran representaciones densas del genoma.
- Validación de flujos de entrenamiento: el repositorio incluye datos mini (`data/data_mini/genome_data/` con chr20, chr21, chr22) para verificar scripts de entrenamiento, carga de datos y checkpoints antes de lanzar trabajos a gran escala.
- Entrenamiento en clúster: mediante `scripts/train_slurm.py`, los equipos pueden ejecutar trabajos de entrenamiento o fine-tuning en entornos Slurm con múltiples GPUs o DCUs.
- Preprocesamiento de datos genómicos: generación de ficheros `.bin/.idx` a partir de FASTA o JSON para alimentar el tokenizador a nivel de byte en pipelines de entrenamiento personalizados.

## Benchmarks y rendimiento

La model card indica que Evo2 "alcanza un rendimiento líder en benchmarks como GenBench", pero no se proporcionan cifras concretas, tablas de resultados ni comparaciones numéricas en la información disponible.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- Se recomienda ejecutar en GPU o DCU. La CPU solo es apta para comprobaciones de importación y validación de conectividad con configuraciones pequeñas; el entrenamiento e inferencia completos serán lentos.
- Los usuarios de DCU deben instalar DTK previamente (se recomienda DTK 25.04.2 o superior, o la versión recomendada por OneScience para el clúster actual).
- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 13,7 GB, lo que da una orientación del tamaño del checkpoint en precisión de entrenamiento, pero no se especifican requisitos de VRAM por cuantización.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Soporte de paralelismo tensorial en inferencia mediante `--tensor-parallel-size`, lo que permite distribuir el modelo en varias GPUs.
- Opciones de despliegue: scripts propios del repositorio (`scripts/infer.py`, `scripts/predict.py`, `scripts/train.py`, `scripts/train_slurm.py`) sobre el entorno `onescience[bio]`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada que permitan una comparación rigurosa. La model card cita GenBench como benchmark de referencia, pero sin cifras.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evo2 (OneScience-Group) | 7B (checkpoint NeMo) | Millones de tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública disponible es escasa: no se detallan cifras de benchmarks, número exacto de tokens de entrenamiento, composición del dataset ni requisitos de VRAM.
- El modelo está etiquetado únicamente para inglés (`en`), aunque opera sobre secuencias de nucleótidos; la documentación y los prompts de ejemplo están en inglés.
- Riesgo de alucinación: como modelo generativo de secuencias, puede producir secuencias genómicas plausibles pero biológicamente incorrectas; toda salida debe validarse experimentalmente.
- Sesgos potenciales derivados de la composición del dataset de preentrenamiento multiespecie, no documentada en detalle; especies infrarrepresentadas podrían modelarse peor.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre el uso clínico.
- El checkpoint publicado es de 7B en formato NeMo; no se documentan otros tamaños ni versiones cuantizadas, lo que limita el despliegue en hardware modesto.
- El repositorio tiene un número muy bajo de descargas (43) y ningún "like", lo que sugiere poca validación comunitaria hasta la fecha.
- Los scripts de inferencia no crean automáticamente el directorio de salida; es necesario crearlo antes de la primera ejecución.
- El entrenamiento no carga un checkpoint por defecto; para fine-tuning desde pesos existentes hay que pasar explícitamente `--ckpt-dir checkpoints/evo2_nemo_7b`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/evo2
- Entorno OneCode para programación AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Repositorio OneScience (referenciado mediante `ONESCIENCE_ROOT`): no disponible como URL directa en la información proporcionada
