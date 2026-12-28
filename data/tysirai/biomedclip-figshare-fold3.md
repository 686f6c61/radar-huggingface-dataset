# tysirai/BiomedCLIP-Figshare-fold3

## Resumen

BiomedCLIP-Figshare-fold3 es un modelo de clasificación multiclase de imágenes médicas cerebrales publicado por el usuario tysirai bajo el ecosistema TysirAI. Se trata de un "rebuild" o reconstrucción: el encoder multimodal BiomedCLIP original de Microsoft (Vit-B/16 + PubMedBERT, entrenado con PMC-15M) permanece congelado y sobre él se ha ajustado una cabeza lineal de regresión logística para clasificar tres tipos de tumor cerebral (meningioma, glioma y tumor pituitario) sobre un conjunto derivado de Figshare.

El modelo forma parte de una validación cruzada de cinco folds y esta versión concreta corresponde al fold 3, entrenada con los splits fold1, fold2, fold4 y fold5. La relevancia del artefacto reside en que demuestra cómo adaptar un encoder imagen-texto biomédico preentrenado a una tarea diagnóstica concreta con una sonda lineal de coste mínimo y, sobre todo, proporciona métricas reproducibles sobre un fold no visto: balanced accuracy 0,924, accuracy 0,923 y macro F1 0,919.

