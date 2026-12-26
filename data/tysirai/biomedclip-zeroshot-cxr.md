# tysirai/BiomedCLIP-ZeroShot-CXR

## Resumen

BiomedCLIP-ZeroShot-CXR es una reconstrucción del modelo BiomedCLIP de Microsoft orientada a clasificación médica multimodal sin entrenamiento específico (zero-shot) sobre hallazgos de radiografías de tórax, publicado por el usuario tysirai en Hugging Face. El modelo original, descrito en el paper de Zhang et al. (arXiv:2303.00915), se preentrenó con quince millones de pares imagen-texto científicos de PMC-15M y combina un codificador visual ViT-B/16 a 224 píxeles con PubMedBERT.

El paquete que aquí se presenta no contiene el codificador de texto completo: conserva el codificador de imagen de BiomedCLIP y los embeddings de pares de prompts calculados con open_clip 2.23.0. Cada hallazgo se puntúa con dos prompts ("this is a photo of <finding>" y "this is a photo of no <finding>") y se aplica softmax sobre el par, siguiendo la metodología de CheXzero (Tiu et al., 2022). El repositorio ocupa aproximadamente 0,3 GB y expone una interfaz TysirAI con entradas de imagen y salidas de probabilidades y logits multiclase.

Es relevante porque permite lanzar clasificación multisalida sobre radiografías de tórax sin reentrenamiento, partiendo de pesos derivados de un modelo biomédico de código abierto con licencia MIT en los pesos y Apache-2.0 en el código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual ViT-B/16 (224x224) de BiomedCLIP; sin codificador de texto en el paquete |
| Parametros totales | no disponible (recuento de parametros sin verificar; tamano de repo 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los prompts usados estan en ingles) |
| Licencia | MIT en pesos; Apache-2.0 en codigo; datos de entrenamiento desconocidos |
| Formato de pesos | model.safetensors y head.safetensors (el primero se descarga de Hugging Face en el primer load) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el codificador de imagen ViT-B/16 de BiomedCLIP, preentrenado con alineamiento contrastivo imagen-texto sobre PMC-15M (figuras y pies de figura de artículos de PubMed Central). El modelo original emplea PubMedBERT como codificador de texto, pero este paquete prescinde de él: guarda los embeddings de los pares de prompts precalculados con open_clip 2.23.0. La inferencia produce, para cada hallazgo, la probabilidad derivada del softmax entre el prompt positivo y el negativo, replicando el esquema de CheXzero para etiquetado multisalida.

No se especifican en la documentación disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino con RLHF o DPO; se trata de un modelo derivado (rebuild) de los pesos originales, no de un entrenamiento nuevo. La versión v3 elimina la copia redundante de los pesos originales: en el primer load se descarga el fichero original desde Hugging Face y se construye el mismo model.safetensors (mismo SHA-256), mientras que head.safetensors almacena los tensores no presentes en el fichero original. Requiere una versión de TysirAI posterior a v0.1.6.

## Capacidades

