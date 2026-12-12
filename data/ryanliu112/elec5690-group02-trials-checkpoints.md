# RyanLiu112/ELEC5690-Group02-TriALS-Checkpoints

## Resumen

ELEC5690-Group02-TriALS-Checkpoints es un repositorio de pesos entrenados para la tarea de segmentación 3D de lesiones hepáticas en TC abdominal, desarrollado por RyanLiu112 en el marco del proyecto final de la asignatura ELEC 5690 (Group 02). No es un modelo de lenguaje, sino una colección de checkpoints de nnU-Net v2 (concretamente la variante ResEnc-UNet) entrenados desde cero sobre la fase portal-venosa del conjunto de datos TriALS Task 1, sin usar pesos preentrenados ni datasets externos.

El repositorio contiene cuatro modelos organizados en validación cruzada de 5 folds, pensados para combinarse en un ensemble. El conjunto "campeón" de producción usa tres de ellos y alcanza un Dice/c de 0,6408 sobre las 80 exploraciones de evaluación oficiales, con un Mean6 de 0,6546. Los pesos están empaquetados como checkpoints `.pth` listos para inferencia con `nnUNetPredictor`, con los buffers del optimizador eliminados para reducir el tamaño.

Es relevante ahora porque demuestra un flujo completo de segmentación médica 3D reproducible y offline (Docker sin red) partiendo exclusivamente de datos públicos de TriALS, con métricas verificadas mediante el script de evaluación oficial. El tamaño del repositorio es de 7,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net v2 con ResEnc-UNet (3d_fullres y 3d_lowres), planes L y M |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D, no de lenguaje) |
| Tipos de cuantización | no disponible (checkpoints en precisión de entrenamiento, formato `.pth`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (checkpoints PyTorch compatibles con `nnUNetPredictor`), empaquetados en `.tar.gz` |

## Arquitectura y entrenamiento

La base es nnU-Net v2 con el planificador ResEnc-UNet (ResEnc-L y ResEnc-M) en configuración 3D completa y 3D de baja resolución. Los modelos se entrenaron desde cero, exclusivamente con TC en fase portal-venosa de TriALS Task 1, sin datasets externos ni pesos médicos preentrenados. Se emplean dos estrategias de normalización y aumento: una variante "MW" con tres canales multi-window y aumento OOD, y una variante "raw" con CTNormalization sobre unidades Hounsfield. Los entrenamientos van de 250 a 500 épocas según el miembro del ensemble.

El repositorio incluye cinco folds por modelo con validación cruzada out-of-fold sobre las 80 exploraciones. Cada `fold_k/checkpoint_final.pth` contiene `network_weights`, `init_args`, `trainer_name` e `inference_allowed_mirroring_axes` en el formato exacto de `nnUNetPredictor`, con los buffers de momento del optimizador eliminados para reducir el tamaño. La verificación se realizó con el script oficial sin modificar `vendor/trials_eval/evaluate.py`.

## Capacidades

- Segmentación 3D de lesiones hepáticas en TC abdominal en fase portal-venosa.
- Segmentación multi-clase con métrica Dice/c y métricas agregadas Mean6.
- Detección de exploraciones vacías (sin lesión): el ensemble de 4 modelos alcanza 6/6 en exploraciones vacías.
- Ensemble por aritmética de probabilidades con histéresis v3 (`Hyst v3`).
- Diversidad de campo de visión (FOV): el modelo `C1_LowRes` aporta FOV de abdomen global.
- Inferencia offline dentro de contenedor Docker (`finalproj-group02`).
- Verificación de integridad mediante `SHA256SUMS.txt`.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en segmentación hepática: reproducir el pipeline completo desde los checkpoints para comparar con otros métodos sobre TriALS Task 1, usando el script oficial de evaluación.
- Despliegue clínico offline en entornos sin red: el Docker `finalproj-group02` permite ejecutar inferencia en un hospital o laboratorio aislado sin dependencias externas.
- Ensamblado de ensembles multi-modelo: combinar `M5L_mw_500ep`, `M5L_raw_500ep` y `M3` con `Hyst v3` para obtener el mejor Dice/c (0,6408) en producción.
- Detección de exploraciones sin lesión: usar la opción de 4 modelos con `C1_LowRes` para cribar estudios vacíos con 6/6 de acierto.
- Docencia y proyectos académicos: servir como referencia de entrenamiento from-scratch con nnU-Net v2 y validación cruzada de 5 folds sobre 80 casos.
- Benchmarking de normalización: comparar la variante multi-window (MW) frente a la raw HU para estudiar el impacto en la segmentación de lesiones pequeñas.
- Integración en pipelines de investigación con Docker: empaquetar la imagen (`docker save | gzip`) para distribución reproducible entre centros colaboradores.

## Benchmarks y rendimiento

Resultados sobre las 80 exploraciones oficiales de TriALS Task 1 (validación cruzada 5-fold OOF, `Hyst v3`):

| Modelo / ensemble | Dice/c | Mean6 | Otras métricas |
|---|---|---|---|
| `M5L_mw_500ep` (individual) | 0,6118 | 0,6185 | Emp=5/6 |
| `M5L_raw_500ep` (individual) | 0,6006 | 0,6423 | Emp=5/6; #1 single model |
| `M3` (individual) | 0,5548 | 0,5862 | Emp=2/6 |
| `C1_LowRes` (individual) | 0,5801 | 0,6355 | Prec.5=0,5755; Emp=5/6 |
| Ensemble campeón 3 modelos | 0,6408 | 0,6546 | LesDice=0,8143; Prec>.5=0,6069; Prec>0=0,7724; Rec>.5=0,4809; Rec>0=0,6120; p=2,8e-5 vs B1 raw (55 W / 5 T / 20 L) |
| Ensemble 4 modelos (multi-FOV) | 0,6305 | 0,6475 | 6/6 exploraciones vacías perfectas; Prec>.5=0,6640 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de parche 3D de los planes ResEnc-L/M y de la GPU.
- GPU recomendadas: no disponible explícitamente; por el tamaño de los modelos 3D ResEnc y el repositorio de 7,6 GB, se requiere una GPU con memoria suficiente para parches 3D completos (categoría profesional tipo A100/H100 o similar).
- ¿Cabe en GPU consumer? no disponible; no se confirma compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: Docker offline (`finalproj-group02`), `nnUNetPredictor` de nnU-Net v2, `huggingface-cli` para descarga, verificación con `sha256sum`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (ensemble 3 modelos) | nnU-Net v2 ResEnc-UNet 3D | TC portal-venosa 3D | Dice/c=0,6408; Mean6=0,6546 | no disponible | Hugging Face (7,6 GB) |
| nnU-Net v2 base (referencia del framework) | nnU-Net v2 | TC 3D | no disponible en esta ficha | Apache-2.0 (framework) | Público |
| Otros modelos de segmentación hepática TriALS | no disponible | TC 3D | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con TC en fase portal-venosa; no se garantiza su comportamiento en otras fases (arterial, no contrastada) ni en otras modalidades.
- Entrenado solo con TriALS Task 1 (80 exploraciones); riesgo de sobreajuste al dominio y baja generalización a otros centros o protocolos.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue clínico o productivo.
- No es un dispositivo médico: no hay validación regulatoria ni clínica; no debe usarse para diagnóstico sin supervisión experta.
- Métricas modestas en algunas clases (Rec>.5=0,4809 en el ensemble campeón), lo que implica falsos negativos en lesiones pequeñas.
- El modelo `M3` tiene un rendimiento individual bajo (Mean6=0,5862, Emp=2/6); su valor está en la diversidad del ensemble.
- Requiere el ecosistema nnU-Net v2 y el repositorio GitHub del proyecto para reconstruir el entorno; no es autónomo fuera de ese pipeline.
- Los checkpoints están recortados (sin buffers del optimizador), por lo que no sirven para reanudar entrenamiento, solo para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/RyanLiu112/ELEC5690-Group02-TriALS-Checkpoints
- Repositorio GitHub del proyecto: https://github.com/RyanLiu112/ELEC5690-Project
- nnU-Net v2 (framework): https://github.com/MIC-DKFZ/nnUNet
- Conjunto de datos TriALS: no disponible en la información proporcionada.
