# Tkameneva/splatter-image-budget-sym

## Resumen

Splatter Image with a Gaussian budget and mirror-symmetry twins es un conjunto de pesos para reconstruccion 3D de coches a partir de una sola vista, desarrollado por Taisia Kameneva y Paul Niggenaber como proyecto de la asignatura DL4CV (Bocconi, 20600). Los modelos parten del checkpoint publicado de Splatter Image (Szymanowicz et al., CVPR 2024) sobre ShapeNet-SRN cars y anaden dos mejoras: un presupuesto variable de gaussianas (budget) y gemelos de simetria especular (symmetry twins) para reforzar la consistencia geometrica.

El problema que resuelve es la reconstruccion de un objeto 3D completo desde una unica imagen, representando la escena como un conjunto de gaussianas 3D que se renderizan con splatting. La relevancia practica esta en el ahorro de computo: los modelos con budget reducen el numero de gaussianas al 10 % o 20 % del total manteniendo calidad cercana al modelo original (23.43 dB PSNR frente a 23.90 dB del modelo base con 16.384 gaussianas en el mismo protocolo), lo que abarata el almacenamiento y el renderizado en produccion.

Se distribuyen seis carpetas de pesos: `sym_ft10`, `sym_anybudget`, `ft10`, `anybudget`, `sym` y `plane2`. El repositorio ocupa 1.2 GB y la licencia es BSD-3-Clause, heredada del codigo y los modelos originales de Splatter Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de prediccion de gaussianas 3D por pixel (Splatter Image) con cabeza de gemelos de simetria (convolucion 1x1 de 516 pesos) y CNN congelada ResNet-18 para predecir el plano de simetria |
| Parametros totales | No disponible (no se indica el numero de parametros de la U-Net en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en `model_state_dict` sin estado del optimizador, formato `.pth`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch `.pth` (`model_best.pth`, `model_latest.pth`, `plane_predictor.pth`) con configuracion Hydra en `.hydra/config.yaml` |

## Arquitectura y entrenamiento

Los modelos se basan en Splatter Image, una arquitectura U-Net que, dada una imagen de entrada, predice por cada pixel un conjunto de gaussianas 3D (posicion, escala, rotacion, opacidad y color) que se renderizan mediante splatting. Todos los checkpoints se han obtenido por fine-tuning del modelo ShapeNet-SRN cars publicado por Szymanowicz et al. (CVPR 2024). El dataset de entrenamiento y evaluacion es ShapeNet-SRN cars, en la version del release de pixelNeRF, con un protocolo propio de 25 vistas sobre 703 coches de test; el modelo Sym se evalua tambien con el protocolo oficial de 250 vistas.

Las dos innovaciones principales son la gestion del presupuesto de gaussianas y la simetria especular. Los modelos `ft10` y `anybudget` aplican fine-tuning con un presupuesto fijo del 10 % o un presupuesto aleatorio por paso, respectivamente. Los modelos `sym*` incorporan gemelos de simetria: un cabezal de convolucion 1x1 con 516 pesos (interruptor por gaussiana y desplazamiento de color) que, junto con el plano de simetria predicho por la CNN ResNet-18 congelada `plane2`, genera la gaussiana espejo correspondiente; el espejado en si es codigo sin pesos (`scene/symmetry.py`). La ablacion "twins switched off" se obtiene ejecutando Sym+AnyBudget con `--sym_mode twins_off`. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconstruccion 3D de coches a partir de una unica imagen de entrada (single-view).
- Prediccion de gaussianas 3D renderizables mediante splatting.
- Control del presupuesto de gaussianas: modelos entrenados para operar con el 10 % o el 20 % de las gaussianas del modelo base (16.384 en el original).
- Simetria especular automatica mediante gemelos y prediccion del plano de simetria con una CNN congelada.
- Evaluacion con metricas de calidad de imagen renderizada: PSNR, SSIM y LPIPS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Reconstruccion 3D de vehiculos en catalogos y configuradores: a partir de una foto del cliente, el modelo genera una representacion 3D con gaussianas que puede renderizarse desde angulos arbitrarios; los modelos con budget del 10 % reducen el coste de almacenamiento y renderizado.
- Prototipado rapido en diseno automotriz: con una sola vista de un concepto, se obtiene una malla implicita de gaussianas util para iterar sobre proporciones antes de modelar en CAD.
- Generacion de activos 3D para simuladores y videojuegos: el modelo produce representaciones 3D ligeras (10 % o 20 % de gaussianas) adecuadas para entornos con presupuesto de memoria y GPU limitado.
- Aumento de datasets de vision: reconstruir coches desde una vista permite sintetizar vistas nuevas para entrenar detectores o clasificadores con datos aumentados.
- Investigacion en reconstruccion monocular: los checkpoints `sym`, `ft10` y `anybudget` sirven como puntos de partida y baselines reproducibles para comparar tecnicas de simetria y compresion de gaussianas.
- Evaluacion comparativa de metodos de splatting: el protocolo de 25 vistas sobre 703 coches de test y las metricas PSNR/SSIM/LPIPS permiten medir mejoras de forma estandarizada frente al modelo base de Splatter Image.
- Despliegue en pipelines de renderizado en tiempo real: al operar con un 10 % de gaussianas, el modelo facilita la integracion en visores web o moviles con requisitos de latencia estrictos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 703 coches de test de ShapeNet-SRN, protocolo propio de 25 vistas con regla de ranking hibrida (salvo indicacion):

| Modelo | Gaussianas conservadas | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---|---|---|---|---|
| Sym+FT10 | 10 % | 23.43 | 0.918 | 0.090 |
| Sym+AnyBudget | 10 % / 20 % | 23.28 / 23.79 | 0.917 / 0.923 | 0.093 / 0.078 |
| FT-10 | 10 % | 23.16 | 0.914 | 0.099 |
| AnyBudget | 10 % / 20 % | 22.95 / 23.44 | 0.912 / 0.918 | 0.104 / 0.088 |
| Sym | 100 % | 24.21 (protocolo oficial, 250 vistas) | 0.926 | 0.071 |
| Splatter Image original (referencia) | 100 % (16.384 gaussianas) | 23.90 | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio de pesos ocupa 1.2 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible; al tratarse de una U-Net con renderizado por splatting, se espera que pueda ejecutarse en GPU consumer, pero no se especifican modelos concretos.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: scripts de evaluacion del repositorio de codigo (`python -m src.evaluation.eval_budget cars --experiment_path ... --ckpt ... --criteria hybrid --budgets 0.1`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Representacion | Gaussianas | PSNR (protocolo propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sym+FT10 (este repo) | Gaussian splatting monocular | 10 % | 23.43 | BSD-3-Clause | Pesos en Hugging Face |
| Splatter Image original | Gaussian splatting monocular | 100 % (16.384) | 23.90 | BSD-3-Clause | Codigo y pesos publicos |
| Sym (este repo) | Gaussian splatting + simetria | 100 % | 24.21 (protocolo oficial) | BSD-3-Clause | Pesos en Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros metodos de reconstruccion monocular (por ejemplo, basados en NeRF o en mallas) ni de sus cifras bajo el mismo protocolo.

## Limitaciones y advertencias

- Dominio restringido: los modelos estan entrenados y evaluados exclusivamente en ShapeNet-SRN cars; no hay evidencia de generalizacion a otras categorias de objetos ni a imagenes reales fuera de ese dataset.
- Entrada de una sola vista: la reconstruccion depende por completo de la informacion visible en la imagen de entrada; las partes ocluidas se infieren y pueden ser incorrectas.
- Riesgo de artefactos: la simetria especular asume objetos simetricos; en coches con asimetrias reales (danos, accesorios, modificaciones) los gemelos pueden introducir geometria incorrecta.
- Presupuesto reducido: los modelos con budget del 10 % pierden calidad frente al modelo completo (23.43 dB frente a 23.90 dB en el mismo protocolo); el 20 % mejora el resultado pero no iguala al 100 %.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; debe conservarse el aviso de copyright y la clausula de no endoso.
- Dependencia de pesos auxiliares: los modelos simetricos requieren el checkpoint `plane2/plane_predictor.pth` en la ruta `weights/plane2/`; sin el, la evaluacion falla.
- Estado del proyecto: se trata de un trabajo academico de asignatura con 0 descargas y 1 like en el momento de la consulta; no hay garantia de mantenimiento ni soporte.
- No disponible: informacion sobre sesgos, latencia, requisitos de hardware y comportamiento fuera del dominio de coches.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tkameneva/splatter-image-budget-sym
- Codigo y resultados del proyecto: https://github.com/paulniggenaber/splatter-image
- Splatter Image original: https://github.com/szymanowiczs/splatter-image
- Paper de Splatter Image (Szymanowicz et al., CVPR 2024): no disponible como enlace directo en la informacion proporcionada
- Dataset ShapeNet-SRN (release de pixelNeRF): no disponible como enlace directo en la informacion proporcionada