Conviene subrayar que no es un modelo listo para producción clínica: la card lo declara explícitamente de uso en investigación y no apto para diagnóstico. Sus pesos de encoder no se distribuyen en el repositorio sino que se descargan desde Microsoft BiomedCLIP al primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiomedCLIP (encoder visual ViT-B/16 224px + encoder textual PubMedBERT) congelado, más cabeza de regresión logística lineal sobre características estandarizadas |
| Parametros totales | no disponible (el encoder es BiomedCLIP-PubMedBERT_256-vit_base_patch16_224; la cabeza es un modelo de scikit-learn) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; PubMedBERT admite secuencias textuales en el encoder) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos publicados; Apache-2.0 para el código; datos de entrenamiento: desconocido y CC-BY-4.0 (Figshare) |
| Formato de pesos | `safetensors` (encoder descargado como `model.safetensors`, cabeza como `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de BiomedCLIP descrito en Zhang et al. (arXiv:2303.00915): un encoder visual ViT-B/16 con parches de 16x16 a 224x224 y un encoder textual PubMedBERT-256, preentrenados de forma contrastiva sobre 15 millones de pares imagen-texto de PMC-15M. En esta versión, el encoder queda congelado y se extrae la representación visual de cada imagen; sobre esas características se ajusta una regresión logística de scikit-learn, con estandarización plegada dentro de la cabeza y regularización C = 0,01, seleccionada por balanced accuracy sobre 249 filas (10 % de los pacientes de los folds 1, 2, 4 y 5, semilla 0) y finalmente entrenada sobre 2.492 filas de esos cuatro folds.

Los datos de entrenamiento de la tarea provienen de `tysirai/Figshare-Brain-Tumor-Cls@v1` (cinco particiones de train listadas en la card). El protocolo de evaluación se identifica como `brain/figshare-fold3@v1`. No se reportan datos sobre RLHF/DPO ni sobre el uso de decodificación especulativa; el ajuste es puramente supervisado mediante clasificación logística.

## Capacidades

- Clasificación multiclase de imágenes de resonancia cerebral en tres clases: meningioma, glioma y tumor pituitario.
- Salida opcional de probabilidades por clase (`cls:probs`) y de la etiqueta predicha (`cls:label`) además de los logits.
- Interfaz específica del paquete TysirAI (`tysirai.load("hf://tysirai/BiomedCLIP-Figshare-fold3@v1")`), con entradas `images` de tipo imagen.
- Fidelidad reproducida frente al pipeline original: tolerancias atol/rtol de 1e-4 para probs, 1e-3 para logits y 0 para label.
- Validación de integridad de los pesos descargados: comprobación SHA-256 del encoder en el primer uso.
- No incluye capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificación de tumores cerebrales en cohortes de investigación: aplicar la cabeza sobre las características del encoder a un conjunto de resonancias y obtener probabilidades por clase para análisis estadísticos.
- Reproducción de resultados académicos: al estar fijado el protocolo y el fold, sirve para verificar métricas publicadas (balanced accuracy 0,924 sobre fold 3) en un entorno de laboratorio.
- Benchmark de representaciones visuales biomédicas: comparar el rendimiento de distintas estrategias de sonda lineal sobre BiomedCLIP con una cabeza de referencia reproducible.
- Control de calidad de conjuntos de datos de imagen médica: usar la probabilidad predicha como indicador de etiquetado erróneo en el conjunto Figshare, revisando los casos con baja confianza.
- Investigación en privacidad y despliegue: al descargar el encoder de Microsoft al primer uso y mantener la cabeza en un archivo separado, permite estudiar flujos de despliegue con artefactos verificables.
- Formación de estudiantes y prototipos: el intervalo de ROC y las métricas del protocolo permiten servir de ejemplo de una cadena completa (preentrenado congelado + sonda lineal) para tareas diagnósticas.
- Análisis de sesgo del encoder: comparar métricas de balanced accuracy y macro F1 entre clases para detectar desequilibrios de rendimiento en el encoder biomédico subyacente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,924 (IC 95 %: 0,901-0,945; remuestreando cortes) |
| Accuracy | 0,923 |
| Macro F1 | 0,919 |

Nota: los intervalos son más estrechos de lo que sería una resample por paciente (board); la card advierte que el intervalo de un protocolo por pacientes sería más ancho. La comparación con otros modelos no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El encoder ViT-B/16 (86 M de parámetros visuales) y PubMedBERT-256 (≈110 M) son ligeros; la inferencia de imágenes con ViT-B/16 suele ocupar entre 2 y 6 GB en FP32 según batch, pero los datos exactos del autor no constan.
- GPU recomendadas: cualquier GPU con >= 6 GB permitiría ejecutar el encoder; RTX 3090/4090, A100, H100 son cómodas para lotes mayores. La cabeza de regresión logística corre en CPU.
- Cabe en GPU de consumo: sí, una RTX 3060 o similar sería suficiente para el encoder ViT-B/16, aunque esta afirmación no está verificada por el autor.
- Opciones de despliegue: el paquete TysirAI v0.1.7+ es la vía declarada; no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM/TGI/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare-fold3 | Sonda lineal sobre BiomedCLIP | No aplica | Balanced acc. 0,924 sobre fold 3 | MIT (pesos), Apache-2.0 (código) | Hugging Face, a través de TysirAI |
| BiomedCLIP (Microsoft, modelo base) | Modelo imagen-texto cero-shot | No aplica | no disponible en esta tarea | MIT (según la card) | Hugging Face |
| tysirai/BiomedCLIP-Figshare (fold 1) | Sonda lineal sobre BiomedCLIP | No aplica | no disponible | MIT | Hugging Face |
| Modelos supervisados de clasificación tumoral (p. ej. CNN médicos) | No disponible | No aplica | no disponible | Variable | Variable |

Las comparativas con modelos suficientemente cercanos no están disponibles en la información proporcionada más allá de la familia BiomedCLIP/Fold.

## Limitaciones y advertencias

- No apto para diagnóstico: la card indica explícitamente "Research use only; not for diagnosis".
- Solo debe evaluarse sobre su fold de test (fold 3). Fue entrenado con fold1, fold2, fold4 y fold5; puntuarlo en otro fold induce fuga de datos.
- La cabeza se ajustó con 249 filas para selección de hiperparámetros y 2.492 filas para entrenamiento final; el tamaño de muestra es reducido y el intervalo de confianza por paciente sería más ancho que el reportado por corte.
- Dependencia externa en tiempo de carga: los pesos del encoder se descargan de `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`; sin acceso a internet no se carga.
- Requiere TysirAI v0.1.7 o superior; el repositorio no incluye los pesos del encoder (tamaño total 0,0 GB).
- Riesgo de sesgo heredado del encoder BiomedCLIP preentrenado sobre PMC-15M y del conjunto Figshare; no se documentan análisis de sesgo.
- Las etiquetas se limitan a tres clases; imágenes con otras patologías se forzarán a una de ellas.
- Licencia de datos de entrenamiento no clara: "unknown; CC-BY-4.0 (Figshare)" en la card.
- No hay información sobre cuantización, latencia ni despliegue fuera de TysirAI.

## Enlaces

- [Hugging Face: tysirai/BiomedCLIP-Figshare-fold3](https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold3)
- [Artículo BiomedCLIP (arXiv:2303.00915)](https://arxiv.org/abs/2303.00915)
- [Modelo base Microsoft BiomedCLIP-PubMedBERT_256-vit_base_patch16_224](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224)
- [Pesos originales del encoder](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin)
- Conjunto de datos PMC-15M (referenciado en la card; sin URL directa disponible en la información proporcionada)
- Conjunto tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado; sin URL directa disponible)
