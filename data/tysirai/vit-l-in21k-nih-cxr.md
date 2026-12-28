# tysirai/ViT-L-IN21k-NIH-CXR

## Resumen

`tysirai/ViT-L-IN21k-NIH-CXR` es un clasificador multilabel de radiografías de tórax publicado por TysirAI sobre el esqueleto de un Vision Transformer Large (ViT-L/16, parches de 16x16 y resolución de 224x224) preentrenado en ImageNet-21k y ajustado después en ImageNet-1k. Sobre ese encoder congelado, el autor ha ajustado una cabeza lineal con 14 salidas, una por cada hallazgo del conjunto NIH ChestX-ray14.

El modelo no entrena el encoder: la inferencia carga los pesos originales de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` desde su repositorio (con verificación SHA-256 en un commit fijado) y aplica una regresión logística por hallazgo, con estandarización de características plegada dentro de la cabeza y regularización C = 0.001. El repositorio propio solo contiene la cabeza lineal.

Su relevancia es acotada pero útil: sirve como referencia reproducible de bajo coste para clasificación multilabel de patologías torácicas (atelectasia, cardiomegalia, efusión, neumonía, neumotórax, etc.) en investigación, con una métrica publicada (AUROC medio 0.746 en el split de test oficial) y una licencia permisiva Apache-2.0. No está pensado para uso clínico ni diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16, parches de 16x16, 224x224) con cabeza lineal multilabel de 14 salidas |
| Parametros totales | no disponible (el recuento del repositorio no está verificado; el encoder se carga desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de una imagen de 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento sujetos a términos de ImageNet y del NIH Clinical Center |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder cargado desde timm en un commit fijado) |

## Arquitectura y entrenamiento

El encoder es un ViT-L/16 de la familia "How to train your ViT?" (Steiner et al., TMLR 2022), con preentrenamiento en ImageNet-21k y ajuste posterior en ImageNet-1k mediante la receta augreg. El modelo resultante se congela y se utiliza como extractor de características para imágenes de radiografía de tórax.

La cabeza se entrena con el conjunto `tysirai/NIH-ChestXray14-Cls@v1`, sobre el split oficial `train_val` de NIH ChestX-ray14 (86.524 imágenes). Para cada uno de los 14 hallazgos se ajusta una regresión logística de scikit-learn sobre características estandarizadas (la estandarización queda plegada en la cabeza), con C = 0.001 seleccionado por AUROC medio en un holdout del 10 % del `train_val` extraído por paciente completo. El encoder permanece congelado durante todo el ajuste, por lo que no hay fine-tuning de la torre visual ni datos de aumento más allá del preprocesamiento de la receta `probe/1` (`src/tysirai/packs/cxr/recipes/vitl-in21k-nih14-v1.yaml`).

## Capacidades

- Clasificación multilabel de imágenes de radiografía de tórax en los 14 hallazgos de NIH ChestX-ray14.
- Salida de logits (`multilabel:logits`, tensor BxK) y, opcionalmente, probabilidades (`multilabel:probs`).
- Extracción de características visuales mediante el encoder ViT-L/16 subyacente (reutilizable para otras tareas de visión si se accede a los pesos de timm).
- Procesamiento por lotes (`B`) de imágenes de entrada.
- Sin soporte de texto, tool calling, agentes, razonamiento multi-paso, audio ni modo "thinking".
- Sin capacidades multilingües: el modelo no procesa lenguaje.

## Casos de uso

- Investigación en clasificación multilabel de patologías torácicas: permite reproducir la línea base del protocolo `cxr/nih14@v1` con un encoder estándar de timm y una cabeza logística ligera, útil para comparar métodos de probing.
- Extracción de características para modelos posteriores: el encoder ViT-L/16 congelado puede alimentar clasificadores lineales o no lineales sobre otros conjuntos de radiografías, reutilizando la misma tubería de carga.
- Evaluación de técnicas de probing: al ser una cabeza lineal con hiperparámetro fijo (C = 0.001) y métrica publicada, sirve como punto de comparación frente a fine-tuning completo o adaptadores.
- Docencia y formación en visión médica: ejemplo reproducible y de coste moderado para ilustrar el pipeline completo (encoder preentrenado en imágenes naturales + cabeza multilabel sobre datos clínicos).
- Prototipado de sistemas de triaje interno: en entornos de investigación, generar probabilidades por hallazgo para priorizar revisiones humanas, siempre con supervisión y sin uso diagnóstico.
- Validación de infraestructura de despliegue: modelo con entrada de imagen y salida tensorial sencilla, adecuado para probar cargas desde Hugging Face con verificación de integridad (SHA-256) y commits fijados.
- Análisis de sesgo y calibración: las 14 salidas permiten estudiar el comportamiento diferencial por patología y por subgrupos demográficos del conjunto NIH.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AUROC medio (14 hallazgos), test oficial NIH ChestX-ray14, protocolo `cxr/nih14@v1` | 0.746 (intervalo del 95 %: 0.742 a 0.751) |
| Fidelidad de salida `multilabel:logits` | atol 0.001, rtol 0 |
| Fidelidad de salida `multilabel:probs` | atol 0.0001, rtol 0 |

El intervalo publicado resamplea imágenes; según el autor, un intervalo por paciente (board) sería más ancho. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros del repositorio no está verificado y el tamaño del repo es 0.0 GB; el encoder se carga desde timm, por lo que el consumo real debe medirse en ejecución).
- GPU recomendadas: no disponible en la documentación del modelo; por la arquitectura ViT-L/16, cabría esperar requisitos de una GPU de gama alta para lotes grandes y de una GPU de consumo para inferencia con lotes pequeños, pero no hay cifras publicadas.
- Cabe en GPU de consumo: no confirmado con datos.
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-NIH-CXR@v1")`); el encoder se obtiene de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` con commit fijado y comprobación SHA-256. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `tysirai/ViT-L-IN21k-NIH-CXR` | Clasificación multilabel CXR (14 hallazgos) | ViT-L/16 + cabeza logística | no disponible | no aplica | AUROC medio 0.746 en test NIH | Apache-2.0 (datos con términos ImageNet y NIH) | Hugging Face (encoder desde timm) |
| `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` | Clasificación ImageNet-1k | ViT-L/16 | no disponible en la información | no aplica | no disponible (no es CXR) | Apache-2.0 | Hugging Face |
| Otros modelos de NIH ChestX-ray14 | Clasificación multilabel CXR | diversas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otros modelos en el mismo protocolo `cxr/nih14@v1`, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Uso exclusivo en investigación: el autor indica explícitamente "not for diagnosis"; no debe emplearse en decisiones clínicas.
- Sesgos conocidos: el entrenamiento usa NIH ChestX-ray14 sin estrategias de mitigación documentadas; el diagnóstico y la prevalencia del conjunto condicionan las predicciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y negativos por hallazgo (no se publican precisiones, recalls ni umbrales por patología).
- Limitación de contexto: el encoder espera imágenes de 224x224 con el preprocesamiento estándar de timm; no se documenta comportamiento con otras resoluciones.
- Licencias: código y pesos Apache-2.0, pero los datos de entrenamiento están sujetos a los términos de acceso de ImageNet y del NIH Clinical Center, lo que puede condicionar el uso derivado.
- El modelo depende de un repositorio externo (timm) en un commit concreto: un cambio de disponibilidad del repositorio o de la red durante la carga puede afectar al despliegue.
- El intervalo de confianza publicado está calculado resampleando imágenes, no pacientes, por lo que la incertidumbre real por paciente es mayor.
- No se documentan umbrales de decisión, calibración ni métricas a nivel de paciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-NIH-CXR
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos originales del encoder: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Código original de ViT: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
- Conjunto de datos de ajuste: `tysirai/NIH-ChestXray14-Cls@v1`
- Receta de entrenamiento (citada por el autor): `src/tysirai/packs/cxr/recipes/vitl-in21k-nih14-v1.yaml`
