# sizzleCarl/cortex-anatomy-detector-v3

## Resumen

Cortex Anatomy Detector V3 es un conjunto de clasificadores de imagen especializados, desarrollado por el usuario sizzleCarl, orientado a la deteccion de deformidades anatomicas graves en ilustraciones de personajes generadas por IA, tanto en estilo anime como fotorrealista. No es un modelo generativo ni un VLM: es una suite de cabezas de clasificacion binaria y de tres clases construidas sobre backbones de vision preentrenados (ViT, SwinV2, EVA02, SigLIP y DINOv2) mediante la libreria `timm`. Su proposito es servir como puerta de control de calidad en pipelines de muestreo automatico, decidiendo si una imagen debe descartarse y regenerarse.

El modelo aborda un problema concreto: los VLM de proposito general y los backbones entrenados con fotografia natural tienden a pasar por alto errores anatomicos severos en ilustraciones estilizadas o con multiples personajes, mientras que sobreactivan la alarma ante poses normales, escorzos de perspectiva o pequenos errores en el numero de dedos. La propuesta de V3 es un enrutado por estilo (anime frente a fotorrealista) hacia backbones especializados en cada dominio, combinado con una perdida de ranking asimetrica y una calibracion estricta sobre validacion out-of-fold.

El modelo esta disenado para inferencia en CPU, con latencias declaradas de aproximadamente 100 ms para el especialista fotorrealista principal y de 821 ms para el especialista anime principal en pruebas de humo con 8 hilos. La licencia es Apache 2.0 y los pesos se distribuyen en FP16 en formato `safetensors`. El repositorio ocupa 2.4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de clasificadores de imagen sobre backbones ViT, SwinV2, EVA02, SigLIP y DINOv2, con enrutado por estilo |
| Parametros totales | no disponible (depende del checkpoint; cinco backbones especialistas) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada de 448x448, 448x256 o 518x294 segun checkpoint) |
| Tipos de cuantizacion | FP16 en los pesos distribuidos; el autor menciona INT8 y ONNX Runtime como opciones de optimizacion no incluidas |
| Idiomas soportados | en (etiquetas y documentacion; la tarea es de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

La suite V3 no es un unico transformer, sino un ensemble de cinco especialistas de clasificacion. Tres de ellos cubren la rama anime y se construyen sobre backbones preentrenados en dominio anime de SmilingWolf: `wd-vit-large-tagger-v3` (entrada 448x448 con relleno blanco, orden de canales BGR), `wd-swinv2-tagger-v3` (misma entrada) y `wd-eva02-large-tagger-v3` (misma entrada, RGB). Los otros dos cubren la rama fotorrealista: `vit_base_patch16_siglip_384` con entrada 448x256 RGB y `vit_large_patch14_dinov2.lvd142m` con entrada 518x294 RGB. Cada checkpoint se exporto a FP16 con una fidelidad numerica verificada frente a su version FP32 de entrenamiento, con una diferencia media absoluta de logits inferior o igual a 0.036.

El entrenamiento se realizo sobre 982 imagenes etiquetadas manualmente por humanos, correspondientes a 122 personajes unicos (783 anime y 199 fotorrealistas), divididas en cinco pliegues estrictamente disjuntos por personaje para evitar fuga de identidad. La perdida combina BCE con suavizado de etiquetas, una entropia cruzada auxiliar de tres clases (normal, minor, severe) y una perdida de ranking asimetrica dentro de escena que empuja las puntuaciones de falsos positivos normales por debajo de las deformidades verdaderas, con el objetivo de maximizar el recall bajo un presupuesto estricto de falsos positivos inferior al 10%. La calibracion de normalizacion y umbrales operativos (fpr5, fpr8, fpr10) se realizo exclusivamente sobre ejemplos negativos de validacion out-of-fold, nunca sobre el benchmark sellado. Una auditoria ciega de reetiquetado sobre 100 imagenes estratificadas reporto un 95.0% de acuerdo binario (kappa de Cohen 0.892) y una estabilidad de recall de casos severos de 34 sobre 35 (97.1%), con un techo estimado de AUROC Bayes de 0.974.

## Capacidades

- Clasificacion binaria y de tres clases de imagenes de personajes generados por IA: normal, minor y severe.
- Deteccion de deformidades estructurales graves: extremidad, mano, brazo, pierna, pie u organo extra completo, ausencia de una extremidad entera, fusion gruesa de miembros o union anatomicamente imposible.
- Tolerancia explicita a poses normales, escorzos de perspectiva, oclusion, interacciones entre dos personas y manos en primera persona.
- Enrutado por estilo: selecciona la rama anime o fotorrealista segun la ilustracion de entrada.
- Inferencia en CPU sin GPU, con latencias declaradas de 100 ms a 821 ms por vista segun el especialista.
- Capacidad de ensemble: combina hasta cinco especialistas en configuracion de 1 vista o 4 vistas por imagen.
- No es un modelo generativo: no produce texto, codigo ni imagenes, y no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Control de calidad en pipelines de generacion de imagenes: el modelo se situa como puerta de salida tras el muestreo y decide si una imagen se acepta o se reencola para regeneracion, usando los umbrales fpr5, fpr8 o fpr10 segun el presupuesto de reintentos.
- Filtrado de datasets sinteticos: procesar lotes masivos de ilustraciones anime o fotorrealistas generadas para descartar imagenes con deformidades severas antes de incorporarlas a un dataset de entrenamiento, aprovechando la inferencia en CPU.
- Moderacion de contenido en plataformas de arte generativo: detectar automaticamente salidas con errores anatomicos evidentes antes de publicarlas, reduciendo la carga de revision manual.
- Enrutado de reintentos en servicios de generacion bajo demanda: integrar el clasificador en el backend para decidir si una peticion de usuario necesita una segunda pasada de muestreo, con latencias compatibles con CPU.
- Evaluacion comparativa de modelos generativos: usar el detector como metrica automatica de calidad anatomica al comparar checkpoints o pipelines de generacion de personajes.
- Investigacion sobre evaluacion de imagenes generadas: emplear los checkpoints y las metricas publicadas como linea base reproducible para estudiar deteccion de errores estructurales en dominios estilizados.
- Despliegue en entornos sin GPU: el diseno CPU-first permite ejecutar el control de calidad en contenedores o servicios sin acelerador, con latencias de decenas a cientos de milisegundos por vista.

## Benchmarks y rendimiento

Evaluacion sobre un benchmark sellado de 160 imagenes anotadas por humanos (29 deformidades severas y 131 imagenes aceptables; 124 anime y 36 fotorrealistas), sin solapamiento de imagenes ni de personajes con el conjunto de entrenamiento.

| Configuracion | Ambito | AUROC | AP | Recall @ FPR<10% (FP<=13) | AUROC anime (124) | AUROC foto (36) |
|---|---|---:|---:|---:|---:|---:|
| Linea base comercial de produccion | API externa | 0.717 | 0.41 | 11/29 (37.9%) | 0.684 | 0.817 |
| V3 routed full (ensemble 5 pliegues) | CPU | 0.751 | 0.46 | 14/29 (48.3%) | 0.735 | 0.878 |
| V3 routed full + hibrido con linea base | Hibrido 5 pliegues | 0.773 | 0.49 | 17/29 (58.6%) | 0.760 | 0.867 |
| Fold-0 minimal subido (1 vista) | CPU (`vitl_f0` + `siglip_f0`) | 0.792 | 0.43 | 17/29 (58.6%) | 0.781 | 0.817 |
| Fold-0 minimal subido (4 vistas) | CPU (`vitl_f0` 4v + `siglip_f0`) | 0.805 | 0.44 | 13/29 (44.8%) | 0.798 | 0.817 |
| Fold-0 full subido (4 vistas) | CPU (los 5 pesos `f0`) | 0.784 | 0.42 | 12/29 (41.4%) | 0.774 | 0.806 |

Nota de transparencia del autor: los pesos subidos son los checkpoints FP16 del pliegue 0. Dado que el benchmark sellado contiene solo 29 ejemplos positivos (intervalo de confianza bootstrap del 95% de aproximadamente mas o menos 0.09), se reportan tanto las medias de validacion cruzada de 5 pliegues como las metricas exactas verificadas del pliegue 0 en FP16.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado explicitamente para ejecucion en CPU. Latencias observadas con 8 hilos en PyTorch FP32: 100 ms para `v3_photo_siglip_f0` y 821 ms para `v3_anime_vitl_f0` (una vista, sin TTA).
- Memoria: el repositorio completo ocupa 2.4 GB; los checkpoints individuales van de 180.0 MB (`v3_photo_siglip_f0`) a 603.5 MB (`v3_anime_eva02l_rgb_f0`).
- GPU: no se especifican requisitos de GPU; el diseno prioriza CPU. No hay datos publicados de VRAM ni de rendimiento en A100, H100 o RTX 4090.
- GPU de consumo: no aplica como requisito; cualquier GPU con suficiente memoria podria ejecutar los backbones, pero no se documenta.
- Opciones de despliegue: PyTorch con `timm`; el autor menciona ONNX Runtime e INT8 como vias de reduccion de latencia, aunque no se incluyen artefactos ONNX en la informacion disponible.
- Throughput: no disponible; solo se publican latencias por vista en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cortex Anatomy Detector V3 | Ensemble de clasificadores de imagen | no disponible (5 backbones) | 448x448, 448x256, 518x294 | AUROC 0.792 (1 vista) en holdout-160 | Apache 2.0 | Hugging Face |
| Linea base comercial de produccion (referenciada por el autor) | API externa de evaluacion | no disponible | no disponible | AUROC 0.717 en holdout-160 | propietaria | API |
| Backbones individuales WD-ViT-Large, WD-SwinV2, WD-EVA02-Large, SigLIP-Base, DINOv2-Large | Clasificadores de vision preentrenados | no disponible | 448x448, 448x256, 518x294 | no disponible de forma aislada para esta tarea | varian (mayoritariamente Apache 2.0 o MIT) | Hugging Face |

No se dispone de comparativas publicadas frente a otros detectores de calidad anatomica especificos, por lo que la comparacion se limita a la linea base comercial citada por el autor y a los backbones upstream utilizados.

## Limitaciones y advertencias

- El benchmark sellado contiene solo 29 ejemplos positivos, con un intervalo de confianza bootstrap del 95% de aproximadamente mas o menos 0.09; las metricas tienen alta incertidumbre estadistica.
- El recall bajo FPR<10% es moderado (17 de 29 en la mejor configuracion subida, 58.6%); el modelo no detecta todas las deformidades severas.
- El modelo esta entrenado para distinguir errores estructurales graves; errores menores como el numero de dedos se toleran deliberadamente y no deben tratarse como fallos del detector.
- El conjunto de entrenamiento es pequeno (982 imagenes, 122 personajes) y esta limitado a dos estilos (anime y fotorrealista); el rendimiento en otros estilos, como 3D, pintura o caricatura, no esta documentado.
- Los pesos subidos corresponden solo al pliegue 0; las metricas de validacion cruzada de 5 pliegues no se reproducen con los pesos distribuidos.
- El modelo solo maneja documentacion y etiquetas en ingles; no es un modelo multilingue ni generativo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre sesgos de los backbones upstream.
- Riesgo de falsos positivos en poses complejas, escorzos y escenas con multiples personajes; el autor reconoce que los VLM generales sobreactivan en estos casos y el diseno intenta mitigarlo, pero no lo elimina.
- No se han publicado datos de sesgo demografico, etnico o de genero para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizzleCarl/cortex-anatomy-detector-v3
- Backbone anime principal: https://huggingface.co/SmilingWolf/wd-vit-large-tagger-v3
- Backbone anime secundario: https://huggingface.co/SmilingWolf/wd-swinv2-tagger-v3
- Backbone anime terciario: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Libreria timm: https://github.com/huggingface/pytorch-image-models
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
