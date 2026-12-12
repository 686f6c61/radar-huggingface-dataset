# raghava137/kcat-km-v22

## Resumen

kcat-km-v22 es un modelo predictivo de parametros cineticos enzimaticos desarrollado por el usuario raghava137 y publicado en Hugging Face. No es un modelo de lenguaje generativo, sino un pipeline especializado que predice el logaritmo decimal de la constante catalitica (log10_kcat) y de la constante de Michaelis (log10_km) a partir de la secuencia de aminoacidos de una enzima y la estructura quimica (SMILES) de un sustrato. Resuelve un problema clasico de biologia computacional: estimar parametros cineticos para reacciones enzimaticas cuando no existen mediciones experimentales.

El sistema combina varias fuentes: embeddings de proteinas mediante ESM2-35M exportado a ONNX, descriptores moleculares calculados con RDKit (fingerprint Morgan de 1024 bits y 9 descriptores adicionales), modelos de gradient boosting LightGBM y una pequena red neuronal PyTorch, ademas de una tabla de consulta de valores publicados procedentes de CatPred-DB, BRENDA 2026.1, DLKcat y EnzyExtractDB. La prediccion final se obtiene combinando la busqueda en la tabla con el modelo de respaldo.

La relevancia actual del modelo reside en su enfoque hibrido: no compite con los grandes modelos de lenguaje, sino que aprovecha bases de datos curadas y modelos ligeros para obtener predicciones razonables en CPU. El repositorio ocupa 0,2 GB y esta disenado para ejecutarse mediante un script `predict.py` que consume un fichero Parquet y produce un CSV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: embeddings ESM2-35M (ONNX) + descriptores RDKit, LightGBM por target y red neuronal PyTorch (features -> 256 -> 64 -> 2), con tabla de consulta de valores publicados |
| Parametros totales | no disponible (el backbone ESM2-35M tiene aproximadamente 35 millones de parametros; el resto de componentes no reporta recuento) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (usa los primeros 510 residuos de la secuencia como entrada) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; los pesos se distribuyen en ONNX, texto LightGBM y PyTorch) |
| Idiomas soportados | no aplica (modelo de prediccion cientifica, no linguistico) |
| Licencia | no disponible (el modelo no declara licencia; ESM2-35M es MIT y BRENDA 2026.1 es CC BY 4.0) |
| Formato de pesos | ONNX (`esm2_35m.onnx`), texto LightGBM (`fallback_kcat.txt`, `fallback_km.txt`, `stacker_kcat.txt`), PyTorch (`net.pt`), Parquet (`lookup_table.parquet`), JSON (`config.json`) |

## Arquitectura y entrenamiento

El modelo se compone de cuatro capas. La primera genera caracteristicas: un embedding medio de ESM2-35M sobre los primeros 510 residuos de la secuencia proteica, ejecutado en ONNX sobre CPU, concatenado con el logaritmo de la longitud de secuencia; para el sustrato se calcula un fingerprint Morgan de 1024 bits y 9 descriptores RDKit. La segunda capa es un modelo de respaldo formado por un LightGBM por target y una red neuronal PyTorch de dos capas ocultas (256 y 64 neuronas) con dos salidas, cuyas predicciones se promedian al 50/50. Ambos se entrenan con los datos de la competicion mas datos publicos: CatPred-DB, DLKcat con peso 0,5 y EnzyExtractDB con peso 0,25, incluyendo filas publicas de las enzimas de validacion.

La tercera capa es una tabla de consulta de valores publicados (CatPred-DB, BRENDA 2026.1, DLKcat, EnzyExtractDB) que se empareja por secuencia de enzima mas InChIKey del sustrato, o por el esqueleto del InChIKey (primeros 14 caracteres) cuando no hay coincidencia exacta. La cuarta capa combina: para KM se usa el valor publicado cuando existe; para kcat un pequeno LightGBM combina los valores publicados con la prediccion de respaldo, gestionando tambien valores de SABIO-RK almacenados por hora en lugar de por segundo. Los pares no presentes en la tabla reciben la prediccion de respaldo. Respecto a la version v4, elimina el ensemble grande, el ajuste intra-enzima y las caracteristicas de Swiss-Prot y Rhea.

## Capacidades

- Prediccion de log10_kcat y log10_km para pares enzima-sustrato a partir de secuencia proteica y SMILES.
- Extraccion de caracteristicas proteicas mediante ESM2-35M en CPU con ONNX, sin necesidad de GPU.
- Calculo de descriptores moleculares con RDKit (fingerprint Morgan de 1024 bits y 9 descriptores).
- Consulta y emparejamiento de valores experimentales publicados por secuencia e InChIKey, con coincidencia por esqueleto cuando no hay match exacto.
- Normalizacion de unidades temporales en valores de SABIO-RK (por hora frente a por segundo).
- Procesamiento por lotes mediante entrada Parquet y salida CSV.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo generativo.

## Casos de uso

