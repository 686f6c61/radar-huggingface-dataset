# tysirai/ViT-L-IN21k-Figshare-fold3

## Resumen

ViT-L-IN21k-Figshare-fold3 es un clasificador de imagenes medicas de tipo multiclase (meningioma, glioma y tumor pituitario) publicado por TysirAI bajo el identificador `tysirai/ViT-L-IN21k-Figshare-fold3`. No es un modelo entrenado de cero: es una sonda lineal (regresion logistica de scikit-learn con C = 0,01) montada sobre los features congelados de un Vision Transformer ViT-Large, `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, preentrenado en ImageNet-21k y afinado en ImageNet-1k.

El modelo forma parte de una validacion cruzada de cinco particiones (folds) sobre el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`; esta es la sonda entrenada con los folds 1, 2, 4 y 5 y evaluada en el fold 3. Es relevante como ejemplo de flujo de trabajo reproducible de sonsado lineal en clasificacion medica con encoder congelado: el repositorio no aloja los pesos del encoder, solo la cabeza lineal, y enlaza los pesos originales con un commit y una verificacion SHA-256.

El paquete se distribuye a traves de la libreria `tysirai`, con entradas de imagen y salidas `cls:logits`, `cls:probs` y `cls:label`. Con 196 descargas registradas y un tamano de repositorio de 0,0 GB, su interes practico es limitado como modelo de produccion: el propio autor lo marca como solo para investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/16 (patch 16, resolucion 224) como encoder congelado mas cabeza lineal (regresion logistica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen a 224x224, patch 16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: terminos de acceso de ImageNet y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors; el encoder se carga externamente desde el repositorio de timm |

## Arquitectura y entrenamiento

El backbone es un ViT-Large con parches de 16x16 y entrada de 224x224 pixels, cargado desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7`. Ese backbone se preentreno primero en ImageNet-21k y despues se afino en ImageNet-1k con tecnicas de aumento y regularizacion descritas por Steiner et al. (TMLR 2022). En esta ficha el encoder permanece completamente congelado y solo se extraen los features `enc:features`.

La cabeza es una regresion logistica multiclase de scikit-learn (3 clases: meningioma, glioma, tumor pituitario) sobre los features estandarizados, con la estandarizacion plegada dentro de la cabeza. El hiperparametro C = 0,01 se selecciono de la rejilla {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10} maximizando balanced accuracy sobre un 10% de las filas por grupos (249 filas) de los folds 1, 2, 4 y 5 con semilla 0. El ajuste final se hizo sobre las 2.492 filas de esos cuatro folds, entrenado con una NVIDIA L4, CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. Los pesos del encoder no se redistribuyen: el grafo los carga del repositorio de timm en el commit fijado y verifica su SHA-256.

## Capacidades

- Clasificacion de imagenes medicas multiclase en tres categorias tumorales: meningioma, glioma y tumor pituitario.
- Extraccion de features de imagen mediante el encoder ViT-L/16 congelado.
- Devuelve logits, probabilidades por clase y etiqueta predicha (`cls:logits`, `cls:probs`, `cls:label`).
- Procesamiento por lotes: las salidas declaran dimensiones `Tensor(B, C)` y `Tensor(B)`, de modo que admite lotes de imagenes.
- Verificacion de fidelidad numerica declarada: tolerancias atol/rtol de 1e-4 para probabilidades, 1e-3 para logits y 0 para la etiqueta.
- No tiene soporte de tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un clasificador puro.

## Casos de uso

- Investigacion sobre clasificacion de tumores cerebrales: el modelo sirve como sonda lineal de referencia en protocolos de validacion cruzada, permitiendo comparar el rendimiento de un backbone ViT-L congelado frente a otros encoders en el mismo conjunto Figshare.
- Reproducibilidad de experimentos: con el commit del encoder, la receta JSON y las tolerancias de fidelidad documentadas, se puede reproducir esta sonda en pipelines de evaluacion interna para auditar resultados publicados.
- Extraccion de features para modelo aguas abajo: los features `enc:features` del ViT-L/16 pueden reutilizarse para entrenar otros cabezales de clasificacion o deteccion sobre imagenes de resonancia magnetica.
- Linea base de comparacion en tareas de clasificacion medica: antes de entrenar un modelo especifico, una sonda lineal sobre ViT-L-IN21k es una referencia barata y rapida, coste de entrenamiento bajo en una L4.
- Prototipado de demos y pruebas de integracion: el snippet Python con `tysirai.load("hf://...@v1")` permite incorporar la inferencia a un cuaderno o a un servicio de pruebas para validar formatos de entrada y salida.
- Validacion de infraestructura de despliegue: al declarar tolerancias numericas y un grafo con pesos externos, el modelo puede usarse para comprobar cargas de checkpoints, resolucion de dependencias y consistencia de resultados en entornos CUDA.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas en el fold 3 (protocolo `brain/figshare-fold3@v1`):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,915 (intervalo de confianza del 95%: 0,893 a 0,938) |
| Accuracy | 0,913 |
| Macro F1 | 0,906 |
| Balanced accuracy en seleccion de C (249 filas) | 0,9142 |

El intervalo se obtiene remuestreando slices; el autor advierte de que un remuestreo por pacientes completos daria un intervalo mas ancho. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El repositorio del modelo ocupa 0,0 GB: los pesos del encoder ViT-L/16 no se alojan aqui, se descargan del repositorio de timm.
- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento de la sonda se realizo en una NVIDIA L4 (24 GB) con CUDA 13.0; el backbone ViT-Large en 224x224 cabe en GPUs consumer de gama alta (RTX 4090 de 24 GB) en inferencia con lotes pequenos.
- GPU recomendadas: NVIDIA L4 (hardware declarado por el autor); tarjetas de 16 GB o mas para ejecutar el encoder con comodidad.
- Cabe en GPU consumer: si, en tarjetas con 12-24 GB de VRAM, en funcion del tamano de lote.
- Opciones de despliegue: la libreria `tysirai` con `tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold3@v1")`; el backbone subyacente es compatible con PyTorch y timm. Otros runners (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare-fold3 | no disponible | imagen 224x224, patch 16 | balanced accuracy 0,915 en fold 3 | Apache-2.0 | Hugging Face y libreria tysirai |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | no disponible en la informacion | imagen 224x224, patch 16 | no disponible en la informacion | Apache-2.0 | timm y Hugging Face |
| tysirai/ViT-L-IN21k-Figshare (fold 1) | no disponible | imagen 224x224, patch 16 | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card: el backbone original de timm y la sonda del fold 1. Otros clasificadores medicos de la misma tarea no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo para investigacion: el autor indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decision clinica.
- Validez restringida a un fold: esta sonda se entrenó con los folds 1, 2, 4 y 5; no debe puntuarse en esos folds, solo en el fold 3, porque se entrenó con sus datos.
- Inestabilidad del intervalo: el intervalo de confianza reportado (0,893 a 0,938) se calcula remuestreando slices, no pacientes, por lo que es mas optimista que un intervalo agrupado por paciente.
- Datos de entrenamiento con licencias concretas: ImageNet bajo sus terminos de acceso y Figshare bajo CC-BY-4.0; conviene revisar ambos antes de reutilizar los datos.
- Riesgo de alucinacion: no aplica generacion de texto, pero las predicciones tienen error; un 0,915 de balanced accuracy implica aproximadamente un 8,5% de error sobre clases equilibradas.
- Sesgos: no disponible informacion sobre la demografia o la procedencia de las imagenes de Figshare.
- Repositorio minimo: no se alojan los pesos del encoder, que se cargan externamente en un commit fijado; la disponibilidad depende de timm y de la verificacion SHA-256 en tiempo de carga.
- Sin soporte linguistico ni conversacional: no admite entradas de texto, tool calling ni agentes.
- Entrenamiento de la sonda reproducible con caveat: el autor senala que el ajuste no registro un commit que contenga el codigo ejecutado.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold3>
- Encoder original: <https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k>
- Pesos del encoder (commit fijado): <https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors>
- Receta de entrenamiento: <https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml>
- Ejemplos de inferencia: <https://github.com/tysirai/examples/blob/samples-v1/samples/README.md>
- Paper: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
- Codigo original de ViT: <https://github.com/google-research/vision_transformer>
