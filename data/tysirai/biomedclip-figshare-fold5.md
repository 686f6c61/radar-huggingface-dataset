# tysirai/BiomedCLIP-Figshare-fold5

## Resumen

BiomedCLIP-Figshare-fold5 es un clasificador multimodal de imagenes medicas publicado por TysirAI el 27 de diciembre de 2026. No es un modelo entrenado desde cero: es un *rebuild* que combina el codificador BiomedCLIP original de Microsoft (ViT-Base, patch 16, 224 px, con texto PubMedBERT de 256 tokens) con una cabeza lineal de regresion logistica entrenada para clasificar tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario.

El modelo resuelve una tarea concreta de clasificacion multiclase sobre imagenes de resonancia magnetica del dataset Figshare Brain Tumor. El codificador se mantiene congelado y solo se ajusta la cabeza, por lo que el coste de entrenamiento es minimo y la reproducibilidad alta: el repositorio documenta el fichero de receta, los hiperparametros y la semilla empleada.

Su relevancia ahora es metodologica: es uno de los cinco pliegues de una validacion cruzada de probes sobre BiomedCLIP, con metricas publicadas en el pliegue de test (balanced accuracy 0,890, accuracy 0,904, macro F1 0,892). Ademas, el repositorio no almacena los pesos del codificador: la primera carga los descarga de Hugging Face con un commit fijado y verifica su SHA-256, lo que reduce el tamano del repo (0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base patch 16 a 224 px (codificador de imagen BiomedCLIP) + cabeza lineal de regresion logistica multiclase de 3 clases |
| Parametros totales | no disponible (se indica ViT-Base de BiomedCLIP; el detalle numerico no consta en la informacion) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija a 224x224; el componente de texto usa 256 tokens, aunque no se emplea en esta tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision; sin componente textual activo) |
| Licencia | MIT para los pesos; Apache-2.0 para el codigo; datos de entrenamiento con licencia desconocida y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (model.safetensors para el codificador descargado y head.safetensors para la cabeza) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de imagen de BiomedCLIP (ViT-Base patch 16, 224 px), preentrenado originalmente por Microsoft sobre PMC-15M (15 millones de pares imagen-texto cientifico-biomedicos, segun el paper arXiv:2303.00915). Este codificador se mantiene congelado y se utiliza como extractor de caracteristicas (enc:embeddings). Sobre esas caracteristicas se entrena una regresion logistica multiclase de scikit-learn con estandarizacion absorbida en la cabeza y regularizacion C = 0,01, valor elegido de una rejilla de 1e-05 a 10 mediante balanced accuracy sobre el 10% de las filas por grupos enteros (256 filas, balanced accuracy 0,9605 en esa seleccion).

El entrenamiento final usa 2.421 filas procedentes de los pliegues fold1, fold2, fold3 y fold4 del dataset tysirai/Figshare-Brain-Tumor-Cls@v1, con semilla 0 y max_iter 1000, ejecutado en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. El pliegue 5 se reserva como test y no participa en el ajuste. No hay RLHF, DPO ni ajuste fino del codificador; la innovacion tecnica se limita a la trazabilidad del pipeline: commit fijado para los pesos de origen, verificacion SHA-256 y tolerancias de fidelidad documentadas (atol 0,0001 para cls:probs, 0,001 para cls:logits, 0 para cls:label).

## Capacidades

- Clasificacion de imagenes medicas de resonancia magnetica cerebral en tres clases: meningioma, glioma y tumor pituitario.
- Extraccion de caracteristicas de imagen con el codificador congelado de BiomedCLIP (enc:embeddings).
- Salida de logits, probabilidades opcionales (cls:probs) y etiqueta discreta opcional (cls:label) por lote de imagenes.
- Procesamiento por lotes de imagenes (dimensiones B, C en la salida).
- Integracion con el framework TysirAI v0.1.7 o superior mediante carga hf://.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues evaluadas ni generacion de texto.

## Casos de uso

