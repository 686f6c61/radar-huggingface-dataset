# PlantG3/FunDLM-Medium-1024bp-Mini

## Resumen

FunDLM-Medium-1024bp-Mini es un adaptador LoRA de clasificación de secuencias de ADN que distingue ventanas de 1.024 pares de bases (bp) pertenecientes a mini-cromosomas (clase 1) frente a cromosomas core (clase 0) en hongos del genero *Pyricularia*. Lo desarrolla el usuario PlantG3 sobre el modelo base gnikesh/FunDLM-Medium-1024bp, un modelo de lenguaje de ADN fúngico presentado junto con el articulo FunDLM. El adaptador se libera para detectar mini-cromosomas (tambien llamados cromosomas accesorios o supernumerarios) en aislamientos no vistos durante el ajuste fino.

El modelo base emplea la arquitectura Caduceus, un transformer bidireccional basado en Mamba-2 con comparticion de parametros entre hebras directa y reverso-complementaria, con 64 capas, dimension de modelo 768 y 471 millones de parametros unicos. El adaptador LoRA tiene rango 8 y se aplica sobre las proyecciones in_proj y out_proj de los bloques Mamba. La longitud maxima de entrada es de 1.024 bp, suficiente para clasificar ventanas individuales pero no secuencias genomicas completas.

La relevancia practica reside en que los mini-cromosomas de hongos fitopatogenos como *Pyricularia* pueden portar genes efectores asociados a virulencia, y su deteccion automatica a partir de ensamblajes genomicos facilita estudios de epidemiologia y diagnostico. El adaptador alcanza un AUROC de 0,967 y una precision media (AP) de 0,866 en un conjunto de test de cuatro aislamientos no usados en el entrenamiento, lo que indica buena generalizacion dentro del genero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus (Mamba-2 bidireccional con comparticion de parametros reverso-complementaria) sobre modelo base FunDLM-Medium-1024bp; adaptador LoRA |
| Parametros totales | 471 M en el modelo base; el adaptador LoRA no reporta recuento explicito |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 bp |
| Tipos de cuantizacion | no disponible (pesos base en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA), pytorch_model.bin (pesos base), codigo Python personalizado (configuration_caduceus.py, modeling_caduceus.py, modeling_rcps.py) |

## Arquitectura y entrenamiento

El modelo base FunDLM-Medium-1024bp sigue la arquitectura Caduceus, una variante bidireccional de Mamba-2 que comparte parametros entre las dos hebras del ADN mediante el mecanismo RCPS (reverse-complement parameter sharing). Consta de 64 capas con d_model de 768 y 471 millones de parametros unicos. El adaptador LoRA se aplica exclusivamente sobre las proyecciones in_proj y out_proj de los bloques Mamba, con rango 8, alpha 32 y dropout 0,1.

El ajuste fino se realizo sobre 13.655.061 ventanas de entrenamiento y 718.688 de validacion, extraidas de seis ensamblajes de *Pyricularia* (70-15, B71Ref2, MZ5-1-6, LpKY97, O135 y TF05). Las secuencias core y mini-cromosomicas se teselaron con pasos distintos para equilibrar las clases y se eliminaron ventanas con alineamiento fiable a secuencia compartida entre ambos compartimentos. El entrenamiento uso AdamW con learning rate 1e-4 y decaimiento coseno, 2.700 pasos de warm-up, weight decay 0,01, gradient clipping 1,0, bfloat16 y semilla 42. Se ejecutaron 27.000 pasos de optimizacion con 512 ventanas por paso (16 por dispositivo x 32 pasos de acumulacion), equivalentes a una pasada completa sobre los datos de entrenamiento. El checkpoint publicado es checkpoint-27000.

Una innovacion tecnica relevante es que las ramas Mamba directa y reverso-complementaria llevan pesos LoRA separados, de modo que fusionar el adaptador con merge_and_unload() altera las predicciones. Por ello el autor advierte explicitamente de no fusionar y de mantener el adaptador aplicado en tiempo de inferencia.

## Capacidades

