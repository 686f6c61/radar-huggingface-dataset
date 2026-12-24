# tysirai/DINOv2-ViT-L-Figshare

## Resumen

tysirai/DINOv2-ViT-L-Figshare es un modelo de clasificación multiclase de imágenes médicas publicado por TysirAI en diciembre de 2026. Se trata de un clasificador de tumores cerebrales que combina un encoder vision transformer DINOv2 ViT-L congelado (viT-L/14 con parches de 14x14, extraído de timm) con una cabeza lineal de regresión logística del paquete scikit-learn, ajustada sobre el conjunto de datos Figshare Brain Tumor (meningioma, glioma y tumor hipofisario). El modelo no entrena el encoder: solo expone una cabeza de 3 clases sobre las características visuales preentrenadas por DINOv2.

Es relevante ahora porque ilustra el patrón de publicación "hosted" de TysirAI: un grafo declarativo que referencia pesos externos anclados a un commit concreto (timm/vit_large_patch14_dinov2.lvd142m, commit 4741e1ca) y solo aloja la cabeza lineal, con los mismos pesos bajo Apache-2.0. Para la comunidad médica e investigadora, ofrece un clasificador ligero y reproducible con una métrica internalizada (balanced accuracy 0,891 en fold 1), aunque con una advertencia explícita de uso solo en investigación y no diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/14 (DINOv2) congelado + cabeza de regresion logistica multiclase |
| Parametros totales | No disponible (el repo solo aloja la cabeza; el encoder se carga desde timm/vit_large_patch14_dinov2.lvd142m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen; el encoder espera parches 14x14 con resolucion configurada en el checkpoint original de DINOv2) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la tarea es de vision, no de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no publicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza; el encoder externo se referencia por commit) |
| Tamano del repo | 0.0 GB |
| Tarea | medical/classification/multiclass |
| Entrada | `images` (tipo imagen) |
| Salida | `cls:logits`, `cls:probs` (opcional), `cls:label` (opcional) |

## Arquitectura y entrenamiento

El modelo es un flujo en dos etapas. El encoder es DINOv2 ViT-L/14 (vit_large_patch14_dinov2.lvd142m de timm), preentrenado de forma autosupervisada sobre LVD-142M de imagenes naturales por Meta AI (Oquab et al., TMLR 2024) y mantenido congelado durante el ajuste. Sobre las características extraidas se entrena una cabeza de regresion logistica multiclase (scikit-learn) con estandarizacion de características integrada en la propia cabeza y regularizacion C = 1. La seleccion de hiperparametros se hizo por balanced accuracy sobre 269 filas (10 % de pacientes de los folds 2 a 5, semilla 0) y el ajuste final se realizo sobre las 2.522 filas de los cuatro folds, usando cuatro copias del dataset tysirai/Figshare-Brain-Tumor-Cls@v1 en el linaje de entrenamiento.

El protocolo de evaluacion es brain/figshare@v1: en el fold 1 el modelo reporta balanced accuracy 0,891 (intervalo del 95 % por paciente 0,862 a 0,918), accuracy 0,895 y macro F1 0,881. No hay RLHF, DPO ni fine-tuning del encoder. La fidelidad esperada frente a la implementacion de referencia es atol 0,0001 para `cls:probs`, 0,001 para `cls:logits` y 0 para `cls:label`. El grafo verifica el SHA-256 de los pesos externos del encoder, pero no los copia al repo. La libreria `tysirai` carga el modelo con `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare@v1")`.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias: meningioma, glioma y tumor hipofisario.
- Inferencia por lotes: las salidas `cls:logits` y `cls:probs` tienen forma `Tensor(B, C)` (lote x clases), por lo que admite lotes de imagenes.
- Devuelve logits, probabilidades (opcional) y etiqueta entera (opcional) directamente.
- Extraccion de características visuales genericas del encoder DINOv2 (util para otros pipelines con la misma cabeza congelada, aunque el modelo publicado solo expone la tarea de clasificacion).
- Reproducibilidad verificada por SHA-256 de los pesos externos del encoder.
- No dispone de capacidades de texto, generacion, tool calling, agentes, vision multimodal conversacional ni modo "thinking".
- Solo aplica a imagenes de resonancia magnetica cerebral compatibles con el protocolo Figshare Brain Tumor.

## Casos de uso

