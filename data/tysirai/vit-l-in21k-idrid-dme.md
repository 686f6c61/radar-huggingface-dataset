# tysirai/ViT-L-IN21k-IDRiD-DME

## Resumen

ViT-L-IN21k-IDRiD-DME es un clasificador de imágenes médicas de retinografía para la detección del riesgo de edema macular diabético (DME), publicado por TysirAI bajo licencia Apache-2.0. El modelo combina un encoder Vision Transformer grande (ViT-L/16) preentrenado en ImageNet-21k y ajustado en ImageNet-1k, extraído de los pesos de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, con una cabeza lineal de regresión logística entrenada específicamente sobre el conjunto IDRiD.

La tarea es clasificación multiclase en tres grados de riesgo de DME (0 a 2). El encoder permanece congelado y la cabeza se ajustó sobre las 413 imágenes del split oficial de entrenamiento de IDRiD, con selección de la regularización mediante kappa cuadrática sobre 41 imágenes. El modelo se distribuye como un grafo "hosted" de la librería `tysirai`: el repositorio solo contiene la cabeza lineal, mientras que los pesos del encoder se cargan en tiempo de ejecución desde el repositorio de `timm` verificando su SHA-256.

Es relevante como ejemplo de reutilización ligera de un backbone de visión preentrenado para una tarea clínica concreta con muy pocos datos etiquetados, y como referencia reproducible de un pipeline de evaluación sobre IDRiD. Su alcance es estrictamente de investigación: no está destinado a diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16, patch 16, resolución 224) con cabeza lineal de regresión logística |
| Parametros totales | no disponible (el repositorio solo aloja la cabeza lineal; el encoder se carga externamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: términos de acceso de ImageNet y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo en `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer grande con parches de 16x16 y resolución de entrada de 224x224, preentrenado en ImageNet-21k y posteriormente ajustado en ImageNet-1k según el procedimiento descrito por Steiner et al. ("How to train your ViT?", TMLR 2022). Sobre ese encoder congelado se añade una cabeza de clasificación lineal implementada como regresión logística de scikit-learn sobre características estandarizadas, con la estandarización plegada dentro de la cabeza y regularización C = 1.

El entrenamiento de la cabeza se realizó sobre las 413 imágenes del split oficial de entrenamiento de IDRiD para la tarea de riesgo de DME (grados 0 a 2). Como el split oficial no incluye validación, la elección de C se hizo mediante kappa cuadrática sobre 41 de esas imágenes con semilla 0. El encoder no se modificó ni se reentrenó; los pesos se cargan desde el repositorio de `timm` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7` y se verifica su SHA-256 en tiempo de carga. La receta de ajuste está documentada en `src/tysirai/packs/retina/recipes/vitl-in21k-idrid-dme-v1.yaml`.

## Capacidades

- Clasificación multiclase de imágenes de retinografía en tres grados de riesgo de edema macular diabético (0, 1 y 2).
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`) por imagen en un lote.
- Extracción implícita de características visuales mediante el backbone ViT-L/16 preentrenado en ImageNet-21k e ImageNet-1k.
- Inferencia por lotes (`Tensor(B, C)`), adecuada para procesar conjuntos de retinografías.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión de una sola pasada.
- No dispone de modo de razonamiento ni de salidas de texto.

## Casos de uso

- Tamizado automatizado de retinografías en investigación clínica: el modelo asigna un grado de riesgo de DME (0 a 2) a cada imagen, lo que permite priorizar revisiones en estudios poblacionales con grandes volúmenes de retinografías.
- Validación reproducible de pipelines de clasificación médica: al cargar el encoder desde `timm` con verificación de SHA-256 y documentar la receta de ajuste, sirve como referencia para comparar experimentos sobre IDRiD.
- Estudio de transferencia con pocos datos: con solo 413 imágenes de entrenamiento y encoder congelado, es un caso práctico para evaluar hasta dónde llega el ajuste de una cabeza lineal sobre un backbone preentrenado.
- Análisis de calibración y métricas clínicas: las salidas de probabilidades permiten calcular kappa cuadrática, sensibilidad balanceada y F1 macro, métricas relevantes en evaluación de modelos médicos.
- Integración en cuadernos y scripts de investigación: la API `tysirai.load("hf://tysirai/ViT-L-IN21k-IDRiD-DME@v1")` devuelve logits, probabilidades y etiquetas en una sola llamada, lo que simplifica la evaluación sobre el split de test de IDRiD.
- Docencia y formación en visión médica: como ejemplo mínimo de reutilización de un ViT preentrenado para una tarea clínica concreta, con trazabilidad completa de pesos, datos y licencias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial de IDRiD (protocolo `retina/idrid-dme@v1`):

| Metrica | Valor |
|---|---|
| Kappa cuadratica | 0.685 (intervalo del 95 %: 0.541 a 0.811) |
| Exactitud (accuracy) | 0.748 |
| Exactitud balanceada | 0.606 |
| F1 macro | 0.605 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0.0 GB porque solo contiene la cabeza lineal; el encoder ViT-L/16 se descarga aparte desde `timm`.
- GPU recomendadas: no disponible. Al tratarse de un ViT-L/16 a 224x224, la inferencia es viable en GPU de consumo, pero no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: no disponible como dato explícito; el backbone ViT-L/16 es un modelo de visión de tamaño medio, pero no se confirma en la información proporcionada.
- Opciones de despliegue: la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-IDRiD-DME@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el backbone utilizado es `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` (ViT-L/16, Apache-2.0), pero no se ofrecen métricas de otros clasificadores de DME sobre IDRiD para comparar.

| Modelo | Parametros | Contexto | Rendimiento en IDRiD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT-L-IN21k-IDRiD-DME | no disponible (encoder externo ViT-L/16 + cabeza lineal) | no aplica (visión 224x224) | kappa cuadrática 0.685; accuracy 0.748 | Apache-2.0 | Hugging Face (repo `tysirai/ViT-L-IN21k-IDRiD-DME`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico ni para decisiones médicas.
- Entrenamiento con muy pocos datos: la cabeza se ajustó sobre 413 imágenes de IDRiD, lo que limita la generalización a otras poblaciones, dispositivos de captura o condiciones de iluminación.
- Métricas moderadas: exactitud balanceada de 0.606 y F1 macro de 0.605 indican un rendimiento desigual entre clases; el intervalo de confianza del kappa (0.541 a 0.811) es amplio.
- Selección de hiperparámetros sobre un subconjunto pequeño (41 imágenes) por ausencia de split de validación oficial, lo que introduce riesgo de sobreajuste en la elección de C.
- Dependencia de pesos externos: el encoder no se aloja en el repositorio del modelo; la inferencia requiere descargar `model.safetensors` de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab33` y verificar su SHA-256.
- Riesgo de alucinación y sesgos: no aplica el concepto de alucinación de texto, pero sí existen sesgos potenciales derivados de los datos de preentrenamiento (ImageNet) y del conjunto IDRiD, que no se documentan en la información disponible.
- Restricciones de licencia: código y pesos bajo Apache-2.0, pero los datos de entrenamiento están sujetos a los términos de acceso de ImageNet y a CC-BY-4.0 (IDRiD); el uso comercial puede requerir revisar esas condiciones.
- Sin soporte multilingüe ni de texto: es un clasificador de imágenes; no procesa lenguaje natural.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creación futura en los metadatos (2026-12-23), lo que sugiere un estado muy incipiente o datos de publicación anómalos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-IDRiD-DME
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Paper de referencia: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
- Código original de ViT: https://github.com/google-research/vision_transformer
- Pesos del encoder (commit fijado): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