- Clasificacion binaria de ventanas de ADN de 1.024 bp en dos clases: cromosoma core (0) y mini-cromosoma (1).
- Deteccion de mini-cromosomas en aislamientos no vistos durante el ajuste fino, incluyendo generalizacion a nuevas cepas del genero *Pyricularia*.
- Procesamiento de secuencias con tokenizacion a nivel de base; los caracteres no ACGT se mapean a [UNK].
- Salida de probabilidad calibrada mediante softmax sobre dos clases, adecuada para umbrales ajustables.
- Inferencia por lotes mediante el script examples/05_predict.py del repositorio FunDLM, que acepta un CSV con columna sequence.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un clasificador de secuencias, no un modelo generativo de proposito general.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anotacion de ensamblajes genomicos de *Pyricularia*: dado un ensamblaje nuevo, se tesela en ventanas de 1.024 bp, se clasifica cada una y se agregan las predicciones por contig para identificar candidatos a mini-cromosomas antes de la curacion manual.
- Diagnostico de virulencia en fitopatologia: los mini-cromosomas pueden portar genes efectores; la deteccion automatica permite priorizar aislamientos para secuenciacion adicional o estudios de patogenicidad.
- Control de calidad en pipelines de ensamblaje: detectar contaminacion o mezcla de compartimentos cromosomicos comparando la proporcion de ventanas clasificadas como mini frente a core en cada contig.
- Estudios comparativos de cepas: procesar por lotes multiples aislamientos con examples/05_predict.py y comparar la fraccion de secuencia mini-cromosomica entre cepas para analisis de evolucion genomica.
- Filtrado previo a analisis de genes efectores: enmascarar o separar regiones mini-cromosomicas antes de buscar efectores, evitando que las regiones ricas en repeticiones contaminen los resultados.
- Investigacion en genomica de hongos: generar conjuntos de entrenamiento etiquetados de forma automatica para modelos posteriores o para validar anotaciones existentes de cromosomas accesorios.
- Deteccion temprana en vigilancia de patogenos: clasificar rapidamente secuencias de campo y senalar aislamientos con alta probabilidad de portar mini-cromosomas para seguimiento epidemiologico.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test retenido de 162.080 ventanas no solapadas de 1.024 bp procedentes de cuatro aislamientos no usados en el ajuste fino (Br62, G239, O137 y JP37), de las cuales 4.551 (2,8%) son mini-cromosomicas.

| Metrica | Valor |
|---|---|
| AUROC | 0,967 |
| Average precision (AP) | 0,866 |
| Precision con umbral 0,5 | 0,909 |
| Recall con umbral 0,5 | 0,817 |
| F1 con umbral 0,5 | no disponible (truncado en la model card) |

No se han publicado resultados comparativos con otros clasificadores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 ocupa aproximadamente 0,9-1,0 GB de pesos; con activaciones y ventanas de 1.024 bp el consumo se mantiene por debajo de 2 GB en GPU.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna con soporte CUDA y kernels Mamba compilados.
- Opciones de despliegue: transformers 4.49.0 con peft 0.14.0 y trust_remote_code; requiere mamba_ssm y causal_conv1d instalados sin aislamiento de build. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un clasificador con codigo personalizado y dependencias Mamba.
- En CPU es posible ejecutando model.float() y sin autocast, aunque con latencia mayor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FunDLM-Medium-1024bp-Mini (este) | 471 M (base) + LoRA | 1.024 bp | Clasificacion mini vs core en *Pyricularia* | MIT | Hugging Face |
| FunDLM-Medium-1024bp (base) | 471 M | 1.024 bp | Modelo de lenguaje de ADN fúngico | no disponible | Hugging Face (gnikesh) |
| MiniC | no disponible | no disponible | Clasificacion de mini-cromosomas (referencia del dataset) | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente con secuencias de *Pyricularia*; su generalizacion a otros generos fungicos u organismos no esta validada.
- La longitud de entrada esta fijada en 1.024 bp; secuencias mas largas deben fragmentarse y agregarse, lo que puede perder contexto genomico de mayor escala.
- Los caracteres no ACGT se mapean a [UNK], por lo que secuencias con ambiguedades (N, codigos IUPAC) pueden degradar la prediccion.
- No se debe llamar a merge_and_unload() sobre el adaptador: las ramas directa y reverso-complementaria tienen pesos LoRA separados y la fusion altera las predicciones.
- El F1 con umbral 0,5 aparece truncado en la model card; conviene recalcular metricas en el conjunto de validacion propio antes de fijar un umbral en produccion.
- El desequilibrio de clases en test (2,8% de ventanas mini) implica que la precision y el recall dependen fuertemente del umbral elegido; un umbral de 0,5 puede no ser optimo para todos los escenarios.
- Riesgo de falsos positivos en regiones ricas en repeticiones no mini-cromosomicas, dado que los mini-cromosomas son ricos en repeticiones y el modelo puede confundir patrones.
- La licencia MIT permite uso comercial, pero el modelo base y sus dependencias (mamba_ssm, causal_conv1d) tienen sus propias condiciones que deben revisarse.
- Requiere codigo personalizado con trust_remote_code=True y kernels Mamba compilados, lo que complica el despliegue en entornos gestionados o sin compilador CUDA.
- No es un modelo generativo: no produce texto, anotaciones ni explicaciones, solo una probabilidad binaria por ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantG3/FunDLM-Medium-1024bp-Mini
- Modelo base: https://huggingface.co/gnikesh/FunDLM-Medium-1024bp
- Repositorio FunDLM: https://github.com/gnikesh/FunDLM
- Script de prediccion por lotes: https://github.com/gnikesh/FunDLM/blob/main/examples/05_predict.py
- Instalacion de referencia (PlantCAD2): https://github.com/plantcad/plantcad/blob/main/docs/local-install.md
