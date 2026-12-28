# tysirai/ViT-L-IN21k-Figshare-fold3

## Resumen

ViT-L-IN21k-Figshare-fold3 es un modelo de clasificacion multiclase de imagenes medicas publicado por TysirAI bajo el identificador `tysirai/ViT-L-IN21k-Figshare-fold3`. Se trata de un probe de validacion cruzada: usa como encoder el Vision Transformer grande (`vit_large_patch16_224.augreg_in21k_ft_in1k` de timm) en modo congelado y anade una cabeza lineal de regresion logistica entrenada sobre el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1` para distinguir tres tipos de tumor cerebral (meningioma, glioma y tumor pituitario).

El modelo se enmarca en una cross-validation de cinco folds sobre el protocolo `brain/figshare-fold3@v1`; este checkpoint corresponde al fold 3 y fue entrenado con los splits fold1, fold2, fold4 y fold5 (2492 filas en total). Sobre ese fold reservado obtiene balanced accuracy de 0,915 (intervalo del 95 %: 0,893 a 0,938), accuracy de 0,913 y macro F1 de 0,906.

Su relevancia es metodologica: ejemplifica un pipeline de evaluacion reproducible que separa pesos del encoder (cargados desde timm con commit fijado y verificacion SHA-256) de la cabeza entrenada, con un bajo coste de entrenamiento al mantener el encoder congelado. Esta pensado exclusivamente para investigacion, no para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolucion 224) con cabeza lineal de regresion logistica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 segun el encoder base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: ImageNet terms of access y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (la cabeza se aloja en el repo; el encoder se carga externamente desde timm) |

## Arquitectura y entrenamiento

El modelo combina un encoder ViT-Large preentrenado con el esquema AugReg sobre ImageNet-21k y afinado despues en ImageNet-1k (`vit_large_patch16_224.augreg_in21k_ft_in1k`, de timm, Apache-2.0), que permanece congelado durante el entrenamiento del probe. Sobre las caracteristicas extraidas se ajusta una regresion logistica de scikit-learn con estandarizacion integrada en la cabeza y regularizacion C = 0,01, seleccionada por balanced accuracy sobre 249 filas (10 % de los pacientes de los folds fold1, fold2, fold4 y fold5, semilla 0). El ajuste final se realiza sobre las 2492 filas de esos cuatro folds.

El protocolo de evaluacion es de validacion cruzada por folds: este checkpoint se entrena sin el fold 3 y se evalua sobre el. La salida `cls:label` predice una de tres clases de tumor cerebral (meningioma, glioma, tumor pituitario). La receta se documenta en `src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml`.

## Capacidades

- Clasificacion multiclase de imagenes medicas (tres clases de tumor cerebral: meningioma, glioma y tumor pituitario).
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta (`cls:label`, opcional).
- Inferencia por lotes: las salidas tienen dimension de batch B.
- Carga via `tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold3@v1")` y paso de imagenes como entrada.
- No dispone de generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta soporte de cuantizacion ni de despliegue fuera del runtime `tysirai`.

## Casos de uso

- Investigacion en clasificacion de tumores cerebrales: servir como baseline reproducible sobre el protocolo `brain/figshare-fold3@v1` para comparar otros encoders o cabezas sobre el mismo fold reservado.
- Estudio de transferencia con encoder congelado: evaluar cuanto rendimiento aporta una cabeza lineal sobre caracteristicas de ViT-Large AugReg frente a modelos afinados, dado que el entrenamiento solo actualiza la cabeza.
- Validacion metodologica de folds: integrar este checkpoint en una cross-validation de cinco folds para analizar varianza entre particiones, recordando que no debe puntuarse en un fold distinto del 3.
- Prototipado de pipelines de triaje asistido por imagen en entornos de investigacion, con la advertencia de que el modelo no es apto para diagnostico.
- Benchmark de fidelidad de runtimes: usar los umbrales de tolerancia documentados (`cls:probs` atol 0,0001, `cls:logits` atol 0,001, `cls:label` exacto) para verificar la reproducibilidad de despliegues.
- Generacion de etiquetas automaticas de referencia en conjuntos de investigacion sobre imagenes tipo Figshare, exclusivamente como herramienta de analisis y no como sustituto de lectura clinica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el fold 3 del protocolo `brain/figshare-fold3@v1`:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,915 (IC 95 %: 0,893 a 0,938; remuestreo por cortes) |
| Accuracy | 0,913 |
| Macro F1 | 0,906 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la informacion del repo (0.0 GB) no incluye los pesos del encoder, que se cargan externamente desde timm, y el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible. Dado que el encoder base es un ViT-Large a 224x224, se trata de una carga de inferencia de vision moderada, pero no se aportan cifras en la documentacion disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold3@v1")`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.
- Requisito de red y verificacion: el encoder se descarga desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7` con comprobacion SHA-256.

## Comparativa con modelos similares

| Modelo | Tarea | Encoder | Licencia | Disponibilidad |
|---|---|---|---|---|
| ViT-L-IN21k-Figshare-fold3 | Clasificacion de tumores cerebrales (fold 3) | ViT-Large patch16 224 AugReg | Apache-2.0 | Repo Hugging Face de TysirAI |
| tysirai/ViT-L-IN21k-Figshare (fold 1) | Clasificacion de tumores cerebrales (fold 1) | ViT-Large patch16 224 AugReg | Apache-2.0 | Mencionado en la model card |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | Clasificacion generica de imagenes (ImageNet) | ViT-Large patch16 224 AugReg | Apache-2.0 | Hugging Face (timm) |

No se dispone de metricas comparativas publicadas para otros modelos de clasificacion de tumores cerebrales en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion; el autor indica explicitamente que no esta destinado a diagnostico.
- El checkpoint esta entrenado con los folds fold1, fold2, fold4 y fold5: no debe evaluarse sobre esos folds, solo sobre el fold 3.
- El intervalo de confianza reportado (0,893 a 0,938) se calcula remuestreando cortes; el propio autor advierte de que un remuestreo por pacientes completos daria un intervalo mas ancho.
- La cabeza es una regresion logistica lineal sobre caracteristicas congeladas: su capacidad expresiva es limitada y puede verse afectada por cambios de dominio en imagenes de adquisicion distinta.
- Riesgo de alucinacion y sesgos: no disponible; no se documentan analisis de sesgos ni de robustez por dispositivo, hospital o poblacion.
- Datos de entrenamiento con restricciones: ImageNet terms of access y CC-BY-4.0 (Figshare); conviene revisar dichos terminos para usos derivados.
- El encoder no se aloja en este repositorio: el despliegue depende de la disponibilidad del repositorio timm en el commit fijado y de la verificacion SHA-256.
- No se documentan cuantizaciones ni formatos distintos de safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold3
- Encoder externo: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del encoder (commit fijado): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Codigo original: https://github.com/google-research/vision_transformer
- Paper: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
