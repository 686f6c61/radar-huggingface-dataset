# tysirai/BiomedCLIP-Figshare-fold2

## Resumen

BiomedCLIP-Figshare-fold2 es una sonda lineal (linear probe) de clasificación multiclase de tumores cerebrales publicada por el usuario tysirai en Hugging Face. Se construye sobre el codificador original BiomedCLIP de Microsoft (PubMedBERT de 256 tokens y ViT-B/16 de parche 16, 224x224), preentrenado con los 15 millones de pares imagen-texto científicos de PMC-15M, y añade una cabeza de regresión logística que distingue tres clases: meningioma, glioma y tumor de pituitaria. El modelo es un artefacto de investigación de un experimento de cross-validation de cinco folds: esta variante corresponde al fold 2, entrenada con los folds 1, 3, 4 y 5 (2.385 filas) y evaluada exclusivamente en el fold 2.

La relevancia no está en una innovación arquitectónica, sino en la reproducibilidad del fenómeno: demuestra que un codificador congelado de visión-lenguaje biomédico, sin ajuste fino, ofrece una separación casi lineal útil en imágenes de resonancia magnética cuando se le aplica una sonda ligera. La ficha es útil como referencia de baseline para experimentos de clasificación médica de imágenes con pocos recursos, no como modelo de producción clínica.

El repositorio no almacena los pesos del codificador: en la primera carga se descargan del repositorio oficial `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` a un commit fijado, se verifica su SHA-256 y se generan localmente como `model.safetensors`; `head.safetensors` contiene la cabeza lineal. Requiere TysirAI v0.1.7 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (parche 16, 224x224) para imagen y PubMedBERT (longitud 256) para texto, ambos como codificador congelado; cabeza de regresión logística multiclase (tres clases) sobre embeddings |
| Parametros totales | No disponible en la información proporcionada; corresponde a los de BiomedCLIP (ViT-B/16 + PubMedBERT) más la cabeza lineal |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen); el codificador de texto de origen opera con 256 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: desconocida y CC-BY-4.0 (Figshare) |
| Formato de pesos | `safetensors` (`model.safetensors` para el codificador y `head.safetensors` para la cabeza) |

## Arquitectura y entrenamiento

El pipeline es un linear probe clásico. El codificador `tysirai/BiomedCLIP@v1` (idéntico al BiomedCLIP original) permanece congelado y produce el vector `enc:embeddings` a partir de la imagen. Sobre esas características estandarizadas se ajusta una regresión logística multiclase de scikit-learn con `C = 0.01`, con iteraciones máximas de 1.000 y semilla 0. El valor de `C` se seleccionó de la rejilla `{1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10}` maximizando la balanced accuracy sobre un 10% de las filas de entrenamiento agrupadas por paciente (247 filas, balanced accuracy 0.9336), y después la cabeza se reajustó sobre las 2.385 filas de los folds 1, 3, 4 y 5. La receta está definida en `src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml`.

Los datos de pretrain del codificador son PMC-15M (15 millones de pares imagen-texto científicos, base del paper de Zhang et al., arXiv:2303.00915). Los datos de la sonda son `tysirai/Figshare-Brain-Tumor-Cls@v1` con etiqueta `tumor` y tres clases. No se reporta ajuste por RLHF ni DPO, ni fine-tuning del codificador; el proceso completo se ejecutó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1 y Python 3.12.16.

## Capacidades

- Clasificación de imagen médica de cerebro en tres clases: meningioma, glioma y tumor de pituitaria.
- Salida de logits (`cls:logits`, `Tensor(B, C)`), probabilidades opcionales (`cls:probs`) e índice de etiqueta (`cls:label`, `int64`).
- Interfaz por lotes: acepta un tensor de imágenes `(B, 3, H, W)` y opera con normalización interna del codificador.
- Uso de características visuales preentrenadas en dominios biomédicos, transferibles a tareas de clasificación con sonda ligera.
- No tiene capacidades de generación de texto, visión-lenguaje conversacional, tool calling, razonamiento multi-paso ni agentes.
- Sin soporte multilingüe declarado ni thinking mode; tampoco vestigios de etiquetas think en la información disponible.

## Casos de uso

- Baseline de investigación para clasificación de resonancias magnéticas cerebrales: sirve como punto de comparación reproducible de un linear probe congelado sobre BiomedCLIP frente a modelos con fine-tuning completo o arquitecturas ResNet/CNN entrenadas desde cero.
- Selección de arquitectura antes de invertir en anotaciones: si un codificador congelado con una regresión logística alcanza 0,898 de balanced accuracy en tres clases, un equipo puede estimar el coste-beneficio de pasar a fine-tuning o a un modelo médico específico.
- Extracción de embeddings como etapa intermedia de un pipeline de búsqueda visual: el codificador `tysirai/BiomedCLIP@v1` subyacente produce vectores reutilizables para similitud de imágenes, priorización de casos o agrupamiento de sellos de resonancia.
- Prototipado de aplicaciones de triaje académico: la API `model(images=...)` permite integrar la clasificación en notebooks y scripts de validación con muy poca infraestructura, sin necesidad de cargar pesos de forma persistente.
- Filtrado de datasets: aplicado como clasificador previo, permite marcar o descartar imágenes de resonancia con clase tumor detectada antes de procesos de anotación manual, reduciendo carga de revisión.
- Reproducción de experimentos de cross-validation: al ser el fold 2 de una serie de cinco folds, permite auditar la estabilidad del protocolo `brain/figshare-fold2@v1` y comparar la dispersión de métricas entre pliegues.
- Docencia y formación en aprendizaje por transferencia: caso realista de cómo una sonda ligera (regresión logística, `C=0.01`) sobre características congeladas resuelve una tarea médica sin GPU dedicada de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy | 0,898 (IC 95%: 0,873–0,922) | Fold 2 (evaluación) |
| Accuracy | 0,912 | Fold 2 (evaluación) |
| Macro F1 | 0,904 | Fold 2 (evaluación) |
| Balanced accuracy (selección de C) | 0,9336 | 10% de entrenamiento agrupado, 247 filas |

