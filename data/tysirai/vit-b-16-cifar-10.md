# tysirai/ViT-B-16-CIFAR-10

## Resumen

ViT-B-16-CIFAR-10 es un clasificador de imágenes publicado en Hugging Face bajo el identificador `tysirai/ViT-B-16-CIFAR-10`, obra de TysirAI a partir de pesos entrenados por Eduardo Dadalto (edadaltocg). Se trata del Vision Transformer ViT-B/16 de la librería timm, preentrenado en ImageNet-21k y ImageNet-1k y ajustado posteriormente en CIFAR-10, con lo que se obtiene un modelo de 10 clases para imágenes de pequeño tamaño.

El modelo se distribuye como un checkpoint "hosted" (no cede los pesos en su repositorio: la gráfica de ejecución descarga `pytorch_model.bin` del repositorio `edadaltocg/vit_base_patch16_224_in21k_ft_cifar10` en un commit fijado y verifica su SHA-256). El tamaño del repositorio de Hugging Face es de 0,0 GB precisamente por esa razón.

Su interés es doble: por un lado sirve como ejemplo reproducible de un modelo de visión transformer entrenado con 86 millones de parámetros; por otro, la model card advierte de que el accuracy publicado de 0,9896 sobre el test set de CIFAR-10 está sesgado al alza porque el checkpoint se seleccionó con ese mismo conjunto. Además, su interfaz se invoca a través de la librería propia `tysirai`, no mediante la API estándar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16x16, imagen 224x224) |
| Parametros totales | 86 millones (valor habitual de ViT-B/16; la model card no lo explicita) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (clasificación de imágenes, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin texto) |
| Licencia | MIT (pesos); Apache-2.0 (código); datos de entrenamiento: no declarada |
| Formato de pesos | PyTorch (`pytorch_model.bin`) en repositorio externo; safetensors como tag del repo |
| Tarea (pipeline) | image-classification |
| Clases de salida | 10 (CIFAR-10) |
| Librería de carga | `tysirai` |
| Tamaño del repositorio | 0,0 GB (pesos externos) |
| Fecha de creación / actualización | 2026-12-26 / 2026-12-26 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Vision Transformer del artículo "An Image is Worth 16x16 Words" (Dosovitskiy et al., ICLR 2021). La imagen de entrada se divide en parches de 16x16 píxeles, cada parche se proyecta linealmente y se procesa por un encoder de tipo transformer con 12 capas y dimensión oculta 768, con token de clase y sin cabeza de texto. La entrada se redimensiona con interpolación bicúbica a 248 píxeles, se recorta centralmente a 224x224 y se normaliza, siguiendo la configuración del repositorio original.

El entrenamiento procede en dos etapas: preentrenamiento con timm sobre ImageNet-21k y después ImageNet-1k, y ajuste final sobre CIFAR-10 (protocolo `cls/cifar-10@v1`, 10.000 imágenes de test). No consta el número de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable en un modelo puramente discriminativo. La innovación destacable es la fidelidad numérica de la reedición: la model card declara que, sobre 8 imágenes sintéticas de 32x32, los logits coinciden exactamente (diferencia 0,0e+00) con la red construida a partir del código original.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Devuelve, por lote de imágenes (`B`), `cls:logits` (tensor `B x C`), `cls:probs` (opcional) y `cls:label` (índice entero `int64`, opcional).
- Funciona sobre lotes (`images` es un input de tipo imagen que acepta un batch `B`).
- No dispone de capacidad de generación de texto, razonamiento, tool calling ni modo de pensamiento.
- No dispone de soporte de agentes ni de capacidades multilingües: es un modelo estrictamente de visión y monoclase fija.
- No contempla visión en el sentido de descripción de escenas o VQA; solo etiquetado de una imagen por clase.

## Casos de uso

- Clasificación rápida de imágenes de baja resolución en prototipos: el modelo acepta imágenes de 32x32 y las exporta a 10 etiquetas fijas, utilizable como línea base en experimentos de clasificación antes de pasar a un modelo mayor.
- Validación de pipelines de inferencia de visión: la model card certifica fidelidad `atol=0.001` frente al modelo original, lo que permite usar esta réplica como referencia para comprobar que un despliegue de ViT reproduce el comportamiento del checkpoint de `edadaltocg`.
- Aplicación docente sobre Vision Transformer: el modelo es un ejemplo reproducible de ViT-B/16 entrenado con timm y pesos de acceso abierto, apropiado para entender particionado de parches, clasificación con token de clase y ajuste fino.
- Benchmark de clasificación de imágenes pequeñas: al estar entrenado sobre CIFAR-10, se puede utilizar como modelo de referencia para comparar modelos más ligeros o cuantizados sobre ese mismo conjunto.
- Integración en demos interactivas mediante `tysirai.load("hf://tysirai/ViT-B-16-CIFAR-10@v1")`: la API por slots (`images` de entrada, `cls:logits` y `cls:probs` de salida) facilita conectar el modelo a una interfaz web o a un notebook de prueba.
- Filtrado de imágenes en conjuntos de datos: para subconjuntos que contengan imágenes de las 10 clases de CIFAR-10, el modelo sirve para etiquetar o limpiar lotes y verificar que el contenido corresponde a la clase esperada.

## Benchmarks y rendimiento