- Clasificación multisalida de hallazgos en radiografías de tórax en modo zero-shot, sin entrenamiento específico sobre NIH ChestX-ray14.
- Inferencia sobre imágenes (salida de probabilidades y logits por hallazgo, tensores de forma B x K).
- Puntuación mediante pares de prompts positivos/negativos en inglés.
- No incluye codificador de texto, por lo que no permite codificar texto nuevo en tiempo de inferencia con este paquete.
- No dispone de soporte documentado de tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de visión más allá de clasificación de imagen médica.
- Compatible con la interfaz de la librería tysiryai (carga mediante hf:// y llamada directa sobre imágenes).

## Casos de uso

- Investigación en biomedicina: evaluación zero-shot de hallazgos torácicos sobre conjuntos como NIH ChestX-ray14 sin ajuste fino, replicando el protocolo CheXzero.
- Tamizaje exploratorio en repositorios de radiografías: filtrar estudios con probabilidad alta de un hallazgo concreto para revisión prioritaria por radiólogos.
- Comparación de baselines: usar el paquete como referencia de clasificación derivada de BiomedCLIP en estudios comparativos frente a clasificadores supervisados.
- Prototipado de pipelines de clasificación médica: validar rápidamente la cadena de carga, preprocesado y puntuación antes de integrar un clasificador entrenado ad hoc.
- Anotación asistida de datasets: generar etiquetas preliminares multisalida sobre imágenes de tórax para reducir el coste de anotación manual, revisables posteriormente.
- Docencia y formación técnica: demostrar en entornos educativos el funcionamiento de alineamiento imagen-texto y zero-shot classification sobre datos biomédicos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente un conjunto de fidelidad (`fidelity`) con tolerancias numéricas respecto al modelo de referencia:

| Salida | atol | rtol |
|---|---|---|
| multilabel:probs | 1e-05 | 0 |
| multilabel:logits | 0.0001 | 0 |

No se reportan métricas AUC, F1 ni comparaciones con modelos supervisados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es de 0,3 GB, pero el recuento de parámetros no está verificado y no se debe inferir el consumo a partir de él.
- GPUs recomendadas: no disponible en la documentación. Por el tamaño del paquete, cabría esperar ejecución en GPUs de consumo actuales, aunque este extremo no está confirmado.
- Ejecución en GPU de consumo: no confirmada.
- Opciones de despliegue: la vía documentada es la librería TysirAI (versión posterior a v0.1.6 para v3; v2 para versiones anteriores). No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni OpenVINO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-CXR v3 | ViT-B/16 derivado de BiomedCLIP | no disponible | no aplica | no disponible | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (619 descargas) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | ViT-B/16 + PubMedBERT | no disponible en la documentación | no aplica (codificador de texto incluido) | definido por paper original | MIT | Hugging Face |
| CheXzero (Tiu et al., 2022) | Clasificador zero-shot derivado de CLIP | no disponible | no aplica | definido por su paper | no disponible | Varios repositorios |

BiomedCLIP original es el modelo base; este paquete lo simplifica eliminando el codificador de texto y precalculando los embeddings de los pares de prompts, lo que reduce la dependencia de la librería open_clip en tiempo de inferencia. CheXzero es la referencia metodológica del esquema de puntuación.

## Limitaciones y advertencias

- No contiene codificador de texto: no se pueden codificar nuevos prompts en tiempo de inferencia; los pares usados son los almacenados en el paquete.
- El conjunto de hallazgos posibles y los pares de prompts concretos no están detallados en la documentación; la dimensión K de la salida no se especifica explícitamente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la puntuación de hallazgos radiológicos; el modelo no está validado clínicamente.
- Los prompts están en inglés; no se documenta soporte multilingüe.
- Incertidumbre sobre los datos de entrenamiento: se desconoce si NIH ChestX-ray14 forma parte de PMC-15M, lo que afecta a las garantías de zero-shot estricto.
- El modelo es una reconstrucción de terceros (tysirai) y no un modelo oficial de Microsoft; la fidelidad frente al original está limitada por las tolerancias del conjunto de fidelidad.
- Requiere una versión de TysirAI posterior a v0.1.6 para cargar v3, y el primer load descarga el fichero de pesos original desde Hugging Face.
- Licencia de datos de entrenamiento desconocida: cualquier uso comercial sobre imágenes médicas reales debe revisar las implicaciones de privacidad y cumplimiento normativo (por ejemplo, RGPD y normativa sanitaria), aunque los pesos sean MIT.
- No debe usarse como herramienta diagnóstica sin validación clínica y supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-CXR
- Modelo original BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper: Zhang et al., BiomedCLIP: a multimodal biomedical foundation model pretrained from fifteen million scientific image-text pairs, arXiv:2303.00915 (https://arxiv.org/abs/2303.00915)
- Dataset PMC-15M (referenciado): https://huggingface.co/datasets/PMC-15M
