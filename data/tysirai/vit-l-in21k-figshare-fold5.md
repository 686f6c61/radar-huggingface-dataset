# tysirai/ViT-L-IN21k-Figshare-fold5

## Resumen

`tysirai/ViT-L-IN21k-Figshare-fold5` es un modelo de clasificación multiclase de imágenes médicas publicado por TysirAI sobre la librería propia `tysirai`. Concretamente, es una sonda (probe) de clasificación de tipo de tumor cerebral —meningioma, glioma y tumor pituitario— construida sobre un encoder Vision Transformer grande (`vit_large_patch16_224.augreg_in21k_ft_in1k` de timm), congelado, al que se le añade una cabeza lineal de regresión logística entrenada sobre el conjunto de datos Figshare Brain Tumor.

Es relevante porque documenta de forma explícita un protocolo de validación cruzada: este repositorio corresponde a la quinta de cinco sondas, entrenada con los pliegues 1 a 4 y evaluada en el pliegue 5, lo que permite razonar sobre generalización paciente a paciente sin fuga de datos. El repositorio no contiene los pesos del encoder (0.0 GB): el grafo los carga desde el repositorio de timm en un commit fijado y verifica su SHA-256, mientras que localmente solo se almacena la cabeza lineal.

El modelo no es un generador de texto ni un asistente: expone una interfaz imagen → logits/probabilidades/etiqueta para investigación en clasificación médica. La cabecera de la model card lo etiqueta como `medical/classification/multiclass` y advierte explícitamente de que es de uso exclusivamente investigador y no apto para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16x16, resolución 224x224), encoder congelado + cabeza lineal de regresión logística |
| Parametros totales | No disponible (la model card advierte de que el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no aplica; tarea de visión) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento bajo términos de acceso de ImageNet y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal en el repo; el encoder se carga externamente desde timm) |

## Arquitectura y entrenamiento

El backbone es un ViT-Large con parches de 16x16 a 224x224, preentrenado por Google Research con el procedimiento de "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers" (Steiner et al., TMLR 2022): preentrenamiento en ImageNet-21k y ajuste posterior en ImageNet-1k. Sobre ese encoder congelado, TysirAI entrena una sonda lineal de clasificación.

La cabeza es una regresión logística de scikit-learn sobre características estandarizadas, con la estandarización plegada dentro de la cabeza y regularización `C = 0.01`. El hiperparámetro se seleccionó maximizando el balanced accuracy sobre 256 filas del 10 % de los pacientes de los pliegues 1 a 4 (semilla 0), y después se ajustó sobre las 2421 filas de esos cuatro pliegues. El entrenamiento se realizó dentro de la receta `src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml`. Las etiquetas objetivo son tres clases de tumor cerebral: meningioma, glioma y tumor pituitario.

