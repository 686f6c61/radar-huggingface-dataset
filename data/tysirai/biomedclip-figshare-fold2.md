# tysirai/BiomedCLIP-Figshare-fold2

## Resumen

tysirai/BiomedCLIP-Figshare-fold2 es un modelo de clasificación multiclase de imágenes médicas publicado por TysirAI (autor: tysirai) el 27 de diciembre de 2026. Se trata de un "rebuild" que combina el codificador BiomedCLIP original de Microsoft (PubMedBERT con ViT-B/16, preentrenado sobre 15 millones de pares imagen-texto de PMC-15M) con una cabeza lineal propia para clasificar tumores cerebrales en tres clases: meningioma, glioma y tumor de hipófisis.

La arquitectura subyacente es un modelo multimodal vision-language de tipo CLIP de doble torre con ViT-B/16 de aproximadamente 86 millones de parámetros en el torso de visión, pero en este artefacto el codificador se congela y la inferencia solo produce salidas de clasificación (`cls:logits`, `cls:probs`, `cls:label`) a partir de la entrada `images`. La cabeza es una regresión logística ajustada con scikit-learn sobre características estandarizadas (C = 0.01), entrenada sobre 2385 filas de los splits fold1, fold3, fold4 y fold5 del conjunto Figshare Brain Tumor.

Es relevante ahora porque la validación cruzada en fold2 (no visto en entrenamiento) arroja un 0.898 de balanced accuracy (IC 95%: 0.873-0.922), 0.912 de accuracy y 0.904 de macro F1. El repo pesa 0.0 GB porque el peso del codificador no se incluye: se descarga desde el repositorio de Microsoft en la primera carga con verificación SHA-256. Es un artefacto de investigación, no apto para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de doble torre (codificador de visión ViT-B/16 + codificador de texto PubMedBERT 256) con cabeza de regresión logística lineal para clasificación |
| Parametros totales | no disponible (BiomedCLIP base reporta ~86M en visión y ~110M en texto según el paper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens de texto en el codificador PubMedBERT; imágenes 224x224 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos), Apache-2.0 (código), datos de entrenamiento CC-BY-4.0 (Figshare) |
| Formato de pesos | model.safetensors (codificador descargado) y head.safetensors (cabeza lineal) |

## Arquitectura y entrenamiento

El modelo parte de BiomedCLIP (Zhang et al., arXiv:2303.00915), un CLIP de doble torre donde el codificador de imágenes es un ViT-B/16 entrenado a 224x224 y el codificador de texto es PubMedBERT con ventana de 256 tokens. Ambos se preentrenaron sobre PMC-15M, 15 millones de pares imagen-texto extraídos de PubMed Central. En este artefacto concreto el codificador se mantiene congelado y se añade una cabeza de clasificación.

La cabeza es una regresión logística de scikit-learn sobre características estandarizadas (la estandarización se integra dentro de la cabeza), con C = 0.01 seleccionado por balanced accuracy sobre 247 filas del 10% de pacientes de fold1, fold3, fold4 y fold5 (semilla 0), y reentrenada sobre las 2385 filas completas de esos cuatro folds. El protocolo es una validación cruzada de cinco pliegues y esta es la sonda de fold2. Los pesos del codificador no se incluyen en el repositorio: en la primera carga se descargan desde microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 en un commit fijado, se verifica su SHA-256 y se materializa model.safetensors. Requiere TysirAI v0.1.7 o superior.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres clases: meningioma, glioma y tumor de hipófisis.
- Devuelve logits, probabilidades opcionales y etiqueta predicha por imagen.
- Entrada de imágenes en lotes (tensor B x ...) y salida tensorial B x C.
- Integración con la librería tysirai mediante `tysirai.load("hf://tysirai/BiomedCLIP-Figshare-fold2@v1")`.
- No expone capacidades de generación de texto, razonamiento, tool calling, agentes, visión abierta ni audio en este artefacto.
- El codificador subyacente es multimodal (imagen-texto), pero la interfaz publicada solo usa la rama de imagen para clasificar.

## Casos de uso

