# PlantG3/FunDLM-Medium-1024bp-H3K27me3

## Resumen

FunDLM-Medium-1024bp-H3K27me3 es un adaptador LoRA para clasificacion de secuencias de ADN, desarrollado por el grupo PlantG3. Se aplica sobre el modelo base FunDLM-Medium-1024bp, un modelo de lenguaje de ADN de origen fungico, y su tarea concreta es predecir si una ventana de 1.024 pares de bases (bp) contiene un pico de ChIP-seq de la marca de histona H3K27me3 (clase 1) o no (clase 0). H3K27me3 es una marca asociada a heterocromatina facultativa, por lo que el adaptador permite anotar regiones de regulacion epigenetica a partir unicamente de la secuencia primaria.

El modelo base emplea una arquitectura Caduceus, un transformer bidireccional basado en Mamba-2 con comparticion de parametros entre la cadena directa y su reverso complementario. Cuenta con 64 capas, dimension de modelo 768 y 471 millones de parametros unicos. El adaptador LoRA tiene rango 8, alpha 32 y dropout 0.1, y se entrena sobre las proyecciones `in_proj` y `out_proj` de los bloques Mamba. El repositorio incluye tanto los pesos del adaptador como los del modelo base, de modo que es autocontenido.

La relevancia de esta ficha radica en que ejemplifica el uso de modelos de lenguaje genomicos con adaptacion eficiente (LoRA) para tareas de clasificacion funcional, algo cada vez mas habitual en bioinformatica. Esta entrenado sobre aislamientos fungicos (Br48, Guy11, O135, O219) y evaluado en un aislamiento retenido (O137), con un AUROC de 0.985 en el conjunto de test, lo que indica una capacidad discriminativa alta para esta marca epigenetica concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus: transformer bidireccional con backbone Mamba-2 y comparticion de parametros entre cadena directa y reverso complementario (RCPS) |
| Parametros totales | 471 M en el modelo base (parametros unicos); el adaptador LoRA anade un conjunto reducido de pesos de rango 8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 bp (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (el checkpoint base se almacena en bfloat16) |
| Idiomas soportados | no aplica (secuencias de ADN; alfabeto ACGT) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), pytorch_model.bin (pesos del modelo base), codigo custom en Python |

## Arquitectura y entrenamiento

El modelo base FunDLM-Medium-1024bp sigue la arquitectura Caduceus, que combina capas Mamba-2 con atencion bidireccional y comparticion de parametros entre la hebra directa y su reverso complementario. Consta de 64 capas con `d_model` de 768, lo que da 471 millones de parametros unicos. El adaptador LoRA se aplica a las proyecciones `in_proj` y `out_proj` de los modulos Mamba, con rango 8, alpha 32 y dropout 0.1. Es importante no fusionar el adaptador con el modelo base mediante `merge_and_unload()`, ya que las ramas directa y reverso complementario tienen pesos LoRA separados y la fusion alteraria las predicciones.

El entrenamiento del adaptador se realizo sobre ventanas de 1.024 bp procedentes de los aislamientos Br48, Guy11, O135 y O219. Los intervalos de pico de H3K27me3 se extendieron 100 bp a cada lado y se teselaron con un paso de 177 bp; las ventanas de control se tomaron del complemento mapeable no solapante con los picos. Se eliminaron ventanas con bases no ACGT o etiquetas conflictivas, se deduplicaron secuencias y se descartaron ventanas de test que compartian secuencia con aislamientos de entrenamiento. El aislamiento O137 se retuvo integramente para test. El conjunto resultante tiene 234.210 ventanas de entrenamiento, 12.327 de validacion y 59.511 de test, con fracciones de positivos de 0.481, 0.475 y 0.466 respectivamente.

Los hiperparametros de entrenamiento incluyen AdamW, tres epocas con 128 ventanas por paso (16 por dispositivo y 8 pasos de acumulacion de gradiente), tasa de aprendizaje 1e-4 con decaimiento coseno y 100 pasos de calentamiento, weight decay 0.01, recorte de gradiente 1.0, precision bfloat16 y semilla 42. El checkpoint reportado es `checkpoint-5487`, tras 5.487 pasos de optimizacion.

## Capacidades

