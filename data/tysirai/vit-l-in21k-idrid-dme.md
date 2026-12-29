# tysirai/ViT-L-IN21k-IDRiD-DME

## Resumen

ViT-L-IN21k-IDRiD-DME es un clasificador de imagenes medicas multiclase publicado por TysirAI que estima el riesgo de edema macular diabetico (DME) en retinografias del conjunto IDRiD, con tres grados posibles (0 a 2). No es un modelo entrenado de cero: es una sonda lineal (regresion logistica de scikit-learn) montada sobre el encoder congelado `tysirai/ViT-L-IN21k@v1`, derivado a su vez de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, un Vision Transformer Large con parches de 16x16 y resolucion de entrada 224x224 preentrenado en ImageNet-21k y ajustado en ImageNet-1k.

El modelo se publica como un paquete alojado (kind `hosted`) de la libreria `tysirai`, con entradas de imagen y salidas de logits, probabilidades y etiqueta. Su relevancia es practica: demuestra un flujo de trabajo de ajuste muy economico (413 imagenes de entrenamiento, solo la cabeza entrenada) con metricas trazables mediante un `model-index` y una receta reproducible publicada en GitHub, lo que facilita la evaluacion rapida en tareas de triaje oftalmologico.

La licencia es Apache-2.0 tanto para codigo como para pesos, aunque los pesos del encoder no se alojan en el repositorio del modelo: el grafo los carga desde el repositorio de timm en un commit fijado y verifica su SHA-256. El autor lo etiqueta explicitamente como uso de investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Large (ViT-L/16, patch 16, entrada 224x224) con cabeza lineal de regresion logistica multiclase |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: ImageNet terms of access y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo en timm, commit 0930ab3308b84cb2ae091a4a80703c459412a4c7) |

## Arquitectura y entrenamiento

El modelo combina dos piezas. El encoder es un ViT-L/16 estandar de la familia de Steiner et al. ("How to train your ViT?", TMLR 2022), preentrenado en ImageNet-21k y ajustado en ImageNet-1k con el esquema de regularizacion augreg de timm. Sobre sus caracteristicas congeladas (`enc:features`) se ajusta una regresion logistica de scikit-learn con estandarizacion integrada en la cabeza, regularizacion C = 1 (elegida entre 1e-05, 0.0001, 0.001, 0.01, 0.1, 1 y 10) y semilla 0.

El ajuste usa las 413 imagenes del split oficial de entrenamiento de IDRiD mediante la receta `probe/1` (`src/tysirai/packs/retina/recipes/vitl-in21k-idrid-dme-v1.yaml`). Como IDRiD no tiene split de validacion oficial, se reservo un 10 % (41 imagenes) para escoger C, obteniendo un quadratic kappa de 0.8116 en esa submuestra. El entrenamiento se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No hubo RLHF, DPO ni ajuste del encoder.

## Capacidades

- Clasificacion de imagenes medicas multiclase: asigna una etiqueta entre los grados 0, 1 y 2 de riesgo de edema macular diabetico de IDRiD.
- Salidas estructuradas: `cls:logits` (Tensor B x C), `cls:probs` (opcional) y `cls:label` (int64, opcional).
- Inferencia por lotes: la interfaz acepta tensores de imagen de forma (B, 3, H, W).
- Extraccion de caracteristicas del encoder ViT-L/16 congelado mediante el slot `enc:features`.
- Integracion via el paquete `tysirai` (carga `hf://tysirai/ViT-L-IN21k-IDRiD-DME@v1`).
- No soporta generacion de texto, tool calling, agentes, vision-lenguaje, audio ni capacidades multilingues.

## Casos de uso