Los datos médicos proceden del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1` (CC-BY-4.0 en Figshare). El modelo forma parte de una validación cruzada de cinco sondas: `tysirai/ViT-L-IN21k-Figshare` corresponde al pliegue 1 y este repositorio al pliegue 5. El grafo de inferencia carga el encoder desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7` y verifica su SHA-256.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres clases: meningioma, glioma y tumor pituitario.
- Salida por imagen de logits (`cls:logits`, tensor `(B, C)`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`, int64).
- Extracción implícita de características visuales mediante el ViT-Large preentrenado en ImageNet-21k/1k.
- Ejecución por lotes (dimensión `B` en todas las salidas).
- Inferencia reproducible: fidelidad declarada con tolerancias `atol=0.0001` para probabilidades, `atol=0.001` para logits y `atol=0` para etiquetas.
- No soporta tool calling, razonamiento multi-paso, generación de texto, multimodalidad texto-imagen ni capacidades de agente.

## Casos de uso

- Evaluación de protocolos de validación cruzada en investigación médica: sirve como pliegue 5 para medir la capacidad de generalización de una sonda lineal sobre ViT-Large sin fuga de pacientes, al haber sido entrenada únicamente con los pliegues 1 a 4.
- Prototipado de pipelines de clasificación de tumores cerebrales en entornos académicos: la interfaz `images` → `cls:probs` permite integrar la sonda en cuadernos de investigación para comparar curvas ROC o matrices de confusión frente a otros clasificadores.
- Estudio de la transferencia de representaciones de ImageNet a imagen médica: al mantener el encoder congelado y entrenar solo una cabeza logística con `C = 0.01`, el modelo aísla cuánto de la señal clínica está ya presente en las características de timm.
- Docencia y formación en visión por computador aplicada a medicina: la simplicidad de la cabeza (regresión logística) y la reproducibilidad de la carga del encoder con SHA-256 lo hacen útil para explicar conceptos de sonda lineal y evaluación paciente a paciente.
- Benchmark de infraestructura de modelos "hosted": el repositorio almacena solo la cabeza y delega en una carga externa verificada, un patrón útil para equipos que quieran replicar despliegues con gestión de pesos externos.
- Análisis de sesgo y robustez por pliegue: comparar las métricas del pliegue 5 con las de los pliegues 1 a 4 permite detectar variabilidad entre particiones del mismo dataset.

## Benchmarks y rendimiento

| Metrica | Valor | Observaciones |
|---|---|---|
| Balanced accuracy (fold 5) | 0.867 (IC 95 %: 0.840–0.894) | Intervalo obtenido remuestreando cortes; con remuestreo por paciente el intervalo es más ancho |
| Accuracy (fold 5) | 0.880 | — |
| Macro F1 (fold 5) | 0.865 | — |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. La model card advierte de que el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de un ViT-Large a 224x224 con encoder congelado, en la práctica cabría esperar requisitos moderados, pero no hay datos verificados.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: la única ruta documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold5@v1")`), que carga el encoder desde el repositorio de timm en un commit fijado. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de visión con esta interfaz).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare-fold5 | ViT-Large congelado + regresión logística | 3 (meningioma, glioma, pituitario) | Apache-2.0 | HF (este repo) |
| tysirai/ViT-L-IN21k-Figshare | Igual (pliegue 1) | 3 | Apache-2.0 | HF |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ViT-Large base, clasificación ImageNet | 1000 (ImageNet-1k) | Apache-2.0 | HF (encoder usado aquí) |

No se han identificado en la información disponible otros modelos comparables de clasificación de tumores cerebrales con el mismo protocolo de validación.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente "Research use only; not for diagnosis".
- No debe evaluarse sobre otro pliegue: el modelo ha visto los pliegues distintos del 5 durante el entrenamiento, por lo que el rendimiento fuera del pliegue 5 estaría sesgado al alza.
- El intervalo de confianza del balanced accuracy se calculó remuestreando cortes, no pacientes; con remuestreo por paciente el intervalo sería más ancho.
- Los pesos del encoder no están alojados en este repositorio: depende de la disponibilidad del repositorio de timm y de la verificación SHA-256 en el commit fijado.
- La licencia Apache-2.0 cubre código y pesos del modelo, pero los datos de entrenamiento están sujetos a los términos de acceso de ImageNet y a CC-BY-4.0 de Figshare, con las obligaciones de atribución correspondientes.
- Al ser un modelo de clasificación con etiquetas limitadas a tres clases de tumor, no debe aplicarse a otras patologías ni a imágenes fuera de la distribución de Figshare.
- No hay información sobre sesgos demográficos ni sobre robustez frente a cambios de dominio (distinto escáner, resolución o secuencia).
- El repositorio indica 0.0 GB de tamaño y 0 descargas, coherente con un modelo experimental sin adopción documentada.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold5
- Encoder original envuelto: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Repositorio de código original de ViT: https://github.com/google-research/vision_transformer
- Paper: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
- Dataset de entrenamiento: `tysirai/Figshare-Brain-Tumor-Cls@v1` (CC-BY-4.0, Figshare)
