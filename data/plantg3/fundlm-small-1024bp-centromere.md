# PlantG3/FunDLM-Small-1024bp-Centromere

## Resumen

FunDLM-Small-1024bp-Centromere es un adaptador LoRA para clasificación binaria de secuencias de ADN de 1.024 pares de bases (bp), entrenado para distinguir ventanas centroméricas (etiqueta 1) de no centroméricas (etiqueta 0). Lo publica el grupo PlantG3 junto con el paper de FunDLM, y se construye sobre el modelo de lenguaje genómico fúngico FunDLM-Small-1024bp (autor gnikesh). El problema que aborda es relevante porque los centromeros se definen epigenéticamente por la histona CENP-A y no por una secuencia de ADN conservada, lo que dificulta su anotación puramente computacional.

El modelo base sigue la arquitectura Caduceus: un transformer bidireccional con backbone de estado-espacio Mamba-2 y compartición de parámetros entre la hebra directa y la reversa-complementaria (RCPS). Tiene 24 capas, dimensión de modelo 768 y 88M parámetros únicos. El adaptador añade un LoRA de rango 8 sobre las proyecciones `in_proj` y `out_proj` de Mamba, con una cabeza de clasificación softmax de dos clases.

Es relevante ahora porque demuestra que un adaptador LoRA de bajo coste sobre un modelo genómico pequeño puede reconocer señal centromérica en un cromosoma completamente retenido del entrenamiento, con AUROC de 0,904 y precisión de 0,874 a umbral 0,5. El repositorio es autocontenido (incluye pesos base, código custom y tokenizador) y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Caduceus: transformer bidireccional con backbone Mamba-2 y compartición de parámetros reverso-complementaria (RCPS) |
| Parametros totales | 88M en el modelo base (parámetros únicos); el adaptador LoRA añade pesos de bajo rango |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 bp (longitud máxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos base en bfloat16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | no aplica (modelo de secuencias de ADN; alfabeto ACGT) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador y pesos base), pytorch_model.bin (pesos base), código custom Python |
| Tarea | Clasificación de secuencias (softmax sobre 2 clases) |
| Etiquetas | 0 = no centromérico, 1 = centromérico |
| Adaptador | LoRA, r = 8, alpha = 32, dropout = 0,1 |
| Checkpoint reportado | checkpoint-25008 (25.008 pasos, 192 ventanas por paso) |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

El backbone es Caduceus, una arquitectura híbrida que combina atención bidireccional con capas de espacio de estados Mamba-2. La innovación clave es la compartición de parámetros entre la rama directa y la rama reverso-complementaria (RCPS), lo que impone equivarianza al cambio de hebra y reduce el número de parámetros únicos a 88M. El modelo base FunDLM-Small-1024bp se preentrenó sobre ADN fúngico con ventanas de 1.024 bp. Sobre él se aplicó un adaptador LoRA de rango 8 y alpha 32 sobre las proyecciones `in_proj` y `out_proj` de las capas Mamba, más una cabeza de clasificación de dos clases.

El entrenamiento usó ventanas de 1.024 bp de tres ensamblados de *Pyricularia*: Guy11, Br36 y Br62. El cromosoma 6 de Br62 se retuvo íntegramente del entrenamiento porque su centromero es menos similar al resto. El conjunto de test contiene 68.168 ventanas de ese cromosoma (33.166 centroméricas y 35.002 no centroméricas). Las ventanas centroméricas del test son teselas de 3 bp de un único centromero de unos 100,5 kb, por lo que se solapan casi por completo. La configuración de entrenamiento fue AdamW con learning rate 1e-5 y decaimiento coseno, 2.501 pasos de warm-up, weight decay 0,01, gradient clipping 0,5, bfloat16 y semilla 42. El batch efectivo fue de 192 ventanas por paso (24 por dispositivo × 8 pasos de acumulación) durante 25.008 pasos de optimización.

Una advertencia técnica importante del autor: no se debe llamar a `merge_and_unload()` sobre este adaptador, porque las ramas Mamba directa y reverso-complementaria llevan pesos LoRA separados y fusionarlos altera las predicciones.

## Capacidades