- Clasificacion binaria de ventanas de ADN de 1.024 bp: predice si la ventana contiene un pico de H3K27me3 (clase 1) o no (clase 0), devolviendo una probabilidad via softmax.
- Procesamiento de secuencias genomicas con contexto de hasta 1.024 bp, adecuado para regiones regulatorias cortas.
- Manejo de secuencias con bases no ACGT: el tokenizador las mapea a `[UNK]`, aunque se recomienda filtrarlas.
- Inferencia en GPU con bfloat16 y en CPU con conversion a float32.
- Capacidad de prediccion por lotes mediante el script `examples/05_predict.py` del repositorio FunDLM.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador de secuencias, no un modelo generativo de proposito general.
- Capacidades multilingues: no aplica; el dominio es exclusivamente secuencial de ADN.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anotacion epigenetica de genomas fungicos: el modelo permite escanear genomas completos ventana a ventana (1.024 bp) para identificar regiones de heterocromatina facultativa marcadas por H3K27me3, como demuestra el escaneo genome-wide de O137 descrito en la model card.
- Priorizacion de regiones regulatorias en estudios de expresion genica: al identificar picos de H3K27me3, se pueden seleccionar regiones candidatas para experimentos de validacion (ChIP-qPCR, ATAC-seq) y reducir el espacio de busqueda experimental.
- Comparacion entre aislamientos fungicos: dado que el adaptador se entreno con multiples aislamientos (Br48, Guy11, O135, O219), puede aplicarse para comparar la distribucion de esta marca entre cepas y detectar diferencias de heterocromatina.
- Filtrado de ventanas en pipelines de secuenciacion: integrado como paso de clasificacion por lotes, permite descartar ventanas sin senal epigenetica antes de analisis costosos, ahorrando computo en etapas posteriores.
- Investigacion en epigenomica comparada de hongos: sirve como herramienta base para estudiar la conservacion de marcas de heterocromatina entre especies o cepas relacionadas.
- Docencia y prototipado en bioinformatica: al ser un adaptador LoRA ligero sobre un modelo de 471 M de parametros con licencia MIT, es adecuado para experimentos academicos de clasificacion de secuencias sin requerir grandes recursos de GPU.
- Generacion de caracteristicas para modelos downstream: las probabilidades de pico pueden usarse como variables de entrada en modelos de prediccion de expresion o de estructura de cromatina.

## Benchmarks y rendimiento

Evaluacion en el conjunto de test retenido: 59.511 ventanas del aislamiento O137 (fraccion de positivos 0.466).

| Metrica | Valor |
|---|---|
| AUROC | 0.985 |
| Average precision (AP) | 0.975 |
| Accuracy (umbral 0.5) | 0.956 |
| Precision (umbral 0.5) | 0.952 |
| Recall (umbral 0.5) | 0.954 |
| F1 (umbral 0.5) | 0.953 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tarea, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 471 M de parametros; en bfloat16 o float16 ocupa aproximadamente 0.9-1.0 GB de pesos, mas overhead de activaciones y kernels Mamba. En la practica, se recomienda al menos 4-6 GB de VRAM para inferencia comoda en GPU.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo es pequeno y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas. Tambien puede ejecutarse en CPU con `model.float()`, aunque con mayor latencia.
- Opciones de despliegue: el modelo requiere `transformers==4.49.0`, `peft==0.14.0` y los kernels `mamba_ssm` y `causal_conv1d` (instalados con `--no-build-isolation`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; dado que es un clasificador con codigo custom y dependencias Mamba, el despliegue recomendado es via Hugging Face Transformers + PEFT o mediante el script de prediccion del repositorio FunDLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de clasificacion de marcas epigeneticas con arquitectura Caduceus o similar. La model card no incluye comparaciones con alternativas como PlantCAD2, DNABERT-2, Nucleotide Transformer u otros modelos genomicos. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la marca H3K27me3 en hongos; no es un clasificador general de marcas epigeneticas ni de otras especies.
- La longitud de entrada esta fijada a 1.024 bp; secuencias mas largas se truncan y las mas cortas se rellenan, lo que puede afectar a la precision en ventanas incompletas.
- Las bases no ACGT se mapean a `[UNK]`, lo que puede degradar las predicciones si no se filtran previamente.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir falsos positivos o negativos en regiones con caracteristicas atipicas; el umbral de 0.5 es arbitrario y conviene calibrarlo segun el caso de uso.
- Sesgo potencial hacia los aislamientos de entrenamiento (Br48, Guy11, O135, O219); aunque se evaluo en O137 retenido, el rendimiento en otras cepas o especies fungicas no esta validado.
- El adaptador no debe fusionarse con `merge_and_unload()`: las ramas directa y reverso complementario tienen pesos LoRA separados y la fusion altera las predicciones.
- Requiere kernels Mamba especificos (`mamba_ssm`, `causal_conv1d`) y `trust_remote_code=True`, lo que anade complejidad de despliegue y riesgos de seguridad al ejecutar codigo custom.
- Licencia MIT: permite uso comercial, pero se recomienda citar el paper de FunDLM y verificar las condiciones de los datos de entrenamiento originales.
- El repositorio tiene solo 50 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantG3/FunDLM-Medium-1024bp-H3K27me3
- Modelo base: https://huggingface.co/gnikesh/FunDLM-Medium-1024bp
- Repositorio FunDLM en GitHub: https://github.com/gnikesh/FunDLM
- Script de prediccion por lotes: https://github.com/gnikesh/FunDLM/blob/main/examples/05_predict.py
- Documentacion de instalacion de PlantCAD2 (referencia para el entorno): https://github.com/plantcad/plantcad/blob/main/docs/local-install.md
