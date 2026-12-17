# yrpark/seg-loom-models

## Resumen

seg-loom models es un conjunto de checkpoints de la primera etapa (stage-1) del proyecto seg-loom, desarrollado por el usuario yrpark (YuriPark0123). No es un modelo de lenguaje, sino una red neuronal de vision por computador orientada a robotica: realiza segmentacion de robots (mascara amodal y visible) y estimacion de desplazamiento 2D denso para el registro de camaras. El repositorio contiene checkpoints en PyTorch (`.pt`) con pesos, optimizador y estado de entrenamiento, ademas de metricas de evaluacion en JSON y scripts de evaluacion.

El modelo se entrena sobre el dataset `yrpark/seg-loom`, con datos sinteticos renderizados en MuJoCo (carpetas `train/` y `train_clutter/`) y datos reales (`train_real/` y `train_real2/`). La arquitectura concreta (tipo de red troncal, numero de parametros, contexto de entrada) no esta documentada en la informacion disponible; la model card solo indica que se trata de una red `Stage1Net` implementada en PyTorch y que el repositorio ocupa 1,2 GB.

Su relevancia radica en que resuelve un problema especifico de percepcion robotica: dada una imagen de camara (top, front o wrist) con ruido de calibracion (rotacion de 3 grados, traslacion de 3 cm, ruido de lente), la red produce una mascara de segmentacion del robot y un campo de desplazamiento 2D que permite refinar el registro de la camara. Los resultados publicados muestran IoU visible de hasta 0,897 en datos sinteticos y 0,843 en re-renderizado con SAPIEN 3, con errores medianos de keypoints de esqueleto de 0,89 px en el split de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal `Stage1Net` en PyTorch; tipo concreto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (licencia personalizada; terminos no detallados en la informacion disponible) |
| Formato de pesos | PyTorch `.pt` (diccionario con `net`, `opt`, `sched`, `step`, `args`, `data`, `time`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de `Stage1Net` mas alla de que es una red PyTorch que produce dos salidas: una segmentacion del robot (mascara amodal y visible) y un desplazamiento 2D denso para el registro de camaras. El entrenamiento se organiza en etapas (`stage1_main`, `stage1_ft_v2`, `stage1_ft_r2`) con checkpoints intermedios y finales, y se documenta mediante archivos `report.md`, `*_eval.json` y `train_log.jsonl`.

El entrenamiento combina datos sinteticos renderizados en MuJoCo (10 carpetas en `train/` y 5 en `train_clutter/`) con datos reales (4 carpetas en `train_real/` y 20 en `train_real2/` en la ultima etapa). La etapa final `stage1_ft_r2` parte de `stage1_ft_v2_b` (step 29000) y usa una mezcla de batch con 50 % de datos sinteticos (`train/` y `train_clutter/`) y 35 % de datos reales (`train_real/` y `train_real2/`), con `--flow-target surface`, `--lens-noise 1`, learning rate 1e-4 con decaimiento coseno y batch de 128. El entrenamiento se detuvo en el step 339000 de los 370000 planificados porque la perdida y la evaluacion estaban planas desde aproximadamente el step 200000. La evaluacion se realiza con ruido de hipotesis de rotacion de 3 grados, traslacion de 3 cm y ruido de lente, sobre frames a escala 0.5 con semilla determinista 20261126.

## Capacidades

- Segmentacion de robots en imagenes de camara con mascara amodal (incluye partes ocluidas) y mascara visible.
- Estimacion de desplazamiento 2D denso para el registro y refinamiento de la calibracion de camaras.
- Prediccion de keypoints de esqueleto 2D del robot (`eval_link2d.py`), con mejora respecto a la pose aproximada inicial derivada de la URDF y los angulos del encoder.
- Funcionamiento con multiples vistas de camara: top, front y wrist.
- Robustez a ruido de calibracion (rotacion, traslacion y distorsion de lente) y a escenas con clutter.
- Evaluacion tanto en datos sinteticos (MuJoCo, SAPIEN 3) como en familias de robots reales.
- No dispone de capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Registro de camaras en celdas robotizadas: el modelo estima el desplazamiento 2D entre la imagen observada y la proyeccion esperada del robot, permitiendo corregir desviaciones de calibracion de rotacion (3 grados) y traslacion (3 cm) en produccion sin recalibrar manualmente.
- Segmentacion de robots para control visual: las mascaras amodal y visible permiten aislar el robot del fondo y de objetos de clutter, lo que facilita tareas de manipulacion y evitacion de colisiones en entornos compartidos.
- Seguimiento de pose de esqueleto 2D: los keypoints predichos (error mediano de 0,89 px en el split de evaluacion) pueden alimentar pipelines de estimacion de pose y verificacion de configuracion articular en robots con camaras top o front.
- Generacion de datos sinteticos etiquetados: al funcionar sobre renderizados de MuJoCo y SAPIEN 3, el modelo puede usarse para anotar automaticamente grandes volumenes de imagenes sinteticas en pipelines de entrenamiento de otros modelos de percepcion.
- Deteccion de oclusiones en entornos colaborativos: la mascara amodal identifica las partes del robot ocultas por personas u objetos, informacion util para sistemas de seguridad y planificacion de movimiento.
- Evaluacion de familias de robots reales: el checkpoint `stage1_ft_r2` esta ajustado con datos reales de varias familias, por lo que sirve para validar la generalizacion de pipelines de percepcion antes de desplegarlos en un robot concreto.
- Investigacion en registro visual: el campo de desplazamiento 2D denso puede integrarse en metodos de odometria visual o de calibracion automatica de camaras en robots moviles.

## Benchmarks y rendimiento

Segmentacion IoU visible / amodal sobre el conjunto v2 `eval` + `eval_real/i000` + `eval_real2/i000` (cada 20 frames, escala 0.5, semilla 20261126, ruido de hipotesis rot 3 grados, trans 3 cm, lente 1):

| Grupo | MuJoCo (renderizador de entrenamiento) | SAPIEN 3 re-render (`yrpark/seg-loom` xsim/) |
|---|---|---|
| all | 0.897 / 0.854 | 0.842 / 0.803 |
| real | 0.901 / 0.853 | 0.843 / 0.800 |
| procgen | 0.865 / 0.869 | 0.838 / 0.835 |
| real top / front / wrist | 0.889 / 0.899 / 0.908 (visible) | 0.873 / 0.882 / 0.807 |

Keypoints de esqueleto, error mediano en pixeles frente al `skel2d` verdadero (`scripts/eval_link2d.py`, stride 20). "rough" es la pose aproximada inicial a partir de la URDF y los angulos del encoder con la camara ruidosa:

| Split / grupo | rough | stage3.5 | ft_v2 final | ft_r2 final |
|---|---|---|---|---|
| eval all | 8.62 | 1.63 | 1.00 | 0.89 |
| eval_real/i000 all | 7.84 | 2.23 | 1.31 | 1.14 |
| eval_real2/i000 all | 8.15 | 2.21 | 1.31 | 1.14 |
| eval_real/i000 real wrist | 7.60 | 3.22 | 2.01 | 1.83 |
| eval_real2/i000 real wrist | 17.65 | 18.42 | 8.67 | 6.74 |
| eval real wrist | 13.86 | 20.80 | 10.53 | 7.01 |

Metricas de etapas anteriores sobre el split `eval/` con lente fija (54 robots reservados):

| Checkpoint | IoU all (amodal / visible) | IoU real | rot deg | trans cm |
|---|---|---|---|---|
| stage3.4_end_step76000 (checkpoint eliminado; JSON conservado) | 0.762 / 0.758 | 0.579 / 0.571 | 3.29 | 3.60 |
| stage3.5_final_step209628 | 0.784 / 0.782 | 0.572 / 0.567 | 3.26 | 3.61 |
| ft.s10c5r4_final_step135919 | 0.783 / 0.819 | 0.774 / 0.814 | 3.07 | 4.26 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 1,2 GB, pero incluye multiples checkpoints con estado de optimizador y scheduler, por lo que el peso real de un checkpoint individual no se puede deducir con precision.
- GPU recomendadas: no disponibles. El modelo se carga en CPU (`map_location="cpu"`) segun el ejemplo de la model card, lo que sugiere que la inferencia es viable sin GPU dedicada, aunque no se publican requisitos de VRAM ni latencia.
- Compatibilidad con GPU de consumo: no confirmada; al ser una red de vision de segmentacion densa, es probable que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` y `Stage1Net`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El proyecto seg-loom es una solucion especifica para segmentacion de robots y registro de camaras, y no se identifican en la informacion proporcionada alternativas directamente comparables en parametros, contexto o licencia.

## Limitaciones y advertencias

- El problema abierto reconocido por el autor es el de las camaras wrist en algunas familias de robots reales: partiendo de una pose rough de 14-18 px, el error final se queda en torno a 7 px, mientras que las vistas top y front alcanzan aproximadamente 1 px.
- Los checkpoints intermedios de `stage1_ft_v2` y `stage3.4` fueron eliminados; solo se conservan los JSON de evaluacion, lo que limita la reproducibilidad de esas etapas.
- La licencia es "other" y no se detallan sus terminos en la informacion disponible; es necesario consultar el repositorio antes de cualquier uso comercial.
- El modelo depende de una hipotesis inicial de calibracion (pose aproximada de la URDF con angulos de encoder); no se documenta su comportamiento con calibraciones muy degradadas.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse para tareas de texto, codigo o razonamiento.
- Los datos de entrenamiento son mayoritariamente sinteticos (MuJoCo) con una proporcion menor de datos reales; el rendimiento en familias de robots no vistas puede degradarse.
- No se dispone de informacion sobre sesgos, alucinaciones ni limitaciones de idioma, al no tratarse de un modelo generativo de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yrpark/seg-loom-models
- Dataset de entrenamiento: https://huggingface.co/datasets/yrpark/seg-loom
- Repositorio GitHub del proyecto: https://github.com/YuriPark0123/seg-loom
- Script de entrenamiento stage-1: `scripts/train_stage1.py` (en el repositorio GitHub)
- Script de evaluacion stage-1: `scripts/eval_stage1.py` (en el repositorio GitHub)
- Script de evaluacion de keypoints 2D: `scripts/eval_link2d.py` (en el repositorio GitHub)
- Script de visualizacion: `scripts/vis_stage1.py` (en el repositorio GitHub)
