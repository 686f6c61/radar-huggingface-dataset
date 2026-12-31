# tysirai/ViT-L-IN21k-Figshare-fold4

## Resumen

ViT-L-IN21k-Figshare-fold4 es un modelo de clasificación de imágenes médicas multiclase publicado por TysirAI bajo el identificador `tysirai/ViT-L-IN21k-Figshare-fold4`. No es un modelo entrenado de cero: la encoder es la ViT-Large/16 de Google Research (timm `vit_large_patch16_224.augreg_in21k_ft_in1k`, preentrenada en ImageNet-21k y afinada en ImageNet-1k) y sobre sus características congeladas se ha ajustado una regresión logística de scikit-learn que distingue tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario. El modelo se distribuye como "hosted" dentro del framework propietario TysirAI, con una interfaz declarativa de entrada (`images`) y salidas (`cls:logits`, `cls:probs`, `cls:label`).

El modelo forma parte de una validación cruzada de cinco particiones sobre el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`: esta versión corresponde al fold 4, entrenada con las particiones fold1, fold2, fold3 y fold5 (2.436 filas) y evaluada sobre el fold 4 reservado, donde obtiene balanced accuracy de 0,926, accuracy de 0,939 y macro F1 de 0,925. Es relevante como ejemplo de transferencia con encoder congelado y cabeza lineal en un dominio médico de pocos datos, y como artefacto reproducible con pesos separados (la encoder se carga desde timm con un commit fijado y verificación SHA-256; el directorio del modelo solo contiene la cabeza lineal).

El repo tiene un tamaño de 0,0 GB y 195 descargas, lo que encaja con que únicamente se alojan los pesos de la cabeza, no los de la encoder completa. La licencia es Apache-2.0 para código y pesos, y el uso declarado es exclusivamente de investigación, no diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, 224 px) congelada + cabeza de regresión logística multiclase (scikit-learn) |
| Parametros totales | No disponible (la encoder ViT-L se carga desde timm; el recuento de la cabeza lineal no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes; entrada 224×224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; etiquetas en inglés en el dataset de origen) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: términos de acceso de ImageNet y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (encoder externo en timm; carpeta del modelo contiene la cabeza lineal) |

## Arquitectura y entrenamiento

El backbone es una Vision Transformer de tipo Large con parches de 16×16 y resolución de entrada 224×224, preentrenada primero en ImageNet-21k y posteriormente afinada en ImageNet-1k (checkpoint `augreg_in21k_ft_in1k`, según el paper de Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022). Sobre esa encoder se usan las características `enc:features` con la encoder completamente congelada, y se ajusta una regresión logística multiclase con estandarización de características integrada en la cabeza.

El ajuste se realizó con la receta `probe/1` (`src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml`) sobre 2.436 filas provenientes de los splits fold1, fold2, fold3 y fold5 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`. La regularización C se eligió entre los valores {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10} maximizando balanced accuracy sobre un 10 % de las filas de entrenamiento agrupadas por paciente (244 filas, balanced accuracy 0,9188), con C = 0.001 como valor seleccionado, semilla 0. El entrenamiento se ejecutó en una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. Como datos de datos de entrenamiento global, la encoder nunca se afina con datos médicos: solo se ha usado como extractor de características fijas, lo que hace que el modelo completo dependa fuertemente de la calidad del la cabeza ajustada y de la representación de la ViT preentrenada en imágenes naturales.

## Capacidades

- Clasificación de imágenes médicas multiclase en tres categorías: meningioma, glioma y tumor pituitario.
- Extracción de características de imágenes por parte de la encoder ViT-L subyacente (aunque el modelo expuesto solo expone la salida de clasificación).
- Salida de logits, probabilidades y etiqueta predicha, con tensores de forma `(B, C)` y etiqueta `(B)` en int64.
- Procesamiento por lotes (`B` como dimensión de batch) según la interfaz declarada.
- Uso de pesos encoder externos con verificación de integridad (SHA-256 contra un commit fijado de timm).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro de visión.
- No dispone de modo thinking, visión generativa, audio ni capacidades multilingües declaradas.

## Casos de uso

