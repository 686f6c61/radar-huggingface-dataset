# ThyaTechnology/instanthmr

## Resumen

InstantHMR Medium Commercial Fit1 es un modelo de recuperación de malla humana (human mesh recovery, HMR) que estima una malla corporal 3D estática y 70 posiciones articulares para una persona detectada en una imagen. Lo desarrolla Thya Technology como adaptación del checkpoint InstantHMR Medium Commercial Fit1 y del grafo corporal MHR de Meta (Momentum Human Rig), empaquetado en formato ONNX para ejecución en dispositivo (on-device) mediante ONNX Runtime Web.

El modelo forma parte de la demo móvil de Thya, donde se ejecuta en secuencia junto a un detector de personas (YOLO26n COCO) y un decodificador de malla. Su relevancia radica en que permite reconstrucción 3D de cuerpo humano en el navegador sin servidor, con pesos en float16 y cálculos de ajuste en float32 para evitar resultados inválidos en CPU.

El repositorio ocupa 0,1 GB e incluye dos ficheros ONNX: el de ajuste (`instanthmr_medium_fit1.onnx`) y el de malla (`mhr_body_mesh.onnx`). La arquitectura interna de la red no se detalla en la información disponible; se describe como un pipeline de estimación de parámetros de forma y pose a partir de un recorte de 288 × 288 píxeles RGB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de regresión de parámetros de malla y pose; pipeline HMR con grafo corporal MHR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 288 × 288 RGB uint8 en NHWC) |
| Tipos de cuantizacion | float16 para pesos grandes; cálculos de ajuste en float32; formato ONNX |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | SAM License (license_name: sam-license, license: other) |
| Formato de pesos | ONNX (`instanthmr_medium_fit1.onnx`, `mhr_body_mesh.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red ni los datos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas). Se sabe que el modelo deriva del checkpoint InstantHMR Medium Commercial Fit1 y del grafo corporal MHR de Meta, y que la adaptación de Thya consiste en exportar ambos a ONNX para ejecución en navegador.

La innovación técnica destacable es la doble precisión: los pesos grandes se almacenan en float16, pero el ajuste (`instanthmr_medium_fit1.onnx`) se ejecuta en float32 para evitar resultados inválidos de media precisión en CPU. El ajuste usa un único recorte por persona. El grafo de malla (`mhr_body_mesh.onnx`) devuelve los índices de caras originales como tercera salida para runtimes de navegador que no pueden leer metadatos ONNX. El pipeline completo consta de tres modelos en secuencia: detección de persona, ajuste y decodificación de malla.

## Capacidades

- Estimación de malla corporal 3D estática para una persona detectada en imagen.
- Predicción de 70 posiciones articulares (joints).
- Salida de malla con 18.439 vértices y 36.874 triángulos.
- Ejecución on-device en navegador con ONNX Runtime Web.
- Entrada: recorte RGB uint8 de 288 × 288 en orden NHWC, vector de condicionamiento de cámara en float32, rectángulo de recorte e intrínsecos de cámara.
- Exportación a OBJ y GLB (superficie estática sin textura fotográfica).
- No incluye detección de personas: requiere un detector externo (YOLO26n COCO en la demo de Thya).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingües.

## Casos de uso

- Prueba virtual de ropa en navegador: el modelo estima la malla corporal y las articulaciones a partir de una foto del usuario, permitiendo superponer prendas sobre la superficie 3D sin enviar imágenes a un servidor.
- Análisis de postura y ergonomía: las 70 posiciones articulares permiten calcular ángulos y detectar posturas incorrectas en aplicaciones de salud o prevención de riesgos laborales.
- Animación y avatares en tiempo real: la malla estática exportable a GLB sirve como base para avatares en experiencias web o videojuegos ligeros.
- Telepresencia y realidad aumentada: la reconstrucción on-device con ONNX Runtime Web encaja en aplicaciones AR que necesitan estimar el cuerpo del usuario sin infraestructura de servidor.
- Estimación antropométrica aproximada: las dimensiones de la malla pueden usarse como entrada para tallaje orientativo, con las cautelas de precisión del modelo.
- Educación y demostraciones técnicas: la demo móvil de Thya sirve como referencia de despliegue de un pipeline HMR completo en el navegador con tres modelos ONNX en secuencia.
- Prototipado de investigación en HMR: el repositorio permite reproducir el pipeline con el script `export_instanthmr.py` y verificar checksums de los ficheros originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un benchmark de Thya que incluye detección de persona, ajuste y decodificación de malla sobre una foto de muestra, excluyendo renderizado y exportación, pero no se proporcionan cifras.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,1 GB y los pesos grandes están en float16, por lo que la huella de memoria es reducida y apta para ejecución en CPU y navegador.
- GPU recomendadas: no se especifican; el diseño está orientado a ejecución on-device con ONNX Runtime Web, sin requisito de GPU dedicada.
- Compatibilidad con GPU de consumo: no disponible como dato oficial; por tamaño del repo es plausible en cualquier GPU de consumo, pero no se confirma.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime en CPU; requiere además un detector de personas externo (YOLO26n COCO en la demo de Thya).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, el propio modelo se basa en el checkpoint InstantHMR Medium Commercial Fit1 de `momolesang/InstantHMR` y en el grafo MHR de Meta, que serían las alternativas directas, pero no se ofrecen cifras de parámetros, contexto ni rendimiento para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InstantHMR Medium Commercial Fit1 (Thya, ONNX) | no disponible | no aplica | no disponible | SAM License | Hugging Face (este repo) |
| InstantHMR Medium Commercial Fit1 (original) | no disponible | no aplica | no disponible | SAM License | Hugging Face (momolesang/InstantHMR) |
| MHR body graph (Meta) | no disponible | no aplica | no disponible | SAM License | GitHub facebookresearch/MHR |

## Limitaciones y advertencias

- Los resultados son estimaciones de pose y forma corporal; las superficies ocultas, la ropa, la escala absoluta y los detalles finos pueden ser inexactos.
- Las exportaciones OBJ y GLB contienen una superficie estática sin textura fotográfica.
- Procesa una sola persona por recorte; el pipeline requiere un detector de personas previo.
- El ajuste usa un único recorte por persona, lo que limita la precisión en escenas con oclusiones o encuadres parciales.
- Es necesario añadir la traslación de cámara antes de proyectar la superficie sobre la imagen original.
- La licencia SAM License (license: other) debe revisarse antes de uso comercial; no se detallan aquí sus restricciones concretas.
- El modelo no tiene componente de lenguaje ni capacidades multilingües; no es apto para tareas de texto.
- Riesgo de sesgos en la estimación de forma corporal según la distribución de los datos de entrenamiento, no documentada en la información disponible.
- Para regenerar los ficheros se necesita ejecutar `export_instanthmr.py` en un directorio temporal y verificar los checksums SHA-256 incluidos en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThyaTechnology/instanthmr
- Demo móvil de Thya: https://demo.thya-technology.com/mobile/
- Checkpoint InstantHMR original: https://huggingface.co/momolesang/InstantHMR/tree/fcde80ffe1181c946ef99251484c80083e8faede
- Proyecto InstantHMR en GitHub: https://github.com/Naturalpad-studio/InstantHMR
- Paper InstantHMR: https://arxiv.org/abs/2611.09195
- Momentum Human Rig (Meta): https://github.com/facebookresearch/MHR
- Detector YOLO26n COCO de Thya: https://huggingface.co/ThyaTechnology/yolo26-coco
- Implementación de referencia (inferencia): https://github.com/Naturalpad-studio/InstantHMR/blob/main/instanthmr/inference.py
