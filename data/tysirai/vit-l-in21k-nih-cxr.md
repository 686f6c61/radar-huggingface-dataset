# tysirai/ViT-L-IN21k-NIH-CXR

## Resumen

ViT-L-IN21k-NIH-CXR es un modelo de clasificación de imagen radiológica de tórax publicado por TysirAI (versión v1, creado el 28 de diciembre de 2026) que predice de forma simultánea la presencia de los 14 hallazgos clínicos anotados en el dataset NIH ChestX-ray14. No es un modelo entrenado de extremo a extremo: se compone de un codificador ViT-Largo/patch16 preentrenado en ImageNet-21k y ajustado en ImageNet-1k (los pesos originales de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, cargados en un commit fijado y verificados por SHA-256) congelado, más una cabeza lineal de regresión logística multietiqueta por cada hallazgo, ajustada sobre 86.524 imágenes del split oficial `train_val`.

La relevancia del modelo es metodológica y de trazabilidad: la ficha documenta la receta de entrenamiento (`probe/1`, fichero YAML exacto, rejilla de C, semilla, hardware), fija los pesos externos a un commit concreto y publica un intervalo de confianza para su rendimiento en el split de test oficial (AUROC medio de 0,746 para los 14 hallazgos). Es un ejemplo de sonda lineal reproducible sobre un ViT grande, útil para investigadores que quieren un punto de partida verificable en clasificación multietiqueta de radiografías de tórax antes de invertir en ajuste fino completo.