- Prototipado de clasificacion de tumores cerebrales en investigacion clinica: permite pasar lotes de imagenes de RM por el modelo y obtener probabilidades por clase para comparar contra anotaciones de referencia en estudios de validacion retrospectiva.
- Evaluacion comparativa de codificadores medicos: al ser un probe lineal sobre BiomedCLIP congelado, sirve como linea base reproducible frente a otros codificadores (por ejemplo, CLIP generico o modelos especificos de radiologia) bajo el mismo protocolo.
- Docencia y formacion en vision medica: el ejemplo publico con la imagen brain/meningioma.jpg permite mostrar como funciona un pipeline de clasificacion multimodal sin necesidad de infraestructura pesada.
- Validacion de pipelines de datos medicos: los pliegues del dataset Figshare y la receta documentada sirven para comprobar que un pipeline de preprocesado, extraccion de caracteristicas y entrenamiento produce resultados coherentes con las metricas publicadas.
- Investigacion sobre sesgo y robustez en imagen medica: el modelo permite medir diferencias de rendimiento entre subgrupos y entre pacientes o cortes distintos, dado que el intervalo de confianza se calcula remuestreando cortes.
- Integracion como componente en herramientas internas de anotacion asistida: la salida cls:label y cls:probs puede alimentar una interfaz de revision para priorizar casos, siempre con supervision profesional y sin uso diagnostico.

## Benchmarks y rendimiento

Resultados publicados por el autor en el pliegue de test (fold 5, protocolo brain/figshare-fold5@v1):

| Metrica | Valor | Intervalo 95% |
|---|---|---|
| Balanced accuracy | 0,890 | 0,865 a 0,915 |
| Accuracy | 0,904 | no disponible |
| Macro F1 | 0,892 | no disponible |

Nota del autor: el intervalo se obtiene remuestreando cortes; un tablero que remuestree pacientes completos obtendra un intervalo mas ancho. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de ViT-Base a 224 px en precision completa, el uso esperado es de unos pocos GB, pero el dato concreto no consta en la informacion.
- GPU recomendadas: no disponibles; el entrenamiento del probe se realizo en una NVIDIA L4.
- Encaje en GPU de consumo: no confirmado en la documentacion; por el tamano del codificador ViT-Base es plausible que quepa en tarjetas de consumo, pero no se ha verificado.
- Opciones de despliegue: carga mediante el framework TysirAI v0.1.7+ (tysirai.load("hf://tysirai/BiomedCLIP-Figshare-fold5@v1")). No se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito de red: la primera carga descarga el codificador desde el repositorio de Microsoft en Hugging Face con un commit fijado y verifica el SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Figshare brain | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-Figshare-fold5 | ViT-Base + cabeza lineal; cifra exacta no disponible | Imagen 224x224 | Balanced accuracy 0,890 (fold 5) | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face |
| tysirai/BiomedCLIP-Figshare | ViT-Base + cabeza lineal; cifra exacta no disponible | Imagen 224x224 | Entrenado sobre los pliegues 2 a 5; metrica concreta no disponible | no disponible | Hugging Face |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | ViT-Base + PubMedBERT; cifra exacta no disponible | Imagen 224x224 y texto de 256 tokens | Modelo base sin cabeza de tarea | no disponible | Hugging Face |
| Otros codificadores medicos (p. ej. CLIP generico) | no disponible | no disponible | No comparado en la informacion | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigacion; el propio autor indica que no es un modelo para diagnostico.
- Debe evaluarse solo en el pliegue 5. Si se le pasa una imagen de los pliegues 1 a 4, la metrica estara sesgada porque el modelo fue entrenado con ellas.
- El intervalo de confianza de 0,865 a 0,915 se calcula remuestreando cortes, no pacientes; en una validacion por pacientes el intervalo real sera mas ancho.
- Riesgo de alucinacion relevante en contexto clinico: falsos positivos y negativos entre meningioma, glioma y tumor pituitario pueden tener consecuencias graves.
- Los datos de entrenamiento tienen licencia desconocida para la parte de entrenamiento del probe; la parte de Figshare es CC-BY-4.0. Conviene revisar la compatibilidad antes de uso comercial.
- Los codigos del ajuste no registraron un commit que contenga el codigo exacto de la ejecucion; la reproducibilidad depende de la receta documentada y de los pesos fijados.
- El repositorio no almacena los pesos del codificador: se necesita acceso a Hugging Face y verificacion de red en la primera carga.
- No hay evaluacion multilingue ni soporte de texto en esta tarea concreta.
- No se documentan cuantizaciones ni despliegue fuera del framework TysirAI, lo que limita la portabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-Figshare-fold5
- Codificador de origen: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos de origen (commit fijado): https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Paper: Zhang et al., BiomedCLIP: a multimodal biomedical foundation model pretrained from fifteen million scientific image-text pairs, arXiv:2303.00915 (https://arxiv.org/abs/2303.00915)
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/biomedclip-figshare-v1.yaml
- Ejemplo de entrada y licencia: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls@v1 (Hugging Face)
