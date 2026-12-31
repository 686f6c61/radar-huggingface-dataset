# tysirai/BiomedCLIP-NIH-CXR

## Resumen

tysirai/BiomedCLIP-NIH-CXR es un modelo de clasificacion multilabel de imagenes de radiografia de torax (CXR) publicado por TysirAI el 28 de diciembre de 2026. Se trata de un "rebuild" que no contiene pesos propios del encoder: en la primera carga descarga el encoder congelado BiomedCLIP de Microsoft (ViT-B/16 con texto PubMedBERT-256) desde un commit fijado, verifica su SHA-256 y le acopla una cabeza lineal entrenada para predecir los 14 hallazgos del dataset NIH ChestX-ray14.

El modelo resuelve la tarea de etiquetado multiple sobre una unica imagen PA de torax, devolviendo logits y probabilidades por cada uno de los 14 hallazgos. Su relevancia practica es que empaqueta un pipeline reproducible (receta `probe/1`) con trazabilidad de linaje, requisitos de fidelidad numerica y una interfaz estandarizada de entrada `images` y salidas `multilabel:logits` / `multilabel:probs`, lo que facilita evaluar rapidamente un clasificador medico sin reentrenar el backbone.

El modelo es un clasificador de vision, no un modelo generativo: el encoder BiomedCLIP es una arquitectura vision-lenguaje de estilo CLIP, pero aqui solo se utiliza la rama visual congelada mas una regresion logistica multietiqueta. El repo ocupa 0.0 GB porque los pesos del encoder no se alojan localmente; solo se guarda la cabeza lineal (`head.safetensors`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (BiomedCLIP, rama visual congelada) + cabeza de regresion logistica multilabel |
| Parametros totales | no disponible (encoder ViT-B/16 subyacente mas cabeza lineal de 14 salidas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; encoder con resolucion 224x224 en la version base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto en inferencia) |
| Licencia | MIT (pesos del modelo); codigo Apache-2.0; datos de entrenamiento: unknown / NIH Clinical Center terms |
| Formato de pesos | safetensors (`head.safetensors` con la cabeza lineal; `model.safetensors` generado en carga desde el encoder original) |

## Arquitectura y entrenamiento

El backbone es BiomedCLIP, un modelo multimodal de estilo CLIP entrenado por Microsoft sobre 15 millones de pares imagen-texto cientificos (PMC-15M), descrito en el articulo arXiv:2303.00915. La rama visual es un ViT-B/16 y la rama de texto un PubMedBERT-256. En esta ficha, la rama visual se mantiene completamente congelada como extractor de caracteristicas (`enc:embeddings`).

Sobre esas caracteristicas se entrena una regresion logistica por cada uno de los 14 hallazgos del dataset NIH ChestX-ray14, usando el split oficial `train_val` con 86,524 imagenes. La estandarizacion de caracteristicas se pliega dentro de la cabeza. Se barre el parametro de regularizacion C en la rejilla `1e-05, 3e-05, 0.0001, 0.0003, 0.001, 0.01, 0.1, 1, 10, 100, 1000`, seleccionando por AUROC medio en un holdout del 10% agrupado por paciente (8,652 filas, AUROC medio 0.7697). El valor final elegido es C=10, con semilla 0 y `max_iter=1000`. El pipeline se ejecuto en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16, y requiere TysirAI v0.1.7 o posterior.

## Capacidades

- Clasificacion multilabel de imagenes de radiografia de torax (entrada `image`, salida Tensor(B, K) con K=14).
- Salida dual: `multilabel:logits` y opcionalmente `multilabel:probs` (probabilidades por hallazgo).
- Extraccion de caracteristicas visuales mediante el encoder BiomedCLIP congelado (salida `enc:embeddings`).
- Reproducibilidad verificada: comprobacion SHA-256 de los pesos del encoder descargados desde un commit fijado.
- Protocolo de fidelidad numerica (atol 0.001 en logits, atol 0.0001 en probs).
- Sin soporte de tool calling, agentes, generacion de texto ni vision general: el modelo solo produce etiquetas sobre imagenes CXR.

## Casos de uso

- Triaje asistencial en radiologia: clasificar una radiografia PA de torax en los 14 hallazgos NIH (nodulo, masa, consolidacion, derrame, neumotorax, cardiomegalia, etc.) para priorizar la lectura por el radiologo.
- Etiquetado automatico de cohortes de investigacion: generar etiquetas multilabel sobre grandes archivos de CXR para construir datasets anotados o filtrar subconjuntos por patologia antes de un estudio retrospectivo.
- Control de calidad de anotaciones: comparar las predicciones del modelo con las etiquetas existentes para detectar casos discrepantes que requieran revision manual.
- Linea base en desarrollo de sistemas medicos: usar el modelo como referencia cuantificada (AUROC medio 0.752 en test oficial) antes de incorporar mejoras como fine-tuning del encoder o tecnicas de atencion.
- Filtrado en pipelines de datos: descartar imagenes con hallazgos concretos antes de alimentar modelos mas costosos (segmentacion, deteccion), reduciendo el coste computacional.
- Educacion y demos tecnicas: ilustrar el flujo extremo a extremo de un clasificador medico multilabel con trazabilidad de pesos e interfaz estandarizada, valido para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

| Dataset y protocolo | Metrica | Resultado | Comentario |
|---|---|---|---|
| NIH ChestX-ray14 test oficial (`cxr/nih14@v1`) | AUROC medio en 14 hallazgos | 0.752 (IC 95%: 0.748-0.757) | Intervalo resampleando imagenes; agrupando por paciente seria mas ancho |
| Holdout interno (10% de train_val, agrupado por paciente) | AUROC medio | 0.7697 | 8,652 filas; seleccion de C |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible: el modelo es un clasificador de vision, no un LLM.

## Requisitos de hardware

- Encoder ViT-B/16 a resolucion 224x224 con cabeza lineal: cabe holgadamente en una GPU consumer (RTX 3060 8 GB, RTX 4060 8 GB, RTX 4090 24 GB), con VRAM estimada de 1-2 GB en FP16 y menos de 1 GB en int8.
- GPUs recomendadas en produccion: NVIDIA L4 (la usada en el entrenamiento), T4, A10, A100 o H100 para procesamiento por lotes a gran escala.
- Despliegue: el modelo usa la libreria propia `tysirai` (v0.1.7+) con `tysirai.load("hf://tysirai/BiomedCLIP-NIH-CXR@v1")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; la inferencia por imagen es del orden de decenas de milisegundos en L4/A10 si se procesa en lote, pero no se han publicado medidas.
- Almacenamiento: el repo pesa 0.0 GB porque el encoder se descarga en la primera carga desde `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` y la cabeza lineal (`head.safetensors`) es pequena.

## Comparativa con modelos similares

| Modelo | Tarea | Encoder | Metrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-NIH-CXR | Clasificacion multilabel CXR (14 hallazgos) | BiomedCLIP ViT-B/16 + regresion logistica | AUROC medio 0.752 en test NIH14 | MIT (pesos), Apache-2.0 (codigo) | Hugging Face (repo sin pesos del encoder) |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | Vision-lenguaje cero-shot | BiomedCLIP completo | no disponible en esta ficha | MIT (segun repo de Microsoft) | Hugging Face |
| Clasificadores especificos de NIH ChestX-ray14 (por ejemplo, CNN supervisado) | Clasificacion multilabel | ResNet/DenseNet entrenadas en NIH14 | habitualmente 0.80-0.85 AUROC medio | variable | variable |
| Modelos generales de vision (por ejemplo, SigLIP o CLIP) | Clasificacion general | ViT-B/16 | no comparable sin fine-tuning | variable | Hugging Face |

La comparativa con modelos supervisados especificos de NIH14 se muestra con rangos publicados en la literatura general; no se dispone en la informacion de una tabla directa en la model card. BiomedCLIP ofrece la ventaja de aprovechar un backbone multimodal sin reentrenamiento y una cabeza lineal trivial de entrenar, pero su AUROC medio (0.752) es inferior al de clasificadores supervisados dedicados.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica explicitamente "Research use only; not for diagnosis".
- El modelo no incluye pesos propios del encoder; la primera carga depende de un commit fijado en `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` y fallara si ese recurso no esta accesible.
- La fidelidad numerica se garantiza solo frente a la implementacion de referencia (`atol` 0.001 en logits, 0.0001 en probs); cambios de version de `tysirai` (requiere 0.1.7+) pueden alterarla.
- Los intervalos de confianza del AUROC en test se calculan resampleando imagenes, no pacientes; un intervalo agrupado por paciente seria mas ancho, por lo que la incertidumbre real es mayor.
- Licencia de datos: los terminos de los datos de entrenamiento son desconocidos / NIH Clinical Center terms, lo que puede restringir el uso comercial de reentrenamientos o derivados, aunque los pesos publicados son MIT.
- El modelo clasifica en 14 hallazgos fijos del esquema NIH14; no detecta otras patologias, no segmenta, no localiza lesiones y no genera informes.
- No soporta texto, preguntas en lenguaje natural ni tool calling: es un clasificador visual puro.
- Sesgos conocidos: no se han documentado en la informacion disponible; el rendimiento en subgrupos demograficos o en equipos/tecnicas de imagen distintas a NIH no se ha medido en la model card.
- Riesgo de alucinacion en sentido estricto no aplica (no es generativo), pero si riesgo de falsos positivos y negativos derivados de la calibracion de las probabilidades por hallazgo.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-NIH-CXR
- Paper BiomedCLIP (arXiv:2303.00915): https://arxiv.org/abs/2303.00915
- Encoder original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales del encoder: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/4e05803b3758284c565d0bf5515e4b18cd9daec6/src/tysirai/packs/cxr/recipes/biomedclip-nih14-v1.yaml
- Ejemplos de uso: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