El modelo se distribuye como repositorio de tipo "hosted" (0,0 GB: solo contiene la cabeza lineal, no el codificador) con licencias Apache-2.0 para código y pesos, y restricciones derivadas de los términos de acceso de ImageNet y del NIH Clinical Center. Está etiquetado explícitamente como uso exclusivamente de investigación y no apto para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-Large (patch 16, resolución 224) congelado más cabeza lineal multietiqueta (regresión logística, una por hallazgo) |
| Parámetros totales | No disponible en la información proporcionada (el recuento de parámetros del repo no está verificado; además el repo no aloja el codificador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224×224 con patch 16) |
| Tipos de cuantización | No disponible (pesos del codificador en safetensors de `timm`; la cabeza lineal adicional no detalla formatos de cuantización) |
| Idiomas soportados | No disponible (modelo de imagen, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento sujetos a términos de acceso de ImageNet y del NIH Clinical Center |
| Formato de pesos | Safetensors para el codificador externo (`timm` en commit `0930ab3…`); la carpeta del modelo contiene únicamente la cabeza lineal |

## Arquitectura y entrenamiento

El modelo es una sonda lineal (linear probe) sobre un Vision Transformer grande con parches de 16 píxeles a 224×224, siguiendo el estudio de Steiner et al. "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers" (TMLR 2022). El codificador proviene de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, preentrenado en ImageNet-21k y ajustado posteriormente en ImageNet-1k con augmentación y regularización (augreg); esos pesos se cargan desde su repositorio original a un commit fijado (`0930ab3308b84cb2ae091a4a80703c459412a4c7`) y se verifican por SHA-256, sin copiarse al repositorio de TysirAI. Sobre las características congeladas del codificador (`enc:features`) se ajusta una regresión logística independiente por cada uno de los 14 hallazgos, con estandarización absorbida en la cabeza, `C = 0.001` (seleccionado de una rejilla de 1e-05 a 10 por AUROC medio), `max_iter = 1000`, `seed = 0` y `batch_size = 32`.

El entrenamiento se realizó sobre el dataset `tysirai/NIH-ChestXray14-Cls@v1` (split `train_val`, 86.524 filas), con una retención del 10 % de las filas (8.652) agrupada por paciente para elegir el hiperparámetro C (AUROC medio de 0,7719 en ese holdout). Se ejecutó en una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No hay RLHF/DPO ni ajuste del codificador: la innovación del modelo es de proceso, no arquitectónica, destacando la receta reproducible publicada, el anclaje de pesos externos a commit y la medición con intervalo de confianza sobre el protocolo oficial `cxr/nih14@v1`.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax (proyección PA) en los 14 hallazgos del NIH ChestX-ray14.
- Devuelve logits y probabilidades por imagen y por hallazgo (`multilabel:logits`, `multilabel:probs` con forma `Tensor(B, K)`).
- Procesa lotes de imágenes (`B`) en una sola llamada.
- No incluye generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües: no hay componente de lenguaje natural.
- No dispone de modo de razonamiento ("thinking") ni de entrada de audio o vídeo.
- Verificación de fidelidad declarada: los logits deben coincidir con `atol = 0.001` y las probabilidades con `atol = 0.0001`.

## Casos de uso

- Investigación en clasificación multietiqueta de radiografía de tórax: usar el modelo como línea base reproducible con AUROC documentado (0,746 en test oficial) para comparar nuevas cabezas, métodos de ajuste fino o arquitecturas alternativas sobre el mismo protocolo.
- Extracción de características para modelos de segunda etapa: consumir las características del codificador congelado (`enc:features`) y entrenar cabezas propias (por ejemplo, modelos con atención sobre hallazgos o arquitecturas más ligeras) sin tocar la parte más costosa del cómputo.
- Construcción de corpus etiquetados de forma débil: aplicar el modelo a grandes volúmenes de radiografías para proponer etiquetas preliminares que luego sean revisadas por radiólogos, acelerando la creación de conjuntos propios.
- Detección automática de hallazgos urgentes en cribado: usar las probabilidades por hallazgo como señal de priorización de la cola de lectura radiológica, siempre con revisión humana obligatoria y sin valor diagnóstico.
- Evaluación de robustez y sesgos de modelos médicos: al ser una sonda lineal simple sobre un codificador de imágenes naturales, sirve como punto de referencia para medir cuánto explica la representación visual genérica frente al dominio médico.
- Demostración de buenas prácticas de trazabilidad en MLOps sanitario: el modelo ejemplifica el bloqueo de versiones de pesos externos por SHA-256, la recogida exacta de hiperparámetros y la medición con intervalo de confianza, útil como plantilla en entornos regulados.
- Prototipos y docencia: ejemplo mínimo de extremo a extremo (imagen de entrada, logits y probabilidades de salida) para enseñar clasificación multietiqueta en imagen médica con una llamada a la librería `tysirai`.

## Benchmarks y rendimiento

| Conjunto / protocolo | Métrica | Valor |
|---|---|---|
| NIH ChestX-ray14, split de test oficial (`cxr/nih14@v1`) | AUROC medio de los 14 hallazgos | 0,746 (IC 95 %: 0,742 – 0,751) |
| Holdout del 10 % de `train_val` (agrupado por paciente, 8.652 filas) | AUROC medio (selección de C) | 0,7719 |
| Fidelidad de salida (`fidelity`) | `multilabel:logits` | `atol = 0.001`, `rtol = 0` |
| Fidelidad de salida (`fidelity`) | `multilabel:probs` | `atol = 0.0001`, `rtol = 0` |

No se han publicado resultados desglosados por hallazgo, ni comparativas con otros modelos en la información disponible. El autor advierte que el intervalo resamplea imágenes, mientras que una comprobación por paciente produciría un intervalo más ancho.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio de TysirAI no contiene el codificador (0,0 GB), que se carga desde `timm`, por lo que la huella de memoria depende por completo de los pesos externos y no puede calcularse a partir de los datos proporcionados.
- GPU de entrenamiento declarada: NVIDIA L4 con CUDA 13.0 (PyTorch 2.14.1+cu130), lo que indica que el ajuste de la cabeza lineal es ligero una vez extraídas las características.
- GPU recomendadas para inferencia: no disponible. Por tipo de entrada (imágenes 224×224 en lotes) es una carga moderada de visión que puede ejecutarse en GPU de consola, pero la información no concreta el umbral de VRAM.
- Despliegue: la interfaz documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-NIH-CXR@v1")`), con tensores de entrada `images` y salidas `multilabel:logits` / `multilabel:probs`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-NIH-CXR | ViT-Large congelado + cabeza logística lineal (14 hallazgos) | Imagen 224×224 | AUROC medio 0,746 en test oficial de NIH ChestX-ray14 | Apache-2.0 (código y pesos); datos con términos de ImageNet y NIH | Hosted en Hugging Face (190 descargas, 1 like en la fecha de la consulta) |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ViT-Large | Imagen 224×224 | No clasifica hallazgos clínicos (clasificación ImageNet) | Apache-2.0 | Hugging Face, pesos safetensors |
| Otras variantes de ViT sobre NIH ChestX-ray14 | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no incluye comparativas con otros modelos de clasificación multietiqueta de radiografía de tórax (por ejemplo, CNN clásicas tipo DenseNet sobre el mismo dataset), por lo que no se pueden emitir cifras comparadas. El único punto de referencia verificable es el propio codificador `timm`, que no resuelve la tarea de los 14 hallazgos.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la ficha indica explícitamente "Research use only; not for diagnosis". No debe emplearse para decisiones clínicas ni como dispositivo médico.
- No es una red entrenada de extremo a extremo: el codificador proviene de ImageNet (imágenes naturales) y está congelado; el único componente ajustado es una regresión logística por hallazgo, con el límite de representación que eso implica.
- Riesgo de calibración y falsos positivos/negativos: las salidas son probabilidades de una sonda lineal; el AUROC medio de 0,746 indica un rendimiento moderado, con variabilidad entre hallazgos no documentada.
- Sensibilidad al dominio y sesgo de datos: el dataset NIH ChestX-ray14 tiene etiquetas extraídas automáticamente de informes y sesgos conocidos por subpoblaciones que no se han analizado en esta ficha. El modelo no incluye evaluación por subgrupos.
- Dependencia de pesos externos: el modelo no contiene el codificador; si el commit fijado en `timm` deja de ser accesible o cambia, la carga falla (mitigado parcialmente por la verificación SHA-256).
- Licencias de datos: los términos de acceso de ImageNet y del NIH Clinical Center se aplican a los datos de entrenamiento y pueden imponer condiciones adicionales al uso comercial aunque código y pesos sean Apache-2.0; conviene revisarlos antes de cualquier explotación.
- Sin soporte multilingüe ni textual: no puede procesar informes clínicos ni texto libre; la única entrada válida es imagen.
- El intervalo de confianza publicado resamplea imágenes y no pacientes, por lo que es más estrecho que el que se obtendría agrupando por paciente.
- La cabeza lineal y la estandarización están plegadas en la salida; no hay documentación sobre cuantización o reducción de precisión para despliegue.
- Tamaño y madurez del proyecto: 190 descargas y 1 like en la fecha de consulta; sin resultados de benchmarks desglosados ni integraciones en entornos estándar como vLLM o Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-NIH-CXR
- Pesos del codificador en `timm`: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos exactos referenciados (commit `0930ab3308b84cb2ae091a4a80703c459412a4c7`): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Código original del ViT: https://github.com/google-research/vision_transformer
- Receta de entrenamiento (`vitl-in21k-nih14-v1.yaml`): https://github.com/tysirai/tysirai/blob/4e05803b3758284c565d0bf5515e4b18cd9daec6/src/tysirai/packs/cxr/recipes/vitl-in21k-nih14-v1.yaml
- Ejemplo de entrada (radiografía PA): https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- Fuente y licencia del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Paper citado: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022 (referenciado sin URL explícita en la información disponible)
