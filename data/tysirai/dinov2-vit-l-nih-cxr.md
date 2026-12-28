# tysirai/DINOv2-ViT-L-NIH-CXR

## Resumen

DINOv2-ViT-L-NIH-CXR es un modelo de clasificacion multilabel de imagenes de radiografia de torax publicado por TysirAI bajo el identificador `tysirai/DINOv2-ViT-L-NIH-CXR`. No es un modelo entrenado desde cero: es un cabezal lineal de regresion logistica por hallazgo montado sobre el codificador visual DINOv2 ViT-L/14 congelado (`timm/vit_large_patch14_dinov2.lvd142m`), ajustado para predecir los 14 hallazgos del conjunto NIH ChestX-ray14.

El modelo resuelve la tarea `medical/classification/multilabel`: recibe un lote de imagenes y devuelve una matriz de logits y probabilidades de forma `Tensor(B, K)` para los 14 hallazgos. Su interes practico reside en que demuestra un flujo de trabajo reproducible de adaptacion lineal con codificador congelado sobre un backbone de vision self-supervised, con una metrica publicada y verificable (AUROC medio de 0,751 en el split de test oficial).

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, con pesos del encoder referenciados externamente a un commit fijado y comprobados por SHA-256, y con la advertencia explicita de uso solo en investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (DINOv2, Vision Transformer self-supervised) congelado + cabezal lineal de regresion logistica multilabel |
| Parametros totales | no disponible (el autor no publica el recuento; el repo ocupa 0.0 GB porque no aloja los pesos del encoder) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; no hay ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos, sujetos a los terminos del NIH Clinical Center |
| Formato de pesos | safetensors (el cabezal lineal en el repo; el encoder se carga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`) |

## Arquitectura y entrenamiento

El componente de vision es DINOv2 ViT-L/14, un Vision Transformer de 14x14 píxeles de patch entrenado de forma self-supervised sobre LVD-142M (imagenes naturales) segun Oquab et al., TMLR 2024. El codificador se mantiene congelado y se usa como extractor de caracteristicas; sobre esas caracteristicas se ha ajustado un cabezal lineal.

El cabezal es una regresion logistica de scikit-learn por cada uno de los 14 hallazgos, sobre caracteristicas estandarizadas con la estandarizacion plegada dentro del cabezal, con hiperparametro C = 0,001. Se entreno sobre el split oficial `train_val` de NIH ChestX-ray14 (86.524 imagenes), con el valor de C seleccionado maximizando el AUROC medio sobre un holdout del 10 % de `train_val` formado por pacientes enteros (no imagenes sueltas). No hay RLHF, DPO ni ajuste fino del backbone: el unico entrenamiento es el de los coeficientes del cabezal lineal.

La receta esta versionada en el propio repositorio (`src/tysirai/packs/cxr/recipes/dinov2-vitl-nih14-v1.yaml`) y el pipeline se carga con la libreria `tysirai`. El commit del encoder externo y su SHA-256 se comprueban en la carga del grafo.

## Capacidades

- Clasificacion multilabel de radiografias de torax en los 14 hallazgos de NIH ChestX-ray14.
- Salida de logits (`multilabel:logits`, `Tensor(B, K)` numerico) y, de forma opcional, probabilidades (`multilabel:probs`).
- Procesamiento por lotes de imagenes (`B` arbitrario).
- Extraccion implicita de caracteristicas visuales mediante DINOv2 ViT-L/14 (heredada del backbone).
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes, vision-lenguaje, audio ni modo de pensamiento.
- No hay capacidades multilingues: el modelo no procesa lenguaje natural.

## Casos de uso

- Triaje de priorizacion en investigacion clinica: dado un lote de radiografias, obtener probabilidades por hallazgo y ordenar los estudios por probabilidad de patologia para revisar primero los de mayor riesgo, aprovechando el procesamiento por lotes del cabezal.
- Reproduccion de la linea base oficial: evaluar el modelo sobre el split de test de NIH ChestX-ray14 bajo el protocolo `cxr/nih14@v1` para obtener el AUROC medio de referencia (0,751) y comparar contra futuros cabezales o backbones.
- Estudio de adaptacion lineal con backbones congelados: usar este modelo como referencia para medir cuanto aporta un backbone self-supervised de vision frente a alternativas CNN o modelos medicos especificos en la misma tarea.
- Filtrado previo de datasets de investigacion: reducir un corpus de imaxes de torax a las que presentan probabilidad alta de algun hallazgo antes de un etiquetado manual mas caro.
- Generacion de etiquetas debiles para entrenamiento posterior: usar las probabilidades del modelo como pseudoetiquetas en pipelines de aprendizaje semi-supervisado, siempre con validacion humana.
- Analisis de sensibilidad de las caracteristicas DINOv2 en imagenes medicas: congelando el encoder y reemplazando el cabezal, se pueden probar rapidamente nuevas definiciones de etiqueta o subconjuntos de los 14 hallazgos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / protocolo |
|---|---|---|
| AUROC medio (14 hallazgos) | 0,751 (IC 95 %: 0,747 a 0,756) | NIH ChestX-ray14, split de test oficial, protocolo `cxr/nih14@v1` |

El intervalo de confianza resamplea imagenes, no pacientes; segun el autor, una evaluacion que resamplee pacientes enteros produciria un intervalo mas ancho. No se han publicado resultados de benchmarks adicionales (por ejemplo, AUROC desglosado por hallazgo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: carga via la libreria `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-NIH-CXR@v1")`) con el grafo que carga el encoder desde `timm/vit_large_patch14_dinov2.lvd142m`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Backbone | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-NIH-CXR | Clasificacion multilabel CXR | DINOv2 ViT-L/14 congelado + regresion logistica | 14 hallazgos NIH ChestX-ray14 | Imagenes; sin contexto textual | Apache-2.0 (pesos del cabezal); encoder Apache-2.0 | HF, 0 descargas |
| timm/vit_large_patch14_dinov2.lvd142m | Vision backbone | DINOv2 ViT-L/14 | Representaciones de imagen | Imagenes | Apache-2.0 | HF (dependencia externa) |
| Benchmarks publicados en NIH ChestX-ray14 (literatura) | Clasificacion multilabel CXR | Varios | 14 hallazgos | Imagenes | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables en la misma tarea con datos verificables, por lo que las filas comparativas son de referencia estructural.

## Limitaciones y advertencias

- Uso solo en investigacion: el autor indica explicitamente que no es para diagnostico clinico.
- Sesgos conocidos: no se documentan; el entrenamiento usa el conjunto NIH ChestX-ray14, cuyas caracteristicas demograficas y de sesgo no se detallan en la informacion disponible.
- Riesgo de alucinacion: aplica el riesgo inherente a la clasificacion multilabel con sensibilidad y especificidad imperfectas; el modelo puede producir falsos positivos y falsos negativos en cada uno de los 14 hallazgos.
- Metrica limitada: el AUROC medio de 0,751 es agregado y no se desglosa por hallazgo ni se acompanha de calibracion ni de curvas de precision-recall.
- Datos de entrenamiento no publicos: los datos de entrenamiento del backbone (LVD-142M) y del conjunto CXR tienen licencias distintas; los datos CXR quedan bajo los terminos del NIH Clinical Center, por lo que la reutilizacion debe revisarse.
- Pesos no alojados: el repo no contiene los pesos del encoder; la inferencia requiere descargar `timm/vit_large_patch14_dinov2.lvd142m` en el commit fijado. Un cambio en ese commit o la retirada del repo externo romperia la carga (aunque la verificacion SHA-256 mitiga el riesgo de manipulacion).
- Dependencia de la libreria `tysirai`: no se documentan exportaciones a formatos estandar (ONNX, GGUF) ni integraciones con servidores de inferencia habituales.
- Cuantizacion no documentada: no se indica soporte para reducir precision, lo que limita el despliegue en hardware de baja capacidad.
- Identificador con 0 descargas y 0 likes: el artefacto es muy reciente (creado el 2026-12-28) y no cuenta aun con validacion comunitaria.
- Fidelidad: el autor documenta tolerancias de fidelidad para las salidas (atol 0,001 en logits y 0,0001 en probabilidades, rtol 0), lo que indica que las salidas deben reproducirse dentro de ese margen en una implementacion conforme.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-NIH-CXR
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Pesos del encoder en el commit fijado: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Paper: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
