# tysirai/DINOv2-ViT-L-RFMiD-Risk

## Resumen

DINOv2-ViT-L-RFMiD-Risk es un clasificador binario de riesgo retiniano (normal frente a anormal) publicado por TysirAI sobre el encoder DINOv2 ViT-Large de Meta AI. El modelo combina un backbone congelado preentrenado de forma auto-supervisada con LVD-142M y una cabeza lineal de regresión logística ajustada sobre las 1.920 imágenes del split oficial de entrenamiento del dataset RFMiD (Retinal Fundus Multi-Disease Image Dataset).

La relevancia práctica del modelo radica en que demuestra un flujo de trabajo de bajo coste computacional: en lugar de reentrenar un ViT-Large completo, se congela el encoder y se ajusta únicamente una cabeza lineal con regularización fuerte (C = 0,01), obteniendo un AUROC de 0,971 en el split de test oficial. El repositorio no aloja los pesos del encoder, sino únicamente la cabeza lineal; el grafo de inferencia descarga `model.safetensors` de `timm/vit_large_patch14_dinov2.lvd142m` en un commit fijo y verifica su SHA-256.

El modelo se distribuye bajo licencia Apache-2.0 para código y pesos, con la advertencia explícita de que es de uso exclusivamente investigador y no apto para diagnóstico clínico. No se ha publicado información sobre el número de parámetros ni sobre el pipeline estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Large (DINOv2, patch 14) congelado + cabeza lineal de regresión logística |
| Parametros totales | no disponible (el repositorio solo aloja la cabeza lineal; el encoder se carga externamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento RFMiD bajo CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal); el encoder se carga desde `timm/vit_large_patch14_dinov2.lvd142m` |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes de retina construido en dos etapas. El backbone es un Vision Transformer Large de DINOv2 (Oquab et al., TMLR 2024), preentrenado de forma auto-supervisada sobre el dataset LVD-142M de imágenes naturales, con parches de 14x14 píxeles. Este encoder se mantiene completamente congelado durante el ajuste.

Sobre las características extraídas por el encoder se ajusta una regresión logística de scikit-learn con estandarización de características incorporada en la propia cabeza, C = 0,01 y selección de C mediante AUROC en el split de validación oficial. El ajuste se realiza sobre las 1.920 imágenes del split de entrenamiento oficial de RFMiD. La cabeza produce logits, probabilidades y etiqueta predicha (normal o anormal). El repositorio no contiene los pesos del encoder: el grafo de inferencia los descarga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca` y valida su SHA-256.

## Capacidades

- Clasificación binaria de riesgo retiniano a partir de imágenes de fondo de ojo (normal frente a anormal).
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta entera (`cls:label`).
- Extracción de características visuales mediante el encoder DINOv2 ViT-Large subyacente.
- Inferencia por lotes (tensores de forma `(B, C)` en la salida).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Triaje automatizado en investigación oftalmológica: el modelo permite clasificar imágenes de fondo de ojo en normales o anormales con un AUROC de 0,971 en el split de test de RFMiD, lo que lo hace adecuado para estudios de cribado retrospectivos.
- Validación de pipelines de clasificación médica: sirve como referencia reproducible para comparar enfoques de ajuste lineal sobre encoders congelados frente a fine-tuning completo.
- Selección de subconjuntos de datos: puede utilizarse para priorizar imágenes candidatas a revisión por especialistas en conjuntos de gran volumen, reduciendo el coste de anotación.
- Investigación sobre transferencia de DINOv2 a dominio médico: el modelo documenta la receta `probe/1` y permite reproducir el experimento de sonda lineal sobre RFMiD.
- Evaluación de robustez de encoders auto-supervisados: al mantener el encoder congelado, facilita aislar el efecto de la cabeza y del preprocesado en el rendimiento final.
- Docencia y experimentación: el código de ejemplo con `tysirai.load` y la interfaz de entrada/salida documentada permiten integrar el modelo en cuadernos de investigación con pocas líneas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial de RFMiD (protocolo `retina/rfmid-risk@v1`):

| Metrica | Valor |
|---|---|
| AUROC | 0,971 (IC 95 %: 0,959 a 0,981) |
| Accuracy | 0,916 |
| Balanced accuracy | 0,873 |
| Macro F1 | 0,873 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El encoder ViT-Large de DINOv2 se carga externamente y su tamaño no se detalla en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se carga mediante la librería `tysirai` con `tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD-Risk@v1")`; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clínicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual al tratarse de un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación de riesgo retiniano.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente textual).
- Restricciones de licencia: código y pesos bajo Apache-2.0; los datos de entrenamiento RFMiD están bajo CC-BY-4.0, lo que puede imponer obligaciones de atribución en trabajos derivados.
- El repositorio no contiene los pesos del encoder: la inferencia depende de la disponibilidad y del commit fijado de `timm/vit_large_patch14_dinov2.lvd142m`, lo que introduce una dependencia externa en producción.
- No se documenta el pipeline estándar de Hugging Face ni el número de parámetros del modelo completo.
- La cabeza lineal se ajustó sobre un conjunto de 1.920 imágenes, lo que limita la generalización a distribuciones de imagen distintas de RFMiD.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-RFMiD-Risk
- Encoder externo: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Paper DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Código original DINOv2: https://github.com/facebookresearch/dinov2
