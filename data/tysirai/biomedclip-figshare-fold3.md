# tysirai/BiomedCLIP-Figshare-fold3

## Resumen

BiomedCLIP-Figshare-fold3 es un modelo de clasificación de imágenes médicas en tres clases (meningioma, glioma y tumor hipofisario) publicado por TysirAI. No es un modelo preentrenado desde cero: se trata de una sonda lineal (regresión logística multiclase) ajustada sobre las representaciones congeladas del encoder de imagen de BiomedCLIP, el modelo multimodal biomédico de Microsoft entrenado con 15 millones de pares imagen-texto de PMC-15M.

El repositorio pertenece a una validación cruzada de cinco particiones sobre el conjunto de datos Figshare Brain Tumor; esta versión corresponde a la partición (fold) 3, entrenada con los folds 1, 2, 4 y 5 y evaluada exclusivamente sobre el fold 3. El interés práctico radica en que demuestra un flujo de trabajo reproducible de ajuste de sondas lineales sobre encoders biomédicos congelados, con métricas de equilibrio de clases (balanced accuracy 0,924) y un protocolo de selección de hiperparámetros documentado.

El modelo se distribuye como un paquete de TysirAI (kind: rebuild): no contiene los pesos del encoder, que se descargan en la primera carga desde el repositorio de Microsoft con verificación SHA-256, sino únicamente la cabeza lineal en formato safetensors. Está etiquetado como uso exclusivo en investigación y no apto para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen ViT-B/16 (BiomedCLIP, congelado) + cabeza lineal de regresión logística multiclase (scikit-learn) con estandarización integrada |
| Parametros totales | No disponible (los pesos del encoder no se alojan en el repositorio; la cabeza lineal es una regresión logística sobre las características de `enc:embeddings`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes; el encoder original de BiomedCLIP usa texto de 256 tokens y entradas de imagen de 224x224 píxeles) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos del modelo); Apache-2.0 (código); datos de entrenamiento: desconocida y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`model.safetensors` para el encoder reconstruido y `head.safetensors` para la cabeza lineal) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de imagen ViT-B/16 de BiomedCLIP que se mantiene congelado y una cabeza de clasificación lineal. Las características utilizadas son la salida `enc:embeddings` del encoder. La cabeza es una regresión logística de scikit-learn sobre características estandarizadas (la estandarización se integra dentro de la cabeza), con regularización C = 0,01 seleccionada entre el conjunto {1e-5, 1e-4, 1e-3, 0,01, 0,1, 1, 10} mediante balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (249 filas, balanced accuracy 0,9375, semilla 0). El ajuste final se realizó sobre las 2.492 filas de los folds 1, 2, 4 y 5, con `max_iter` = 1000.

El encoder base, BiomedCLIP-PubMedBERT_256-vit_base_patch16_224, fue preentrenado por Microsoft con 15 millones de pares imagen-texto biomédicos de PMC-15M (Zhang et al., arXiv:2303.00915). Los datos de ajuste de la sonda provienen de `tysirai/Figshare-Brain-Tumor-Cls@v1`, un conjunto de imágenes de resonancia magnética cerebral etiquetadas en tres clases. El entrenamiento se ejecutó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16, mediante la receta `probe/1` (archivo `biomedclip-figshare-v1.yaml`). La model card advierte de que el ajuste no registró un commit que contenga su código.

## Capacidades