- Anotacion de genomas y proteomas: dado un conjunto de enzimas candidatas y sus sustratos probables, el modelo genera estimaciones de kcat y KM en lote para priorizar dianas experimentales, usando la tabla de consulta cuando existen valores publicados y el modelo de respaldo en el resto.
- Ingenieria de proteinas y diseno de vias metabolicas: al evaluar variantes de una enzima, el pipeline permite estimar el impacto de mutaciones en la cinetica comparando predicciones sobre secuencias modificadas, aunque sin el ajuste intra-enzima presente en la version v4.
- Modelado metabolico a escala genomica: los valores de kcat y KM predichos pueden alimentar modelos cineticos o restricciones de flujo (FBA) cuando faltan parametros medidos, con la ventaja de que los valores publicados se recuperan directamente de la tabla.
- Cribado virtual de sustratos: dado un panel de moleculas en SMILES, se calcula su fingerprint y se predicen parametros cineticos frente a una enzima de interes, permitiendo descartar candidatos con KM desfavorable antes de ensayos in vitro.
- Curacion y control de calidad de bases de datos: la deteccion de valores SABIO-RK almacenados por hora y la normalizacion de unidades ayudan a armonizar registros de distintas fuentes antes de integrarlos en pipelines internos.
- Docencia y prototipado en bioinformatica: al ejecutarse en CPU con un repositorio de 0,2 GB, sirve para demostrar pipelines de featurizacion proteica y molecular sin infraestructura GPU.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las correlaciones en folds reservados (held-out folds):

| Metrica | kcat (fold 1 / fold 2) | KM (fold 1 / fold 2) |
|---|---|---|
| kcat-km-v22 | 0,715 / 0,679 | 0,828 / 0,803 |
| Version v4 | 0,720 / 0,698 | 0,836 / 0,811 |
| Sin red neuronal | 0,700 / 0,668 | 0,817 / 0,802 |

No se especifica la metrica exacta (probablemente correlacion de Pearson o Spearman) ni se aportan resultados de MMLU, HumanEval, GSM8K u otros benchmarks de modelos de lenguaje, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; ESM2-35M en ONNX puede ejecutarse en CPU. En GPU, el backbone requeriria del orden de 1-2 GB en FP32, aunque no se documenta soporte GPU.
- GPU recomendadas: no se documentan; el diseno es explicitamente CPU (ONNX Runtime en CPU para ESM2-35M).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de memoria si se ejecutara en GPU, aunque el flujo previsto es CPU.
- Opciones de despliegue: script `predict.py` con entrada Parquet y salida CSV; ONNX Runtime para el backbone, LightGBM nativo y PyTorch para `net.pt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kcat-km-v22 | ESM2-35M + RDKit + LightGBM + red + tabla de consulta | no disponible (backbone ~35M) | primeros 510 residuos | no disponible | Hugging Face |
| CatPred | Prediccion de kcat, KM y Ki con modelos de aprendizaje profundo | no disponible en la informacion | no disponible | no disponible | fuente de datos citada, no comparada directamente |
| DLKcat | Red neuronal sobre grafos moleculares y secuencias | no disponible en la informacion | no disponible | no disponible | fuente de datos citada, no comparada directamente |
| EnzyExtractDB | Base de datos de parametros extraidos de literatura | no aplica | no aplica | no disponible | fuente de datos citada |

No se dispone de resultados comparativos directos entre kcat-km-v22 y estos sistemas en la informacion proporcionada; las fuentes citadas se usan como datos de entrenamiento y como tabla de consulta, no como lineas base evaluadas en la model card.

## Limitaciones y advertencias

- No se declara licencia para el modelo, lo que impide determinar si el uso comercial esta permitido; habria que contactar con el autor.
- El modelo depende de una tabla de consulta de valores publicados: para pares enzima-sustrato presentes en la tabla, la prediccion puede ser esencialmente el valor experimental recuperado, no una inferencia del modelo.
- La coincidencia por esqueleto de InChIKey (primeros 14 caracteres) puede asignar valores de un compuesto a otro estructuralmente relacionado pero distinto, introduciendo error.
- Solo se procesan los primeros 510 residuos de la secuencia; enzimas largas pierden informacion de dominios relevantes.
- Rendimiento inferior a la version v4 en los folds reservados (kcat 0,715/0,679 frente a 0,720/0,698; KM 0,828/0,803 frente a 0,836/0,811).
- Riesgo de alucinacion en sentido amplio: el modelo de respaldo puede producir predicciones poco fiables fuera de la distribucion de entrenamiento, sin senal de incertidumbre documentada.
- No es un modelo de lenguaje: no admite prompts, tool calling ni conversacion; cualquier uso fuera de la prediccion cinetica no esta soportado.
- Dependencia de ESM2-35M (MIT) y de BRENDA 2026.1 (CC BY 4.0), cuyas condiciones deben respetarse en la redistribucion.
- No se documentan sesgos de genero, raza o idioma por no ser un modelo linguistico, pero si posibles sesgos de cobertura taxonomica y quimica en los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raghava137/kcat-km-v22
- ESM2-35M (Meta AI, export ONNX por Xenova): no disponible en la informacion proporcionada
- CatPred-DB: no disponible en la informacion proporcionada
- DLKcat: no disponible en la informacion proporcionada
- EnzyExtractDB: no disponible en la informacion proporcionada
- BRENDA 2026.1: no disponible en la informacion proporcionada
- SABIO-RK: no disponible en la informacion proporcionada
- PubChem: no disponible en la informacion proporcionada
- EnzymeMap: no disponible en la informacion proporcionada