El intervalo de confianza se calcula remuestreando cortes (slices); el autor advierte de que un board que remuestree pacientes completos obtendría un intervalo más amplio. No hay otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, el codificador ViT-B/16 más PubMedBERT y la cabeza lineal son ligeros (escala de cientos de MB en FP16), pero la información no ofrece cifras medidas.
- GPU recomendadas: el autor reporta una NVIDIA L4 para el ajuste de la sonda; no se especifican requisitos para inferencia.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño del codificador sugiere que sí, pero no hay dato explícito.
- Opciones de despliegue: carga vía la librería TysirAI (`tysirai.load("hf://tysirai/BiomedCLIP-Figshare-fold2@v1")`), que requiere TysirAI >= 0.1.7 y descarga los pesos del codificador de Microsoft en la primera llamada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Condición de red en primer uso: la carga inicial necesita acceso a Hugging Face para descargar y verificar (SHA-256) los pesos del codificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare-fold2 | BiomedCLIP (ViT-B/16 + PubMedBERT) + cabeza lineal | No aplica (clasificación de imagen) | Clasificación de tumores cerebrales (3 clases) | MIT (pesos), Apache-2.0 (código) | Hugging Face, vía TysirAI |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | BiomedCLIP base (ViT-B/16 + PubMedBERT) | 256 tokens (texto) | Visión-lenguaje biomédico (embeddings, clasificación con sonda externa) | No disponible en la información | Hugging Face |
| tysirai/BiomedCLIP-Figshare (fold 1) | Misma arquitectura | No aplica | Misma tarea, entrenada sin fold 1 | MIT | Hugging Face |
| Otros folds tysirai/BiomedCLIP-Figshare-fold* | Misma arquitectura | No aplica | Misma tarea, folds 3, 4, 5 | MIT | Hugging Face |

La comparativa se limita a la familia BiomedCLIP/TysirAI porque la información no menciona modelos alternativos de la misma categoría (baseline médico de clasificación de tumores). Nota importante del autor: no se debe puntuar este fold 2 sobre otro fold, porque fue entrenado con ellos.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el propio autor indica "not for diagnosis". El ejemplo de la model card remarca que la salida no es un diagnóstico.
- Evaluación restringida: la sonda corresponde solo al fold 2; no debe puntuarse sobre los folds 1, 3, 4 o 5, que formaron parte del entrenamiento.
- Intervals de confianza optimistas: el IC del 95% remuestrea cortes, no pacientes; un protocolo que remuestree pacientes completos (board) dará un intervalo más amplio.
- Dependencia de pesos externos: el repositorio no contiene el codificador; la primera carga descarga pesos de `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` desde un commit fijado y comprueba SHA-256. Sin red o con cambios en ese repositorio, la carga falla.
- Licencia de datos de entrenamiento ambigua: se declara "unknown; CC-BY-4.0 (Figshare)" para los datos de entrenamiento, lo que puede complicar el uso comercial aunque los pesos y el código sean permisivos (MIT y Apache-2.0).
- Arquitectura mínima: es una regresión logística de tres clases sobre embeddings congelados; no hay mecanismos de incertidumbre calibrada, explicabilidad visual ni razonamiento clínico.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificación errónea silenciosa en clases desbalanceadas o imágenes fuera de distribución (por ejemplo, resonancias con artefactos o modalidades distintas a las de Figshare).
- Idiomas y contexto: no aplica a texto; las imágenes se procesan con la normalización del codificador y cualquier metadato textual no está soportado por esta sonda.
- Sesgos conocidos: no disponibles en la información proporcionada. Los datos provienen de un dataset Figshare único, de un solo centro o distribución, sin reporte de estratificación por sexo, edad o fabricante de equipo.
- Tamaño del repo declarado como 0,0 GB: no incluye pesos; cualquier uso en producción exige gestionar la descarga y verificación de dependencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold2
- Codificador original (Microsoft): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del codificador (commit fijado): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper BiomedCLIP (arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml
- Ejemplo de uso (imagen de meningioma): https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg
- Notas de los ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Dataset de la sonda (Figshare Brain Tumor Cls): https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
- Variante del fold 1: https://huggingface.co/tysirai/BiomedCLIP-Figshare