- Clasificación binaria de ventanas de ADN de 1.024 bp como centroméricas o no centroméricas, con salida de probabilidad vía softmax.
- Reconocimiento de señal centromérica asociada a secuencia en un cromosoma no visto durante el ajuste fino (generalización a nivel de cromosoma retenido).
- Procesamiento de secuencias con alfabeto ACGT; los caracteres no ACGT se mapean a `[UNK]` por el tokenizador.
- Inferencia por lotes mediante el script `examples/05_predict.py` del repositorio FunDLM, que acepta un CSV con columna `sequence` y devuelve una columna `probability`.
- Ejecución en GPU con autocast bfloat16 y también en CPU (casteando el modelo con `model.float()`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador de secuencias, no un modelo generativo de uso general.
- Capacidades multilingües: no aplica.

## Casos de uso

- Anotación de centromeros en genomas fúngicos: dado un ensamblado de *Pyricularia* u hongo relacionado, deslizar ventanas de 1.024 bp y usar la probabilidad del adaptador para localizar regiones candidatas a centromero, priorizando después la validación experimental con ChIP-seq de CENP-A.
- Priorización de regiones para experimentos de epigenómica: reducir el espacio de búsqueda de CENP-A en genomas grandes filtrando primero las ventanas con alta probabilidad centromérica, lo que abarata el diseño de experimentos.
- Control de calidad de ensamblados: detectar ventanas con señal centromérica inesperada en regiones que deberían ser únicas, lo que puede indicar colapsos o mala resolución de repeticiones en el ensamblado.
- Estudio comparativo de evolución de centromeros: aplicar el adaptador a múltiples cepas o especies y comparar los perfiles de probabilidad para identificar regiones centroméricas conservadas o divergentes, aprovechando que los centromeros evolucionan rápido.
- Filtrado de datasets genómicos: excluir o etiquetar ventanas centroméricas antes de entrenar otros modelos genómicos, evitando que regiones repetitivas y de evolución rápida dominen el aprendizaje.
- Docencia y prototipado en genómica computacional: el repositorio es autocontenido (0,4 GB) e incluye pesos base, código y tokenizador, lo que facilita reproducir el pipeline en un curso o en un primer prototipo sin depender de checkpoints externos.
- Integración en pipelines de anotación: el script de predicción por lotes permite encadenar el clasificador con herramientas de anotación existentes y generar un campo `probability` por ventana para su posterior umbralización.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test retenido: 68.168 ventanas del cromosoma 6 de Br62.

| Metrica | Valor |
|---|---|
| AUROC | 0,904 |
| Average precision (AP) | 0,916 |
| Accuracy a probabilidad 0,5 | 0,826 |
| Precision a probabilidad 0,5 | 0,874 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks equivalentes, que además no aplican a un clasificador de secuencias de ADN. El autor advierte que las ventanas centroméricas del test son teselas de 3 bp de un único centromero de ~100,5 kb y se solapan casi por completo, por lo que los intervalos de confianza a nivel de ventana subestiman la incertidumbre real de este test.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 88M parámetros; en bfloat16 ocupa aproximadamente 0,18 GB de pesos, y con activaciones y overhead de Mamba el consumo realista es de 1-2 GB en GPU para lotes pequeños.
- GPU recomendadas: cualquier GPU con soporte CUDA y kernels de Mamba compilables; una RTX 3090, RTX 4090, A100 o H100 son suficientes y sobradas. El cuello de botella es la compilación de `mamba_ssm` y `causal_conv1d`, no la VRAM.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 4 GB de VRAM; también puede ejecutarse en CPU casteando el modelo a float32.
- Opciones de despliegue: PyTorch + Transformers 4.49.0 + PEFT 0.14.0 + `mamba_ssm` + `causal_conv1d`; script de predicción por lotes del repositorio FunDLM. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y probablemente no sean viables por el backbone Mamba y el código custom.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento usó 24 ventanas por dispositivo con acumulación de 8 pasos, lo que da una idea del orden de magnitud del batch manejable, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FunDLM-Small-1024bp-Centromere | 88M (base) + LoRA | 1.024 bp | Clasificación centromérico/no centromérico | MIT | Hugging Face (PlantG3) |
| FunDLM-Small-1024bp (base) | 88M | 1.024 bp | Modelo genómico fúngico preentrenado | no disponible en la información | Hugging Face (gnikesh) |
| PlantCAD2 | no disponible en la información | no disponible en la información | Modelo genómico de plantas | no disponible en la información | Repositorio plantcad en GitHub |

No se dispone en la información proporcionada de otros clasificadores de centromeros comparables con métricas publicadas, por lo que la comparación cuantitativa de rendimiento con alternativas queda como no disponible.

## Limitaciones y advertencias

- El adaptador se entrenó exclusivamente con tres ensamblados de *Pyricularia* (Guy11, Br36, Br62); su generalización a otros hongos, a plantas o a metazoos no está validada.
- El test retenido procede de un único centromero de ~100,5 kb muestreado con teselas de 3 bp solapadas; las métricas reportadas (AUROC 0,904, precisión 0,874) pueden ser optimistas respecto a centromeros con estructura o composición distintas.
- Riesgo de falsos positivos en regiones repetitivas no centroméricas: los centromeros son regiones de evolución rápida y repetitiva, y el modelo puede confundir repeticiones satélite con señal centromérica.
- No se debe llamar a `merge_and_unload()` sobre el adaptador: las ramas directa y reverso-complementaria tienen pesos LoRA separados y fusionarlos cambia las predicciones.
- Requiere kernels de Mamba (`mamba_ssm`, `causal_conv1d`) y `trust_remote_code=True`; la instalación es más frágil que la de un transformer estándar y depende de la versión de CUDA y de PyTorch.
- Entrada limitada a 1.024 bp exactos; secuencias más largas deben trocearse y los caracteres no ACGT se mapean a `[UNK]`, lo que puede degradar la predicción en regiones con ambigüedades (`N`).
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias del modelo base y de las dependencias (Mamba, Caduceus) antes de desplegar en producción.
- No es un modelo generativo: no produce texto, código ni explicaciones; solo devuelve una probabilidad de clase.
- No se han publicado análisis de sesgos ni de calibración más allá de las métricas del test retenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantG3/FunDLM-Small-1024bp-Centromere
- Modelo base: https://huggingface.co/gnikesh/FunDLM-Small-1024bp
- Repositorio FunDLM en GitHub: https://github.com/gnikesh/FunDLM
- Script de predicción por lotes: https://github.com/gnikesh/FunDLM/blob/main/examples/05_predict.py
- Guía de instalación de PlantCAD2 (referenciada para el entorno): https://github.com/plantcad/plantcad/blob/main/docs/local-install.md
