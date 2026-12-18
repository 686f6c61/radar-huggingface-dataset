# wsu-uwg-bioai/dnabert-p-denovo-plasticdb

## Resumen

DNABERT-P (de novo, PlasticDB) es un modelo de embeddings de ADN desarrollado por wsu-uwg-bioai que se entrena desde cero, sin partir de pesos preentrenados, mediante aprendizaje contrastivo sobre el conjunto PlasticDB. Su objetivo es que dos ventanas de ADN de la misma especie queden proximas en el espacio de embeddings, lo que permite tareas de emparejamiento, recuperacion y clasificacion de secuencias genomicas. La relevancia actual reside en que demuestra que un modelo tipo BERT entrenado unicamente con datos de PlasticDB puede superar claramente a su version sin entrenar en tareas de similitud entre secuencias.

El modelo emplea la arquitectura DNABERT-S (117,8 millones de parametros, 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y sesgo posicional ALiBi), con un tokenizador de 4.096 tokens entrenado sobre PlasticDB. Es un modelo de extraccion de caracteristicas (feature-extraction) que devuelve embeddings de 768 dimensiones, pensado para ser usado como codificador en pipelines bioinformaticos.

El checkpoint recomendado es el paso 260.604, alojado en la raiz del repositorio, que obtiene un AUROC medio de 0,897 en el embedding del codificador frente a 0,872 del checkpoint final. El entrenamiento completo se realizo en una NVIDIA H200 NVL durante 37,5 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (DNABERT-S) con sesgo posicional ALiBi |
| Parametros totales | 117.068.544 (117,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (tokenizador); el ejemplo de uso trunca a 512 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas / dimension oculta / cabezas | 12 / 768 / 12 |
| Dimension del embedding de salida | 768 (codificador); 128 (cabeza de proyeccion) |
| Tamano del repositorio | 0,9 GB |
| Version de transformers requerida | 4.44.x (verificado en 4.44.2) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DNABERT-S: un transformer de 12 capas con 768 dimensiones ocultas, 12 cabezas de atencion y sesgo posicional ALiBi en lugar de embeddings posicionales absolutos. El tokenizador, de 4.096 tokens, se entreno especificamente sobre PlasticDB. El codigo de modelado se distribuye dentro del propio repositorio (custom_code), incluyendo `bert_layers.py` y `bert_padding.py` derivados de DNABERT-2, con la importacion opcional de Triton FlashAttention eliminada para usar siempre el fallback de PyTorch.

El entrenamiento se realizo desde cero (de novo) con aprendizaje contrastivo HardConLoss y un curriculum i-Mix a partir de la epoca 2. Se usaron 833.949 pares de secuencias de la misma especie, que se convirtieron en 4.169.745 pares de ventanas de 2.000 pb. El proceso duro 390.912 pasos, 3 epocas, batch size 32, tasa de aprendizaje maxima de 2e-5 con 6% de warmup lineal y decaimiento lineal, en fp16 sin loss scaling ni gradient clipping. Se ejecuto en una NVIDIA H200 NVL durante 37,5 horas (8-10 de diciembre de 2026).

## Capacidades

- Extraccion de embeddings de secuencias de ADN (768 dimensiones con mean-pooling sobre la salida del codificador).
- Aprendizaje contrastivo que acerca ventanas de ADN de la misma especie en el espacio de embeddings.
- Emparejamiento y recuperacion de secuencias: dado un fragmento y un conjunto de candidatos, identifica su pareja mas probable.
- Evaluacion a distintos niveles de ensamblaje genomico: genomas, contigs, scaffolds y cromosomas.
- Soporte de la cabeza de proyeccion de 128 dimensiones mediante `con_weights.ckpt` y el wrapper `DNABert_S`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es exclusivamente un modelo de representacion.

## Casos de uso

- Emparejamiento de fragmentos genomicos: dado un contig o scaffold y un conjunto de candidatos, el modelo puede recuperar la secuencia de la misma especie mas similar mediante similitud coseno entre embeddings de 768 dimensiones, con una tasa de acierto en primer puesto del 5,2-6,7% frente al 0,1% esperado por azar.
- Clasificacion taxonomica de secuencias: los embeddings pueden alimentar un clasificador supervisado para asignar secuencias a nivel de especie o de unidad taxonomica, aprovechando que el modelo agrupa ventanas de la misma especie.
- Agrupamiento (clustering) de metagenomas: al proyectar ventanas de 2.000 pb en el espacio de embeddings, se pueden agrupar secuencias por origen biologico sin etiquetas previas.
- Deteccion de duplicados y contaminacion en bases de datos: comparar embeddings de nuevas secuencias frente a un indice existente para detectar secuencias ya presentes o contaminantes.
- Recuperacion semantica en repositorios de PlasticDB: construir un indice vectorial de embeddings para busqueda por similitud sobre grandes colecciones de secuencias.
- Analisis de ensamblajes a distintos niveles: evaluar la coherencia de genomas, contigs, scaffolds y cromosomas mediante la similitud entre sus ventanas, util como control de calidad de ensamblajes.
- Extraccion de caracteristicas para modelos downstream: usar el embedding de 768 dimensiones como entrada de clasificadores, regresores o modelos de prediccion de propiedades de secuencias.

## Benchmarks y rendimiento

Resultados sobre pares reservados del split de test de PlasticDB (1.024 pares por nivel de ensamblaje). AUROC mide la probabilidad de que un par verdadero puntue mas similar que dos ventanas de pares distintos; 0,5 equivale a azar.

Embedding del codificador (768-d, mean-pooled):

| Nivel de ensamblaje | Sin entrenar | Paso 260.604 | Final |
|---|---|---|---|
| Genomas | 0,734 | 0,930 | 0,908 |
| Contigs | 0,688 | 0,906 | 0,883 |
| Scaffolds | 0,688 | 0,882 | 0,859 |
| Cromosomas | 0,651 | 0,869 | 0,837 |

Embedding de la cabeza de proyeccion (128-d):

| Nivel de ensamblaje | Sin entrenar | Paso 260.604 | Final |
|---|---|---|---|
| Genomas | 0,704 | 0,944 | 0,944 |
| Contigs | 0,648 | 0,929 | 0,932 |
| Scaffolds | 0,658 | 0,913 | 0,918 |
| Cromosomas | 0,616 | 0,896 | 0,901 |

Recuperacion (paso 260.604, embedding de cabeza): con una ventana y 1.024 candidatos, la pareja verdadera ocupa el primer puesto el 5,2-6,7% de las veces (azar: 0,1%), con un mean reciprocal rank de 0,124-0,164 frente a 0,016-0,021 sin entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp16 para los 117,8 M de parametros, mas el overhead de activaciones segun la longitud de secuencia (hasta 4.096 tokens).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; el modelo se entreno en una NVIDIA H200 NVL, pero la inferencia cabe en GPUs consumer.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4070 o superiores.
- Opciones de despliegue: transformers 4.44.x con `trust_remote_code=True` (requiere `einops`); compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. El modelo usa el fallback de atencion de PyTorch en lugar del kernel Triton FlashAttention, por lo que la inferencia es mas lenta que con atencion optimizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DNABERT-P (de novo, PlasticDB) | 117,8 M | 4.096 tokens | Contrastivo, entrenado desde cero sobre PlasticDB | MIT | Hugging Face |
| DNABERT-S | 117,8 M | 4.096 tokens | Contrastivo, preentrenado | No disponible en la informacion | Hugging Face (zhihan1996/DNABERT-S) |
| DNABERT-2 | No disponible | No disponible | Transformer con tokenizacion BPE | No disponible en la informacion | Hugging Face |

El autor indica explicitamente que el modelo no se ha comparado todavia con otros modelos, incluido DNABERT-S. La arquitectura es identica a DNABERT-S, pero el entrenamiento parte de cero sobre PlasticDB en lugar de pesos preentrenados.

## Limitaciones y advertencias

- Una sola ejecucion y una sola semilla: no hay barras de error; diferencias de 0,01 AUROC pueden ser ruido.
- Cobertura de especies sin verificar: no se ha confirmado cuantas especies abarcan los pares de test ni si las especies de test aparecen en entrenamiento. Si hay solapamiento, las puntuaciones reflejan reconocimiento de especies vistas, no generalizacion.
- Muestra de evaluacion no aleatoria: se usaron las primeras 1.024 filas de cada fichero de test, y otros pares de la muestra se tratan como de especies distintas sin comprobarlo.
- Sin comparacion con otros modelos, incluido DNABERT-S.
- Seleccion de checkpoint usando los mismos pares de test que reportan su puntuacion, por lo que 0,897 es ligeramente optimista.
- La perdida de validacion registrada durante el entrenamiento (~4,0) es un artefacto de batches de validacion sin mezclar; puntuando una ventana por secuencia, los mismos checkpoints dan 3,17-3,52.
- Entrenado en fp16 sin loss scaling ni gradient clipping; una tasa de aprendizaje maxima de 5e-5 colapso en el paso 29.300.
- Requiere transformers 4.44.x: en transformers 5.x el codigo de modelado falla al cargar con `RuntimeError: Tensor on device meta is not on the expected device cpu`.
- La representacion del codificador se estrecha en la epoca 3 (el rango efectivo cae de 237 a 146), por lo que el checkpoint final es peor para embeddings pese a entrenar mas.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wsu-uwg-bioai/dnabert-p-denovo-plasticdb
- DNABERT-S (arquitectura base): https://huggingface.co/zhihan1996/DNABERT-S
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