- Clasificación de tumores cerebrales en investigación radiológica: dado un lote de imágenes de RM, el modelo devuelve probabilidades por clase y la etiqueta predicha; sirve para generar etiquetas preliminares en estudios retrospectivos o para comparar contra anotaciones manuales.
- Filtrado previo en bases de datos de imágenes médicas: usar las probabilidades por clase para priorizar o descartar estudios durante la curaduría de un corpus, con umbral configurable.
- Evaluación de protocolos de validación cruzada: al ser una sonda de fold2, permite reproducir el protocolo brain/figshare-fold2@v1 con el codificador congelado y comprobar la estabilidad de la métrica (0.898 de balanced accuracy).
- Baseline para modelos más complejos: la cabeza lineal sobre características de BiomedCLIP ofrece una línea base simple que cualquier modelo con ajuste fino completo debe superar.
- Prototipado de pipelines clínicos de pre-análisis: integrar en notebooks de investigación junto a herramientas de segmentación o registro para añadir una capa de clasificación gruesa.
- Auditoría de sesgo: al ser un clasificador de tres clases con una cabeza lineal, es fácil inspeccionar fronteras de decisión y errores por paciente en el conjunto de test.

## Benchmarks y rendimiento

| Metrica (fold 2) | Valor | Intervalo 95% |
|---|---|---|
| Balanced accuracy | 0.898 | 0.873 - 0.922 (remuestreo de cortes; por paciente el intervalo es más ancho) |
| Accuracy | 0.912 | no disponible |
| Macro F1 | 0.904 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Estos números provienen del conjunto Figshare Brain Tumor Clasification (tres clases) y corresponden a la sonda fold2, entrenada sin ver esa partición.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; para el codificador ViT-B/16 de BiomedCLIP (padrino ~86M en visión y ~110M en texto) una inferencia en fp16 requiere alrededor de 1-2 GB de VRAM para lote pequeño, pero este dato no está confirmado en la información proporcionada.
- GPUs recomendadas: no disponible.
- Consumer GPU: no confirmado; por tamaño del codificador, una GPU consumer de 8 GB o más probablemente es suficiente, pero no hay dato explícito en la card.
- Opciones de despliegue: librería `tysirai` v0.1.7 o superior; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Detalle operativo: el repositorio pesa 0.0 GB porque no contiene los pesos del codificador; la primera ejecución descarga el codificador de Microsoft y verifica su SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare-fold2 | no disponible (codificador congelado + cabeza lineal) | 256 tokens de texto, 224x224 imagen | MIT (pesos), Apache-2.0 (código), CC-BY-4.0 (datos) | Hugging Face (solo cabeza; codificador desde Microsoft) | balanced accuracy 0.898, accuracy 0.912, macro F1 0.904 en fold2 |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | ~196M entre visión y texto (según paper y repositorio) | 256 tokens de texto, 224x224 | MIT | Hugging Face | No comparable directamente: es modelo cero-shot y no clasificador específico |
| tysirai/BiomedCLIP-Figshare | mismo codificador congelado + otra cabeza lineal | igual | MIT (pesos) | Hugging Face | correspondiente a fold1; no comparable con fold2 (entrenado en él) |

No se dispone de resultados comparativos con otros clasificadores de tumores cerebrales en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la card indica explícitamente "Research use only; not for diagnosis".
- Sesgo de partición: este modelo es la sonda de fold2; no debe evaluarse en otro fold porque esos datos se usaron en entrenamiento. Para evaluar fold1 debe usarse tysirai/BiomedCLIP-Figshare.
- La etiqueta "Figshare" refiere al conjunto Figshare Brain Tumor Clasification, con tres clases cerradas (meningioma, glioma, tumor de hipófisis); no cubre otras patologías ni grados tumorales.
- El codificador no se incluye en el repositorio: la primera carga depende de la disponibilidad del repo de Microsoft y de la verificación SHA-256; sin ese paso no hay inferencia.
- Riesgo de alucinación de etiqueta: como todo clasificador, siempre devuelve una de las tres clases aunque la imagen no sea cerebral o no contenga tumor.
- Idoneidad clínica: no validado en entorno clínico real, sin estudio prospectivo ni datos de pacientes hospitalarios reportados en la información disponible.
- Licencias mixtas: código Apache-2.0, pesos MIT, datos de entrenamiento CC-BY-4.0 (Figshare) y entrenamiento sobre PMC-15M cuya licencia se describe como "unknown" en la propia card.
- Sin datos de idiomas, cuantizaciones ni benchmarks adicionales; cualquier medida de robustez fuera del conjunto Figshare está sin publicar.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold2
- Paper: Zhang et al., BiomedCLIP: a multimodal biomedical foundation model pretrained from fifteen million scientific image-text pairs, arXiv:2303.00915
- Codificador original: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del codificador: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Modelo hermano (fold1): https://huggingface.co/tysirai/BiomedCLIP-Figshare (enlazado en la card; no se han proporcionado más enlaces)
- Datos de entrenamiento: PMC-15M y tysirai/Figshare-Brain-Tumor-Cls@v1 (citados en la card sin URL directa)