- Clasificación de imágenes de resonancia magnética cerebral en tres clases: meningioma, glioma y tumor hipofisario.
- Salida de logits (`cls:logits`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional), con formas `Tensor(B, C)` y `Tensor(B)` respectivamente.
- Procesamiento por lotes de imágenes RGB (`images` de tipo `image`, forma (B, 3, H, W)).
- Extracción de características de imagen mediante el encoder BiomedCLIP congelado (salida `enc:embeddings`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No soporta visión generalista más allá de la clasificación para la que fue ajustado.

## Casos de uso

- Investigación en clasificación de tumores cerebrales: uso como línea base reproducible en experimentos de validación cruzada sobre el conjunto Figshare, comparando sondas lineales sobre encoders biomédicos congelados.
- Evaluación de encoders biomédicos: medir la calidad de las representaciones de BiomedCLIP en una tarea de clasificación concreta sin necesidad de reentrenar el encoder.
- Aprendizaje por transferencia con recursos limitados: al mantener congelado el encoder, el ajuste de la cabeza lineal se realiza en una GPU NVIDIA L4 en minutos, lo que permite iterar sobre hiperparámetros y combinaciones de folds.
- Docencia y reproducción de pipelines: el paquete TysirAI incluye la receta completa y la interfaz de entrada/salida, útil para ilustrar protocolos de validación cruzada agrupada por paciente y selección de hiperparámetros por balanced accuracy.
- Prototipado de sistemas de triaje asistido en entorno de laboratorio: como componente de un flujo de investigación para priorizar estudios en conjuntos de datos anonimizados, siempre sin valor clínico.
- Integración en pipelines de investigación con PyTorch: la API `tysirai.load` devuelve un modelo invocable que expone logits y probabilidades, adecuado para generar predicciones sobre lotes de imágenes en scripts de análisis.
- Validación de metodologías de evaluación: el intervalo de confianza reportado (0,901 a 0,945) resampling por cortes frente a un intervalo más ancho si se remuestrea por paciente sirve para estudiar el efecto de la unidad de remuestreo en la estimación de incertidumbre.

## Benchmarks y rendimiento

Métricas publicadas en la model card para el fold 3 (protocolo `brain/figshare-fold3@v1`, evaluado sobre el fold no visto durante el entrenamiento):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,924 (intervalo del 95 %: 0,901 a 0,945, remuestreando cortes) |
| Accuracy | 0,923 |
| Macro F1 | 0,919 |
| Balanced accuracy en validación interna (10 % de entrenamiento, 249 filas) | 0,9375 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card no proporciona comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El encoder ViT-B/16 de BiomedCLIP ronda los 86 millones de parámetros en la torre de imagen, por lo que la inferencia en precisión completa (fp32) ocupa del orden de 350 MB de pesos más activaciones; la cabeza lineal es despreciable.
- GPU recomendadas: el ajuste documentado se realizó en una NVIDIA L4. Cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores; no se han publicado mediciones específicas.
- Opciones de despliegue: paquete TysirAI v0.1.7 o superior mediante `tysirai.load("hf://tysirai/BiomedCLIP-Figshare-fold3@v1")`. No se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.
- La primera carga requiere acceso a red para descargar los pesos de BiomedCLIP desde el repositorio de Microsoft y verificar su SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare-fold3 | Encoder ViT-B/16 congelado + cabeza lineal | Imagen 224x224 (encoder) | Balanced accuracy 0,924 en fold 3 | MIT (pesos), Apache-2.0 (código) | Hugging Face, paquete TysirAI |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | ViT-B/16 + PubMedBERT (dos torres) | Imagen 224x224, texto 256 tokens | No disponible en esta ficha | Licencia del repositorio original (no detallada aquí) | Hugging Face |
| tysirai/BiomedCLIP-Figshare (fold 1) | Misma arquitectura, ajuste distinto | Imagen 224x224 | No disponible en esta ficha | MIT (pesos) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso exclusivo en investigación: la model card indica explícitamente que no debe emplearse para diagnóstico clínico.
- Sesgos conocidos: no se documentan, pero el conjunto Figshare Brain Tumor tiene una distribución de clases y procedencia concreta que puede no reflejar poblaciones o equipos de imagen distintos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la clasificación; las métricas reportadas no incluyen análisis por subgrupo ni por paciente.
- Particularidad de la validación cruzada: este modelo fue entrenado con los folds 1, 2, 4 y 5, por lo que no debe evaluarse sobre esos folds; solo es válido el fold 3. La variante `tysirai/BiomedCLIP-Figshare` corresponde al fold 1 y no debe puntuarse en otro fold.
- Intervalo de confianza: el intervalo del 95 % (0,901 a 0,945) se calculó remuestreando cortes, no pacientes; un remuestreo por paciente produciría un intervalo más ancho, por lo que la incertidumbre real es mayor de lo que sugiere el dato publicado.
- Limitaciones de idioma: no aplica directamente, pero el modelo no procesa texto.
- Restricciones de licencia: los pesos son MIT y el código Apache-2.0, pero la licencia de los datos de entrenamiento se declara como desconocida y CC-BY-4.0 (Figshare), lo que puede condicionar el uso comercial del modelo derivado.
- Reproducibilidad: el ajuste no registró un commit que contenga su código, lo que limita la reproducción exacta del entrenamiento.
- Dependencia externa: el repositorio no contiene los pesos del encoder; la carga depende de la disponibilidad del repositorio de Microsoft y de la verificación SHA-256 en el primer uso.
- Requisito de versión: se necesita TysirAI v0.1.7 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold3
- Repositorio del encoder original (Microsoft BiomedCLIP): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del encoder: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper (BiomedCLIP, arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml
- Ejemplos de uso y muestras: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
- Variante fold 1: https://huggingface.co/tysirai/BiomedCLIP-Figshare
