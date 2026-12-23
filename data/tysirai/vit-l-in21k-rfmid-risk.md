# tysirai/ViT-L-IN21k-RFMiD-Risk

## Resumen

`tysirai/ViT-L-IN21k-RFMiD-Risk` es un clasificador binario de riesgo retinal (normal o anormal) construido sobre un Vision Transformer de tamano Large preentrenado en ImageNet-21k y ajustado en ImageNet-1k (`timm/vit_large_patch16_224.augreg_in21k_ft_in1k`). Lo publica TysirAI como modelo "hosted" bajo la libreria `tysirai`, con la tarea declarada `medical/classification/multiclass` aunque la salida practica es una puntuacion de riesgo de dos clases.

El modelo congela el encoder ViT-L/16 y anade una cabeza lineal de regresion logistica (scikit-learn, con estandarizacion plegada en la cabeza, C = 0,01) entrenada sobre las 1.920 imagenes del split oficial de entrenamiento del dataset RFMiD (Retinal Fundus Multi-disease Image Dataset). El hiperparametro C se selecciono por AUROC en el split de validacion oficial.

Es relevante como ejemplo de pipeline reutilizable de clasificacion medica con encoder generico congelado y cabeza ligera: no se alojan los pesos del encoder en el repositorio del modelo, sino que el grafo los descarga de `timm` verificando su SHA-256, lo que reduce el peso del repositorio a la cabeza lineal. El modelo es solo para investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Large, patch 16, resolucion 224 (ViT-L/16) con cabeza lineal de regresion logistica |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el repositorio solo contiene la cabeza lineal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: terminos de acceso de ImageNet y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors (cabeza lineal); el encoder se carga desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab33` |

## Arquitectura y entrenamiento

El encoder es un ViT-L/16 de Google Research (Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022), preentrenado en ImageNet-21k y ajustado en ImageNet-1k con el recetario `augreg`. En este modelo el encoder permanece congelado y sin modificar; solo se entrena la cabeza.

La cabeza es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion se integra en la propia cabeza), con C = 0,01, ajustada sobre las 1.920 imagenes del split de entrenamiento oficial de RFMiD. El valor de C se eligio maximizando AUROC en el split de validacion oficial. La receta asociada es `src/tysirai/packs/retina/recipes/vitl-in21k-rfmid-risk-v1.yaml` (receta `probe/1`).

El grafo de inferencia no copia los pesos del encoder: los carga desde el repositorio de `timm` en el commit indicado y verifica su SHA-256. El directorio del modelo aloja unicamente la cabeza lineal.

## Capacidades

- Clasificacion binaria de riesgo retinal a partir de imagenes de fondo de ojo: salida de logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta (`cls:label`, opcional).
- Entrada por lotes: los tensores de salida tienen forma `(B, C)` y `(B,)`, por lo que admite inferencia batch.
- Extraccion implicita de caracteristicas visuales mediante el encoder ViT-L/16 congelado.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues: es un clasificador de imagen de proposito unico.
- Integracion mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD-Risk@v1")`).

## Casos de uso

- Cribado preliminar de riesgo retinal en investigacion: el modelo asigna una probabilidad de "anormal" a cada imagen de fondo de ojo, util para priorizar revisiones en estudios epidemiologicos o conjuntos de datos de investigacion.
- Etiquetado asistido de datasets: generar etiquetas normal/anormal sobre imagenes no etiquetadas de RFMiD o de cohortes similares para acelerar la anotacion manual, con AUROC reportado de 0,970 en el split de test oficial.
- Baseline reproducible en experimentos de clasificacion medica: al congelar el encoder y usar una cabeza logistica, sirve como referencia rapida frente a fine-tuning completo del ViT.
- Seleccion de casos para revision especializada: ordenar imagenes por probabilidad de riesgo y derivar solo las de mayor puntuacion a revision por oftalmologo en un flujo de investigacion.
- Validacion de pipelines de despliegue: el modelo permite probar la carga remota de pesos con verificacion SHA-256 y la interfaz de slots (`images` -> `cls:logits`, `cls:probs`, `cls:label`) de la libreria `tysirai`.
- Experimentos de comparacion de encoders: al compartir interfaz con otros modelos de la familia `tysirai`, facilita comparar ViT-L/16 frente a otros backbones sobre la misma tarea RFMiD.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test de RFMiD (protocolo `retina/rfmid-risk@v1`):

| Metrica | Valor |
|---|---|
| AUROC | 0,970 (intervalo de confianza del 95 %: 0,958 a 0,981) |
| Accuracy | 0,922 |
| Balanced accuracy | 0,904 |
| Macro F1 | 0,887 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El encoder ViT-L/16 tiene del orden de cientos de millones de parametros, pero no se confirma el tamano exacto de pesos en la informacion disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD-Risk@v1")`), que descarga el encoder desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab33` y verifica su SHA-256. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos sobre RFMiD ni de especificaciones de modelos comparables de la misma familia, por lo que la comparativa no esta disponible.

## Limitaciones y advertencias

- Uso exclusivamente en investigacion; el propio autor indica que no es apto para diagnostico.
- Entrenado sobre un unico dataset (RFMiD, 1.920 imagenes de entrenamiento) con encoder congelado; el rendimiento fuera de la distribucion de RFMiD no esta documentado.
- La tarea declarada es `medical/classification/multiclass`, pero la cabeza descrita es una regresion logistica binaria (normal o anormal); conviene verificar la semantica exacta de las clases antes de integrarlo.
- Riesgo de alucinacion no aplica como tal, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; no se reportan curvas de calibracion ni umbrales recomendados.
- Idiomas soportados no disponibles (modelo de vision sin componente textual).
- Licencia Apache-2.0 para codigo y pesos, pero los datos de entrenamiento estan sujetos a los terminos de acceso de ImageNet y a CC-BY-4.0 (RFMiD); el uso comercial de los pesos derivados debe revisarse frente a esas condiciones.
- El repositorio no contiene los pesos del encoder: la inferencia depende de la disponibilidad y del commit exacto de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` (`0930ab33`).
- Tolerancias de fidelidad declaradas: `cls:logits` con atol 0,01 y rtol 0; `cls:probs` con atol 0,001 y rtol 0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-RFMiD-Risk
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del encoder (commit fijado): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Codigo original del ViT: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
- Dataset de entrenamiento citado: `tysirai/RFMiD-Cls@v1` (referenciado en la model card)