Solo se reporta el accuracy del checkpoint original sobre el test set de CIFAR-10 (protocolo `cls/cifar-10@v1`, 10.000 imágenes):

| Conjunto | Metrica | Valor |
|---|---|---|
| CIFAR-10 test (10.000 imagenes) | accuracy | 0,9896 (valor de la model card original, optimista; ver limitaciones) |
| Fidelidad de la replica sobre 8 imagenes sinteticas 32x32 | diferencia maxima de logits | 0,0e+00 |
| Tolerancia de fidelidad declarada | atol / rtol | 0,001 / 0 |

No se han publicado más resultados de benchmarks (MMLU, HumanEval, GSM8K y similares no son aplicables a un modelo de imagen; no hay datos de otras métricas de visión) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se ha publicado; por tamaño de ViT-B/16 (86 M de parámetros en fp32) el modelo ocupa alrededor de 0,35 GB en pesos, más memoria de activaciones que depende del tamaño del lote y de si se aplica AMP o cuantización.
- GPU recomendadas: no hay indicación específica del autor. Por el tamaño del modelo, cabe en cualquier GPU de consumo actual con al menos 4 GB de VRAM para inferencia en lotes pequeños; en GPU de datacenter (A100, H100) el rendimiento estará limitado por el tamaño de entrada 224x224 más que por el número de parámetros.
- Cabe en GPU de consumo: sí, en GPUs tipo RTX 3060 o superiores con al menos 4 GB, siempre que la librería `tysirai` pueda cargar el checkpoint.
- Opciones de despliegue: la única vía documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-B-16-CIFAR-10@v1")`); no hay instrucciones para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador de imagen de este tipo. Requiere la librería `tysirai` en versión posterior a v0.1.6 (instalar la rama main hasta el próximo release) para disponer del nodo `cls.HubTimmClassifier@1`.
- Latencia y throughput: no disponible. La model card no publica measuraciones y los resultados dependen del hardware, del tamaño del lote y de las condiciones de carga del checkpoint externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-B-16-CIFAR-10 | 86 M (aprox.) | Imagen 224x224 (ViT-B/16) | 0,9896 (según autor, optimista) | MIT (pesos), Apache-2.0 (código) | HF, vía librería `tysirai`; pesos en repo externo |
| edadaltocg/vit_base_patch16_224_in21k_ft_cifar10 | 86 M (aprox.) | Imagen 224x224 | 0,9896 (model card original) | MIT | HF, pesos `pytorch_model.bin` accesibles |
| ViT-B/16 (timm, `vit_base_patch16_224`) | 86 M (aprox.) | Imagen 224x224 | no disponible sin ajuste en CIFAR-10 | Apache-2.0 (código), pesos con licencia propia de timm | timm / Hugging Face |

Como alternativa directa y sin capa adicional de la librería `tysirai`, el modelo original `edadaltocg/vit_base_patch16_224_in21k_ft_cifar10` ofrece las mismas métricas con carga estándar de `transformers` o `timm`; la ventaja de la versión `tysirai` es la verificación SHA-256 del commit y la interfaz por slots.

## Limitaciones y advertencias

- Sesgo de selección en el accuracy: el script de entrenamiento del autor valida sobre el split de test de CIFAR-10 y guarda los pesos con mejor accuracy en ese conjunto, por lo que la cifra de 0,9896 es optimista y no debe interpretarse como rendimiento limpio en producción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí lo es la sobreconfianza: el modelo siempre asigna una de las 10 clases de CIFAR-10, aunque la imagen no pertenezca a ninguna.
- Dominio muy restringido: es un clasificador de 10 clases sobre imágenes pequeñas (32x32) reescaladas; no generaliza a categorías arbitrarias ni a descripciones abiertas.
- Idiomas: no disponible; el modelo no procesa texto, por lo que no hay capacidades multilingües que evaluar.
- Dependencias de despliegue: requiere la librería `tysirai` en una versión posterior a v0.1.6 (o la rama main) para el nodo `cls.HubTimmClassifier@1`; los pesos no se alojan en el repositorio y su carga depende de la disponibilidad del repositorio externo en el commit `af39f3ca8ecb0cea36cd2f18259b19529c76494f`.
- Licencias: los pesos son MIT, el código Apache-2.0, pero la licencia de los datos de entrenamiento no está declarada ("none stated"), lo que puede complicar usos comerciales sobre las imágenes de ImageNet-21k, ImageNet-1k y CIFAR-10 si la organización del usuario exige trazabilidad de datos.
- Estado del repositorio: descargas y likes a 0 en la información disponible y fecha de creación muy reciente, señal de que es un artefacto poco validado por terceros.
- No se han publicado datos de cuantización ni de despliegue en producción; no conviene tratarlo como una solución de clasificación generalista sin medir su rendimiento en el dominio propio.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/tysirai/ViT-B-16-CIFAR-10>
- Repositorio de pesos originales: <https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar10>
- Commit de pesos enlazado en la model card: <https://huggingface.co/edadaltocg/vit_base_patch16_224_in21k_ft_cifar10/resolve/af39f3ca8ecb0cea36cd2f18259b19529c76494f/pytorch_model.bin>
- Código original (detectors): <https://github.com/edadaltocg/detectors>
- Paper: Dobovitskiy et al., "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale", ICLR 2021: <https://arxiv.org/abs/2010.11929>
