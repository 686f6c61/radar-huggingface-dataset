# sy000/MDA

## Resumen

MDA (Modeling Depth Ambiguity) es un método de representación de profundidad basado en mezclas de densidades, desarrollado por Siyuan Bian, Congrong Xu y Jun Gao, y publicado en arXiv (2606.02552). En lugar de predecir una única profundidad por píxel, el modelo estima varias hipótesis de profundidad con sus probabilidades asociadas, lo que elimina en gran medida los artefactos conocidos como *flying points* (puntos flotantes) en los bordes de los objetos, habituales en estimadores de profundidad feed-forward.

El repositorio `sy000/MDA` contiene dos checkpoints oficiales de investigación para predicción de geometría multi-vista (profundidad espacialmente consistente y pose de cámara a partir de un conjunto de imágenes). Ambos se construyen sobre backbones existentes (DA3 Giant y VGGT-1B) y se entrenan con una cabeza de profundidad Mixture-of-Gaussians (MoG) y una función de pérdida `logl2`. Cada checkpoint tiene aproximadamente 1,16-1,36 mil millones de parámetros y el repositorio ocupa 20,9 GB.

La relevancia actual radica en que aborda un problema estructural de los estimadores de profundidad modernos (incluidos Depth Anything 3 y VGGT) sin necesidad de post-procesado heurístico, y lo hace con pesos abiertos bajo licencia Apache 2.0, lo que facilita su evaluación y reproducción en pipelines de reconstrucción 3D, gaussian splatting y estimación de pose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones DA3 Giant y VGGT-1B con cabeza de profundidad Mixture-of-Gaussians (MoG); checkpoints PyTorch Lightning |
| Parametros totales | ~1,36 B (`DA3_MOG_Sky_LogL2.ckpt`) y ~1,16 B (`VGGT_MOG_LogL2.ckpt`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch Lightning (`.ckpt`, `save_weights_only=True`, Lightning 2.5.6); claves con prefijo `net.net.*` |

## Arquitectura y entrenamiento

MDA no es un backbone nuevo, sino una representación de profundidad y una cabeza de predicción. Los dos checkpoints incluidos envuelven dos backbones distintos: DA3 Giant (bajo `DA3Wrapper`, identificador `mda_mog_sky_l2` en `model_choice.py`, ~1,36 B de parámetros) y VGGT-1B (bajo `VGGTWrapper`, identificador `vggt_mog_l2`, ~1,16 B). Sobre cada backbone se añade una cabeza Mixture-of-Gaussians que, por cada píxel, predice varias hipótesis de profundidad junto con sus probabilidades, en lugar de una única estimación puntual.

El entrenamiento utiliza un objetivo `logl2` sobre la mezcla de gaussianas. La model card no detalla el número de tokens, la composición del dataset ni si se empleó RLHF o DPO (en un modelo de visión pura estos mecanismos no son habituales). Los checkpoints son de investigación: las claves del estado están prefijadas con `net.net.*` porque la red está envuelta en un módulo Lightning, y deben quitarse antes de cargar en la red desnuda. No son cargables mediante la API estándar `DepthAnything3.from_pretrained`.

## Capacidades

- Estimación de profundidad multi-vista con consistencia espacial entre imágenes.
- Predicción de pose de cámara a partir de un conjunto de imágenes.
- Representación de profundidad ambigua: múltiples hipótesis con probabilidades por píxel.
- Reducción de artefactos *flying-point* en bordes de objetos, sin post-procesado heurístico.
- Salida compatible con pipelines de reconstrucción 3D y gaussian splatting.
- Generación de mapa de profundidad por imagen individual (pipeline `depth-estimation`).
- Capacidades multilingües, tool calling, agentes, visión-lenguaje, audio y thinking mode: no disponibles o no aplicables (modelo puramente visual).

## Casos de uso

- Reconstrucción 3D multi-vista: combinando varias imágenes de una escena, el checkpoint predice profundidad consistente y pose de cámara, sirviendo de base para mallas o nubes de puntos sin pasos intermedios de SfM.
- Alimentación de pipelines de gaussian splatting: la salida de profundidad y pose proporciona inicializaciones geométricas para entrenar representaciones 3D Gaussian Splatting con menos artefactos en los bordes.
- Efectos de profundidad de campo y bokeh en post-producción de vídeo/imagen: la representación MoG reduce halos y contornos erróneos en bordes finos (pelo, ramas, rejillas), donde los estimadores puntuales fallan.
- Segmentación asistida por profundidad: como la cabeza devuelve probabilidades por hipótesis, se puede usar la varianza como proxy de incertidumbre para separar objetos del fondo con mayor fiabilidad.
- Investigación en geometría computacional: comparar DA3 Giant y VGGT-1B bajo la misma cabeza MoG permite estudiar el efecto de la representación independientemente del backbone.
- Evaluación de modelos de profundidad sin flying points: benchmark interno para cuantificar la mejora sobre Depth Anything 3 y VGGT estándar en métricas de error a lo largo de los bordes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de geometría (AbsRel, δ1, RMSE) comparando con los backbones base o con otros estimadores de profundidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con ~1,16-1,36 B de parámetros en fp16/aproximado. Se estima entre 2,5 y 3,5 GB para los pesos en precisión semi, más el espacio de activaciones y del backbone multi-vista (potencialmente varios GB adicionales según el número de vistas de entrada). El dato es orientativo y no está en la información publicada.
- GPU recomendadas: una GPU con al menos 16 GB de VRAM es razonable para una sola vista; para lotes multi-vista conviene una A100, H100 o similar con 40-80 GB.
- GPU de consumo: es probable que quepa en una RTX 4090 (24 GB) o RTX 4080 (16 GB) en precisión reducida y número moderado de vistas; no está confirmado en la documentación.
- Despliegue: el repositorio es de investigación; los checkpoints son `.ckpt` de PyTorch Lightning y no se cargan con `from_pretrained`. El despliegue típico sería mediante el código del proyecto (probablemente el repo `biansy000/mda-site` o el código de Depth Anything 3/VGGT) en un entorno PyTorch, no a través de vLLM, llama.cpp, Ollama o TGI (son servidores orientados a modelos de lenguaje, no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / vistas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDA (DA3 Giant) | ~1,36 B | multi-vista | Profundidad + pose, sin flying points | Apache 2.0 | HF `sy000/MDA` |
| MDA (VGGT-1B) | ~1,16 B | multi-vista | Profundidad + pose, sin flying points | Apache 2.0 | HF `sy000/MDA` |
| Depth Anything 3 | no disponible | single/multi-vista | Profundidad y pose | no disponible (depende del upstream) | HF / repo oficial |
| VGGT-1B | ~1,2 B (VGGT) | multi-vista | Geometría multi-vista | no disponible | HF `facebook/VGGT-1B` (referencia típica) |

Nota: las comparativas upstream (Depth Anything 3, VGGT) se citan como referencia del backbone; sus cifras exactas de parámetros, contexto y licencia no están en la información proporcionada y no se confirman aquí.

## Limitaciones y advertencias

- Checkpoints de investigación: no son cargables mediante `DepthAnything3.from_pretrained`; requieren código del proyecto y quitar el prefijo `net.net.*` del state dict.
- Formato `.ckpt` de PyTorch Lightning 2.5.6: puede no ser compatible con futuras versiones de Lightning si cambia el formato de serialización.
- Sin datos publicados de sesgos, idiomas ni evaluación exhaustiva en la información disponible.
- Riesgo de alucinación geométrica: como todo modelo predictivo, puede generar superficies plausibles donde no hay evidencia, especialmente en configuraciones multi-vista con poca superposición.
- La representación MoG aumenta la salida (varias hipótesis por píxel), lo que implica mayor coste de memoria y post-procesado si se quiere una única profundidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar la precisión geométrica en un caso de producción recae en el usuario.
- No hay garantía de soporte, mantenimiento ni API estable; el repositorio tiene 0 descargas en el momento de la consulta.
- No dispone de cuantizaciones publicadas (GGUF/ONNX/etc.), lo que complica el despliegue en entornos de baja VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sy000/MDA
- arXiv: https://arxiv.org/abs/2606.02552
- Página del proyecto: https://biansy000.github.io/mda-site/
- Bibliografía (BibTeX) en la model card del repositorio.