- **Triage de investigacion en oncologia**: clasificar estudios de RM cerebral de Figshare en meningioma, glioma o tumor hipofisario para priorizar revision manual en estudios retrospectivos. El modelo es ligero (cabeza lineal sobre encoder congelado) y la metrica de balanced accuracy 0,891 en fold 1 lo hace util como linea base reproducible.
- **Etiquetado asistido en curaduria de datos**: pre-anotar grandes lotes de imagenes con `cls:label` y `cls:probs` para revision humana, aprovechando el procesamiento por lotes `Tensor(B, C)` y la salida de probabilidades para filtrar por confianza.
- **Estudio de tecnicas de transferencia congelada**: usar el modelo como referencia para comparar otras cabezas (SVM, MLP, regresion logistica con otro C) sobre las mismas características DINOv2 ViT-L/14 en la tarea Figshare Brain Tumor.
- **Auditoria de reentrenamiento reproducible**: replicar el pipeline brain/figshare@v1 con folds de pacientes (division a nivel de paciente) y comparar balanced accuracy, accuracy y macro F1 frente a los valores publicados.
- **Prototipado rapido en un entorno Python**: integrar el modelo mediante `tysirai.load` en notebooks de investigacion sin subir petabytes: los pesos del encoder se descargan de timm al vuelo y se verifican contra SHA-256.
- **Validacion de robustez con datos externos**: aplicar el modelo a conjuntos de RM cerebral con distribucion distinta para medir la caida de balanced accuracy y estudiar sesgos de dominio antes de recomendar ampliaciones del dataset.
- **Uso docente en cursos de IA medica**: demostrar el riesgo de un clasificador de tumores con balanced accuracy 0,891 que aun asi no debe usarse para diagnostico, y discutir la diferencia entre metrica de investigacion y validacion clinica.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Balanced accuracy (fold 1, protocolo brain/figshare@v1) | 0,891 | IC 95 % por paciente: 0,862 a 0,918 |
| Accuracy (fold 1) | 0,895 | — |
| Macro F1 (fold 1) | 0,881 | — |
| Fidelidad `cls:probs` | atol 0,0001, rtol 0 | Frente a implementacion de referencia |
| Fidelidad `cls:logits` | atol 0,001, rtol 0 | Frente a implementacion de referencia |
| Fidelidad `cls:label` | atol 0, rtol 0 | Frente a implementacion de referencia |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no se indica en el repo. El repo aloja solo la cabeza lineal (tamano del repo 0,0 GB). El encoder DINOv2 ViT-L/14 (~300 M de parametros en el checkpoint externo de timm; el dato exacto no se proporciona en esta ficha) se ejecuta congelado y en precision fp32 o fp16.
- **GPU recomendadas**: no se especifican en la informacion disponible. El modelo es lo bastante pequeno para caber en casi cualquier GPU consumer con suficiente VRAM para un ViT-L/14 y un lote moderado; no hay datos del autor sobre que GPU se uso.
- **Cabe en consumer GPU**: si, segun la VRAM del encoder externo; no se proporciona una cifra concreta de VRAM.
- **Opciones de despliegue**: libreria `tysirai` (la unica interfaz documentada); el encoder externo se obtiene de timm/vit_large_patch14_dinov2.lvd142m. No se documenta vLLM, llama.cpp, Ollama ni TGI (arquitectura de vision, no de lenguaje).
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-Figshare | Encoder ViT-L/14 (~300 M) + cabeza lineal; no confirmado | Imagen; parches 14x14 | Balanced accuracy 0,891 (fold 1) | Apache-2.0 | Hugging Face (tysirai) |
| timm/vit_large_patch14_dinov2.lvd142m | No disponible en esta informacion | Imagen | No aplica (encoder generico sin cabeza) | Apache-2.0 | Hugging Face (timm) |
| Otros clasificadores Figshare Brain Tumor | No disponible | Imagen | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables publicados con metricas en el mismo protocolo brain/figshare@v1.

## Limitaciones y advertencias

- **Uso solo en investigacion**: la model card indica explicitamente "Research use only; not for diagnosis". No debe utilizarse para diagnostico clinico ni para decisiones medicas.
- **Clases limitadas**: solo cubre tres tipos tumorales (meningioma, glioma y tumor hipofisario); no detecta otras patologias ni clases fuera del espacio de entrenamiento.
- **Riesgo de alucinacion / falsos positivos**: como clasificador, puede asignar una de las tres clases con probabilidad alta a imagenes fuera de distribucion; la balanced accuracy de 0,891 implica aproximadamente un 10,9 % de error medio en la clase balanceada.
- **Tarea medica sensible**: los sesgos derivados del dataset Figshare (composicion de pacientes, centro, equipos de RM) pueden no transferirse a otros hospitales o poblaciones; no hay validacion externa reportada.
- **Datos de entrenamiento no publicos**: el linaje de entrenamiento se declara no publico con licencia CC-BY-4.0 para Figshare; la trazabilidad del dataset concreto no se detalla.
- **Encoder congelado**: las características son las de DINOv2 sobre imagenes naturales (LVD-142M), no adaptadas al dominio de RM cerebral; los casos fuera de esa distribucion pueden degradar el rendimiento.
- **Dependencia de pesos externos**: el modelo no funciona sin descargar el checkpoint de timm/vit_large_patch14_dinov2.lvd142m, con la licencia Apache-2.0 de ese repositorio; el grafo verifica el SHA-256, pero la disponibilidad a largo plazo del commit anclado no esta garantizada.
- **Idiomas y modalidades**: no hay soporte de texto ni de otras modalidades; el campo de idiomas aparece como no disponible.
- **Cabeza lineal**: al ser una regresion logistica sobre características estandarizadas, no modela interacciones no lineales mas alla de las ya capturadas por DINOv2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare
- Checkpoint del encoder en timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Paper DINOv2: Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision", TMLR 2024 (no se proporciona URL en la informacion disponible)
- Codigo original DINOv2: https://github.com/facebookresearch/dinov2