- Triaje preliminar de retinografias en investigacion: el modelo produce una probabilidad por grado de DME (0 a 2), util para priorizar revisiones en estudios retrospectivos con grandes volumenes de imagenes.
- Linea base reproducible para comparar tecnicas: al publicar receta, semilla, hiperparametros y metricas con intervalo de confianza, sirve como referencia frente a modelos ajustados de extremo a extremo.
- Prototipado de pipelines de clasificacion medica: su interfaz tipada (entrada `images`, salidas `cls:logits`, `cls:probs`, `cls:label`) permite conectarlo rapido a un servicio de inferencia sin escribir preprocesado propio.
- Evaluacion de tecnicas de sonda lineal: con el encoder congelado y una cabeza logistica, es un caso de estudio claro para medir cuanto aporta la sonda frente al ajuste completo con solo 413 ejemplos.
- Extraccion de caracteristicas para tareas derivadas: el slot `enc:features` permite reutilizar las representaciones ViT-L/16 en otros clasificadores o en agrupamiento no supervisado de retinografias.
- Validacion de un marco de gobernanza de modelos: el esquema `model-index`, el compromiso fijado del encoder y la verificacion SHA-256 ilustran como documentar trazabilidad y linaje en modelos medicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados; `verified: false`), evaluados sobre el split de test oficial de IDRiD (`tysirai/IDRiD-Cls`, revision v1, protocolo `retina/idrid-dme@v1`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0.69 |
| Accuracy | 74.76 |
| Balanced accuracy | 60.56 |
| Macro F1 | 60.47 |

La model card detalla cifras adicionales: quadratic kappa 0.685 con intervalo de confianza al 95 % de 0.541 a 0.811, accuracy 0.748, balanced accuracy 0.606 y macro F1 0.605. El `model-index` repite los mismos valores bajo el dataset agregado `retina/idrid-dme@v1 average` de la tabla `TysirAI retina-idrid-dme board 2026.1` (run afde8c9f46fc51e6). No hay resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros del repositorio esta sin verificar y desde el tamaño del repo (0.0 GB) no se puede inferir, ya que los pesos del encoder se cargan externamente.
- El ajuste de la cabeza se ejecuto en una GPU NVIDIA L4; no se documentan requisitos de inferencia.
- No se dispone de datos para confirmar si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: el paquete `tysirai` (carga `hf://...`) es la unica via documentada. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion disponible. Como referencia estructural, todos los modelos de esta familia comparten el encoder ViT-L/16 de timm y difieren solo en la cabeza y el conjunto de datos de ajuste:

| Modelo | Tarea | Encoder | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/ViT-L-IN21k-IDRiD-DME | Clasificacion DME (3 clases) | ViT-L/16 congelado + regresion logistica | Apache-2.0 | Hugging Face |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | Clasificacion ImageNet-1k (1000 clases) | ViT-L/16 | Apache-2.0 | Hugging Face |
| tysirai/ViT-L-IN21k | Encoder base sin cabeza | ViT-L/16 | No disponible | Hugging Face |
| Modelos comparables en DME | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso de investigacion unicamente: la propia model card indica "Research use only; not for diagnosis". No debe emplearse en decision clinica.
- Accuracy balanceada de 0.606 y macro F1 de 0.605: el rendimiento es muy desigual entre clases, probablemente por desequilibrio de grados en las 413 imagenes de entrenamiento.
- Intervalo de confianza amplio en quadratic kappa (0.541 a 0.811), lo que indica alta incertidumbre por el tamano reducido del conjunto de test.
- El 10 % de validacion usado para elegir C (41 imagenes) tiene un kappa de 0.8116, muy por encima del test (0.685): posible sobreajuste de la seleccion de hiperparametros.
- El encoder esta congelado: no se beneficia de ajuste por dominio en imagenes oftalmologicas y su preentrenamiento es en imagenes naturales (ImageNet).
- Resolucion fija de 224x224: pueden perderse detalles finos relevantes en retinografias.
- Sesgos no documentados: no se informa de analisis por subpoblaciones (edad, etnia, calidad de imagen).
- Dependencia de artefactos externos: los pesos del encoder se cargan desde timm en un commit fijado; si ese repositorio cambia o desaparece, el modelo deja de funcionar.
- La receta de entrenamiento no registra un commit que contenga su codigo, lo que limita la reproducibilidad exacta.
- Licencias de datos heterogeneas: ImageNet terms of access para el preentrenamiento y CC-BY-4.0 para IDRiD, ajenas a la licencia Apache-2.0 de pesos y codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-IDRiD-DME
- Encoder en Hugging Face (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del encoder (safetensors, commit 0930ab33): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Dataset de resultados y tabla comparativa: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DME-Leaderboard-results/tree/2026.1
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/vitl-in21k-idrid-dme-v1.yaml
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Repositorio de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Codigo original de Vision Transformer: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