- Clasificación automatizada de tumores cerebrales en imágenes de resonancia magnética: el modelo recibe una imagen RGB y devuelve probabilidades sobre meningioma, glioma y tumor pituitario, lo que permite integrarlo en un pipeline de triaje de imágenes médicas junto a revisiones profesionales. Es adecuado por su balance entre precisión (0,939 de accuracy) y la sencillez de la cabeza lineal, que se puede reajustar sobre datos locales.
- Investigación sobre transferencia con encoder congelado: sirve como baseline reproducible para estudiar cuánto rinde una ViT-L preentrenada en ImageNet-21k/1k cuando se añade solo una regresión logística en un dominio concreto de imágenes médicas, con una receta y una partición documentadas.
- Validación de pipelines de datos médicos: al ser un artefacto pequeño (cabeza lineal) y cargar la encoder desde timm, se puede usar en tests de integración que comprueben reproducibilidad, verificación de pesos externos y consistencia de salidas (logits, probs, label) con las tolerancias de la fidelidad declaradas.
- Experimento de ablation sobre regularización y selección de C: la receta deja documentados los valores de C probados y la métrica de selección (balanced accuracy), lo que facilita reproducir y estudiar el efecto de la regularización en problemas médicos desbalanceados.
- Demo y documentación de frameworks de modelos distribuidor: el modelo funciona como ejemplo de un nodo "hosted" en TysirAI, con interfaz de entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`, útil para desarrolladores que necesiten ver el patrón de carga de pesos externos con commit y SHA-256.
- Docencia y formación en visión por computador médico: al ser un modelo pequeño en tamaño de artefacto y con entrenamiento bien documentado, se puede usar en laboratorios para mostrar preentrenamiento en ImageNet, extracción de características, clasificación multiclase y validación cruzada con particiones por paciente.

## Benchmarks y rendimiento

| Metrica | Valor en fold 4 | Notas |
|---|---|---|
| Balanced accuracy | 0,926 (IC 95 %: 0,902 a 0,950) | Intervalo obtenido remuestreando cortes; un board que remuestrea pacientes por completo daría un intervalo más ancho |
| Accuracy | 0,939 | Evaluación sobre fold 4 reservado |
| Macro F1 | 0,925 | Evaluación sobre fold 4 reservado |
| Balanced accuracy de selección de C | 0,9188 | Sobre 10 % de las filas de entrenamiento (244 filas), con C = 0.001 |

No se han publicado comparativas con otros modelos en la información disponible. Las métricas anteriores corresponden al protocolo `brain/figshare-fold4@v1` y solo son válidas sobre ese fold; la model card advierte explícitamente de que no se debe puntuar sobre otro fold, porque el modelo fue entrenado en los demás.

## Requisitos de hardware

- La encoder ViT-Large (patch 16, 224 px) se carga desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`; el modelo completo requiere inferencia en GPU o CPU para una ViT-L, no se especifican requisitos de memoria en la model card.
- La model card indica que el ajuste se realizó en una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130, lo que sugiere que la inferencia puede ejecutarse en GPUs de gama media-profesional.
- No se aportan estimaciones de VRAM para inferencia ni de throughput/latencia.
- No se declaran opciones de despliegue compatibles (vLLM, llama.cpp, Ollama, TGI) más allá del cargador propio `tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold4@v1")`.
- El repo ocupa 0,0 GB porque solo aloja la cabeza lineal; el espacio total en disco dependerá de la descarga de los pesos de la encoder desde timm.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare-fold4 | ViT-L/16 congelada + regresión logística | No disponible (encoder externa ViT-L) | Imagen 224×224 | Apache-2.0 | Hugging Face, framework TysirAI |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | ViT-L/16 (backbone original sin cabeza médica) | No disponible en la información | Imagen 224×224 | Apache-2.0 | Hugging Face / timm |
| tysirai/ViT-L-IN21k-Figshare (fold 1) | Misma receta, fold 1 como test | No disponible | Imagen 224×224 | Apache-2.0 | Hugging Face |
| Otras ViT-L ajustadas a clasificación de tumores cerebrales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los artefactos mencionados en la información proporcionada; no se dispone de resultados de benchmark comparativos entre ellos.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis".
- Riesgo de alucinación y errores de clasificación inherente a un clasificador de 3 clases: no debe utilizarse como sistema de decisión clínica.
- El modelo está entrenado con particiones concretas (fold1, fold2, fold3, fold5) y evaluado en fold 4; no debe puntuarse sobre otros folds porque forman parte del entrenamiento.
- La encoder está congelada y preentrenada en imágenes naturales (ImageNet-21k/1k); su representación puede no capturar matices radiológicos específicos.
- Dependencia de pesos externos: la carpeta del modelo solo contiene la cabeza lineal; la carga de la encoder depende de un repositorio y un commit de timm concretos y de la verificación SHA-256.
- Los datos de entrenamiento están sujetos a los términos de acceso de ImageNet y a la licencia CC-BY-4.0 de Figshare; su uso comercial puede estar restringido.
- La selección de hiperparámetros se hizo con una muestra pequeña (244 filas) y con C = 0.001; la estimación puede ser sensible al particionado.
- La interfaz es específica del framework TysirAI (`tysirai.load`, claves `cls:logits`, `cls:probs`, `cls:label`), lo que puede requerir adaptadores para integrarla en otros entornos.
- No se documentan sesgos demográficos, de adquisición de imagen ni de equipamiento, por lo que se recomienda validación local antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold4
- Encoder externa (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Commit fijado de la encoder: `0930ab3308b84cb2ae091a4a80703c459412a4c7`
- Paper de referencia: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
- Código original de ViT: https://github.com/google-research/vision_transformer
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml
- Ejemplo de uso (imagen de muestra): https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Dataset de entrenamiento referenciado: tysirai/Figshare-Brain-Tumor-Cls@v1
