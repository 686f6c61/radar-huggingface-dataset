# Tkameneva/splatter-image-budget-sym

## Resumen

Splatter Image with a Gaussian budget and mirror-symmetry twins es un conjunto de pesos de un modelo de reconstruccion 3D de una sola vista, desarrollado por Taisia Kameneva y Paul Niggenaber como proyecto del curso DL4CV de la Universidad Bocconi. El modelo parte del Splatter Image original (Szymanowicz et al., CVPR 2024) y lo fine-tunea sobre la categoria de coches de ShapeNet-SRN para introducir dos innovaciones: un presupuesto variable de gaussianas (budget) y un mecanismo de simetria especular mediante "twins" gaussianas.

El problema que aborda es la reconstruccion de un objeto 3D completo a partir de una unica imagen RGB, representando la escena como un conjunto de gaussianas 3D que se renderizan por splatting. La relevancia practica esta en que permite reducir el numero de gaussianas necesarias (hasta un 10 % del total original de 16.384) manteniendo una calidad competitiva, lo que abarata el almacenamiento y el renderizado en pipelines de reconstruccion.

El repositorio contiene seis checkpoints distintos (Sym+FT10, Sym+AnyBudget, FT-10, AnyBudget, Sym y el CNN de plano congelado) mas las configuraciones Hydra necesarias para evaluarlos. No es un modelo de lenguaje: es un modelo de vision 3D especializado, por lo que muchas de las filas de especificaciones habituales (idiomas, contexto, cuantizacion) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con cabezas de prediccion de gaussianas 3D (Splatter Image) + cabeza twin de simetria especular (convolucion 1x1) + CNN de plano congelado (ResNet-18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | checkpoints PyTorch (`model_best.pth`, `model_latest.pth`, `plane_predictor.pth`) con configuracion Hydra `.hydra/config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Splatter Image: una red U-Net que, a partir de una unica imagen de entrada, predice un conjunto de gaussianas 3D (posicion, escala, rotacion, opacidad y color) que se renderizan mediante splatting gaussiano diferencial. Sobre esta base, los autores anaden un mecanismo de simetria especular: una cabeza twin (convolucion 1x1 de 516 pesos que produce un interruptor por gaussiana y un desplazamiento de color) que genera gaussianas espejo respecto a un plano de simetria. El plano lo predice un CNN ResNet-18 congelado (`plane2/`), y el propio espejado es codigo sin pesos (`scene/symmetry.py`).

El entrenamiento parte del modelo oficial de coches de ShapeNet-SRN publicado por Splatter Image y aplica fine-tuning con dos ejes experimentales: (1) un presupuesto de gaussianas (budget), bien fijado al 10 %, bien aleatorio por paso para que el modelo funcione con cualquier presupuesto (AnyBudget); y (2) la simetria especular con twins. Los modelos simetricos se apoyan en el modelo `sym/` (entrenado por Paul Niggenaber) como punto de partida; los modelos con budget fueron entrenados por Taisia Kameneva. El dataset es ShapeNet-SRN cars en la version de pixelNeRF, evaluado con un protocolo propio de 25 vistas sobre 703 coches de test, ademas del protocolo oficial de 250 vistas para el modelo Sym.

## Capacidades

- Reconstruccion 3D de una sola vista: genera una representacion de gaussianas 3D completa a partir de una unica imagen RGB de un coche.
- Renderizado por splatting gaussiano diferencial con calidad fotometrica medida en PSNR, SSIM y LPIPS.
- Control del presupuesto de gaussianas: los modelos AnyBudget permiten operar con distintos porcentajes de gaussianas (evaluados al 10 % y 20 %).
- Simetria especular aprendida: los modelos `sym*` incorporan twins gaussianas y prediccion del plano de simetria, lo que mejora la coherencia geometrica.
- Ablacion de simetria: el mismo modelo Sym+AnyBudget puede ejecutarse con `--sym_mode twins_off` para desactivar los twins.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de dominio restringido a coches.

## Casos de uso

- Reconstruccion 3D de vehiculos a partir de fotografia unica: el modelo genera una nube de gaussianas 3D de un coche desde una sola imagen, util para catalogos, tasaciones o visualizacion en e-commerce donde solo se dispone de una foto.
- Prototipado rapido en pipelines de vision 3D: al reducir el presupuesto de gaussianas al 10 %, el modelo permite iterar sobre representaciones 3D ligeras antes de pasar a un escaneo multivista completo.
- Renderizado en tiempo real con presupuesto controlado: los modelos AnyBudget permiten ajustar el numero de gaussianas segun la potencia del dispositivo de destino, algo relevante para visores web o moviles.
- Aumento de datos sinteticos: las reconstrucciones simetricas pueden usarse para generar vistas novedosas de vehiculos y ampliar datasets de entrenamiento de otros modelos de deteccion o segmentacion.
- Investigacion en simetria aprendida: el checkpoint `sym/` y la cabeza twin sirven como base para estudiar como imponer simetria especular en representaciones gaussianas, con ablaciones ya implementadas.
- Benchmarking de reconstruccion monocular: los seis checkpoints y el protocolo de 25 vistas permiten comparar variantes de budget y simetria bajo condiciones controladas sobre ShapeNet-SRN cars.
- Docencia y reproduccion de resultados: el repositorio incluye comandos de evaluacion y configuraciones Hydra que facilitan reproducir las cifras del informe del proyecto.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 703 coches de test de ShapeNet-SRN, protocolo propio de 25 vistas y regla de ranking hibrida (salvo donde se indique):

| Modelo | Gaussianas | PSNR ↑ | SSIM ↑ | LPIPS ↓ |
|---|---|---|---|---|
| Sym+FT10 | 10 % | 23,43 | 0,918 | 0,090 |
| Sym+AnyBudget | 10 % / 20 % | 23,28 / 23,79 | 0,917 / 0,923 | 0,093 / 0,078 |
| FT-10 | 10 % | 23,16 | 0,914 | 0,099 |
| AnyBudget | 10 % / 20 % | 22,95 / 23,44 | 0,912 / 0,918 | 0,104 / 0,088 |
| Sym (protocolo oficial, 250 vistas) | 100 % | 24,21 | 0,926 | 0,071 |
| Splatter Image original (referencia) | 100 % (16.384) | 23,90 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 1,2 GB e incluye seis checkpoints, por lo que cada modelo individual es de tamano moderado.
- GPU recomendadas: no especificadas por los autores; al tratarse de un U-Net con renderizado gaussiano diferencial, se beneficia de GPU con soporte CUDA (por ejemplo, RTX 3090/4090 o A100/H100 para lotes grandes).
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no se confirma en la model card.
- Opciones de despliegue: scripts de evaluacion del repositorio (`python -m src.evaluation.eval_budget`), con pesos PyTorch y configuracion Hydra; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR (SRN cars) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Splatter Image (original, Szymanowicz et al.) | no disponible | no aplica | 23,90 (protocolo propio) | BSD-3-Clause | Codigo y pesos publicos en GitHub |
| Este modelo (Sym+FT10) | no disponible | no aplica | 23,43 con 10 % de gaussianas | BSD-3-Clause | Pesos en Hugging Face |
| pixelNeRF (referencia de dataset) | no disponible | no aplica | no disponible | no disponible | Publico |

La comparativa se limita al Splatter Image original, del que estos pesos son fine-tuning, y a pixelNeRF como origen del dataset; no se dispone de cifras de otros metodos de reconstruccion monocular en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente sobre la categoria de coches de ShapeNet-SRN; no se espera buen rendimiento en otras clases de objetos.
- Dependencia de una unica vista: la calidad de la reconstruccion cae con oclusiones fuertes o angulos de camara atipicos.
- Simetria asumida: el mecanismo de twins impone simetria especular, lo que puede perjudicar objetos asimetricos dentro de la propia categoria.
- Presupuesto bajo: al 10 % de gaussianas se observa una caida de PSNR respecto al modelo completo (23,43 frente a 24,21 en el protocolo oficial, aunque las cifras no son directamente comparables por el cambio de protocolo).
- Sin datos de sesgo, alucinacion o idioma: no aplica en el sentido habitual, pero no hay evaluacion de robustez fuera de ShapeNet-SRN.
- Licencia BSD-3-Clause: permite uso comercial con atribucion, pero conviene revisar las condiciones del Splatter Image original del que deriva.
- Estado del repositorio: 0 descargas y creado en diciembre de 2026; es un artefacto academico, sin mantenimiento ni soporte garantizado.
- Los pesos se distribuyen como `model_state_dict` sin estado del optimizador; requieren el codigo del repositorio y las configuraciones Hydra para funcionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tkameneva/splatter-image-budget-sym
- Codigo del proyecto (rama `final-cleanup`): https://github.com/paulniggenaber/splatter-image
- Splatter Image original (Szymanowicz et al., CVPR 2024): https://github.com/szymanowiczs/splatter-image
- Dataset ShapeNet-SRN (release de pixelNeRF): referenciado en el repositorio de codigo, sin URL directa en la model card.
